# ovi-distill/Llama-3.2-1B-distillation-pilot

## Resumen

Llama-3.2-1B-distillation-pilot es un repositorio de artefactos de investigación publicado por el usuario ovi-distill en Hugging Face. No se trata de un modelo entrenado para uso general, sino de la recopilación de dos ejecuciones de entrenamiento del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje (comparando un método denso denominado OVI frente a GKD y otras líneas base). Los pesos se suben para permitir la reevaluación de los experimentos, no para su uso en producción.

El material parte del modelo estudiante Llama-3.2-1B-Instruct (una copia local con la plantilla de chat corregida, denominada llama-3.2-1b-instruct-fixdate) y utiliza como profesor Llama-3.1-8B-Instruct de Meta. Cada carpeta del repositorio corresponde a una ejecución de entrenamiento nombrada con el patrón `<grupo>__<celda>__s<semilla>`, y dentro de ella la ruta `global_step_<N>/actor/huggingface/` contiene el estudiante en formato Hugging Face en el paso N, con la LoRA fusionada cuando existe el fichero `lora_merged.json`.

Su relevancia es metodológica más que de producto: sirve como material reproducible para estudiar técnicas de destilación on-policy sobre un modelo de 1B parámetros con licencia Llama 3.2. El repositorio ocupa 12,4 GB, lo que refleja que incluye varios checkpoints y metadatos de entrenamiento, no un único conjunto de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-1B-Instruct); detalles de la destilación no disponibles |
| Parametros totales | 1B (modelo estudiante Llama-3.2-1B); parametros del profesor: 8B (Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License (estudiante); Llama 3.1 Community License (profesor) |
| Formato de pesos | safetensors (formato Hugging Face); metadatos en data.pt, fsdp_config.json y lora_train_meta.json |

## Arquitectura y entrenamiento

La arquitectura del estudiante es la de Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1.000 millones de parámetros. El profesor es Llama-3.1-8B-Instruct, también denso. El proyecto aplica destilación on-policy: el estudiante genera secuencias con su propia política y estas se evalúan contra las distribuciones del profesor, en contraste con la destilación offline clásica sobre datos fijos. La model card menciona explícitamente la comparación entre un método denso llamado OVI y GKD (Generalized Knowledge Distillation) como línea base.

Se documentan dos ejecuciones concretas. La primera, F2pilot__llama1b_t8b_gkd_fkl_top128_lr1e-4__s0, corresponde a GKD con divergencia forward KL y top-128, con tasa de aprendizaje 1e-4 y semilla 0. La segunda, F2pilot__llama1b_t8b_ovi_dense_eta1_lr3e-5__s0, corresponde al método OVI denso con eta=1, tasa de aprendizaje 3e-5 y semilla 0. En ambos casos el estudiante parte de la copia local llama-3.2-1b-instruct-fixdate y el profesor es meta-llama/Llama-3.1-8B-Instruct. El entrenamiento se realizó con FSDP (hay ficheros fsdp_config.json) y con LoRA, cuyos adaptadores se fusionan en los pesos publicados cuando existe lora_merged.json. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación: al derivar de Llama-3.2-1B-Instruct, conserva la capacidad base de instrucciones y diálogo del modelo original, aunque el ajuste por destilación no está orientado a uso general.
- Razonamiento y conocimiento general: heredado del estudiante original y modulado por el profesor de 8B durante la destilación; no hay evaluaciones publicadas que cuantifiquen la mejora.
- Capacidades multilingües: no documentadas en la información disponible.
- Tool calling y function calling: no documentado; no se puede asumir soporte.
- Modo de razonamiento o thinking: no disponible.
- Visión o audio: no disponible; los pesos del estudiante son de un modelo de texto.
- Uso como artefacto de investigación: permite reproducir y reevaluar los experimentos de destilación on-policy del proyecto ovi-distill.

## Casos de uso

- Reproducción de experimentos de destilación: cargar los checkpoints de `global_step_<N>/actor/huggingface/` y comparar las curvas de aprendizaje entre la ejecución GKD y la ejecución OVI densa con las mismas condiciones de profesor y estudiante.
- Evaluación de métodos de destilación on-policy: utilizar las dos ejecuciones como referencia para medir la eficacia de OVI frente a GKD con forward KL y top-128 en un estudiante de 1B.
- Estudio de la fusión de LoRA: analizar los pesos con `lora_merged.json` para verificar cómo se integran los adaptadores en el modelo final y su efecto en la calidad.
- Investigación sobre transferencia de profesor grande a estudiante pequeño: emplear el par 8B a 1B como caso de estudio controlado para analizar qué capacidades se transfieren y cuáles se pierden.
- Docencia y formación: usar el repositorio como ejemplo práctico de pipeline de destilación con FSDP, LoRA y evaluación de checkpoints intermedios.
- Auditoría de artefactos de investigación: revisar los metadatos (`data.pt`, `fsdp_config.json`, `lora_train_meta.json`) para reconstruir la configuración exacta de cada ejecución antes de reutilizarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1B parámetros, en fp16 requiere aproximadamente 2 GB de pesos; en cuantización de 8 bits alrededor de 1 GB y en 4 bits en torno a 0,5-0,7 GB, aunque el repositorio no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM es suficiente para inferencia en fp16; para entrenamiento o evaluación con el profesor de 8B se recomiendan A100, H100 o GPUs de 40-80 GB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores para el estudiante de 1B; el profesor de 8B requiere al menos 16-24 GB en fp16.
- Opciones de despliegue: transformers (formato nativo del repositorio); para servir el modelo se podría convertir a GGUF y usar llama.cpp u Ollama, o desplegar con vLLM o TGI, aunque no se documenta ninguna de estas rutas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-distillation-pilot | 1B (estudiante) | No disponible | Sin benchmarks publicados | Llama 3.2 Community License | Hugging Face (ovi-distill) |
| Llama-3.2-1B-Instruct | 1B | 128K (según Meta) | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| Llama-3.1-8B-Instruct | 8B | 128K (según Meta) | Benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face (meta-llama) |

La comparación con los modelos originales de Meta es la más directa porque el artefacto deriva de ellos; no se dispone de datos de rendimiento del artefacto destilado que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor indica explícitamente que los artefactos son material de investigación y no están ajustados para ningún uso; no deben desplegarse en producción.
- No hay benchmarks publicados, por lo que se desconoce si la destilación mejora, mantiene o degrada las capacidades del estudiante original.
- Riesgo de alucinación: inherente a los modelos Llama, agravado por la falta de evaluación específica del artefacto.
- Sesgos conocidos: los del modelo base Llama-3.2-1B-Instruct; no se documentan análisis de sesgo propios.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Restricciones de licencia: se aplica la Llama 3.2 Community License al estudiante y la Llama 3.1 Community License al profesor, con sus políticas de uso aceptable en llama.com; el uso comercial está sujeto a los términos de dichas licencias.
- El repositorio contiene checkpoints intermedios y metadatos de entrenamiento (12,4 GB), no un único modelo listo para usar; es necesario identificar la carpeta y el paso concretos.
- No se especifican la longitud de contexto efectiva ni la composición del dataset de destilación, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ovi-distill/Llama-3.2-1B-distillation-pilot
- Modelo estudiante base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Modelo profesor: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Política de uso de Llama 3.2: https://www.llama.com/llama3_2/use-policy
- Política de uso de Llama 3.1: https://www.llama.com/llama3_1/use-policy
