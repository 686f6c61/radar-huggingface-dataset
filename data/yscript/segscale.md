# yscript/SegScale

## Resumen
SegScale (en el Hub como `yscript/SegScale`, variante citada en la model card como SegScale-9B-RL) es un modelo vision-lenguaje para segmentacion de imagenes medicas desarrollado por Sicheng Yang y colaboradores (incluye autores de Huawei, UCL y universidades colaboradoras segun la cita del paper). Se construye como un fine-tune del modelo base Qwen3.5-9B y resuelve un problema concreto: dada una imagen clinica y un objetivo textual (por ejemplo `liver`), el modelo traza el contorno de la estructura siguiendo un punto cada vez y devuelve las coordenadas del poligono en formato JSON, que un script de inferencia convierte en una mascara binaria a la resolucion original.

El modelo tiene 9.409.813.744 parametros (aproximadamente 9,4 mil millones, todos activos al tratarse de una arquitectura transformer densa de la familia Qwen3.5), un tamano de repositorio de 18,8 GB en safetensors y soporte de vLLM. Es relevante porque propone un enfoque de segmentacion unificado guiado por lenguaje en lugar de modelos especializados por modalidad, y porque la model card documenta cobertura en 12 modalidades de imagen (RM, rayos X, PET, fondo de ojo, OCT, TC, ecografia, microscopia, endoscopia, dermatoscopia, escaneo intraoral y patologia).

La ficha recoge unicamente los datos disponibles en el Hub y en la model card; cualquier especificacion no documentada se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.5 (vision-lenguaje, fine-tune de Qwen/Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 18,8 GB |
| Modalidades de imagen | 12 modalidades medicas: RM, rayos X, PET, fondo de ojo, OCT, TC, ecografia, microscopia, endoscopia, dermatoscopia, escaneo intraoral y patologia |
| Resolucion de entrada requerida | 1024 x 1024 RGB (redimensionado bicubico automatico) |
| Formato de salida | poligonos en JSON (coordenadas normalizadas 1-1000) y mascara binaria generada por script |
| Pipeline | image-text-to-text |
| Biblioteca | transformers (inferencia documentada con vLLM 0.24.0) |

## Arquitectura y entrenamiento
SegScale parte de Qwen3.5-9B, un modelo vision-lenguaje multimodal, y lo especializa mediante fine-tuning supervisado (la relacion declarada en el Hub es `base_model_relation: finetune`). La model card nombra la variante checkpoint como "SegScale-9B-RL", lo que sugiere una fase de ajuste por refuerzo, aunque el detalle del procedimiento de entrenamiento (tipo de RL, recompensa, datos) no se describe en la informacion disponible.

La innovacion funcional descrita es el esquema de decodificacion de contornos punto a punto: el modelo genera secuencialmente las coordenadas de un poligono en lugar de emitir una mascara densa o un bounding box, y la mascara final se rasteriza en un script externo (`evaluation/inference.py`) a la resolucion original de la imagen. El input debe ser RGB de 1024 x 1024; la model card advierte que otras resoluciones reducen sustancialmente la precision. El numero de tokens de entrenamiento, la composicion del dataset y los detalles de alineacion (RLHF/DPO) no estan disponibles. Tampoco se documenta soporte de decodificacion especulativa ni de atencion lineal.

## Capacidades
- Segmentacion de imagenes medicas guiada por lenguaje: recibe una imagen y una etiqueta textual del objetivo (por ejemplo `liver`) y devuelve un poligono en JSON.
- Generacion de mascaras binarias a traves del script de inferencia del repositorio GitHub, con superposicion (`overlay.png`) y coordenadas normalizadas (`polygons.json`).
- Cobertura sobre 12 modalidades radiologicas y de imagen clinica, segun la Figura 1c de la model card.
- Modelo conversacional (`conversational` como tag) con pipeline image-text-to-text.
- Integracion con vLLM (version documentada 0.24.0) para inferencia y batch.
- Salida estructurada en JSON con poligonos punto a punto.
- Compatibilidad declarada con endpoints compatibles (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la informacion disponible.

## Casos de uso
- Segmentacion de organos en TC abdominal: con una imagen en ventana de TC, el modelo recibe `--target "liver"` y devuelve el poligono del higado, util para prototipos de volumetria hepatica o preprocesamiento de estudios clinicos.
- Segmentacion de lesiones en RM: el modelo permite consultar estructuras o regiones con etiquetas textuales sin reentrenar un modelo por tarea, aprovechando su cobertura multimodal.
- Analisis de fondo de ojo y OCT: al cubrir ambas modalidades en el mismo backbone, se puede unificar el pipeline de segmentacion oftalmologica con una sola API de inferencia.
- Procesamiento de imagen ecografica y endoscopica: el esquema basado en poligonos evita generar mascaras densas de gran resolucion y simplifica la rasterizacion a la resolucion original.
- Patologia digital y dermatoscopia: segmentacion de regiones de interes (lesiones, tejido) como paso previo a clasificacion o medicion, usando el JSON de poligonos como entrada de pipelines aguas abajo.
- Investigacion sobre scaling laws en segmentacion medica: el modelo forma parte del estudio SegScale, cuyos autores exploran leyes de escalado y generalizacion; es util como punto de comparacion y como modelo de referencia reproducible con vLLM.
- Integracion en servidores de inferencia: al estar soportado por vLLM 0.24.0 y tener endpoints compatibles, se puede desplegar como servicio HTTP para consultas interactivas de segmentacion en herramientas de anotacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza al paper arXiv:2612.39464, pero no se incluyen tablas numericas en el material proporcionado.

## Requisitos de hardware
- VRAM estimada: el modelo pesa 9,4 B parametros y el repositorio ocupa 18,8 GB en safetensors (principalmente BF16/FP16). En BF16/FP16 se necesitan aproximadamente 19-20 GB de VRAM solo para pesos, mas memoria para activaciones y procesamiento de imagenes de 1024 x 1024; con cuantizacion no documentada no se puede estimar con precision.
- GPU recomendadas: la model card exige una GPU con CUDA. Para BF16 sin cuantizar, una A100 40 GB, H100 80 GB o L40S 48 GB son opciones seguras; con cuantizacion a 8 bits podria ajustarse a GPUs de 24-32 GB, aunque no se documenta una variante cuantizada especifica.
- GPU de consumo: no cabe en tarjetas de 16 GB en BF16; en tarjetas de 24 GB (RTX 4090, RTX 3090) solo es viable con cuantizacion no documentada o mediante offload de CPU, no verificado en la informacion disponible.
- Despliegue: vLLM 0.24.0 con Python 3.12 y CUDA, segun el ejemplo de la model card. La libreria `transformers` esta soportada como framework base. No se documentan opciones llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El esquema de decodificacion punto a punto implica generaciones de texto con muchos tokens de salida (uno por vertice del poligono), por lo que la latencia dependera de la longitud del contorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yscript/SegScale (este modelo) | 9,4 B | no disponible | VLM de segmentacion medica guiado por texto, salida en poligonos | no disponible | Hugging Face, 80 descargas, repo 18,8 GB |
| Qwen/Qwen3.5-9B (modelo base) | ~9 B | no disponible | VLM generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas medicas de segmentacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar con el modelo base Qwen3.5-9B, del cual SegScale hereda la arquitectura. No hay datos de benchmarks ni de modelos competidores concretos en el material disponible.

## Limitaciones y advertencias
- La resolucion de entrada esta fijada en 1024 x 1024 RGB; la model card advierte que otras resoluciones reducen sustancialmente la precision. El preprocesado no hace cropping ni padding, solo redimensionado bicubico.
- Riesgo de alucinacion geometrica: al generar poligonos punto a punto, los contornos pueden ser imprecisos o inesperados en estructuras no presentes en la imagen o con etiquetas ambiguas; no se documentan medidas de calibracion.
- Licencia no disponible: no se puede confirmar si permite uso comercial, por lo que cualquier uso en produccion sanitaria requiere contacto previo con los autores.
- El modelo es de investigacion y no se documentan validaciones regulatorias (CE, FDA) ni uso clinico autorizado.
- Sesgos de datos: no se documenta la composicion del conjunto de entrenamiento ni su distribucion geografica o demografica, lo que impide evaluar sesgos por poblacion, fabricante de escaner o protocolo de adquisicion.
- Idiomas soportados no disponibles; la model card esta en ingles y no se especifica comportamiento multilingue.
- Contexto maximo no disponible, lo que limita planificar conversaciones largas o imagenes con prompts extensos.
- La variante se denomina "SegScale-9B-RL" en la model card pero el identificador del Hub es `yscript/SegScale`; conviene verificar la correspondencia exacta del checkpoint.
- Dependencia de un script externo para rasterizar los poligonos: el modelo no devuelve directamente la mascara binaria.

## Enlaces
- Hugging Face: https://huggingface.co/yscript/SegScale
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper arXiv: https://arxiv.org/abs/2612.39464
- Repositorio GitHub: https://github.com/script-Yang/SegScale
- Script de inferencia: https://github.com/script-Yang/SegScale/blob/main/evaluation/inference.py
- Instrucciones de batch y evaluacion: https://github.com/script-Yang/SegScale#batch-inference
