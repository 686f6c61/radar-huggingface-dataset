# ScAGI/agi-counts-chat

## Resumen

ScAGI Counts-Chat (SGC4) es un chatbot conversacional desarrollado por ScAGI que no utiliza redes neuronales ni multiplicaciones de matrices. En su lugar, genera texto mediante conteo discreto puro: tablas hash de sufijos de n-gramas en orden 1, 2, 3, 4, 5, 6 y 8, conteos PPMI entre turnos y un indice invertido BM25 disperso que alimenta una sintesis dinamica de n-gramas condicionales con top-32 de conversaciones. El modelo emplea el tokenizador BPE `r50k_base` de OpenAI GPT-2 con un vocabulario reducido a V=4096.

El proyecto es relevante por su enfoque extremo de eficiencia: dispone de una variante (`SGC4-ESP32`, 2,22 MiB) que cabe en la flash de un ESP32 estandar de 4 MiB y una variante web (`SGC4-Web`, 10,19 MiB) entrenada con 30.128 turnos. En evaluacion held-out sobre 119 conversaciones cotidianas del split de test de `HuggingFaceTB/everyday-conversations-llama3.1-2k` (17.122 tokens), `SGC4-Web` alcanza 1,7081 bpb, perplejidad 57,04 y 37,41% de precision top-1, frente a 76,13 de perplejidad del conteo de sufijos exacto (reduccion del 25,1%).

La propuesta no compite con modelos neuronales en calidad de lenguaje: su interes es demostrar que un sistema conversacional offline, sin GPU y con pesos verificables por SHA-256, puede ejecutarse en hardware embebido y en navegador con paridad bit a bit entre implementaciones en Python, Rattle, C11 y JavaScript.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conteo discreto puro no neuronal (n-gramas de sufijos multiorden, PPMI entre turnos, indice BM25 + sintesis de n-gramas condicionales) |
| Parametros totales | 0 pesos neuronales; checkpoint binario de 10,19 MiB (`SGC4-Web`, 10.689.542 B) o 2,22 MiB (`SGC4-ESP32`, 2.323.728 B) |
| Parametros activos | No aplica (no es MoE; 0 multiplicaciones de matrices) |
| Longitud de contexto | No disponible como ventana de tokens de atencion; el estado es O(1) sin KV-cache y la memoria multic turno usa arrastre de 0,35x del turno anterior |
| Tipos de cuantizacion | No aplica (conteos enteros y tablas hash; no hay pesos que cuantizar) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (codigo, pruebas Rattle, motores C11/JS y pares `scagi_core`) |
| Formato de pesos | Checkpoint propietario `.sgc4` (`scagi_counts_chat_web.sgc4`) con tokenizador `tok_r50k_4096.bin`; release en GitHub con SHA-256 verificado |

## Arquitectura y entrenamiento

SGC4 sustituye la red neuronal por tres componentes de conteo: (1) conteos globales de sufijos multiorden (ordenes 1, 2, 3, 4, 5, 6 y 8) mediante una tabla hash de direccionamiento abierto con doble FNV-1a-64 sobre el tokenizador BPE `r50k_base` reducido a V=4096 (45,3 KiB sin perdidas); (2) conteos PPMI entre prompt y respuesta a traves de turnos sobre palabras normalizadas, jerga de chat (`u` a `you`, `hw r u`, `wyd`, `im`), bigramas de palabras y 3-gramas de caracteres para tolerar erratas, con arrastre de 0,35x del turno previo; y (3) un indice invertido BM25 disperso que selecciona los 32 turnos mas relevantes y vota token a token en ordenes 0 a 8, incluyendo votos de fin de turno (etiquetas EOS), produciendo una distribucion normalizada sobre los 4096 tokens.

No hay backpropagation, RLHF ni DPO. Los datos de entrenamiento estan disjuntos por SHA-256 del conjunto de test e incluyen `HuggingFaceTB/everyday-conversations-llama3.1-2k` (Apache-2.0), `OpenAssistant/oasst1` (Apache-2.0), `databricks/databricks-dolly-15k` (CC-BY-SA-3.0), Stanford Alpaca (CC-BY-4.0) y el prefijo BPE `r50k_base` de GPT-2. Se aportan pruebas formales en Rattle (`sgc4_contracts.rt`, `Sgc4Bounds.antt`) que acreditan el ajuste en 4 MiB de flash ESP32 (902.627 B de margen), 328 KiB de DRAM con Wi-Fi activo (55.728 B de margen), estado O(1) sin KV y cero multiplicaciones de matrices. La paridad bit a bit entre Python, Rattle `-O3 --no-fallback`, C11 `-Werror` y JavaScript se verifica con `max_abs` de 5,52e-8 en `SGC4-Web` y 7,68e-8 en `SGC4-ESP32`.

## Capacidades

- Generacion de texto conversacional en ingles con estilo informal y jerga de chat.
- Memoria multic turno limitada mediante arrastre de 0,35x del turno anterior.
- Normalizacion de erratas y abreviaturas de chat mediante 3-gramas de caracteres.
- Recuperacion de turnos relevantes por similitud BM25 (top-32) como base de la respuesta.
- Votacion token a token en ordenes 0 a 8 con emision de fin de turno.
- Ejecucion 100% offline, sin GPU, sin PyTorch y sin operaciones matriciales.
- Inferencia en navegador (sitio interactivo con "rayos X" del conteo en vivo) y en microcontrolador ESP32.
- Paridad numerica verificada entre cuatro implementaciones independientes.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Chat de acompanamiento en navegador sin conexion: el sitio interactivo y las cuatro replicas HTTPS permiten conversar en ingles sin servidor ni GPU, con el conteo visible en tiempo real para auditar cada token generado.
- Asistente embebido en ESP32: la variante `SGC4-ESP32` (2,22 MiB) cabe en la flash de 4 MiB de un modulo estandar y opera con 328 KiB de DRAM con Wi-Fi activo, lo que permite un chatbot local en dispositivos de bajo coste sin conexion a la nube.
- Prototipado de interfaces conversacionales deterministas: al ser un sistema de conteo con paridad bit a bit entre Python, C11, Rattle y JavaScript, sirve para validar flujos de UI y pruebas de regresion reproducibles sin variabilidad estocastica.
- Demostracion educativa de modelos de lenguaje sin pesos neuronales: util para explicar n-gramas, PPMI, BM25 y decodificacion por votacion en cursos de procesado de lenguaje.
- Pruebas de verificabilidad de artefactos: los pesos y el tokenizador se distribuyen con SHA-256 verificado, adecuado para entornos donde se exige trazabilidad del binario desplegado.
- Evaluacion comparativa de lineas base no neuronales: el protocolo held-out sobre `everyday-conversations-llama3.1-2k` (119 conversaciones, 17.122 tokens) sirve como referencia reproducible de bpb, perplejidad y precision top-1 para sistemas de conteo puro.

## Benchmarks y rendimiento

Evaluacion ablativa held-out sobre 119 conversaciones cotidianas disjuntas por SHA-256 (17.122 tokens de evaluacion), con hiperparametros calibrados en un split de validacion disjunto:

| Configuracion de conteo puro (0 matmuls) | Tamano binario | bpb held-out | Perplejidad de tokens | Precision top-1 |
|---|---:|---:|---:|---:|
| 1. Solo conteos unigrama | No disponible | 2,8372 | 826,29 | 4,02% |
| 2. Solo sufijos globales (estilo v3) | No disponible | 1,8300 | 76,13 | 34,01% |
| 3. Sufijos globales + PPMI entre turnos | No disponible | 1,7986 | 70,69 | 35,10% |
| 4. Global + conteos condicionales BM25 | No disponible | 1,7300 | 60,08 | 36,64% |
| 5. `SGC4-ESP32` completo (4.500 turnos) | 2,22 MiB (2.323.728 B) | 1,8146 | 73,40 | 34,25% |
| 6. `SGC4-Web` completo (30.128 turnos) | 10,19 MiB (10.689.542 B) | 1,7081 | 57,04 | 37,41% |

Rendimiento de inferencia y paridad:

| Metrica | `SGC4-Web` | `SGC4-ESP32` |
|---|---:|---:|
| Tiempo por paso en Rattle nativo `-O3` | 0,75 ms (1.333 tok/s) | 0,60 ms (1.667 tok/s) |
| Tiempo por paso en C11 `gcc -O3` | 1,02 ms | No disponible |
| Diferencia maxima absoluta entre implementaciones | 5,52e-8 | 7,68e-8 |
| Coincidencia argmax | 5/5 | 5/5 |
| Coincidencia BM25 top-3 | 5/5 | 5/5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar en la informacion disponible. Las pruebas formales en Rattle devuelven `rc=0` en `theorem`, `typing` y `verdict` nativo sin `--unproved`, y rechazan 3/3 mutantes negativos de solidez.

## Requisitos de hardware

- VRAM: 0 bytes; el modelo no usa GPU ni aceleradores tensor.
- CPU: cualquier arquitectura con soporte para ejecucion nativa C11 o Rattle; el sitio web funciona integramente en el navegador del cliente.
- Microcontrolador: ESP32 con 4 MiB de flash (uso de 2,22 MiB, margen de 902.627 B) y 328 KiB de DRAM con Wi-Fi activo (margen de 55.728 B).
- Memoria de trabajo: estado O(1) sin KV-cache; el mayor requisito es cargar el checkpoint (`SGC4-Web` de 10,19 MiB o `SGC4-ESP32` de 2,22 MiB) y el tokenizador de 45,3 KiB.
- Despliegue: CLI en Python con solo Python y NumPy (`src/counts_chat_cli.py`), motor C11, motor Rattle nativo, motor JavaScript en navegador y replicas HTTPS publicas.
- Throughput: 1.333 tok/s en Rattle `-O3` para `SGC4-Web` a 0,75 ms/paso; 1.667 tok/s para `SGC4-ESP32` a 0,60 ms/paso; 1,02 ms/paso en C11 `-O3` para `SGC4-Web`.
- No requiere vLLM, llama.cpp, Ollama ni TGI, al no haber pesos neuronales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de lenguaje | Licencia | Despliegue |
|---|---|---|---|---|---|
| ScAGI Counts-Chat (SGC4) | 0 parametros neuronales; binario de 2,22 o 10,19 MiB | Estado O(1), memoria de 1 turno con arrastre de 0,35x | Perplejidad 57,04 y top-1 37,41% en el test propio | MIT | ESP32, navegador, C11, Rattle, CLI Python |
| Modelos neuronales conversacionales de ~0,5B a 3B | Cientos de millones a miles de millones | 2k a 32k tokens | Muy superior cualitativamente | Variable (MIT, Apache-2.0, otras) | GPU o CPU con llama.cpp, vLLM u Ollama |
| Chatbot basado en n-gramas clasico | 0 | Depende de la implementacion | Normalmente inferior al conteo por sufijos exactos (perplejidad 76,13) | Variable | CPU y microcontroladores |

Los modelos comparables neuronales no se detallan con cifras concretas porque la informacion proporcionada no incluye datos de otros sistemas.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); no hay soporte multilingue.
- La generacion procede de conteos sobre conversaciones de entrenamiento, por lo que no generaliza a mensajes fuera de dominio y puede producir repeticiones, respuestas incoherentes o copias literales de turnos.
- No dispone de razonamiento, tool calling, agentes, calculo simbólico, vision ni audio; no es un sustituto de un LLM para tareas complejas.
- La memoria multic turno es muy corta (arrastre de 0,35x del turno anterior) y puede sufrir deriva tematica en conversaciones largas.
- La precision top-1 es de 37,41% en `SGC4-Web`, lo que implica una alta probabilidad de alucinacion o de respuestas fuera de tema.
- La calidad depende de la disponibilidad de fragmentos de entrenamiento con sufijos o turnos similares; la jerga y erratas se mitigan con 3-gramas de caracteres, pero no se eliminan.
- La licencia MIT cubre codigo, motores y pruebas, pero los datos de entrenamiento tienen licencias propias (Apache-2.0, CC-BY-SA-3.0, CC-BY-4.0); conviene revisar si el uso comercial se beneficia de contenido CC-BY-SA.
- No se han publicado evaluaciones independientes ni resultados en benchmarks estandar; las cifras proceden de la propia evaluacion del autor.
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta, por lo que no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/agi-counts-chat
- Sitio interactivo (primario): https://zqx.lat/scagi-counts-chat/
- Replica SG1: https://sg1.opentransformers.dynv6.net/scagi-counts-chat/
- Replica SG2: https://sg2.opentransformers.dynv6.net/scagi-counts-chat/
- Replica apex: https://opentransformers.dynv6.net/scagi-counts-chat/
- Release GitHub `v1.0-counts-chat`: https://github.com/Marxist-Leninist/agi-counts-chat/releases/tag/v1.0-counts-chat
- Dataset de evaluacion: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
