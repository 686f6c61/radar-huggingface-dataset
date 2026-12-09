# sartajbhuvaji/Gemma-4-31B-IT-NVFP4-FP8attn-text

## Resumen

Gemma-4-31B-IT-NVFP4-FP8attn-text es una cuantización derivada del modelo Gemma 4 de 31 mil millones de parámetros en su variante instruct, publicada por el desarrollador independiente Sartaj Bhuvaji. Parte del checkpoint NVFP4 oficial de NVIDIA (nvidia/Gemma-4-31B-IT-NVFP4) y aplica dos modificaciones: elimina la torre de visión SigLIP y recuantiza las 230 proyecciones de atención de BF16 a FP8, reduciendo el peso del repositorio de 32,63 GB a 23,00 GB (−29,5 %). El resultado es un modelo exclusivamente de texto, con licencia Apache 2.0 y pesos en formato safetensors.

La motivación es concreta: el build de NVIDIA deja 63 módulos sin cuantizar, de los cuales 60 son bloques de atención, lo que convierte la atención en BF16 en el mayor bloque individual del archivo (15,85 GB de 7,93B parámetros). El autor cuantiza únicamente los pesos de esas proyecciones a float8_e4m3 con escala por tensor, sin tocar las MLP (que permanecen byte a byte idénticas a las de NVIDIA) ni las escalas RMSNorm q_norm y k_norm.

Es relevante para quienes despliegan Gemma 4 en entornos con memoria limitada y no necesitan entrada multimodal: reduce el espacio en disco y acelera la decodificación en batch 1, que está limitada por ancho de banda de memoria, a cambio de renunciar a la ganancia de prefill (las activaciones BF16 no alimentan los tensor cores FP8) y de degradar el rendimiento de decodificación especulativa. El autor documenta la verificación de identidad bit a bit de las proyecciones extraídas y una comparación de divergencia KL frente al modelo BF16 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), con atención y MLP por capas; `attention_k_eq_v` en 10 capas |
| Parámetros totales | 30.697.345.340 (30,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (MLP, grupo 16) heredado de NVIDIA; FP8 `float8_e4m3` con escala por tensor en atención; BF16 en embeddings y normas |
| Idiomas soportados | Inglés (declarado en la model card); el autor reporta traducción al alemán correcta en pruebas cualitativas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 23,0 GB); etiquetado como 8-bit |
| Componentes | MLP 20,8B (NVFP4), atención 7,93B (FP8), embeddings atados 1,41B (BF16); torre de visión eliminada |
| Librería declarada | transformers (aunque el checkpoint no carga en transformers, ver limitaciones) |
| Creado / actualizado | 2026-08-22 / 2026-11-02 |
| Descargas / likes | 32 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Gemma 4, con 60 capas y un total de 30,7B parámetros. Una particularidad estructural es que Gemma 4 activa `attention_k_eq_v`, de modo que 10 capas comparten K y V y carecen de `v_proj` separada; por eso el recuento de proyecciones de atención recuantizadas es 230 y no 240. Los embeddings están atados y suman 1,41B parámetros. El modelo original incluye una torre de visión SigLIP de aproximadamente 576M parámetros que en esta variante se ha eliminado por completo.

No se aporta información sobre el entrenamiento original (número de tokens, composición del dataset, fases de RLHF o DPO), ya que esta ficha describe una cuantización, no un modelo entrenado desde cero. La innovación técnica del checkpoint es el proceso de cuantización: extracción de los pesos de atención del build de NVIDIA (que los conserva en BF16), conversión a FP8 solo de pesos con escala por tensor, y verificación de que la extracción es bit-idéntica al original BF16 (diferencia máxima 0,0000 en `q_proj` de las capas 0, 30 y 59). Las MLP conservan la cuantización NVFP4 de dos niveles de NVIDIA, cuya reconstrucción de rango se valida (`weight_scale.max() × weight_scale_2 × 6 = 0,261719`, igual al absmax original). El autor documenta además el impacto en decodificación especulativa: el borrador `google/gemma-4-31B-it-assistant` (0,47B) fue entrenado contra el objetivo BF16, y cuantizar el objetivo reduce los tokens por forward pass de 2,220 (BF16) a 1,655 (NVFP4 de NVIDIA) y a 1,247 (esta variante), es decir, una pérdida del 43,8 % del techo aritmético de aceleración.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (variante IT).
- Razonamiento y respuesta a preguntas de tipo múltiple elección (el modelo base reporta GPQA).
- Aritmética y resolución de problemas numéricos: el autor verifica 17 × 24 = 408 con resultados equivalentes al BF16.
- Traducción: se reporta una traducción al alemán idéntica a nivel de token respecto a la referencia BF16.
- Capacidades multilingües limitadas: la model card solo declara inglés, aunque la prueba cualitativa sugiere transferencia parcial a otras lenguas.
- Sin visión: la torre SigLIP ha sido eliminada, por lo que no procesa imágenes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Audio: no soportado.

## Casos de uso

- Despliegue de chat de texto en GPUs con memoria ajustada: al ocupar 23 GB en lugar de 32,63 GB, el checkpoint cabe en tarjetas de 24 GB con cuantización adicional o en GPUs de 48 GB con margen para caché KV, siempre que no se requiera entrada de imagen.
- Servicio de generación en batch 1 con latencia sensible al ancho de banda: la decodificación está limitada por memoria, y el recorte de atención a FP8 reduce el tráfico de pesos en esa fase, lo que se traduce en mayor velocidad por token.
- Traducción automática de documentos de texto: el modelo produce traducciones token-idénticas a la referencia BF16 en las pruebas del autor, lo que lo hace apto para pipelines de traducción donde no se necesita multimodalidad.
- Asistente de cálculo y resolución de problemas aritméticos: verificado con resultados correctos en operaciones como 17 × 24, adecuado para tareas de matemáticas escolares o validación numérica en formularios.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para estudiar el efecto de cuantizar atención en FP8 frente a mantenerla en BF16, con métricas de KL y top-1 publicadas por el autor.
- Investigación sobre decodificación especulativa con objetivos cuantizados: el checkpoint documenta la degradación de tokens por forward pass (de 2,220 a 1,247), útil para calibrar expectativas en pipelines que combinan drafter y objetivo cuantizado.
- Sustitución de un modelo multimodal por uno de texto en producción: si el pipeline solo consume texto, eliminar la torre de visión reduce 576M parámetros y 1,15 GB sin afectar a las rutas de texto.

## Benchmarks y rendimiento

El autor no publica benchmarks de precisión estándar (MMLU, HumanEval, GSM8K) para esta variante. Sí reporta métricas de divergencia frente al BF16 `google/gemma-4-31B-it` mediante la plantilla de chat, sobre seis prompts:

| Métrica | NVIDIA NVFP4 | Esta variante |
|---|---|---|
| Peor top-1 | 0,7826 | 0,9130 |
| Peor KL | 1,448e-01 | 1,716e-01 |
| Tokens por forward del objetivo (decodificación especulativa) | 1,655 | 1,247 |
| Pérdida de techo de speedup frente a BF16 (2,220 tok/fwd) | −25,4 % | −43,8 % |

El autor advierte que seis prompts son una muestra pequeña, que la columna top-1 no está limpiamente ordenada entre ambos builds y que la KL sobre un vocabulario de 262k es mucho más sensible que la precisión en múltiple elección. Cita como referencia que NVIDIA publicó GPQA 85,35 % frente a 85,80 % para su build, lo que considera prácticamente sin pérdida.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 23,0 GB en disco; en runtime, sin embargo, NVFP4 no se beneficia de ahorro de memoria si no hay tensor cores FP4 nativos (ver más abajo). Una A100 de 40 GB se quedó sin memoria al cargar este checkpoint según el autor.
- GPU recomendadas: Blackwell (para tensor cores FP4 nativos y máximo aprovechamiento del formato NVFP4); A100 y T4 están validadas por `ModelOptMixedPrecisionConfig.get_min_capability()` (SM75 y SM80) mediante el kernel `MarlinNvFp4LinearKernel`, que repaqueta a W4A16.
- Caché KV en FP8: requiere SM89 o superior. En tarjetas anteriores hay que pasar `--kv-cache-dtype bfloat16`, o vLLM rechaza la carga con el error de backend Triton.
- Cabe en GPU de consumo: no confirmado; con 23 GB de pesos más caché KV, una RTX 4090 de 24 GB queda al límite y no hay datos publicados de ejecución en esa tarjeta.
- Opciones de despliegue: vLLM es la vía documentada (selecciona `MarlinNvFp4LinearKernel`); transformers no puede cargar el checkpoint porque `quant_method: modelopt` no está soportado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo la métrica relativa de tokens por forward pass en decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Tamaño en disco | Notas |
|---|---|---|---|---|---|---|
| Esta variante (sartajbhuvaji) | 30,7B | No disponible | NVFP4 MLP + FP8 atención | Apache 2.0 | 23,00 GB | Solo texto; sin torre de visión |
| nvidia/Gemma-4-31B-IT-NVFP4 | 30,7B (aprox.) | No disponible | NVFP4 MLP, atención BF16 | Apache 2.0 (según base) | 32,63 GB | Multimodal; punto de partida |
| google/gemma-4-31B-it | 30,7B (aprox.) | No disponible | BF16 | Términos Gemma (no confirmado) | No disponible | Referencia de calidad; borrador asociado de 0,47B |
| google/gemma-4-31B-it-assistant | 0,47B | No disponible | BF16 | No disponible | No disponible | Borrador para decodificación especulativa |

No se dispone de datos de benchmarks comparativos adicionales entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de visión SigLIP se ha eliminado; para tareas de imagen hay que usar el modelo base.
- NVFP4 no requiere Blackwell bajo vLLM, pero sin tensor cores FP4 nativos el kernel Marlin repaqueta a W4A16 y el ahorro de tamaño almacenado no se convierte en ahorro de memoria en runtime; el autor reporta OOM en una A100 de 40 GB al cargar 23 GB.
- La caché KV en FP8 exige SM89 o superior; en GPUs más antiguas hay que forzar `bfloat16` en vLLM.
- transformers no puede cargar el checkpoint (`quant_method: modelopt` no soportado), lo que contradice la etiqueta `library_name: transformers` del repo.
- La decodificación especulativa pierde el 43,8 % del techo de aceleración frente al objetivo BF16; un "hasta 3×" publicado para el emparejamiento BF16 no se traslada a este objetivo cuantizado.
- La validación de calidad se basa en seis prompts, muestra pequeña y con ordenamiento inconsistente en top-1; el propio autor pide tratar los datos como indicativos.
- La model card solo declara inglés; el rendimiento en otros idiomas no está evaluado sistemáticamente.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta variante; heredados del modelo base Gemma 4 IT.
- Uso comercial: la licencia del repo es Apache 2.0, pero conviene verificar los términos del modelo base de Google antes de un despliegue en producción.
- No hay información sobre tool calling, agentes ni modo thinking; no asumir su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sartajbhuvaji/Gemma-4-31B-IT-NVFP4-FP8attn-text
- Modelo base: https://huggingface.co/nvidia/Gemma-4-31B-IT-NVFP4
- Referencia BF16: https://huggingface.co/google/gemma-4-31B-it
- Borrador especulativo: https://huggingface.co/google/gemma-4-31B-it-assistant
- Herramienta de cuantización `unfuse`: https://github.com/SartajBhuvaji/unfuse
- Notebook con resultados: https://github.com/SartajBhuvaji/unfuse/tree/main/notebooks/gemma-4-31b-nvfp4
