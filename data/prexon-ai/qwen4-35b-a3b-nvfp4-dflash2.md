# prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2

## Resumen

Qwen4-35B-A3B-NVFP4-DFlash2 es una cabeza de borrador (draft head) para decodificación especulativa, entrenada por los mineros de Prexon (subred 137 de Bittensor) para acelerar la inferencia del modelo Qwen4-35B-A3B-NVFP4 en SGLang. No es un modelo generativo independiente: funciona únicamente emparejado con ese modelo objetivo, que actúa como verificador de las propuestas del borrador.

El repositorio ocupa 7,1 GB y se distribuye en formato safetensors con licencia Apache 2.0. La versión publicada corresponde a v9 de la competición, ganada el 20 de diciembre de 2026 por el minero UID 106, y sustituye a la cabeza pública inicial de RadixArk (v0).

Su relevancia radica en el mecanismo de mejora continua: cada sesión de la competición evalúa las nuevas cabezas sobre 2.000 prompts extraídos al azar de conversaciones reales, documentos, código, matemáticas y tareas de agente, exigiendo una mejora superior al 1 % con un 95 % de confianza y sin degradar más de un 2 % ningún tipo de prompt. La v9 alcanza una longitud de aceptación media de 3,666 tokens por paso del modelo objetivo, frente a 3,193 de la v0, lo que supone una ganancia media del 15,9 % por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de borrador DFlash2 para decodificación especulativa (requiere el modelo objetivo Qwen4-35B-A3B-NVFP4) |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para la cabeza; la configuración de ejemplo de SGLang usa `--context-length 8192` |
| Tipos de cuantizacion | NVFP4 en el modelo base asociado; la cabeza se ejecuta con `--speculative-draft-kv-cache-dtype bf16` |
| Idiomas soportados | no disponible (el benchmark incluye prompts en varios idiomas, entre ellos FineWeb-2 no inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sglang) |

## Arquitectura y entrenamiento

La cabeza DFlash2 implementa decodificación especulativa por bloques: propone bloques de tokens candidatos que el modelo objetivo Qwen4-35B-A3B-NVFP4 verifica en paralelo mediante `--speculative-use-block-verification`, con un tamaño de bloque de 8 (`--speculative-dflash-block-size 8`). La longitud de aceptación —tokens generados por cada paso del modelo objetivo— es la métrica que determina la velocidad final: cuanto mayor es, más rápido se genera.

El entrenamiento sigue un esquema competitivo continuo en la subred 137 de Bittensor. Los mineros entrenan nuevas cabezas sobre conjuntos de datos públicos (WildChat-4.8M, Arena human preference, FineWeb, FineWeb-2, The Stack, FineMath, WebInstructSub, Infinity-Instruct, Orca AgentInstruct, AgentTrove y ToolMind) y cada nueva versión se compara contra la vigente sobre 2.000 prompts renovados en cada sesión. Para ganar debe superar a la actual en más de un 1 % con un 95 % de confianza y no ser más de un 2 % más lenta en ningún tipo de prompt. Los tres últimos ganadores comparten las recompensas. Las versiones anteriores (v1 a v6) siguen disponibles como etiquetas del repositorio.

## Capacidades

- Aceleración de la generación de texto del modelo objetivo Qwen4-35B-A3B-NVFP4 mediante decodificación especulativa en SGLang.
- Propuesta de bloques de tokens candidatos verificados en paralelo por el modelo objetivo.
- Mejora especialmente marcada en tareas de agente y uso de herramientas: +51,1 % en AgentTrove (sesiones de agente en terminal) y +85,8 % en ToolMind (conversaciones con tool calling).
- Mejoras moderadas en conversación real (+14,7 % en WildChat-4.8M), documentos web (+14,4 % en FineWeb, +16,8 % en FineWeb-2), código (+13,0 % en The Stack) y matemáticas (+10,2 % en FineMath, +7,1 % en WebInstructSub).
- No genera texto por sí sola: no tiene capacidades propias de razonamiento, visión, audio ni multilingüismo independientes del modelo objetivo.

## Casos de uso

- Servicio de chat de producción con SGLang: desplegar la cabeza junto a Qwen4-35B-A3B-NVFP4 con `--speculative-algorithm DFLASH` reduce el número de pasos del modelo objetivo por token generado, con una ganancia media del 15,9 % por prompt en el benchmark de Prexon.
- Agentes de terminal y automatización de tareas: en sesiones de agente (AgentTrove) la longitud de aceptación pasa de 3,622 a 5,467, un +51,1 %, lo que acelera bucles multi-paso donde el modelo encadena comandos y observaciones.
- Asistentes con tool calling: en conversaciones de llamada a herramientas (ToolMind) la aceptación sube de 3,230 a 5,909 (+85,8 %), útil en pipelines que intercalan razonamiento y llamadas a funciones.
- Atención al cliente multi-turno: los prompts de conversación real (WildChat, Arena) mejoran entre un 9,3 % y un 14,7 %, adecuado para reducir latencia percibida en despliegues con 24 peticiones concurrentes.
- Generación y revisión de código asistida: las peticiones sobre código fuente (The Stack) pasan de 3,456 a 3,913 de aceptación (+13,0 %), aplicable a entornos de autocompletado y refactorización.
- RAG sobre documentos web y multilingües: las peticiones sobre páginas web (FineWeb y FineWeb-2, esta última en idiomas distintos del inglés) mejoran un 14,4 % y un 16,8 % respectivamente.
- Evaluación comparativa de cabezas de borrador: el repositorio sirve como referencia para experimentar con configuraciones de decodificación especulativa (tamaño de bloque, dtype de KV cache del borrador) en SGLang.

## Benchmarks y rendimiento

Resultados de la competición Prexon (longitud de aceptación con decodificación greedy, 1.024 tokens de salida por prompt, 24 peticiones concurrentes, misma GPU para ambas cabezas):

| Dataset | Prompts | v0 | v9 | Ganancia media |
|---|---:|---:|---:|---:|
| WildChat-4.8M | 540 | 2,820 | 3,227 | +14,7 % |
| Arena human preference | 60 | 2,761 | 3,011 | +9,3 % |
| FineWeb | 160 | 3,277 | 3,744 | +14,4 % |
| FineWeb-2 | 100 | 2,858 | 3,332 | +16,8 % |
| The Stack | 160 | 3,456 | 3,913 | +13,0 % |
| FineMath | 80 | 3,701 | 4,103 | +10,2 % |
| WebInstructSub | 200 | 3,909 | 4,192 | +7,1 % |
| Infinity-Instruct 7M | 300 | 3,416 | 3,731 | +10,0 % |
| Infinity-Instruct Gen | 100 | 2,718 | 2,915 | +8,8 % |
| Orca AgentInstruct | 100 | 3,431 | 3,740 | +10,3 % |
| AgentTrove | 160 | 3,622 | 5,467 | +51,1 % |
| ToolMind | 40 | 3,230 | 5,909 | +85,8 % |
| **Total** | **2.000** | **3,193** | **3,666** | **+15,9 %** |

Evolución de versiones ganadoras:

| Version | Gano | Minero | Longitud de aceptacion | Ganancia media sobre v0 |
|---|---|---|---:|---:|
| v0 | – | Cabeza pública de RadixArk | 3,193 | línea base |
| v7 | 2026-12-18 | UID 59 | 3,553 | +12,4 % |
| v8 | 2026-12-19 | UID 102 | 3,609 | +14,3 % |
| v9 | 2026-12-20 | UID 106 | 3,666 | +15,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para la cabeza: no disponible; el repositorio ocupa 7,1 GB en safetensors, pero no se especifica la huella en memoria durante la inferencia.
- La inferencia requiere además cargar el modelo objetivo Qwen4-35B-A3B-NVFP4, de mayor tamaño; la VRAM total depende de ese modelo y de la cuantización NVFP4.
- GPU de referencia del autor: una RTX PRO 6000 Blackwell, con `lmsysorg/sglang:v1.0.1`.
- No se indica si cabe en GPU de consumo; el modelo objetivo de 35B en NVFP4 no se ha validado en tarjetas de gama doméstica en la documentación proporcionada.
- Despliegue: SGLang con `--speculative-algorithm DFLASH`, `--speculative-draft-model-path prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2`, `--speculative-dflash-block-size 8`, `--speculative-draft-kv-cache-dtype bf16` y `--speculative-use-block-verification`. La configuración de ejemplo usa `--max-running-requests 24`, `--mem-fraction-static 0.85`, `--chunked-prefill-size 8192`, `--dtype bfloat16`, `--kv-cache-dtype bf16`, `--mamba-ssm-dtype bfloat16`, `--qsa-indexer-dtype fp8_e4m3` y `--linear-attn`.
- Latencia y throughput: no se publican valores absolutos de tokens por segundo; el único dato de rendimiento es la longitud de aceptación (3,666 en v9 frente a 3,193 en v0).

## Comparativa con modelos similares

| Modelo | Tipo | Longitud de aceptacion | Ganancia sobre v0 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2 (v9) | Cabeza DFlash2 | 3,666 | +15,9 % | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 (v0) | Cabeza DFlash2 | 3,193 | línea base | no disponible | Hugging Face |
| Versiones v1–v6 de Prexon | Cabezas DFlash2 | no disponible | no disponible | Apache 2.0 | Etiquetas del repositorio |

No se dispone de información sobre otras cabezas de borrador o alternativas de decodificación especulativa comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: solo funciona junto a Qwen4-35B-A3B-NVFP4 y con el algoritmo DFLASH de SGLang; no puede usarse con otros motores ni modelos.
- Sesgos: no se documentan sesgos específicos de la cabeza; los hereda del modelo objetivo y de los conjuntos de datos de entrenamiento.
- Riesgo de alucinación: la cabeza no altera la distribución final del modelo objetivo, ya que sus propuestas se verifican, pero no se han publicado evaluaciones de calidad de salida.
- Sesgo de benchmark: los mineros entrenan sobre los mismos conjuntos públicos que forman el benchmark, por lo que las ganancias serán menores en prompts distintos, como tests estándar de matemáticas y código donde la v0 ya es fuerte.
- Idiomas: no se declaran idiomas soportados; el benchmark incluye prompts no ingleses (FineWeb-2), pero no hay garantía de cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo Qwen4-35B-A3B-NVFP4 tiene su propia licencia que debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el recuento de parámetros no está verificado.
- La configuración de ejemplo fija `--context-length 8192`; no se documenta el comportamiento con ventanas más largas.

## Enlaces

- Hugging Face: https://huggingface.co/prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Cabeza pública v0 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- SGLang: https://github.com/sgl-project/sglang
- Prexon: https://prexonai.com
- Panel de la competición: https://dashboard.prexonai.com
- Repositorio de la subred: https://github.com/prexon-ai/prexon-subnet
- Datasets del benchmark: WildChat-4.8M (https://huggingface.co/datasets/allenai/WildChat-4.8M), Arena human preference (https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k), FineWeb (https://huggingface.co/datasets/HuggingFaceFW/fineweb), FineWeb-2 (https://huggingface.co/datasets/HuggingFaceFW/fineweb-2), The Stack (https://huggingface.co/datasets/bigcode/the-stack-dedup), FineMath (https://huggingface.co/datasets/HuggingFaceTB/finemath), WebInstructSub (https://huggingface.co/datasets/TIGER-Lab/WebInstructSub), Infinity-Instruct (https://huggingface.co/datasets/BAAI/Infinity-Instruct), Orca AgentInstruct (https://huggingface.co/datasets/mlabonne/orca-agentinstruct-1M-v1-cleaned), AgentTrove (https://huggingface.co/datasets/open-thoughts/AgentTrove), ToolMind (https://huggingface.co/datasets/Nanbeige/ToolMind)
