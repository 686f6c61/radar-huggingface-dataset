# yanjunfu/LogT-SFT

## Resumen

LogT-SFT es un checkpoint de ajuste fino supervisado (SFT) del modelo Qwen2.5-VL-7B-Instruct, publicado por el autor yanjunfu como parte del trabajo "LogT: Logically Think with Images for Visual Search", presentado en NeurIPS 2026. El modelo esta orientado a tareas de vision-lenguaje, en particular a la busqueda visual y al razonamiento multimodal guiado por imagenes.

Se trata de un modelo de 7.000 millones de parametros aproximadamente (heredados de la arquitectura Qwen2.5-VL-7B-Instruct) con soporte de entrada imagen-texto y salida de texto. El ajuste se realizo sobre 7.100 ejemplos durante tres epocas, con una tasa de aprendizaje de 1e-5 y un tamano de lote efectivo de 128, segun la model card.

Su relevancia radica en que propone un enfoque de razonamiento logico con imagenes para busqueda visual, una tarea donde los modelos de vision-lenguaje genericos suelen fallar al carecer de capacidad de descomposicion paso a paso. El repositorio ocupa 16,6 GB y esta publicado con licencia "other" (heredada del modelo base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), basada en Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B (heredados del modelo base; no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de Qwen2.5-VL-7B-Instruct) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

LogT-SFT se construye sobre Qwen2.5-VL-7B-Instruct, un transformer multimodal de 7.000 millones de parametros que procesa entradas de imagen y texto y genera texto. El checkpoint es el resultado de un ajuste fino supervisado (SFT) sobre 7.100 ejemplos generados mediante el pipeline de sintesis de datos del proyecto LogT (disponible en el repositorio de GitHub del proyecto).

El entrenamiento se realizo durante tres epocas con una tasa de aprendizaje de 1e-5 y un tamano de lote efectivo de 128. No se especifica en la informacion disponible si hubo fases adicionales de RLHF, DPO u otro tipo de alineacion, ni el numero total de tokens de entrenamiento. La innovacion principal del trabajo es el enfoque "Logically Think with Images" para busqueda visual, que entrena al modelo a razonar de forma logica a partir de imagenes para localizar objetos o regiones relevantes.

## Capacidades

- Generacion de texto condicionada por imagen (image-text-to-text).
- Razonamiento visual y busqueda visual guiada por imagenes (objetivo principal del modelo).
- Razonamiento multi-paso sobre contenido visual, segun el enfoque LogT.
- Procesamiento de conversaciones multi-turno (tag "conversational").
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Busqueda visual en catalogos de producto: el modelo puede recibir una imagen de consulta y razonar paso a paso para localizar el objeto o la region correspondiente, aprovechando el entrenamiento especifico en busqueda visual del proyecto LogT.
- Asistencia en comercio electronico: identificacion de articulos a partir de fotos de usuario, con generacion de descripciones y comparaciones entre productos presentes en la imagen.
- Analisis de documentos e imagenes tecnicas: extraccion y razonamiento sobre diagramas, capturas o figuras para responder preguntas concretas sobre su contenido.
- Moderacion y verificacion de contenido visual: analisis de imagenes para detectar elementos especificos mediante razonamiento logico multi-paso.
- Automatizacion de tareas de inspeccion: revision de imagenes de calidad o inventario donde el modelo localiza y describe anomalias visuales.
- Investigacion en vision-lenguaje: uso como checkpoint de referencia para reproducir los resultados de LogT y comparar con el modelo base Qwen2.5-VL-7B-Instruct.
- Integracion en pipelines de inferencia: despliegue mediante text-generation-inference o vLLM (el script de evaluacion oficial usa vLLM) para servir consultas imagen-texto a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al script de evaluacion del repositorio de GitHub del proyecto para reproducir las metricas del trabajo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo base (7B) y el repo de 16,6 GB en safetensors (posiblemente en fp16/bf16), se requiere aproximadamente 14-16 GB de VRAM en precision completa y menos con cuantizacion.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, GPUs de 16 GB o mas (por ejemplo RTX 4090, A100, H100) son las candidatas habituales para el modelo base.
- Cabe en GPU de consumo: si, en GPUs con al menos 16 GB de VRAM en precision reducida; con cuantizacion podria caber en GPUs de 8-12 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers, text-generation-inference (tag oficial), vLLM (usado en el script de evaluacion oficial), endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LogT-SFT | 7B (heredados de Qwen2.5-VL-7B-Instruct) | no disponible | other | Hugging Face (yanjunfu/LogT-SFT) |
| Qwen2.5-VL-7B-Instruct | 7B | no disponible en esta ficha | licencia de Qwen2.5-VL | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| Alternativas de vision-lenguaje de 7B | no disponible | no disponible | no disponible | no disponible |

El comparador natural es el modelo base Qwen2.5-VL-7B-Instruct, del que LogT-SFT hereda arquitectura y tamano pero al que anade el ajuste especifico para razonamiento logico en busqueda visual. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar de Qwen2.5-VL-7B-Instruct, es previsible que comparta sus sesgos, pero no se documentan.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo multimodal, puede producir descripciones o localizaciones incorrectas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la ficha.
- Restricciones de licencia: la licencia es "other" y se hereda del modelo base Qwen2.5-VL-7B-Instruct; es necesario revisar los terminos de dicha licencia antes de cualquier uso comercial.
- El ajuste se realizo sobre un conjunto relativamente pequeno (7.100 ejemplos), lo que puede limitar la generalizacion fuera del dominio de busqueda visual.
- No se publican cuantizaciones oficiales ni datos de latencia/throughput, lo que complica la planificacion de despliegues en produccion.
- El recuento de parametros no esta verificado en la ficha; el tamano de 7B se infiere del modelo base declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yanjunfu/LogT-SFT
- Repositorio GitHub del proyecto LogT: https://github.com/Dynamite321/LogT
- Script de evaluacion (vLLM): https://github.com/Dynamite321/LogT/blob/main/eval/logt_vllm_inference.py
- Codigo de sintesis de datos: https://github.com/Dynamite321/LogT/tree/main/data_engine
- Space con modelos y datos LogT: https://huggingface.co/spaces/yanjunfu/LogT
- Paper en Hugging Face: https://huggingface.co/papers/2611.19200
- arXiv: https://arxiv.org/abs/2611.19200
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
