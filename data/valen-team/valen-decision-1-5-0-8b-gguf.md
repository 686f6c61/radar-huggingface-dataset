# Valen-Team/Valen-Decision-1.5-0.8B-GGUF

## Resumen

Valen-Decision-1.5-0.8B-GGUF es la conversion a formato GGUF del modelo Valen-Decision-1.5-0.8B, un modelo de 756.871.277 parametros (aproximadamente 0,76B) desarrollado por Valen-Team y construido sobre el modelo base Qwen/Qwen3.5-0.8B. Su proposito no es la generacion libre de texto, sino la toma de decisiones estructurada: clasificar mensajes de clientes, evaluar si imagenes cumplen requisitos y detectar acciones en videos, devolviendo probabilidades sobre opciones predefinidas (preguntas de tipo `choice`, `score`, `noul` y `bbox`) en una sola pasada hacia adelante.

El modelo esta disenado para producir salidas tipadas y estructuradas en lugar de texto libre, lo que lo hace adecuado para pipelines de enrutamiento, moderacion y vision por computador con requisitos de determinismo y baja latencia. La version GGUF se distribuye junto a un runtime propio de llama.cpp (version 0.2.0) que expone los endpoints `/v1/systemone` y `/v1/decisions`, y requiere un fichero de vision separado para peticiones de imagen y bounding boxes.

Su relevancia actual radica en que ofrece una alternativa de menos de 1.000 millones de parametros, con licencia Apache 2.0 y ejecutable en CPU, para tareas de decision multimodal que normalmente requieren modelos mucho mayores o pipelines de varios modelos especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B con atencion bidireccional por bloques y cabeza de grounding para bounding boxes |
| Parametros totales | 756.871.277 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `-c 4096` |
| Tipos de cuantizacion | F32 y Q8_0 (ficheros GGUF); el fichero de vision se distribuye en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto: `Q8_0` de 0,77 GiB y `F32` de 2,83 GiB; vision: `vision-native-limits-F32.gguf` de 0,37 GiB); pesos nativos tambien en el repo original |

## Arquitectura y entrenamiento

Valen-Decision-1.5 se construye sobre Qwen/Qwen3.5-0.8B e incorpora dos modificaciones tecnicas destacables segun la model card: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para bounding boxes. El modelo realiza una unica pasada hacia adelante que devuelve simultaneamente probabilidades para preguntas de tipo `choice` (clasificacion entre opciones), `score` (puntuacion) y `noul` (predicado booleano), y una caja delimitadora para cada pregunta de tipo `bbox`. Este diseno evita la generacion autoregresiva de texto y permite obtener resultados estructurados directamente de la distribucion de probabilidad.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que los datos de entrenamiento de Valen-Decision-1.5 no son publicos, aunque el codigo de entrenamiento esta disponible en el repositorio de GitHub del proyecto. El runtime GGUF incluido (version 0.2.0) implementa el formato de preguntas nativo y sirve peticiones de texto e imagen.

## Capacidades

- Clasificacion de texto mediante preguntas de tipo `choice`, devolviendo probabilidades por candidato.
- Puntuacion de texto mediante preguntas de tipo `score`.
- Evaluacion de predicados booleanos mediante preguntas de tipo `noul`.
- Deteccion y localizacion de objetos mediante preguntas de tipo `bbox`, con cabeza de grounding que devuelve una caja delimitadora.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con fichero de vision separado para peticiones de imagen y bbox.
- Salida estructurada y tipada, sin generacion libre de texto.
- Evaluacion de una peticion completa en una sola pasada hacia adelante.
- Soporte de peticiones paralelas configurable en el runtime (`--parallel`).
- Analisis de acciones en videos segun la descripcion del proyecto (la model card menciona la identificacion de acciones en videos como caso de uso).
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento explicito.

## Casos de uso

- Enrutamiento de tickets de atencion al cliente: el modelo recibe el mensaje del usuario y una pregunta `choice` con las categorias de destino (por ejemplo, facturacion, soporte tecnico, reclamaciones) y devuelve la probabilidad de cada categoria en una sola pasada, lo que permite integrarlo en un sistema de triaje con umbral de confianza configurable.
- Moderacion y clasificacion de sentimiento: con preguntas `choice` o `score` sobre el texto del mensaje, se obtiene una puntuacion de sentimiento o una etiqueta de toxicidad sin necesidad de generar texto, reduciendo la latencia frente a modelos generativos.
- Cribado de imagenes de producto: usando el fichero de vision y preguntas `noul` o `choice`, el modelo comprueba si una imagen cumple requisitos (fondo blanco, presencia de producto, calidad minima) antes de publicarla en un catalogo.
- Localizacion de objetos en imagenes: las preguntas `bbox` devuelven una caja delimitadora con su confianza, util para recortar regiones de interes o validar que un objeto aparece en la posicion esperada.
- Etiquetado de acciones en video: aplicando el modelo sobre fotogramas o clips, se identifican acciones presentes mediante preguntas `choice`, segun el tutorial de video tagging del Cookbook oficial.
- Filtrado previo en pipelines de vision por computador: el modelo actua como etapa de bajo coste que descarta imagenes que no cumplen criterios antes de pasar a un modelo mayor, reduciendo el coste computacional del pipeline.
- Servicio en CPU sin GPU: gracias al runtime GGUF y a los ficheros Q8_0, el modelo puede desplegarse en servidores Linux x86-64 con AVX2/FMA/F16C/BMI2 para tareas de decision en entornos sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica comparativa numerica proporcionada es la fidelidad de la conversion GGUF frente a la inferencia nativa en FP32 con `model.predict`, medida como diferencia absoluta maxima sobre seis peticiones (texto, imagen y cuatro peticiones bbox) en CPU Linux x86-64. El umbral de aceptacion del release es una diferencia de probabilidad de como maximo 0,08:

| Fichero | Probabilidad | Caja | Confianza de bbox |
|---|---:|---:|---:|
| F32 | 0,00029 | 0,0045 | 0,0031 |
| Q8_0 | 0,02081 | 0,0335 | 0,0438 |

El numero de tokens fue identico en todas las peticiones comparadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, el modelo Q8_0 ocupa 0,77 GiB y el F32 2,83 GiB, a lo que se suma 0,37 GiB del fichero de vision si se usan peticiones de imagen.
- GPU recomendadas: no se especifican; el runtime documentado es de CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2) y el ejemplo de servicio usa `-ngl 0` y `--device none`, es decir, ejecucion en CPU.
- Cabe en GPU consumer: si, por tamano de pesos, aunque no se documenta soporte GPU en el runtime 0.2.0.
- Opciones de despliegue: runtime propio `valen-gguf-runtime-0.2.0-linux-x86_64` con `serve` y endpoints `/v1/systemone` y `/v1/decisions`; los pesos nativos se usan con `transformers` y `model.predict`. No se documenta compatibilidad con vLLM, Ollama, TGI ni llama.cpp estandar.
- Latencia y throughput estimados: no disponibles; el ejemplo de servicio usa `-t 4 --parallel 1` y `-c 4096 -b 4096 -ub 4096` como configuracion de referencia.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio proyecto distribuye Valen-Decision-1.5 en cinco tamanos (0.8B, 2B, 4B, 9B y un quinto tamano no detallado en el extracto), todos con la misma licencia Apache 2.0 y el mismo runtime GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B | 756.871.277 | no disponible | Apache 2.0 | GGUF, pesos nativos | Hugging Face, API gratuita, demo web |
| Valen-Decision-1.5-2B | no disponible | no disponible | Apache 2.0 | pesos nativos y GGUF | Hugging Face, API gratuita |
| Valen-Decision-1.5-4B | no disponible | no disponible | Apache 2.0 | pesos nativos y GGUF | Hugging Face, API gratuita |
| Valen-Decision-1.5-9B | no disponible | no disponible | Apache 2.0 | pesos nativos y GGUF | Hugging Face |

## Limitaciones y advertencias

- El modelo no es un generador de texto libre: solo responde a preguntas estructuradas de tipo `choice`, `score`, `noul` y `bbox`. No debe usarse para conversacion abierta ni para generar contenido.
- Los datos de entrenamiento no son publicos, por lo que no se pueden evaluar sesgos conocidos ni la composicion del dataset.
- No se documentan los idiomas soportados; la model card no incluye informacion sobre cobertura multilingue.
- La longitud de contexto no esta documentada en la model card; el ejemplo de servicio usa 4096 tokens, pero no se garantiza como limite oficial.
- El riesgo de alucinacion se traslada a la calibracion de las probabilidades: las salidas son distribuciones sobre opciones, no texto verificable, por lo que conviene aplicar umbrales de confianza en produccion.
- La version GGUF requiere el runtime propio del proyecto (0.2.0) y no es compatible con llama.cpp estandar ni con servidores genericos; el fichero de vision debe emparejarse con el fichero de texto correspondiente.
- El runtime documentado es solo para Linux x86-64 con instrucciones AVX2/FMA/F16C/BMI2; no se documentan builds para Windows, macOS ni ARM.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto no ofrece garantias sobre el rendimiento en dominios distintos a los entrenados.
- La diferencia de fidelidad de la cuantizacion Q8_0 frente a FP32 alcanza 0,0438 en confianza de bbox, dentro del umbral de 0,08 pero no despreciable en aplicaciones sensibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Modelo 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Modelo 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Paper: https://arxiv.org/abs/2612.19976
- Hugging Face Daily Paper: https://huggingface.co/papers/2612.19976
- Repositorio de codigo y entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- API gratuita y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Tutorial de API: https://valen-team.github.io/cookbook/api-quickstart/
- Tutorial de inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Tutorial de enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Tutorial de cribado de imagenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Tutorial de etiquetado de video: https://valen-team.github.io/cookbook/video-tagging/
