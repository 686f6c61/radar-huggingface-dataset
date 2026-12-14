# Xylolabs/Hy4-MLX-8bit

## Resumen

Hy4 MLX 8-bit es una conversión y cuantización a 8 bits del modelo Tencent Hy4, un transformer de tipo mezcla de expertos (MoE) con 770 000 millones de parámetros totales y 49 000 millones activos por token. La conversión la publica Xylolabs, un tercero independiente del desarrollador original, y está empaquetada en formato MLX para su ejecución con `mlx-lm` sobre hardware Apple Silicon. El modelo base lo desarrolla Tencent y se distribuye bajo la Tencent Hy License, versión 1.0.

El problema que resuelve esta variante es concreto: permitir ejecutar un MoE de escala muy grande en Macs con memoria unificada, algo que los pesos en BF16 no permiten por tamaño. El repositorio ocupa 828,7 GB, de modo que la inferencia requiere configuraciones de memoria muy altas; según la propia model card, la tabla de hardware para esta variante de 8 bits no asigna ningún equipo, y solo la versión de 4 bits (456,6 GB) aparece recomendada para un Mac Studio M5 Ultra de 512 GB con el límite de memoria GPU de macOS elevado.

La relevancia actual está en la fidelidad de la cuantización: frente a BF16, la variante de 8 bits reporta una divergencia KL de 0,038634 en WikiText-2 con un 94,118 % de coincidencia top-1, y de 0,119845 con un 93,565 % en el conjunto de chat, valores claramente mejores que los de la variante de 4 bits del mismo autor. Es, por tanto, una opción para quien necesite la mayor fidelidad posible dentro del ecosistema MLX y disponga de memoria suficiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parámetros totales | 770 000 millones (770B) |
| Parámetros activos | 49 000 millones (49B) |
| Longitud de contexto | 16K (según la tabla de hardware de la model card, para la variante de 4 bits; no se especifica para la de 8 bits) |
| Tipos de cuantización | 8 bits (esta variante); el autor publica también una variante de 4 bits |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Tencent Hy License, versión 1.0 (`license: other`, `license_name: tencent-hy-license`) |
| Formato de pesos | safetensors en formato MLX; incluye torre de visión y borrador DFly2 en archivos separados |
| Tamaño del repositorio | 828,7 GB |
| Librería | `mlx-lm` (versión indicada: 0.32.2) |
| Modelo base | tencent/Hy4 |
| Descargas | 588 |
| Fecha de creación | 2026-11-20 |
| Última actualización | 2026-12-14 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 770B de parámetros totales y 49B activos, lo que implica un enrutamiento por token hacia un subconjunto de expertos. La model card de esta conversión no detalla la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo etapas de RLHF o DPO; esos datos corresponden a la documentación del modelo original de Tencent y no se reproducen aquí. La información disponible confirma la presencia de una torre de visión, lo que indica capacidades multimodales de entrada de imagen, y de un borrador DFly2 para decodificación especulativa.

La innovación técnica destacable de este repositorio no está en el modelo sino en el pipeline de conversión y cuantización: pesos convertidos a MLX con cuantización de 8 bits y evaluación de fidelidad frente a BF16 mediante divergencia KL y coincidencia top-1 en tres conjuntos (WikiText-2, chat y held-out). El autor incluye además un borrador de decodificación especulativa (`dfly`) cargable con `load_drafter` y utilizable con `stream_generate`, lo que permite acelerar la generación aceptando tokens propuestos por un modelo pequeño. La model card indica que `hy_v4.py` incorpora código de Transformers y de mlx-lm, con las licencias correspondientes en `LICENSE.transformers` y `ORIGINS.md`.

## Capacidades

- Generación de texto conversacional y de propósito general, con pipeline declarado `text-generation`.
- Razonamiento y conversación multi-turno, según los tags `conversational` del repositorio.
- Procesamiento de imagen mediante la torre de visión incluida como archivo separado.
- Decodificación especulativa con el borrador DFly2, que acelera la generación en `mlx-lm`.
- Soporte bilingüe inglés y chino; no se declaran otros idiomas.
- Ejecución local en Apple Silicon mediante `mlx_lm.generate`, `mlx_lm.chat` y `mlx_lm.server`.
- No se documenta en la información disponible soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Inferencia local de un MoE de gran escala en estaciones de trabajo Apple: con 828,7 GB de pesos, el despliegue exige un Mac con memoria unificada muy superior a la de los equipos de la tabla (el mayor listado es de 512 GB y no tiene archivo asignado para 8 bits), por lo que se plantea en configuraciones de memoria extrema o en servidores con soporte MLX.
- Evaluación de fidelidad de cuantización: el repositorio sirve como referencia para medir el impacto de 8 bits frente a BF16 con métricas KL y top-1 publicadas, útil en investigación sobre compresión de modelos.
- Generación de texto bilingüe inglés-chino: adecuado para pipelines que necesiten alternar ambos idiomas sin cambiar de modelo.
- Aceleración con decodificación especulativa: integrable en aplicaciones interactivas donde la latencia por token importa, usando el borrador DFly2 y `stream_generate` con estadísticas de aceptación.
- Prototipado de asistentes conversacionales con contexto de hasta 16K tokens (valor documentado para la variante de 4 bits), suficiente para diálogos largos o documentos medianos.
- Tareas que requieran entrada visual: la torre de visión separada permite procesar imágenes junto con texto, aunque la model card no detalla el rendimiento en estas tareas.
- Servicio local mediante `mlx_lm.server` para exponer el modelo a otras aplicaciones dentro de una red interna.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

| Variante | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 828,681 GB | 0,038634 | 94,118 % | 0,119845 | 93,565 % | 0,016506 | 96,088 % |
| Xylolabs MLX 4-bit | 456,630 GB | 0,142528 | 88,549 % | 0,193011 | 90,126 % | 0,066185 | 92,363 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio pesa 828,7 GB, por lo que la inferencia en 8 bits requiere al menos esa cantidad de memoria más el espacio de trabajo del runtime; no se documenta un mínimo exacto.
- La tabla de hardware de la model card no asigna ningún archivo de 8 bits a los equipos listados: Mac Studio M5 Max con 36, 48, 64 y 128 GB, Mac Studio M5 Ultra con 96 y 256 GB.
- El único equipo con archivo asignado es el Mac Studio M5 Ultra de 80 núcleos GPU con 512 GB de memoria unificada, y corresponde a la variante de 4 bits (456,6 GB), con el límite de memoria GPU de macOS elevado.
- GPU dedicadas: no se documenta soporte; el formato es MLX, orientado a Apple Silicon.
- Despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code`, mediante `mlx_lm.generate`, `mlx_lm.chat` o `mlx_lm.server`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación especulativa con el borrador DFly2 es la única vía de aceleración documentada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Hy4 MLX 8-bit | 770B | 49B | no disponible para 8 bits (16K en 4 bits) | MLX safetensors | Tencent Hy License 1.0 | Hugging Face, 588 descargas |
| Xylolabs Hy4 MLX 4-bit | 770B | 49B | 16K | MLX safetensors | Tencent Hy License 1.0 | Hugging Face |
| tencent/Hy4 (base) | 770B | 49B | no disponible | no disponible | Tencent Hy License 1.0 | Hugging Face |

La comparación con modelos de otros desarrolladores no está disponible en la información proporcionada. Las dos alternativas del mismo autor se diferencian en tamaño (828,7 GB frente a 456,6 GB) y en fidelidad: la variante de 8 bits mejora la coincidencia top-1 entre 5,6 y 3,7 puntos porcentuales según el conjunto, a costa de casi duplicar el espacio en disco.

## Limitaciones y advertencias

- Tamaño prohibitivo: 828,7 GB de pesos hacen inviable la ejecución en cualquier equipo de consumo; la propia model card no asigna esta variante a ninguno de los Mac listados.
- Solo dos idiomas declarados (inglés y chino); el rendimiento en castellano no está documentado y previsiblemente será inferior.
- La licencia Tencent Hy License 1.0 es de tipo `other`; es imprescindible revisar `LICENSE` antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Riesgo de alucinación inherente a los modelos generativos; no se publican evaluaciones de veracidad ni de sesgos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- La cuantización introduce degradación medible: incluso en 8 bits, la coincidencia top-1 frente a BF16 baja al 93,565 % en el conjunto de chat.
- El contexto documentado (16K) corresponde a la variante de 4 bits; para 8 bits no se especifica.
- Requiere `--trust-remote-code`, lo que implica ejecutar código del repositorio; conviene auditar `hy_v4.py` antes de desplegarlo.
- El recuento de parámetros figura como no verificado en los metadatos de Hugging Face.
- Soporte limitado al ecosistema MLX; no hay pesos GGUF ni integración documentada con servidores de inferencia convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-MLX-8bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Variante de 4 bits: https://huggingface.co/Xylolabs/Hy4-MLX-4bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Hy4-MLX-8bit/blob/main/LICENSE
- MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
