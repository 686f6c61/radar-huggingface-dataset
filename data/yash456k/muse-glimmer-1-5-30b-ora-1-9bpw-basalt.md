# yash456k/Muse-Glimmer-1.5-30B-Ora-1.9bpw-Basalt

## Resumen
Muse-Glimmer-1.5-30B-Ora-1.9bpw-Basalt es un paquete de cuantización de un modelo de lenguaje de 30.000 millones de parámetros (según el identificador del repositorio y del modelo base), empaquetado en un único fichero `.basalt` de 9,200 GiB para el motor de inferencia Basalt-Ada v1.0.0. Lo publica el usuario yash456k a partir del checkpoint cuantizado de Ora Computing `oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR` (formato EXL3, 1,9 bits por peso en promedio) e incluye un modelo asistente DFlash-2 de 5 capas embebido para decodificación especulativa.

El objetivo central es permitir inferencia de un modelo de 30B en una GPU de consumo con 8 GB de VRAM (RTX 4060 Laptop, 8 GB, 90 W) mediante pesos EXL3 de 1,5 a 4,0 bpw, tabla de embeddings mapeada en memoria desde disco en BF16 y decodificación especulativa con el asistente de 5 capas. El autor reporta 112,96 tok/s de decodificación ponderada en Python nuevo y 44,78 tok/s en conversación a 4K de contexto en ese hardware.

Es relevante ahora porque combina dos palancas habitualmente separadas —cuantización extrema por debajo de 2 bpw y un motor con decodificación especulativa que acepta en torno al 96,5 % de borradores en trabajos estructurados— y porque se distribuye como un solo artefacto verificado con el SHA-256 indicado en la model card. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (deducible del modelo base); el paquete incluye un asistente DFlash-2 de 5 capas para decodificación especulativa |
| Parámetros totales | 30B (según identificador del modelo base); número de tensores en el paquete: 712 |
| Parámetros activos | no disponible |
| Longitud de contexto | Hasta 16.384 tokens configurable (`--max-context 16384`); valores probados: 4K, 5K y 16K |
| Tipos de cuantización | EXL3: `lm_head` a 2 bits, decodificador mixto entre 1,5 y 4,0 bpw, `embed_tokens` en anillo EXL3 de 4 bits decodificado a BF16; KV en int8; ruta opcional de prompt int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Un único fichero `Muse-Ora-1.9-Compact.basalt` (9.878.766.679 bytes, 9,200 GiB); modelo base en formato EXL3 (`exllamav3/`) |

Datos adicionales del paquete: tamaño del repositorio 9,9 GB, 712 tensores y 7 sumas de comprobación de sección verificadas con `tools/convert/convert.py --verify`, SHA-256 `e711b03db34eef96cd878e15e55aab11198a3b5e22d7fdc76f07c64c0cc5d352`, asistente DFlash-2 EXL3 de 5 capas con 439 MiB de pesos en GPU.

## Arquitectura y entrenamiento
El artefacto es una cuantización derivada: parte del target EXL3 de Ora Computing (`oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR`) y lo reempaqueta junto con un asistente de 5 capas en EXL3, empaquetado como drafter DFlash-2, dentro de un único fichero Basalt. El decodificador usa una mezcla de precisiones que va de 1,5 a 4,0 bpw, la cabeza de salida `lm_head` se cuantiza a 2 bits y la tabla `embed_tokens` se almacena en un anillo EXL3 de 4 bits que se decodifica a BF16; el motor mapea en memoria la tabla de embeddings en BF16 y lee solo las filas necesarias, lo que permite que el paquete supere la VRAM disponible sin volcar pesos a PCIe (0 MiB de spill reportados a 4K, 5K y 16K con KV en int8).

La innovación técnica destacable es la combinación de cuantización extrema con decodificación especulativa: el asistente de 5 capas propone tokens y el target los verifica, con una tasa de aceptación de borradores del 96,5 % y 32,8 tokens por pasada en cargas estructuradas JSONL a 16K. El autor indica que la carga EXL3 en `load_plan.cpp` impone una única sesión de texto activa (`--max-running 1`). No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO. Ora Computing reporta una retención media de precisión del 97,3 % respecto a BF16 en 10 benchmarks de razonamiento, código y agentes para su checkpoint target.

## Capacidades
- Generación de texto y conversación multi-turno con contexto configurable de hasta 16.384 tokens.
- Generación de código: la model card reporta EvalPlus HumanEval base 162/164 (98,8 %) y HumanEval+ strict 153/164 (93,3 %) con Basalt-Ada.
- Salida estructurada: JSONL y formatos afines, con 203,3 tok/s y 96,5 % de aceptación de borradores a 16K en el caso JSONL estructurado.
- Decodificación especulativa con asistente embebido DFlash-2 de 5 capas (activada por defecto con `--spec 16`, desactivable con `--spec 0`).
- Decodificación determinista: soporte de decodificación voraz exacta con `temperature: 0`.
- Servidor compatible con la ruta `/v1/chat/completions` en `http://127.0.0.1:8874`.
- Caché de prompt (`--prompt-cache`, valor 0 en la configuración de referencia).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: el autor menciona benchmarks de agentes de Ora Computing, pero no se detallan capacidades concretas.

## Casos de uso
- Despliegue local en portátiles con GPU de 8 GB: el paquete está dimensionado para una RTX 4060 Laptop de 8 GB a 90 W con 4K de contexto y KV int8, con 804 MiB de pico de RAM del proceso WSL; encaja en entornos de desarrollo sin GPU de centro de datos.
- Generación de código asistida en el escritorio: con 112,96 tok/s ponderados en Python nuevo y EvalPlus HumanEval base de 162/164, es adecuado para autocompletado y generación de funciones en un IDE local sin conexión a servicios externos.
- Producción de datos estructurados a granel: la ruta JSONL a 16K alcanza 203,3 tok/s con 32,8 tokens por pasada y 96,5 % de aceptación, útil para extracción de campos, anotación y generación de registros con esquema fijo.
- Chat de uso personal o interno con contexto largo: a 16K sostiene 51,1 tok/s en conversación y 35,8 tok/s en prosa, suficiente para asistentes de documentación o resúmenes de textos extensos en una sola sesión.
- Integración en pipelines de CI/CD con requisitos de reproducibilidad: el modo voraz exacto (`temperature=0`) y la verificación por SHA-256 del artefacto permiten resultados deterministas y auditables en pruebas de regresión.
- Servicio HTTP local para prototipos: el servidor expone `/v1/chat/completions` en `127.0.0.1:8874`, lo que facilita conectar clientes existentes compatibles con la API de chat sin infraestructura adicional.
- Evaluación comparativa de motores de inferencia: el paquete sirve como banco de pruebas reproducible para comparar Basalt-Ada frente a ExLlamaV3 1.7.6 con los mismos pesos target, mismo KV Q8 y misma decodificación voraz.

## Benchmarks y rendimiento

Testbed declarado: HP OMEN 16, 16 GB de RAM, Windows 11 + WSL2 Ubuntu, NVIDIA RTX 4060 Laptop GPU de 8 GB (AD107, `sm_89`, ~247 GB/s de GDDR6, 90 W). Configuración: decodificación voraz exacta, `--kv int8 --spec 16 --vram-reserve-mib 64 --max-running 1` salvo indicación. Suites de 4K con 12 prompts × 2 pasadas = 24 ejecuciones.

| Métrica | v1.0.0 · Ora 1.9 | v0.10.0 · Muse-1.93 (SC-QAD) | Cambio |
|---|---:|---:|---:|
| Python nuevo, decodificación ponderada (4K) | 112,96 tok/s | 98,94 tok/s | +14,2 % |
| Chat plano, decodificación ponderada (4K) | 44,78 tok/s | 39,31 tok/s | +13,9 % |
| EvalPlus · HumanEval base | 162/164 (98,8 %) | 159/164 | — |
| EvalPlus · HumanEval+ strict | 153/164 (93,3 %) | 151/164 | — |
| Pico de RAM del proceso WSL (`VmHWM`) | 804 MiB | 1.460 MiB | -45 % |

Decodificación a 4K por pasada (v1.0.0):

| Carga (tok/s) | Ponderado | Pasada 1 | Pasada 2 | Media | Mediana | Pico |
|---|---:|---:|---:|---:|---:|---:|
| Python nuevo retenido | 112,96 | 117,47 | 108,79 | 114,4 | 111,8 | 168,5 |
| Chat plano | 44,78 | 46,00 | 43,62 | 45,6 | 43,9 | 61,9 |

19 de 24 ejecuciones de Python alcanzaron al menos 100 tok/s; las dos pasadas de 24 tareas se completaron con 0 pausas por enfriamiento térmico.

Contexto de 16K y memoria (`--ctx 16384 --kv int8 --spec 16`):

| Carga | Decodificación | Aceptación de borradores | Tokens por pasada |
|---|---:|---:|---:|
| JSONL estructurado | 203,3 tok/s | 96,5 % | 32,8 |
| Conversación | 51,1 tok/s | no disponible | no disponible |
| Prosa | 35,8 tok/s | no disponible | no disponible |

Spill de pesos por PCIe: 0 MiB a 4K, 5K y 16K con `--kv int8`; a 16K el motor reportó 6,47 GiB de pesos en dispositivo y 0 B de spill. La ejecución EvalPlus de v1.0.0 usó `--ctx 5120 --kv int8 --prompt-int8`; el autor advierte de que la ruta int8 de prompt puede alterar las salidas. Ora Computing reporta 97,3 % de retención media de precisión frente a BF16 en 10 benchmarks de razonamiento, código y agentes. La sección de comparación en vivo contra ExLlamaV3 1.7.6 aparece truncada en la información disponible, por lo que no se incluyen sus cifras.

## Requisitos de hardware
- VRAM: 8 GB de GPU son suficientes según las pruebas del autor; a 16K con KV int8 el motor reporta 6,47 GiB de pesos en dispositivo y 0 B de spill. El paquete completo ocupa 9,200 GiB en disco y puede exceder la VRAM porque la tabla de embeddings BF16 se mapea en memoria.
- GPU probada: NVIDIA RTX 4060 Laptop, 8 GB, AD107 `sm_89`, ~247 GB/s, 90 W. La compilación de referencia usa `-DCMAKE_CUDA_ARCHITECTURES=89`.
- GPU de centro de datos (A100, H100) u otras consumer: no disponibles en la información proporcionada.
- RAM del sistema: 16 GB en el testbed; pico de RAM del proceso WSL de 804 MiB con v1.0.0 (frente a 1.460 MiB en v0.10.0).
- Opciones de despliegue: motor Basalt-Ada v1.0.0 (rama `muse-exl3-ada`, compilación con CMake y Ninja, `BASALT_MODELS=museglimmer`), servidor local con `bin/basalt serve`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible. El autor menciona una comparación con ExLlamaV3 1.7.6 sobre los mismos pesos.
- Latencia y throughput: 112,96 tok/s ponderados en Python nuevo (4K), 44,78 tok/s en chat plano (4K), 203,3 tok/s en JSONL estructurado (16K), 51,1 tok/s en conversación (16K) y 35,8 tok/s en prosa (16K).
- Sistema operativo: Linux o WSL2 Ubuntu; se recomienda ubicar el paquete en el sistema de ficheros de Linux en WSL2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Ora-1.9bpw-Basalt (este paquete) | 30B | hasta 16K | 112,96 tok/s Python 4K; HumanEval base 162/164 | Apache 2.0 | Hugging Face (yash456k), 1 fichero de 9,200 GiB |
| Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR (target base) | 30B | no disponible | 97,3 % de retención media frente a BF16 según Ora Computing | Apache 2.0 | Hugging Face (oracomputing), carpeta `exllamav3/` |
| Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB (asistente) | 5 capas | no disponible | borradores para decodificación especulativa, 439 MiB en GPU | no disponible | Hugging Face (yash456k) |
| Muse-1.93 (SC-QAD) en Basalt-Ada v0.10.0 (referencia de la propia comparativa) | no disponible | 4K en la prueba | 98,94 tok/s Python; 39,31 tok/s chat | no disponible | no disponible |

Alternativas de la misma categoría (otros modelos de ~30B cuantizados) no se detallan en la información disponible.

## Limitaciones y advertencias
- Una sola sesión de texto activa: el cargador EXL3 en `load_plan.cpp` impone `--max-running 1`, lo que limita el despliegue a un único flujo concurrente.
- Compromiso de precisión: el decodificador va de 1,5 a 4,0 bpw, el `lm_head` a 2 bits y la retención reportada por Ora Computing es del 97,3 % de media frente a BF16; degradaciones en tareas no cubiertas por esa media son esperables.
- La ruta `--prompt-int8` puede cambiar las salidas; las comprobaciones de paridad declaradas aplican solo a las ejecuciones voraces probadas.
- El paquete supera la VRAM disponible y depende del mapeo en memoria de la tabla de embeddings BF16; el almacenamiento y su latencia pasan a ser críticos para el rendimiento.
- Requiere compilar un motor propio (Basalt-Ada v1.0.0) con CUDA; no hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI.
- La comparación en vivo contra ExLlamaV3 1.7.6 está truncada en la documentación disponible, de modo que no se pueden verificar las cifras de ese frente.
- No se detallan sesgos conocidos, idiomas soportados, datos de entrenamiento ni riesgos de alucinación; como en cualquier modelo de lenguaje cuantizado, existe riesgo de alucinación sin cuantificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; el artefacto no ha sido validado por terceros en la información disponible.
- Licencia Apache 2.0 declarada tanto para el target de Ora Computing como para el paquete; no consta la licencia del asistente DFlash-2 en la información proporcionada.
- La ejecución de EvalPlus usó 5.120 tokens de contexto y prompt int8, no la configuración de 16K; los resultados de HumanEval no equivalen a la configuración máxima de contexto.
- El asistente puede desactivarse con `--spec 0`; sin él se pierde el aumento de velocidad, que depende notablemente del tipo de carga (203,3 tok/s en JSONL frente a 35,8 tok/s en prosa).

## Enlaces
- Repositorio Hugging Face del paquete: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-Ora-1.9bpw-Basalt
- Modelo base (target EXL3 de Ora Computing): https://huggingface.co/oracomputing/Muse-Glimmer-1.5-30B-Ora-1.9bpw-OR
- Asistente DFlash-2 embebido: https://huggingface.co/yash456k/Muse-Glimmer-1.5-30B-assistant-exl3-Win8GB-439MiB
- Repositorio del motor Basalt-Ada: https://github.com/Yash456k/Basalt-Ada
- Rama `muse-exl3-ada`: https://github.com/Yash456k/Basalt-Ada/tree/muse-exl3-ada
- Release v1.0.0: https://github.com/Yash456k/Basalt-Ada/releases/tag/v1.0.0
- Prerrequisitos de compilación: https://github.com/Yash456k/Basalt-Ada/blob/v1.0.0/docs/building.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Recurso incluido en la model card: `muse-8gb-v1-benchmark-card.png` (en el propio repositorio Hugging Face)
