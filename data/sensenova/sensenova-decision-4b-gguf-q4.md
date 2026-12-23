# sensenova/SenseNova-Decision-4B-GGUF-Q4

## Resumen

SenseNova-Decision-4B-GGUF-Q4 es la version cuantizada en 4 bits (formato GGUF) de SenseNova-Decision-4B, un modelo multimodal ligero de 4.000 millones de parametros desarrollado por SenseNova (OpenSenseNova) orientado a tareas de decision estructurada en lugar de generacion libre de texto. El modelo acepta entradas de texto, imagen y video y devuelve predicciones estructuradas en JSON: distribuciones de probabilidad sobre opciones, probabilidad de que una afirmacion sea verdadera, puntuaciones ordinales, cajas delimitadoras normalizadas y marcas temporales de eventos en video.

Su relevancia radica en que unifica en un unico modelo tres capacidades que habitualmente requieren sistemas separados: clasificacion estructurada, grounding espacial (localizacion de objetos en imagen) y grounding temporal (localizacion de eventos en video), con una ventana de contexto de hasta 256K tokens. Al estar disponible en GGUF Q4, puede desplegarse en inferencia local por linea de comandos o mediante servidor HTTP sin necesidad de GPU de gran formato, lo que lo hace interesante para pipelines de enrutamiento, verificacion y seleccion de evidencia en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal de 4B; detalles de la arquitectura no publicados en la informacion disponible) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens |
| Tipos de cuantizacion | Q4 (4-bit GGUF); existe tambien variante Q8 |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (esta variante); safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de backbone, mecanismo de atencion, integracion de vision o estrategia de entrenamiento). Se sabe que es un modelo multimodal de 4B parametros que procesa contexto, preguntas y respuestas candidatas, opcionalmente acompanadas de imagenes o de un video, y que produce salidas estructuradas en JSON con resultados indexados por ID de pregunta.

Cada resultado incluye probabilidades por opcion (hasta 255 candidatos en tareas de eleccion multiple), probabilidad de veracidad en el intervalo [0,1] para tareas de verdadero/falso, probabilidades sobre 1-10 niveles ordenados y puntuacion esperada para scoring ordinal, coordenadas normalizadas `xyxy` para localizacion de objetos, y tiempos de inicio y fin en segundos (con puntos normalizados y una estimacion de calidad de localizacion) para grounding temporal. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de intencion y enrutamiento de peticiones a herramientas mediante eleccion multiple con distribucion de probabilidad sobre 1-255 candidatos.
- Verificacion de contenido: probabilidad de que una afirmacion sea verdadera (tarea `noul`, salida en [0,1]).
- Scoring ordinal sobre 1-10 niveles con puntuacion esperada (tarea `score`).
- Grounding espacial: localizacion de objetos en imagen con cajas delimitadoras normalizadas `xyxy` (tarea `bbox`).
- Grounding temporal en video: identificacion de tiempos de inicio y fin de eventos descritos en el prompt (tarea `temporal_grounding`).
- Comprension de video: soporta una entrada de video junto con el contexto y las preguntas.
- Seleccion de evidencia y eleccion multiple multimodal con texto, imagenes o video.
- Salida estructurada en JSON, disenada para integrarse en sistemas de decision en lugar de generar texto abierto.
- Soporte multilingue limitado a chino e ingles.
- No dispone de generacion de texto libre: la interfaz devuelve predicciones estructuradas.

## Casos de uso

- Clasificacion de correo y deteccion de phishing: el modelo asigna probabilidades a categorias predefinidas (por ejemplo, phishing frente a legitimo) y permite umbralizar la decision en un pipeline de seguridad sin generar texto.
- Enrutamiento de peticiones a herramientas en un asistente: con la tarea `choice` sobre hasta 255 opciones, se puede mapear la intencion del usuario a una herramienta concreta y usar la distribucion de probabilidad para decidir si se requiere confirmacion.
- Localizacion de objetos en imagenes para automatizacion de inspeccion: descripciones espaciales ("la botella en pie", "la que esta tumbada") se traducen en cajas `xyxy` normalizadas que alimentan un sistema de conteo o control de calidad.
- Grounding temporal en video para indexado de contenido: dado un prompt que describe un evento, el modelo devuelve inicio y fin en segundos, util para generar capitulos, clips o marcas de navegacion en un catalogo de video.
- Verificacion de afirmaciones en pipelines de moderacion o fact-checking: la salida probabilistica en [0,1] permite fijar umbrales calibrados y combinar la senal con otras fuentes.
- Scoring ordinal de calidad: evaluacion de respuestas, resenas o contenido en una escala de 1 a 10 con puntuacion esperada, util para ranking y filtrado previo a revision humana.
- Seleccion de evidencia en sistemas RAG: el modelo elige entre fragmentos candidatos el mas relevante para una consulta, con distribucion de probabilidad para ordenar alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de una cuantizacion Q4 de un modelo de 4B, la huella de pesos ronda los 2-3 GB; la VRAM total depende del contexto y de los buffers de vision/video, no disponibles en la informacion.
- GPU recomendadas: no disponibles en la informacion. Por tamano, el modelo es apto para GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: si, previsiblemente, al ser un 4B en GGUF Q4; no se detallan modelos concretos.
- Opciones de despliegue: inferencia local por linea de comandos mediante `run.sh` o `run.cmd`, y despliegue como servidor HTTP segun la guia de API del repositorio SenseNova-Decision. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Decision-4B-GGUF-Q4 | 4B | 256K | Decision estructurada multimodal (texto/imagen/video) | Apache-2.0 | GGUF Q4 en Hugging Face |
| SenseNova-Decision-4B-GGUF-Q8 | 4B | 256K | Igual, cuantizacion Q8 | Apache-2.0 | GGUF Q8 en Hugging Face |
| SenseNova-Decision-4B (safetensors) | 4B | 256K | Igual, pesos completos para PyTorch | Apache-2.0 | Safetensors en Hugging Face |

No se dispone en la informacion de modelos comparables de otros autores con la misma combinacion de decision estructurada, grounding espacial y temporal.

## Limitaciones y advertencias

- El modelo no genera texto abierto: solo devuelve predicciones estructuradas; no es adecuado para tareas conversacionales o de redaccion.
- En tareas `choice` siempre selecciona una de las opciones suministradas; si la respuesta correcta puede faltar, debe incluirse explicitamente "unknown" o "none of the above" entre las opciones.
- Idiomas soportados limitados a chino e ingles; no se garantiza rendimiento en castellano.
- La version Q4 puede degradar la precision respecto a los pesos completos o Q8, especialmente en tareas de localizacion fina; no se han publicado metricas comparativas.
- La model card indica que los pesos Q4 estan "coming soon" en el momento de su publicacion, por lo que la disponibilidad efectiva de esta variante debe verificarse.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al tratarse de un modelo probabilistico de decision, las salidas deben calibrarse y validarse en el dominio de uso.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar los terminos completos en el fichero LICENSE del repositorio.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Modelo base (safetensors): https://huggingface.co/sensenova/SenseNova-Decision-4B
- Variante GGUF Q8: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Repositorio GGUF: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
- GitHub del proyecto: https://github.com/OpenSenseNova/SenseNova-Decision
- Guia de API HTTP: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/api.md
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF/blob/main/LICENSE
