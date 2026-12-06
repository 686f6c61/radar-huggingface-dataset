# zaharinea/T-Decision-1-4B-SystemOne-GGUF

## Resumen

T-Decision-1-4B-SystemOne-GGUF es un empaquetado comunitario en formato GGUF del modelo T-Decision-1-4B desarrollado por T-Tech, publicado por el usuario zaharinea. El modelo original es un transformer multimodal de aproximadamente 4.840 millones de parametros (4,84B) orientado a tareas de clasificacion y toma de decisiones, con soporte de entrada image-text-to-text. Esta distribucion anade metadatos y una ruta de inferencia especifica que habilita lo que el autor denomina "Decision Models" nativos y un endpoint `POST /v1/systemone`, pensado para su uso en LM Studio sobre el runtime de llama.cpp.

La innovacion principal de este empaquetado no reside en los pesos, que son identicos al GGUF oficial de T-Tech (cuantizacion Q4_K_M, con proyector de vision en BF16 sin modificar), sino en la seleccion de una rutina de inferencia basada en el camino de puntuacion de tokens `pplx-decider` de llama.cpp, junto con el prompt propio de T-Decision y un mapeo de tokens New256. El resultado es un modelo que devuelve decisiones sin generar tokens de salida, lo que reduce drasticamente la latencia y el coste computacional en tareas de clasificacion.

Es relevante ahora porque propone un paradigma distinto al de la generacion autoregresiva clasica: en lugar de producir texto, el modelo puntua opciones y devuelve una decision estructurada. Esto encaja con casos de enrutamiento, moderacion o clasificacion binaria donde la generacion de texto es un coste innecesario. La licencia Apache 2.0 y la compatibilidad con llama.cpp y LM Studio facilitan su adopcion en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con ruta de inferencia de decision sobre llama.cpp |
| Parametros totales | 4.841.450.496 (4,84B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (incluida); otras cuantizaciones disponibles en el repositorio upstream de T-Tech |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector de vision BF16) |

## Arquitectura y entrenamiento

El modelo base T-Decision-1-4B de T-Tech es un transformer multimodal de 4,84B parametros que procesa entradas de texto e imagen (pipeline image-text-to-text) y esta orientado a clasificacion y toma de decisiones. Incluye un proyector de vision en BF16 que LM Studio selecciona automaticamente. Esta distribucion concreta no modifica el payload de tensores: el script `build_systemone_gguf.py` verifica que los tensores de salida se preservan byte a byte respecto al GGUF de entrada.

La innovacion tecnica del empaquetado es la incorporacion de metadatos que seleccionan la ruta de puntuacion de tokens `pplx-decider` de llama.cpp, junto con el prompt de decision propio de T-Decision (en `systemone.jinja`) y el mapeo de tokens New256. El endpoint nativo acepta texto, JSON estructurado e imagenes inline, y soporta los modos `choice`, `noul` y `score`, devolviendo decisiones con cero tokens de salida. La API nativa usa su propio esquema de peticion y respuesta; por ejemplo, ordena las opciones de `noul` como falso y luego verdadero, y omite el campo `x_label_mass` del adaptador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion y toma de decisiones: devuelve decisiones estructuradas con cero tokens de salida mediante puntuacion de tokens.
- Modos de operacion `choice`, `noul` y `score` en el endpoint nativo `/v1/systemone`.
- Entrada multimodal: acepta texto, JSON estructurado e imagenes inline (image-text-to-text).
- Procesamiento de texto e imagen en ingles y ruso.
- Integracion con llama.cpp y LM Studio mediante el runtime de llama.cpp (probado con la version 2.86.0 en Apple Silicon).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion binaria de contenido: el modo `noul` permite decidir entre falso y verdadero sin generar texto, adecuado para filtros de moderacion o validacion donde la latencia importa.
- Enrutamiento de peticiones: el modo `choice` selecciona entre opciones predefinidas, util para dirigir consultas a distintos servicios o colas de procesamiento sin coste de generacion.
- Puntuacion de candidatos: el modo `score` asigna puntuaciones a opciones, aplicable a ranking de respuestas o seleccion de candidatos en pipelines de retrieval.
- Clasificacion de imagenes con contexto textual: al aceptar imagenes inline y texto, puede etiquetar capturas o documentos escaneados en ingles o ruso.
- Despliegue local en estaciones de trabajo: con cuantizacion Q4_K_M y 4,5 GB de repositorio, cabe en equipos consumer y se ejecuta via LM Studio o llama.cpp.
- Automatizacion de decisiones en flujos JSON: al aceptar JSON estructurado, se integra en pipelines que necesitan una etiqueta de decision sin parsear texto generado.
- Prototipado rapido en Apple Silicon: probado en el runtime de llama.cpp 2.86.0, permite validar flujos de decision en local antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion Q4_K_M y 4,84B parametros, el peso ronda los 2,7-3 GB; anadiendo el proyector de vision BF16 y el contexto, se estima un uso de 4-6 GB de VRAM, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabe en GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 8 GB, RTX 4060, RTX 4070 y superiores, asi como en Apple Silicon (probado por el autor).
- Opciones de despliegue: llama.cpp (runtime 2.86.0 probado), LM Studio (via `lms get zaharinea/t-decision-1-4b@q4_k_m --gguf --yes`), y el endpoint nativo `/v1/systemone`. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: el autor indica cero tokens de salida en el modo de decision, lo que reduce la latencia frente a generacion autoregresiva; no se proporcionan cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| T-Decision-1-4B-SystemOne-GGUF | 4,84B | no disponible | GGUF Q4_K_M | Apache 2.0 | Empaquetado comunitario con ruta de decision |
| T-Decision-1-4B (base) | 4,84B | no disponible | safetensors/GGUF | Apache 2.0 | Modelo original de T-Tech |
| T-Decision-1-4B-GGUF (oficial) | 4,84B | no disponible | GGUF (varias cuantizaciones) | Apache 2.0 | Distribucion oficial upstream |

No se identifican en la informacion disponible otros modelos de decision con cero tokens de salida para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: el modelo devuelve decisiones mediante puntuacion de tokens, no texto generado; el riesgo se traslada a la calibracion de las puntuaciones, no documentada.
- Limitaciones de idioma: solo se declaran ingles y ruso; no hay soporte documentado de castellano.
- Limitaciones de contexto: la longitud de contexto no esta disponible, lo que impide evaluar su idoneidad para entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el empaquetado depende del runtime de llama.cpp y del esquema de API nativo, que pueden cambiar entre versiones.
- Caveat de produccion: la API nativa usa un esquema propio distinto del adaptador (por ejemplo, ordena `noul` como falso y verdadero y omite `x_label_mass`), lo que exige adaptar los clientes.
- Dependencia de version: probado solo con llama.cpp 2.86.0 en Apple Silicon; no hay garantias en otras plataformas o versiones.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/zaharinea/T-Decision-1-4B-SystemOne-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-4B
- GGUF oficial upstream: https://huggingface.co/t-tech/T-Decision-1-4B-GGUF/tree/400edda1f311ee966cce8598ba74c9bba85fae1c
- LM Studio Hub: https://lmstudio.ai/zaharinea/t-decision-1-4b
- llama.cpp (commit de referencia gguf-py): https://github.com/ggml-org/llama.cpp/tree/4c92c5bfb7cab395af9fc0fe0939e34ae5083345/gguf-py
