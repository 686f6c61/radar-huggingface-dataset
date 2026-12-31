# shardiolabs/shardio-decide-1

## Resumen
Shardio Decide 1 es un modelo de clasificacion de texto de 27 000 millones de parametros desarrollado por shardiolabs, afinado a partir del backbone Qwen/Qwen3.8-27B (Apache-2.0). Su funcion no es generar texto, sino recibir un documento y una o varias preguntas tipadas y devolver respuestas estructuradas con probabilidades calibradas a traves de un endpoint HTTP propio (POST /v1/systemone) con cero tokens de salida. Resuelve el problema de tomar decisiones deterministas y cuantificables sobre texto (preguntas si/no, eleccion entre opciones nombradas y puntuacion con rubrica) sin el coste ni la variabilidad de una generacion generativa.

El modelo se distribuye en bf16 nativo con cabezales de decision y calibracion en FP32, con un tamano de pesos de backbone de 48,6 GiB y una ventana de contexto por defecto de 32 768 tokens. La arquitectura hereda del backbone hibrido Gated DeltaNet + GQA de Qwen3.8-27B. Su relevancia actual radica en que propone un patron de "System One" (decision rapida, sin decodificacion autoregresiva) con latencia medida de 37,5 ms de mediana en una H200 y una calibracion baja (ECE de 0,0113 en validacion cruzada de 5 pliegues), lo que lo hace apto para enrutado y politicas dentro de pipelines de agentes.

La ficha corresponde al checkpoint 27B BF16; el autor publica variantes FP8 (25,9 GiB), Flash 9B BF16 (15,6 GiB) y Flash 9B FP8 (9,2 GiB) en repositorios separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido Gated DeltaNet + GQA (Qwen/Qwen3.8-27B), con cabezales de decision y calibracion en FP32 |
| Parametros totales | 27B (backbone); tamano de pesos del backbone: 48,6 GiB en BF16 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32 768 tokens (por defecto en decision.json y en el deployment.yaml de Keystone) |
| Tipos de cuantizacion | BF16 nativo en este repo; FP8 disponible en shardio-decide-1-FP8 (25,9 GiB); variantes Flash 9B en BF16 y FP8 |
| Idiomas soportados | Ingles, espanol, frances, aleman, japones, chino y portugues (etiquetas de idioma de la model card: en, es, fr, de, ja, zh, pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modalidad | Solo texto (inputs: ["text"]) |
| Interfaz | POST /v1/systemone con output_tokens: 0 |
| Tipos de pregunta | noul (si/no), choice (1-255 opciones), score (1-32 niveles de rubrica) |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |
| Fecha de creacion / actualizacion | 2026-12-22 / 2026-12-29 |

## Arquitectura y entrenamiento
Shardio Decide 1 parte del backbone Qwen/Qwen3.8-27B, un transformer hibrido que combina capas Gated DeltaNet (atencion lineal con compuertas) con atencion GQA (Grouped Query Attention). Sobre ese backbone el autor anade cabezales de decision y calibracion en FP32, de modo que la inferencia no genera tokens de texto sino que calcula directamente distribuciones de probabilidad sobre las opciones o niveles definidos en la peticion. El servidor incluido soporta CUDA graphs estaticas de tamano de lote uno (de 64 a 2048 tokens) y cacheo y bifurcacion del estado KV de prefijos compartidos de al menos 1024 tokens; tambien admite kernels opcionales causal-conv1d y flash-linear-attention.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card si aporta un dato de calidad de calibracion: un ECE de 0,0113 medido con validacion cruzada de 5 pliegues. El proceso de despliegue se documenta como "receta Keystone" con ficheros decision.json y deployment.yaml.

## Capacidades
- Clasificacion binaria calibrada (tipo noul): devuelve la probabilidad de que una pregunta de si/no sea verdadera.
- Eleccion entre opciones nombradas (tipo choice): admite de 1 a 255 opciones con criterios descriptivos y devuelve la opcion seleccionada, su confianza y el mapa completo de probabilidades.
- Puntuacion con rubrica (tipo score): admite de 1 a 32 niveles ordenados y devuelve la puntuacion esperada con base cero, leyenda, confianza y probabilidades por nivel.
- Multiples preguntas por peticion: una sola llamada HTTP puede plantear varias preguntas sobre el mismo documento en un solo request.
- Decodificacion sin tokens de salida: el endpoint opera con output_tokens: 0.
- Soporte multilingue en ingles, espanol, frances, aleman, japones, chino y portugues.
- Estructuracion JSON garantizada de respuestas y trazabilidad de uso (input_tokens, output_tokens, questions, passes, truncated).
- No se documentan capacidades de generacion libre, razonamiento encadenado, tool calling, agentes autonomas, vision ni audio.

## Casos de uso
- Enrutado de tickets de atencion al cliente: el modelo puede recibir el texto del ticket y una pregunta de tipo choice con las colas disponibles (soporte tecnico, facturacion, ventas), devolviendo la cola y una confianza util para derivar a revision humana cuando el valor sea bajo.
- Clasificacion de facturas en cuentas por pagar: tal como ilustra la model card, permite comprobar si existe numero de orden de compra (noul), elegir la cola contable (choice) y puntuar la severidad de la excepcion (score) en una sola peticion.
- Control de riesgos en documentos: una pregunta noul con probabilidad calibrada sirve para filtrar contratos o solicitudes que incumplan una politica, usando el umbral de probabilidad como criterio de corte antes de la revision manual.
- Buen/malo de respuestas generadas: dado un prompt y una respuesta producida por otro modelo, Shardio Decide 1 puede puntuar calidad o cumplimiento de instrucciones con una rubrica de varios niveles, lo que resulta util en pipelines de evaluacion automatizada.
- Enrutado en pipelines de agentes: con 37,5 ms de mediana de latencia en H200 y salida estructurada, el modelo encaja como nodo de decision rapido para elegir la siguiente accion o herramienta sin la latencia de una generacion completa.
- Clasificacion de contenidos multilingues: al soportar siete idiomas, puede aplicarse a moderacion o etiquetado de documentos de clientes sin traducirlos previamente.
- Evaluacion de politicas empresariales: una rubrica de niveles (por ejemplo, ninguno, leve, bloqueante) permite cuantificar el grado de excepcion en cada documento y agregar puntuaciones para monitorizacion.

## Benchmarks y rendimiento

| Checkpoint | Backbone (GiB) | Six-suite (medida no oficial) | SWE-Decision (0-shot) | Latencia p50 / p95 en caliente | GPU medida | ECE 5-fold CV |
|---|---:|---:|---:|---:|---|---:|
| Shardio Decide 1 (este repo) | 48,6 | 81,78 | 78,40 % | 37,5 / 40,5 ms | 1x H200 | 0,0113 |
| Shardio Decide 1 FP8 | 25,9 (-46,6 %) | 81,62 | no evaluado | 54,0 / 56,3 ms | 1x H200 | 0,0120 |
| Shardio Decide 1 Flash (9B) | 15,6 | 76,55 | 61,20 % | 21,5 / 22,9 ms | 1x H100 SXM | 0,0161 |
| Shardio Decide 1 Flash FP8 (9B) | 9,2 (-41,2 %) | 75,88 | no evaluado | 26,5 / 27,4 ms | 1x H100 SXM | 0,0122 |

Notas del autor: el indice de seis suites es una evaluacion no oficial con pesos de Artificial Analysis Decision Index v2.1 (aa_v21_proxy). Las latencias son medianas y percentil 95 de HTTP sobre 30 repeticiones de una peticion corta de tres opciones con --cuda-graphs. El SWE-Decision se midio sobre una submuestra equilibrada de 500 ejemplos (250 de Routing y 250 de Programming) del conjunto uchicagobooth/SWE-Decision, revision f747432d, en modo eager sobre una GPU; el texto de la model card queda cortado en ese punto. Con entradas largas las latencias crecen: 115,2 / 235,0 ms en When2Call de 100 filas y 150,6 / 283,9 ms en Typed Decisions de 120 peticiones. Las comparativas entre tamanos contrastan H200 (27B) con H100 SXM (9B).

## Requisitos de hardware
- VRAM para inferencia en BF16: los pesos del backbone ocupan 48,6 GiB, por lo que se necesita una GPU con al menos 80 GB de memoria (H100, H200, A100 80GB) para cargar el checkpoint completo con margen para el estado KV de 32 768 tokens.
- Variante FP8: 25,9 GiB de backbone, apta para GPU de 40-48 GB; el autor la midio en 1x H200.
- Variantes Flash 9B: 15,6 GiB en BF16 y 9,2 GiB en FP8, segun el autor, lo que las hace viables en GPU de 24 GB para BF16 en condiciones ajustadas y en GPU consumer de 16-24 GB en FP8.
- GPU recomendada por el autor: 1x NVIDIA H200 para el 27B BF16 (latencia mediana de 37,5 ms con CUDA graphs) y 1x H100 SXM para el Flash 9B.
- Cabida en GPU consumer: el 27B BF16 no cabe; el repo no publica variantes GGUF ni cuantizaciones de 4 bits. Las variantes Flash 9B FP8 son las unicas con posibilidad realista en GPU consumer.
- Despliegue: se distribuye un servidor de inferencia independiente con endpoint POST /v1/systemone y soporte de CUDA graphs, causal-conv1d y flash-linear-attention; la receta Keystone (deployment.yaml) documenta el despliegue. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,5 / 40,5 ms p50 / p95 en peticiones cortas de tres opciones en H200; hasta 283,9 ms p95 en cargas de 120 peticiones tipadas. En las variantes FP8 la latencia empeora frente al BF16 (54,0 ms p50 en el 27B FP8; 26,5 ms en el Flash FP8). No se proporciona throughput en tokens por segundo porque la salida es de cero tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Latencia p50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shardio Decide 1 (27B BF16) | 27B | 32 768 | Clasificacion/decision con probabilidades calibradas | 37,5 ms (H200) | Apache-2.0 | Hugging Face (este repo) |
| Shardio Decide 1 Flash (9B BF16) | 9B | no disponible en la informacion | Igual, version reducida | 21,5 ms (H100 SXM) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible en la informacion | Generacion de texto multimodelo y multilingue | no disponible | Apache-2.0 | Hugging Face |
| Clasificadores encoder tipo DeBERTa o ModernBERT | no disponible | no disponible | Clasificacion de texto por etiquetas | no disponible | variable | Hugging Face |

Los unicos datos comparativos aportados en la informacion son internos de la familia Shardio Decide 1: frente a las variantes FP8 y Flash, el 27B BF16 obtiene el mejor indice de seis suites (81,78 frente a 81,62, 76,55 y 75,88) y el mejor SWE-Decision (78,40 % frente a 61,20 % de la Flash, con las FP8 no evaluadas), a cambio de mayor huella de memoria. No hay datos publicados frente a modelos de terceros.

## Limitaciones y advertencias
- El modelo solo emite etiquetas, elecciones o puntuaciones: no genera texto explicativo. Cualquier justificacion debe obtenerse por otra via.
- La calibracion tiene un error esperado (ECE de 0,0113 en validacion de 5 pliegues), por lo que las probabilidades son estimaciones, no certezas; conviene aplicar umbrales de confianza y revision humana en decisiones criticas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea cuando el documento contiene informacion ambigua o fuera de las categorias definidas.
- El indice de seis suites es una evaluacion no oficial del autor con pesos de terceros, y el SWE-Decision se midio sobre una submuestra de 500 ejemplos en modo eager: los resultados pueden no generalizar a otros conjuntos.
- La longitud de contexto por defecto es 32 768 tokens; no se documenta el comportamiento mas alla de ese limite ni el truncado (la respuesta incluye un campo truncated, lo que sugiere que puede producirse).
- La licencia Apache-2.0 permite uso comercial, pero el modelo hereda las condiciones del backbone Qwen/Qwen3.8-27B (tambien Apache-2.0).
- El endpoint de inferencia es un servidor propio del autor (POST /v1/systemone); no se documenta compatibilidad con servidores de inferencia estandar como vLLM o TGI, lo que puede condicionar la integracion en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card aparece truncada en la seccion de evaluaciones: se trata de un lanzamiento muy reciente (creado el 22 de diciembre de 2026).
- Esta ficha cubre el checkpoint de 27B BF16; la model card menciona etiquetas think en su contenido original, aunque no se detalla su uso en esta tarea de decision.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/shardiolabs/shardio-decide-1
- Checkpoint FP8: https://huggingface.co/shardiolabs/shardio-decide-1-FP8
- Checkpoint Flash 9B BF16: https://huggingface.co/shardiolabs/shardio-decide-1-flash
- Checkpoint Flash 9B FP8: https://huggingface.co/shardiolabs/shardio-decide-1-flash-FP8
- Backbone: https://huggingface.co/Qwen/Qwen3.8-27B
- Pagina del modelo: https://labs.shardio.ai/models/shardio-decide-1
- Post de lanzamiento: https://labs.shardio.ai/blog/introducing-shardio-decide-1
- Evaluacion SWE-Decision: https://labs.shardio.ai/blog/evaluating-shardio-decide-1-on-swe-decision
- Receta Keystone: https://github.com/shardiolabs/recipes/tree/main/custom/shardio-decide-1
- Conjunto SWE-Decision: https://huggingface.co/datasets/uchicagobooth/SWE-Decision
