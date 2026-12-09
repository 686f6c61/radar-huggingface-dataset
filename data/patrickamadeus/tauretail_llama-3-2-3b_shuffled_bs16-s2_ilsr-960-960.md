# patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.960.960

## Resumen

tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.960.960 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación correspondiente al paso 960 de un esquema de entrenamiento de 960 pasos, generado dentro de la rama "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience, con el brazo experimental etiquetado como "Shuffled" y el run "srrtaushuf_s2".

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros totales y una ventana de contexto de 128.000 tokens (la estándar de la familia Llama 3.2). El propósito declarado en la model card es exclusivamente de reproducibilidad experimental: el autor publica únicamente los pesos, manteniendo el estado del optimizador en la máquina de entrenamiento, e incluye en la carpeta `resume/` la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

La relevancia de esta ficha es limitada desde el punto de vista de producción: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados ni documentación sobre el dataset de ajuste. Resulta útil como referencia para quienes sigan la línea de trabajo del autor, pero no como modelo listo para despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base: principalmente inglés y multilingüe limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint meta-llama/Llama-3.2-3B-Instruct, que emplea una arquitectura transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. No se trata de un modelo MoE ni híbrido: los 3.606 millones de parámetros son todos activos en cada paso de inferencia.

La información sobre el entrenamiento es mínima. La model card indica que se trata del paso 960 de un esquema de 960 pasos, con batch size 16 (bs16), run "srrtaushuf_s2", brazo "Shuffled" y rama "repro/srreal". No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o ajuste supervisado, ni la función de pérdida empleada. El autor remite a la carpeta `resume/` del repositorio para obtener la configuración exacta, los hashes del dataset y el commit de git, pero esa información no está incluida en la model card. No se documenta ninguna innovación técnica destacable (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Soporte de tool calling y function calling, siempre que se conserve el formato de plantilla de Llama 3.2 Instruct.
- Capacidad de seguir instrucciones multi-turno dentro de la ventana de contexto del modelo base.
- Razonamiento multi-paso y uso como agente, condicionado a que el fine-tune no haya degradado estas habilidades (no verificado).
- Capacidades multilingües limitadas, heredadas del modelo base (predominantemente inglés, con soporte parcial de otros idiomas).
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.
- No se documenta ninguna capacidad especial añadida por el fine-tune.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar el paso 960 del esquema de entrenamiento descrito en el repositorio del autor, usando la carpeta `resume/` para restaurar la configuración exacta.
- Estudio de los efectos del brazo "Shuffled" frente a otros brazos del mismo experimento: útil para analizar cómo el orden de los datos de entrenamiento afecta al comportamiento del modelo.
- Comparación de checkpoints intermedios: al ser un checkpoint de un paso concreto, sirve para trazar la evolución del ajuste fino a lo largo del esquema de 960 pasos.
- Generación de texto asistida en entornos controlados de laboratorio: el modelo puede emplearse para tareas de generación y resumen, siempre que se valide su calidad frente al modelo base.
- Base para futuros fine-tunes: al compartir arquitectura y tokenizador con Llama 3.2 3B Instruct, puede servir como punto de partida para nuevos ajustes en la misma línea de trabajo.
- Docencia y divulgación: útil como ejemplo práctico de publicación de checkpoints de investigación con trazabilidad de configuración, hashes y commit.
- No se recomienda su uso en atención al cliente, generación de código en producción ni pipelines críticos sin una evaluación previa exhaustiva, dado que no hay benchmarks ni documentación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (el repo ocupa 7,2 GB en safetensors).
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB; en 4 bits: en torno a 2,5 GB (estimaciones para la arquitectura Llama 3.2 3B; el autor no publica cuantizaciones).
- GPU recomendadas: A100, H100 o L40S para inferencia en precisión completa con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits, y en tarjetas con 6 GB o más en 4 bits, siempre que se generen las cuantizaciones a partir de los pesos safetensors.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, previa conversión a los formatos correspondientes (el autor solo publica safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.960.960 | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face, solo safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, safetensors y GGUF de la comunidad |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face, safetensors y GGUF |
| Gemma-2-2B-it | 2,6 B | 8.192 | Gemma Terms of Use | Hugging Face, safetensors y GGUF |

El modelo aquí descrito no publica benchmarks, por lo que la comparación de rendimiento no puede establecerse con datos. Frente al modelo base, la única diferencia documentada es el ajuste fino del paso 960; frente a Qwen2.5-3B-Instruct y Gemma-2-2B-it, la licencia llama3.2 es más restrictiva que Apache 2.0 y comparable en complejidad a los términos de Gemma.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad; se desconoce si el fine-tune degrada las capacidades del modelo base.
- La model card no documenta el dataset de entrenamiento, la composición ni el número de tokens, lo que impide evaluar sesgos introducidos.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, no mitigado ni documentado por el autor.
- Licencia llama3.2: uso comercial permitido con restricciones (atribución "Built with Llama", límite de 700 millones de usuarios mensuales, obligaciones de nomenclatura y cláusulas de uso aceptable), no es una licencia permisiva tipo Apache 2.0.
- El autor solo publica pesos en safetensors; no hay cuantizaciones GGUF, AWQ ni GPTQ, lo que obliga al usuario a generarlas.
- El estado del optimizador no está incluido, por lo que la reanudación exacta del entrenamiento requiere acceso a la máquina original o a la configuración de `resume/`.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.
- El identificador del modelo sugiere un experimento sobre ordenación de datos ("Shuffled"), pero no se documenta el efecto esperado ni los resultados.
- No se confirma explícitamente la ventana de contexto efectiva tras el fine-tune; se asume la del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_Shuffled_bs16-s2_ILSR.960.960
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
