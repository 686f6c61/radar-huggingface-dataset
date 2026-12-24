# Renesas/Phi-3-mini-4k-GGUF

## Resumen

Renesas/Phi-3-mini-4k-GGUF es un repositorio de referencia publicado por Renesas Electronics que documenta la ejecución de microsoft/Phi-3-mini-4k-instruct sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante el SDK NPX_Toolkit (una distribución de llama.cpp con backend de NPU). El repositorio no contiene pesos propios: enlaza el GGUF FP16 publicado por Microsoft en el repositorio oficial microsoft/Phi-3-mini-4k-instruct-gguf, fijado a un commit concreto (a641133) y verificado por SHA-256, de modo que las mediciones sean reproducibles.

El interés de esta ficha no reside en un modelo nuevo, sino en la puesta a punto de un LLM de 3.800 millones de parámetros en hardware embebido de automoción e industrial. Renesas publica cifras de rendimiento medidas con llama-bench sobre una instancia NPX6 (12 núcleos a 1066 MHz, batch 1): 6,35 tok/s en decodificación en FP16 y 8,24 tok/s en W8A8, con una divergencia KL frente a CPU en F32 de 0,0002 (FP16) y 0,018 (W8A8). Es un caso de estudio útil para quien necesite desplegar inferencia local en un SoC con NPU en lugar de en GPU de servidor.

La licencia del modelo subyacente es MIT, lo que permite uso comercial sin restricciones significativas. La disponibilidad del SDK NPX_Toolkit está restringida al portal seguro de Renesas con login de myRenesas, lo que condiciona la reproducibilidad fuera de clientes de la compañía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Phi-3-mini-4k-instruct) |
| Parametros totales | 3.800 millones (3,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | FP16 (GGUF); W8A8 aplicada en carga por NPX_Toolkit (NPX_W8A8=1) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base de Microsoft soporta principalmente ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (FP16); el repositorio no aloja pesos, solo enlaza el fichero de Microsoft |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-3-mini-4k-instruct de Microsoft, un transformer decoder-only denso de 3.800 millones de parámetros con ventana de contexto de 4096 tokens, afinado para instrucciones. La model card de este repositorio no aporta detalles sobre el corpus de entrenamiento, el número de tokens vistos ni si se emplearon técnicas de alineamiento como RLHF o DPO; esa información corresponde a la documentación de Microsoft y no está reproducida aquí.

La innovación técnica relevante de este repositorio es de despliegue, no de arquitectura: NPX_Toolkit es una build de llama.cpp con backend para la NPU NPX6 del R-Car X5H. Soporta ejecución en FP16 y cuantización W8A8 aplicada en el momento de la carga del GGUF FP16, sin necesidad de un fichero cuantizado aparte. El SDK expone llama-cli, llama-server (con API compatible con OpenAI) y llama-bench, y requiere cargar el driver de la NPU en la placa. Las mediciones se han realizado con el flag -fa on (flash attention) y -t 4.

## Capacidades

- Generación de texto en inglés con instrucciones conversacionales (modelo instruct).
- Razonamiento de sentido común y matemáticas de nivel básico-intermedio, dentro de los límites de un modelo de 3,8B.
- Generación y explicación de código en lenguajes habituales.
- Soporte de chat multi-turno mediante plantilla de instrucciones de Phi-3.
- Ventana de contexto de 4096 tokens, suficiente para prompts cortos y documentos breves.
- Ejecución local en NPU embebida con API compatible con OpenAI a través de llama-server.
- No dispone de visión, audio, tool calling nativo documentado ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Asistente de cabina o HMI en vehículo: el modelo cabe en la NPU NPX6 del R-Car X5H y puede atender consultas de voz transcritas con prompts de menos de 4K tokens, sin depender de conectividad a la nube.
- Clasificación y resumen de tickets de mantenimiento en pasarela industrial: con 6-8 tok/s en decodificación, un resumen de 100 tokens se genera en torno a 12-16 segundos, aceptable para procesos asíncronos.
- Generación de documentación técnica en el borde: integrado mediante llama-server con API OpenAI, un sistema de gestión de flota puede pedir explicaciones de códigos de error en lenguaje natural.
- Prototipado de agentes locales en robótica: el modelo actúa como planificador de alto nivel que emite comandos estructurados a un controlador, aprovechando la latencia de prefill de 367 tok/s para prompts de 512 tokens.
- Filtrado y enrutado de consultas en dispositivos con recursos limitados: dado su tamaño reducido, puede decidir si una petición se resuelve localmente o se reenvía a un modelo mayor en la nube.
- Evaluación de precisión numérica en NPU: el repositorio sirve como banco de pruebas para medir divergencia KL de FP16 y W8A8 frente a CPU F32 antes de certificar un pipeline de inferencia en producción embebida.
- Educación y demos en placa: llama-cli con el GGUF FP16 permite demostrar inferencia de un LLM en un SoC de automoción sin GPU dedicada.

## Benchmarks y rendimiento

Rendimiento medido por Renesas en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con llama-bench (pp512 y tg64):

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 6,35 | 367 | 0,0002 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 8,24 | 365 | 0,018 | 96,2% |

Con 2048 tokens ya en caché:

| SDK | Precisión | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 2,62 | 229 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 2,91 | 227 |

La divergencia KL se midió con llama-perplexity --kl-divergence frente a CPU en F32 sobre 6 secuencias de 256 tokens. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos a 1066 MHz) y xOS v4.32; el driver de la NPU debe estar cargado.
- Memoria: los comandos de ejemplo reservan NPX_MEMORY_MB=18432 (18 GB) para el modelo y la caché KV con contexto de 4096.
- VRAM en GPU: no aplica al caso documentado; para ejecución en GPU convencional con llama.cpp, un modelo de 3,8B en FP16 ronda los 7,6 GB de pesos más caché KV, y en cuantizaciones de 4 bits cabe en GPUs consumer de 8 GB como la RTX 4060 o superiores.
- Despliegue: NPX_Toolkit (llama-cli, llama-server con API OpenAI, llama-bench) sobre la placa R-Car X5H; el GGUF FP16 también es utilizable con llama.cpp estándar en CPU o GPU.
- Throughput medido en NPX6: 6,35 tok/s (FP16) y 8,24 tok/s (W8A8) en decodificación con caché vacía; cae a 2,62 y 2,91 tok/s con 2048 tokens en caché.
- Prefill medido: 367 tok/s (FP16) y 365 tok/s (W8A8) para un prompt de 512 tokens; 229 y 227 tok/s con 2048 tokens en caché.
- El SDK npx-llm-b001-1.0-rc5.tgz se descarga desde el portal seguro Gen5 R-Car X5x SW AI de Renesas con login de myRenesas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Phi-3-mini-4k-instruct (Microsoft) | 3,8B | 4096 | MIT | Hugging Face, abierto | Modelo base de esta ficha; sin backend NPU específico |
| Phi-3-mini-128k-instruct (Microsoft) | 3,8B | 128K | MIT | Hugging Face, abierto | Misma arquitectura con contexto extendido; no validado en NPX6 en la información disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Hugging Face, abierto | Alternativa de tamaño similar con contexto mayor; sin mediciones en R-Car X5H |
| Llama-3.2-3B-Instruct | 3,2B | 128K | Llama 3.2 Community License | Hugging Face, abierto | Contexto mayor y licencia con restricciones de uso comercial |

La ventaja diferencial de este repositorio no es el modelo en sí, sino la validación de rendimiento y precisión numérica sobre la NPU NPX6 del R-Car X5H, dato que no está disponible para los modelos comparables.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende del fichero FP16 de microsoft/Phi-3-mini-4k-instruct-gguf en el commit a641133; si ese fichero cambia o se retira, la reproducibilidad se pierde.
- Contexto limitado a 4096 tokens, insuficiente para documentos largos o conversaciones extensas sin truncado.
- El modelo base está orientado principalmente al inglés; el rendimiento en castellano no está documentado en la información disponible.
- Riesgo de alucinación propio de un modelo de 3,8B, especialmente en preguntas factuales y matemáticas complejas.
- Las cifras de rendimiento corresponden a una instancia NPX6 con batch 1; no escalan linealmente con más núcleos ni con batching.
- La decodificación cae de 6,35 a 2,62 tok/s (FP16) cuando la caché contiene 2048 tokens, lo que limita la interactividad en conversaciones largas.
- La cuantización W8A8 reduce la fidelidad (divergencia KL 0,018 frente a 0,0002 en FP16 y 96,2% de coincidencia en el token top-1), aceptable para muchas tareas pero no para usos sensibles a la precisión.
- El SDK NPX_Toolkit está en versión 1.0-rc5 y su descarga requiere credenciales de myRenesas, lo que restringe el acceso fuera de la clientela de Renesas.
- La licencia MIT del modelo permite uso comercial, pero el SDK y el hardware tienen sus propias condiciones de licencia y suministro que deben revisarse por separado.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las métricas publicadas son exclusivamente de velocidad y divergencia numérica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Phi-3-mini-4k-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- GGUF FP16 de Microsoft (commit a641133): https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/blob/a64113399c2f6b8ad3e11c394733a2ddadaa7f33/Phi-3-mini-4k-instruct-fp16.gguf
- Portal seguro Gen5 R-Car X5x SW AI (requiere login): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Licencia MIT: https://opensource.org/license/mit
- Web de Renesas: https://www.renesas.com/en
