# Valen-Team/Valen-Decision-1.5-2B-GGUF

## Resumen

Valen-Decision-1.5-2B-GGUF es la conversion a formato GGUF del modelo Valen-Decision-1.5-2B, desarrollado por Valen-Team y derivado de Qwen/Qwen3.5-2B. No es un modelo generativo de texto al uso: es un modelo de decision que, en una sola pasada hacia delante, devuelve probabilidades para preguntas de tipo `choice`, `score` y `noul`, ademas de cajas delimitadoras para preguntas `bbox`. Esta disenado para clasificar mensajes de cliente, comprobar si imagenes cumplen requisitos e identificar acciones en videos.

El modelo combina entrada de texto e imagen (pipeline `image-text-to-text`) con salidas tipadas y estructuradas, lo que lo orienta a tareas de enrutamiento, moderacion y anotacion automatizada. Cuenta con 1.888.668.781 parametros y una ventana de contexto operativa de 4096 tokens segun la configuracion de ejemplo del runtime. Se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que ofrece un modelo pequeno (2B) ejecutable en CPU mediante un runtime propio de llama.cpp (version 0.2.0), con archivos Q8_0 de 1,90 GiB y F32 de 7,05 GiB, lo que permite desplegar clasificacion multimodal y grounding de cajas sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-2B con atencion bidireccional por bloques (block-bidirectional attention) y cabeza de grounding bbox |
| Parametros totales | 1.888.668.781 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de ejemplo del runtime; no se indica maximo oficial) |
| Tipos de cuantizacion | F32 y Q8_0 (texto); F32 para el archivo de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto y vision separados) y pesos nativos en safetensors en el repo del modelo base |

## Arquitectura y entrenamiento

Valen-Decision-1.5 se construye sobre Qwen/Qwen3.5-2B e incorpora dos modificaciones tecnicas destacadas: atencion bidireccional por bloques y una cabeza de grounding bbox. El modelo evalua la peticion completa en una sola pasada y devuelve, para cada pregunta, probabilidades de las candidatas en preguntas `choice`, valores en preguntas `score`, y una caja delimitadora con su confianza en preguntas `bbox`. El runtime expone estas salidas a traves de los endpoints `/v1/systemone` y `/v1/decisions`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que los datos de entrenamiento de Valen-Decision-1.5 no son publicos. El codigo de entrenamiento si esta disponible en el repositorio GitHub del proyecto, lo que permite reentrenar o afinar el modelo con datos propios.

## Capacidades

- Clasificacion de texto mediante preguntas `choice` con probabilidades por candidata.
- Puntuacion mediante preguntas `score`.
- Preguntas de tipo `noul` (sin etiqueta) segun el esquema nativo del runtime.
- Grounding visual: devolucion de cajas delimitadoras (`bbox`) con confianza para imagenes.
- Procesamiento conjunto de texto e imagen en una sola pasada hacia delante.
- Salidas tipadas y estructuradas (structured output), adecuadas para integrarse en pipelines automatizados.
- Clasificacion de mensajes de cliente y enrutamiento de tickets.
- Comprobacion de requisitos sobre imagenes de producto.
- Identificacion y etiquetado de acciones en videos.
- Estado compartido (`shared-state`) entre peticiones segun el esquema del runtime.
- No es un modelo conversacional generativo: no produce texto libre, sino probabilidades y cajas.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y devuelve la probabilidad de cada categoria o cola de destino en una sola pasada, lo que permite clasificar en tiempo real sin un LLM generativo y con coste de computo minimo en CPU.
- Analisis de sentimiento en resenas: con una pregunta `choice` de sentimiento (positivo/negativo) el modelo devuelve probabilidades calibradas, util para moderacion o priorizacion de resenas.
- Cribado de imagenes de producto: usando preguntas `bbox` y `choice` sobre el archivo de vision, se comprueba si una imagen cumple requisitos (presencia de producto, encuadre, elementos obligatorios) antes de publicarla en un catalogo.
- Etiquetado de acciones en video: procesando fotogramas clave, el modelo identifica acciones presentes y devuelve etiquetas y cajas, util para indexacion automatica de archivos audiovisuales.
- Control de calidad en pipelines de anotacion: el modelo actua como preetiquetador de datos para revision humana, reduciendo el coste de anotacion en tareas de clasificacion y deteccion.
- Moderacion de contenido multimodal: combinando texto e imagen en una misma peticion se evaluan publicaciones que incluyen ambos tipos de contenido con una unica llamada.
- Clasificacion en entornos sin GPU: gracias a los archivos Q8_0 (1,90 GiB) y al runtime de CPU, se puede desplegar en servidores x86-64 convencionales con AVX2/FMA/F16C/BMI2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica comparativa numerica disponible es la fidelidad entre el runtime GGUF 0.2.0 y la inferencia nativa en FP32 (`model.predict`), medida como diferencia absoluta maxima en seis peticiones (texto, imagen y cuatro peticiones bbox):

| Archivo | Probabilidad | Caja | Confianza bbox |
|---|---:|---:|---:|
| F32 | 0.00262 | 0.1011 | 0.0863 |
| Q8_0 | 0.01092 | 0.0992 | 0.0856 |

El umbral de aceptacion de la release es una diferencia de probabilidad de 0,08 como maximo. El conteo de tokens fue identico en todas las peticiones.

## Requisitos de hardware

- VRAM estimada: no aplica para el runtime de CPU; en GPU, el archivo Q8_0 de texto ocupa 1,90 GiB y el de vision 1,23 GiB, por lo que la inferencia cabria en GPUs consumer con al menos 4 GB de VRAM (no confirmado por el autor).
- GPU recomendadas: no disponibles; el autor documenta y valida el runtime en CPU Linux x86-64.
- Cabe en consumer GPU: previsiblemente si con el archivo Q8_0 y el de vision (unos 3,13 GiB combinados), aunque no hay validacion publicada en GPU.
- Opciones de despliegue: runtime propio Valen GGUF 0.2.0 (`serve`, con flags `--mmproj`, `-c`, `-b`, `-ub`, `-ngl 0`), endpoints `/v1/systemone` y `/v1/decisions`; tambien API HTTP gratuita y demo web del proyecto. No se menciona compatibilidad con vLLM, Ollama o TGI.
- Requisitos del runtime: Linux x86-64, Ubuntu 22.04+, glibc 2.35+, instrucciones AVX2/FMA/F16C/BMI2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-2B-GGUF | 1,89B | 4096 (ejemplo runtime) | Texto + imagen, salida tipada | Apache 2.0 | GGUF, runtime CPU, API gratuita |
| Valen-Decision-1.5-0.8B | 0,8B | No disponible | Texto + imagen | Apache 2.0 | Pesos y API |
| Valen-Decision-1.5-4B | 4B | No disponible | Texto + imagen | Apache 2.0 | Pesos y API |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Texto generativo | No disponible | Pesos nativos |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada, mas alla de que las tres tallas de Valen-Decision-1.5 (0.8B, 2B y 4B) se sirven en la API gratuita y la demo web.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo produce probabilidades y cajas segun el esquema de preguntas, por lo que no sirve para tareas generativas.
- Los datos de entrenamiento no son publicos, lo que impide auditar la composicion del dataset y evaluar sesgos de origen.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.), lo que dificulta la comparacion objetiva con alternativas.
- La longitud de contexto maxima oficial no esta documentada; 4096 tokens proviene de la configuracion de ejemplo del runtime.
- Los idiomas soportados no estan declarados; no hay garantia de rendimiento multilingue.
- El runtime GGUF es propio y especifico (version 0.2.0), con requisitos de CPU concretos (AVX2/FMA/F16C/BMI2) y solo Linux x86-64 documentado; no es compatible con llama.cpp estandar ni con otros servidores.
- La cuantizacion Q8_0 introduce diferencias de hasta 0,0992 en coordenadas de caja y 0,0856 en confianza bbox frente a FP32, ligeramente por encima del umbral de 0,08 en probabilidad solo en el caso de bbox.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de calibracion deficiente en las probabilidades; el autor recomienda politicas de incertidumbre en los tutoriales.
- Uso comercial permitido por licencia Apache 2.0, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-GGUF
- Modelo nativo (no GGUF): https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Variante 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Variante 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- Repositorio GitHub: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook (inicio API): https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook (inferencia local): https://valen-team.github.io/cookbook/local-inference/
- Cookbook (enrutamiento de tickets): https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook (cribado de imagenes de producto): https://valen-team.github.io/cookbook/product-screening/
- Cookbook (etiquetado de video): https://valen-team.github.io/cookbook/video-tagging/
