# ScAGI/scagi-esp32

## Resumen

ScAGI ESP32-Pro es una familia de checkpoints de lenguaje de muy bajo tamaño orientados a ejecución completamente offline en placas ESP32 de gama corriente (4 MiB de flash, 328 KiB de DRAM real, sin PSRAM), en concreto la placa ESP32-2432S028R conocida como CYD. El autor, ScAGI, distribuye variantes que van desde 265 KiB hasta 2,95 MiB en disco y desde 260K hasta 7,4M de parámetros, todas con el tokenizador OpenAI `r50k_base` recortado a un vocabulario de 4096 tokens (45,3 KiB).

La versión más reciente (v6, `ScAGI-PocketQA-2.1M`) incorpora un checkpoint Q3_0 de 884,5 KiB con 2.124.032 parámetros, pensado para preguntas y respuestas con contexto (grounded Q&A), abstención cuando no hay evidencia y conversación básica. El modelo se acompaña de pesos `.safetensors` en FP32 y dequantizados, una batería de pruebas formales con la herramienta Rattle (teoremas de tipado y mutantes negativos) y un emulador de hardware ESP32 que verifica paridad bit a bit entre PyTorch, C11, JavaScript y el emulador.

Es relevante ahora porque demuestra una vía viable para LLMs en microcontroladores sin PSRAM: cuantización agresiva Q3_0/Q4_0, arquitecturas de atención acotada o de memoria constante O(1), y un flujo de verificación formal que no depende de GPU. Todos los datos de rendimiento deben interpretarse con cautela: son tamaños diminutos, el idioma es solo inglés y las velocidades de inferencia son simuladas, no medidas sobre hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo transformer con variantes propias (SGM3/SGM1 con memoria acotada, SGD1 de memoria O(1) y sin atención denominada Dyadic, y SGC1 basada en tablas de conteo FNV-1a-64 sin matmuls) |
| Parametros totales | 2.124.032 en el checkpoint PocketQA-2.1M; hasta 7,4M en ScAGI-TS-7.4M v3; 473K en Turbo-O1 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | ctx=64 con Wi-Fi activado (87.296 B de DRAM); ctx=128 con Wi-Fi desactivado (153.088 B de DRAM) en el emulador |
| Tipos de cuantizacion | Q3_0-g64 y Q4_0-g32; existen pesos FP32 y dequantizados en safetensors |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.bin` propietario (SGM3, SGD1, SGC1) y `.safetensors` (FP32 y dequantizado) |

## Arquitectura y entrenamiento

La familia emplea arquitecturas mínimas diseñadas para caber en la SRAM de un ESP32. El checkpoint de 7,4M usa `SGM3` con 8 capas, dimensión 128, 16 cabezas, FF=512 y memoria 128, cuantizado a Q3_0 con grupos de 64. Las variantes `SGD1` (Turbo-O1 y Dyadic) eliminan la atención clásica para ofrecer memoria constante O(1) de 3 a 9 KiB de KV, y `SGC1` (Counts) sustituye las multiplicaciones de matrices por tablas de conteo con hash FNV-1a-64. El tokenizador es OpenAI `r50k_base` (tiktoken) recortado a V=4096, verificado byte a byte contra la implementación oficial.

El entrenamiento de PocketQA-2.1M cuenta con 204.719 registros curados y 32.000 ítems de inducción de copia exacta de spans a nivel de BPE, procedentes de conjuntos públicos con separación documental: `rajpurkar/squad_v2`, `google/boolq`, `databricks/databricks-dolly-15k` y `HuggingFaceTB/everyday-conversations-llama3.1-2k`. La model card de la versión anterior también citaba `roneneldan/TinyStories`. No se detalla en la información disponible el uso de RLHF, DPO ni el número exacto de tokens de entrenamiento. Como innovación técnica destacan la cuantización de precisión muy baja, la memoria O(1) en variantes sin atención y un pipeline de verificación formal con Rattle (prueba de tipos y mutantes negativos) junto a un emulador de la placa CYD.

## Capacidades

- Generación de texto en inglés a escala de microcontrolador, con calidad limitada por los 2,1M de parámetros.
- Respuesta a preguntas con contexto y abstención ante preguntas sin respuesta: 47,5% de abstención en SQuAD v2 no respondible y 92% de rechazo en trampas factuales sin fundamento.
- Conversación cotidiana básica: 1,6121 bits por byte y perplejidad 45,84 en un conjunto de chat everyday.
- Clasificación binaria de tipo BoolQ (52,0% en Q3_0, 59,5% en FP32 frente al modelo val de 64,2%).
- Ejecución offline sin red y con Wi-Fi opcional; el modelo cabe junto a la pila Wi-Fi y la pantalla TFT dentro de la DRAM disponible.
- Variante AgentCLI-2.1M (v5) orientada a tareas de agente de línea de comandos sobre dispositivo, aunque sin detalles funcionales adicionales disponibles.
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni soporte explícito de tool calling o function calling.

## Casos de uso

- Asistente de preguntas y respuestas con base documental acotada en un dispositivo de campo: el modelo puede cargar el contexto de una consulta y responder o abstenerse según haya evidencia, gracias a su modo de abstención entrenado (47,5% en SQuAD v2 no respondible).
- Kiosco o placa educativa con pantalla TFT: el checkpoint de 884,5 KiB cabe junto a la interfaz gráfica en la DRAM del ESP32-2432S028R, permitiendo un chatbot offline sin conexión ni servidores.
- Selección binaria de tipo sí/no en flujos de sensor en el borde: el modelo emplea tabla de conteo o memoria O(1) para clasificaciones rápidas como activación de actuadores o alarmas sencillas.
- Prototipado de agentes locales mínimos con la variante AgentCLI, para explorar cadenas de comandos sin depender de la nube en entornos sin conectividad.
- Investigación y docencia sobre cuantización, memoria constante en atención y verificación formal de modelos en microcontroladores; las pruebas Rattle y la paridad bit a bit entre implementaciones son material reutilizable.
- Firmware con asistente de chat para operadores en plantas aisladas o sin red: la variante TS-7.4M con 8 capas responde en inglés para consultas ligeras y relatos, dentro de los 328 KiB de DRAM.

## Benchmarks y rendimiento

| Prueba | ScAGI PocketQA-2.1M Q3_0 | Baseline Dot 260K | Baseline TS-7.4M |
|---|---|---|---|
| SQuAD v2 answerable (n=200) EM | 13,0% | 0,0% | 0,0% |
| SQuAD v2 answerable (n=200) F1 | 17,38% | 1,02% | 0,67% |
| SQuAD v2 unanswerable (n=200) abstención | 47,5% | 0,0% (F1 armónico) | 0,0% (F1 armónico) |
| Dolly-15k (n=100) F1 | 14,86% | 3,28% | 2,55% |
| Trampas factuales sin fundamento (n=100) rechazo | 92,0% | 0,0% | 0,0% |
| BoolQ (n=200) | 52,0% Q3_0 / 59,5% FP32 / 64,2% val | no disponible | no disponible |
| Everyday Chat (n=100) | 1,6121 bpb / 45,84 ppl / 39,46% top-1 | no disponible | no disponible |

En las variantes anteriores, la model card recoge resultados de perplejidad sobre TinyStories y chat real: TS-7.4M v3 alcanza 0,7507 bpb (59,6% top-1) en TinyStories y 1,0345 bpb (57,8%) en chat no visto; Turbo-O1-473K obtiene 1,0916 bpb y 1,3858 bpb respectivamente; Dyadic-2.4M v3 logra 0,8903 y 1,1020 bpb sin atención; Counts v3 registra 2,0056 y 1,8558 bpb.

Paridad verificada: 5 de 5 coincidencias exactas de argmax entre PyTorch Q3_0, el emulador Rattle de hardware, C11 y JavaScript, con error máximo absoluto de 5,7e-6. Velocidad emulada: 13,52 tok/s a un núcleo y 18,87 tok/s a dos núcleos (unos 61,7 caracteres por segundo). No se ha flasheado hardware físico; las cifras son simuladas.

## Requisitos de hardware

- DRAM con Wi-Fi y TFT activados en ctx=64: 87.296 B, con 46,75 KiB libres.
- DRAM sin Wi-Fi en ctx=128: 153.088 B, con 58,50 KiB libres.
- El checkpoint PocketQA-2.1M ocupa 905.750 B (884,52 KiB) de flash, encajando en una placa de 4 MiB.
- GPU no requerida para inferencia; las pruebas se ejecutan en PC con PyTorch, C11, JavaScript en navegador o el emulador Rattle.
- Opciones de despliegue documentadas: firmware C/C++ en ESP32, emulador Rattle de la placa CYD, y laboratorio web offline de cuatro espejos HTTPS. No se citan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento emulado: 13,52 tok/s a un núcleo y 18,87 tok/s a dos núcleos, unos 61,7 caracteres por segundo; sin mediciones sobre placa real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultados clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScAGI-PocketQA-2.1M (Q3_0) | 2,12M | 64–128 | SQuAD v2 F1 17,38%; abstención 47,5% | MIT | Hugging Face y GitHub |
| ScAGI-TS-7.4M v3 | 7,4M | 32–64 | TinyStories 0,7507 bpb | MIT | Hugging Face y GitHub |
| ScAGI-Turbo-O1-473K | 473K | O(1), 3 KiB | TinyStories 1,0916 bpb | MIT | Hugging Face y GitHub |
| Baseline Dot 260K | 260K | no disponible | SQuAD v2 F1 1,02% | no disponible | citado en la model card |
| Baseline TS-7.4M | 7,4M | no disponible | SQuAD v2 F1 0,67% | no disponible | citado en la model card |

Frente a alternativas de tamaño comparable ejecutables en microcontrolador, la familia ScAGI se distingue por ofrecer abstención entrenada y verificación formal, cualidades ausentes en los baselines citados, a costa de rendimientos absolutos bajos.

## Limitaciones y advertencias

- Solo inglés; no se documenta soporte multilingüe.
- Los parámetros (hasta 7,4M) implican calidad de generación muy limitada, con perplejidades altas y riesgo elevado de alucinación fuera de los dominios entrenados.
- El contexto máximo es de 64 o 128 tokens según el modo Wi-Fi, insuficiente para conversaciones largas o documentos extensos.
- La abstención es imperfecta: 47,5% en SQuAD v2 no respondible implica que más de la mitad de las preguntas sin respuesta podrían responderse de forma incorrecta.
- Los datos de velocidad son emulados; no se ha probado en hardware ESP32 real, por lo que rendimiento, estabilidad y consumo reales están sin verificar.
- La licencia MIT permite uso comercial, pero los conjuntos de entrenamiento (SQuAD v2, BoolQ, Dolly, Everyday Conversations) tienen sus propias condiciones que conviene revisar.
- La model card no detalla sesgos demográficos ni de dominio; al entrenarse sobre datasets públicos en inglés, es probable que refleje sus sesgos.
- El formato de pesos propietario `.bin` requiere firmware o emulador específicos; los safetensors existen solo para algunos checkpoints.
- El repositorio indica tamaño de 0,0 GB y descargas y likes a cero; el proyecto es reciente (creado el 25 de diciembre de 2026) y sin adopción verificable.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/scagi-esp32
- Repositorio de código, firmware y pruebas Rattle: https://github.com/Marxist-Leninist/scagi-esp32/tree/main/esp32-pro
- Release v6.0-esp32-pocket-qa: https://github.com/Marxist-Leninist/scagi-esp32/releases/tag/v6.0-esp32-pocket-qa
- Release v5.0-esp32-agent-cli: https://github.com/Marxist-Leninist/scagi-esp32/releases/tag/v5.0-esp32-agent-cli
- Release v5.0-esp32-pro: https://github.com/Marxist-Leninist/scagi-esp32/releases/tag/v5.0-esp32-pro
- Laboratorio web offline: https://opentransformers.dynv6.net/scagi-esp32/
- Espejo SG1: https://sg1.opentransformers.dynv6.net/scagi-esp32/
- Espejo SG2: https://sg2.opentransformers.dynv6.net/scagi-esp32/
- Espejo primario: https://zqx.lat/scagi-esp32/
