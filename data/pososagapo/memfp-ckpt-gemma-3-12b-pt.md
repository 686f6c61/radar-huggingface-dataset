# PososAgapo/memfp-ckpt-gemma-3-12b-pt

## Resumen

`PososAgapo/memfp-ckpt-gemma-3-12b-pt` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo, consistentes en ejecuciones cortas de preentrenamiento continuado (unas pocas centenas de pasos cada una) sobre el modelo base `google/gemma-3-12b-pt` de Google. Cada carpeta del repositorio corresponde a una ejecución y un paso concreto, y contiene únicamente pesos en formato safetensors.

No se trata de un modelo utilizable en producción: el propio autor lo etiqueta como `research-checkpoint` y advierte explícitamente de que no está pensado como modelo funcional. Su interés es documental y experimental, para reproducir o comparar experimentos de continuación de preentrenamiento sobre Gemma 3 12B.

El modelo base, Gemma 3 12B PT, es un transformer denso de 12.000 millones de parámetros con ventana de contexto de 128.000 tokens, licencia Gemma y soporte multilingüe. Al ser pesos derivados de Gemma, los checkpoints heredan las restricciones de la Gemma Terms of Use y la Gemma Prohibited Use Policy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de google/gemma-3-12b-pt) |
| Parametros totales | 12B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible en el repositorio (el modelo base Gemma 3 soporta mas de 140 idiomas) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Los checkpoints derivan de `google/gemma-3-12b-pt`, un transformer denso de 12.000 millones de parámetros. El autor indica que cada carpeta corresponde a una ejecución de preentrenamiento continuado de unas pocas centenas de pasos sobre ese modelo base. No se proporcionan detalles sobre el dataset utilizado, la composición de los datos, el número exacto de tokens procesados, la tasa de aprendizaje ni si hubo fases de ajuste posteriores (SFT, RLHF o DPO).

El repositorio ocupa 76,7 GB, lo que es coherente con múltiples copias de pesos de un modelo de 12B en precisión bf16/fp16 (aproximadamente 24 GB por checkpoint). No se documenta ninguna innovación técnica adicional más allá de la continuación de preentrenamiento.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Gemma 3 12B PT.
- Razonamiento, código y matemáticas en el nivel propio del modelo base (no evaluado en estos checkpoints).
- Capacidades multilingües heredadas del modelo base (más de 140 idiomas según Google).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- No se documentan capacidades adicionales específicas de estos checkpoints; al ser ejecuciones de preentrenamiento continuado de pocos pasos, es previsible que el comportamiento se degrade respecto al modelo base.

## Casos de uso

- Reproducción de experimentos de preentrenamiento continuado: cargar una carpeta concreta mediante `AutoModelForCausalLM.from_pretrained(..., subfolder="<folder>")` para analizar cómo evolucionan los pesos y las métricas de validación a lo largo de los pasos.
- Investigación sobre olvido catastrófico: comparar el rendimiento del modelo base frente a los checkpoints intermedios en tareas estándar para medir la degradación tras pocas centenas de pasos de continuación.
- Estudio de dinámica de entrenamiento: inspeccionar diferencias de pesos entre checkpoints de distintos pasos para analizar normas de actualización, espectros de singularidad o deriva de representaciones.
- Validación de pipelines de entrenamiento: usar estos checkpoints como referencia para verificar que un pipeline propio de continuación de preentrenamiento sobre Gemma 3 12B produce resultados comparables.
- Análisis de datos de entrenamiento: si el autor publica los datasets asociados, los checkpoints permiten estudiar el efecto de dominios concretos en el modelo.
- Docencia y formación: ilustrar en un curso o taller cómo se comporta un modelo grande tras un ajuste mínimo, sin necesidad de entrenar desde cero.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni ninguna aplicación final, dado que el autor declara explícitamente que no son modelos utilizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 24-26 GB solo para pesos, más KV cache; con contexto de 128.000 tokens el KV cache puede superar holgadamente los 20 GB adicionales.
- VRAM estimada con cuantización a 8 bits: aproximadamente 13-14 GB para pesos; a 4 bits, aproximadamente 7-8 GB para pesos.
- GPU recomendadas para precisión completa: A100 40/80 GB, H100 80 GB, L40S 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con cuantización de 8 bits o inferior y contextos moderados; en RTX 3090 (24 GB) en las mismas condiciones.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión). El repositorio solo distribuye safetensors, por lo que las herramientas basadas en GGUF requieren conversión previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PososAgapo/memfp-ckpt-gemma-3-12b-pt | 12B | 128.000 (base) | Gemma | Hugging Face | Checkpoints de investigación, no utilizables |
| google/gemma-3-12b-pt | 12B | 128.000 | Gemma | Hugging Face | Modelo base oficial de Google |
| google/gemma-3-12b-it | 12B | 128.000 | Gemma | Hugging Face | Versión instruida oficial |
| Mistral NeMo 12B | 12B | 128.000 | Apache 2.0 | Hugging Face | Alternativa densa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- El autor declara explícitamente que estos checkpoints no están pensados como modelos utilizables; su comportamiento esperado es inferior al del modelo base.
- Al ser ejecuciones de preentrenamiento continuado de pocas centenas de pasos, es probable que presenten degradación en instrucciones, razonamiento y coherencia respecto a `google/gemma-3-12b-pt`.
- No se documenta el dataset de continuación, por lo que no se pueden evaluar sesgos introducidos ni riesgos de contaminación.
- Riesgo de alucinación no evaluado en estos checkpoints.
- Restricciones de licencia: al ser derivados de Gemma, están sujetos a la Gemma Terms of Use, incluida la sección 3.2 sobre usos prohibidos (Gemma Prohibited Use Policy). Cualquier uso comercial debe cumplir dichos términos.
- El repositorio ocupa 76,7 GB, lo que implica un coste de almacenamiento y descarga considerable para un conjunto de checkpoints no utilizables en producción.
- No hay información sobre idiomas, cuantizaciones publicadas ni métricas de evaluación en el repositorio.
- Fecha de creación del repositorio: 2026-12-13; sin descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-gemma-3-12b-pt
- Modelo base: https://huggingface.co/google/gemma-3-12b-pt
- Gemma Terms of Use: https://gemma.ai/resources/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
