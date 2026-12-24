# Valen-Team/Valen-Decision-1.5-0.8B-GGUF

## Resumen

Valen-Decision-1.5-0.8B-GGUF es la conversion a formato GGUF del modelo Valen-Decision-1.5-0.8B, desarrollado por Valen-Team y construido sobre Qwen/Qwen3.5-0.8B. No es un modelo de generacion de texto al uso: es un modelo de decision que devuelve probabilidades para preguntas de tipo `choice` (eleccion entre candidatos), `score` (valoracion numerica), `noul` (predicado booleano) y `bbox` (caja delimitadora sobre imagenes), todo en un unico pase hacia adelante. Resuelve tareas de clasificacion y verificacion multimodal (mensajes de cliente, requisitos sobre imagenes, acciones en video) con salida estructurada y tipada en lugar de texto libre.

Con 756.871.277 parametros según los metadatos del Hub (etiquetado comercialmente como 0.8B), el modelo incorpora dos innovaciones respecto a su predecesor: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding tipo bbox. Se distribuye en tres ficheros GGUF (texto Q8_0, texto F32 y vision F32) que se sirven mediante el runtime propietario Valen llama.cpp 0.2.0, con soporte de CPU x86-64 y API HTTP compatible con los endpoints `/v1/systemone` y `/v1/decisions`. Es relevante ahora porque ofrece una alternativa ligera, con licencia Apache 2.0 y ejecutable en CPU, para pipelines de enrutamiento y cribado que antes requerían modelos generativos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5 con atencion bidireccional por bloques y cabeza de grounding bbox |
| Parametros totales | 756.871.277 (metadatos del Hub; etiquetado como 0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de servicio usan `-c 4096` |
| Tipos de cuantizacion | F32 y Q8_0 (ficheros GGUF de texto); F32 para el fichero de vision |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (runtime Valen llama.cpp 0.2.0); pesos nativos en el repositorio base Valen-Decision-1.5-0.8B |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y anade, segun la model card, atencion bidireccional por bloques y una cabeza de grounding bbox. El resultado es un modelo que en un solo forward pass devuelve probabilidades para preguntas de predicado (`noul`), eleccion (`choice`) y puntuacion (`score`), ademas de una caja delimitadora por cada pregunta `bbox`. El repositorio incluye etiquetas `shared-state`, `structured-output` y `image-text-to-typed-output`, que describen el esquema de peticion basado en un estado compartido al que se adjuntan preguntas tipadas.

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card indica explicitamente que los datos de entrenamiento de Valen-Decision-1.5 no son publicos. Si se referencia el articulo arXiv:2612.19976 y el codigo de entrenamiento en GitHub, que permite ajustar el modelo con datos propios. No hay informacion disponible sobre tecnicas de decodificacion especulativa, atencion lineal ni otros mecanismos de eficiencia.

## Capacidades

- Clasificacion de texto mediante preguntas de tipo `choice`, con probabilidades por candidato.
- Evaluacion de predicados booleanos (`noul`) sobre texto e imagen.
- Puntuacion numerica (`score`) definida por el usuario mediante instrucciones y criterios.
- Localizacion de objetos en imagen mediante preguntas `bbox`, con caja y confianza por caja.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), con fichero de vision independiente (`vision-native-limits-F32.gguf`).
- Identificacion de acciones en video, segun se describe en los tutoriales del proyecto (etiquetado de video).
- Salida estructurada y tipada en lugar de texto generativo libre, apta para integrarse en logica de decision.
- Evaluacion de todas las preguntas de una peticion en un unico pase, lo que reduce el coste frente a una llamada por pregunta.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente o modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente como estado y varias preguntas `choice` (categoria, urgencia, idioma) y devuelve probabilidades por candidato para decidir la cola de destino en un solo pase.
- Cribado de imagenes de producto en comercio electronico: con el fichero de vision se plantean predicados `noul` ("fondo blanco", "producto centrado") y preguntas `bbox` para localizar el objeto principal antes de la revision humana.
- Etiquetado de video para busqueda y moderacion: el tutorial oficial de video tagging describe el uso de preguntas de clasificacion sobre fotogramas o segmentos para asignar etiquetas de accion.
- Monitorizacion de calidad de datos anotados: usando preguntas `score` con criterios definidos por el usuario se obtiene una puntuacion numerica comparable para filtrar muestras.
- Moderacion de contenido en tiempo real en CPU: al ejecutarse con el runtime GGUF en x86-64 sin GPU, encaja en servicios donde la latencia importa mas que la longitud del contexto generado.
- Ajuste fino para dominio propio: el codigo de entrenamiento publicado en GitHub permite entrenar el modelo con datos internos de la organizacion manteniendo el mismo esquema de preguntas tipadas.
- Evaluacion de requisitos documentales: preguntas booleanas encadenadas sobre un texto (presencia de clausulas, fechas, firmas) para precribado antes de revision legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Si se publican metricas de consistencia entre la conversion GGUF y el modelo nativo en FP32, medidas como diferencia absoluta maxima en seis peticiones (texto, imagen y cuatro bbox) en CPU x86-64 Linux:

| Fichero | Probabilidad | Caja | Confianza de bbox |
|---|---:|---:|---:|
| F32 | 0.00029 | 0.0045 | 0.0031 |
| Q8_0 | 0.02081 | 0.0335 | 0.0438 |

El umbral de aceptacion de la release es una diferencia de probabilidad maxima de 0.08.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El fichero de texto Q8_0 ocupa 0.77 GiB, el F32 2.83 GiB y el fichero de vision F32 0.37 GiB.
- GPU recomendadas: no disponible; la model card no menciona GPU concretas (A100, H100, RTX 4090, etc.).
- Ejecucion en CPU: si, el runtime Valen llama.cpp 0.2.0 se distribuye para Linux x86-64 CPU (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2) y los ejemplos de servicio usan `-ngl 0`.
- Consumer GPU: no se documenta; por tamano de pesos (menos de 1 GiB en Q8_0 y 3.2 GiB en F32 con vision), seria viable en GPUs de consumo, pero no hay confirmacion del autor.
- Opciones de despliegue: runtime propietario Valen llama.cpp 0.2.0 con `serve`, que expone `/v1/systemone` y `/v1/decisions`; los pesos nativos estan en el repositorio Valen-Decision-1.5-0.8B con `transformers`. No se menciona soporte para vLLM, Ollama o TGI.
- Latencia y throughput: no disponible; solo se documenta que el servidor se lanza con `-t 4 --parallel 1 --no-warmup` y procesa la peticion completa en un pase.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B-GGUF | 756.871.277 | no disponible | Clasificacion, score y bbox multimodales con salida tipada | Apache 2.0 | GGUF en el Hub y API gratuita |
| Valen-Decision-1.5-2B | no disponible en esta ficha | no disponible | Misma familia, mayor tamano | no disponible en esta ficha | Repositorio del Hub y API |
| Valen-Decision-1.5-4B | no disponible en esta ficha | no disponible | Misma familia, mayor tamano | no disponible en esta ficha | Repositorio del Hub y API |
| Qwen/Qwen3.5-0.8B | no disponible en esta ficha | no disponible | Modelo base generativo | no disponible en esta ficha | Repositorio del Hub |

No hay datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, por lo que no se puede auditar la composicion del dataset ni estimar sesgos con rigor.
- No se proporciona informacion sobre idiomas soportados; el comportamiento fuera del idioma de entrenamiento es desconocido.
- No se documenta la longitud de contexto maxima del modelo nativo; los ejemplos de servicio usan 4096 tokens y la model card indica subir `-c`, `-b` y `-ub` juntos para peticiones mayores, sin especificar el limite real.
- El runtime GGUF es un desarrollo propio de Valen-Team (0.2.0) y no se indica compatibilidad con llama.cpp estandar, Ollama, vLLM u otros servidores.
- La cuantizacion Q8_0 introduce diferencias de probabilidad de hasta 0.02081 frente a FP32, y diferencias de caja y confianza bbox de hasta 0.0335 y 0.0438; conviene fijar umbrales de decision teniendo en cuenta ese margen.
- El modelo devuelve probabilidades, no decisiones cerradas: la politica de umbral y el tratamiento de la incertidumbre son responsabilidad del integrador.
- No se documentan capacidades de generacion de texto libre, tool calling ni agentes; no debe usarse como sustituto de un LLM conversacional.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.5-0.8B deben verificarse en su propio repositorio, que no se detalla aqui.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-GGUF
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Articulo: https://arxiv.org/abs/2612.19976
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2612.19976
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- API y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Tutorial de API: https://valen-team.github.io/cookbook/api-quickstart/
- Tutorial de inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Tutorial de enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Tutorial de cribado de imagenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Tutorial de etiquetado de video: https://valen-team.github.io/cookbook/video-tagging/
