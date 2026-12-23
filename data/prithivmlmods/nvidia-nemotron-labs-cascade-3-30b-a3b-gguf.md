# prithivMLmods/NVIDIA-Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

NVIDIA Nemotron-Labs Cascade-3-30B-A3B es un modelo de lenguaje de pesos abiertos desarrollado por NVIDIA, con 31,6 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Se trata de un Mixture-of-Experts híbrido post-entrenado a partir de NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16, orientado específicamente a programación agéntica y uso complejo de herramientas. La versión analizada es la cuantización GGUF publicada por prithivMLmods en Hugging Face.

El modelo emplea la arquitectura `NemotronHForCausalLM` (`nemotron_h`), con 52 capas que combinan 23 capas Mamba, 23 capas MoE y 6 capas de atención, 128 expertos enrutados con top-6 más un experto compartido, y una ventana de contexto de 1.048.576 tokens. Se entrenó mediante Cascade RL y destilación on-policy multidominio (MOPD) sobre cerca de un millón de entornos que cubren ingeniería de software, uso de terminal, desarrollo front-end, ciberseguridad y creación 3D.

Su relevancia actual reside en que combina un contexto de un millón de tokens con un coste de inferencia reducido gracias al enrutamiento MoE (solo ~3B parámetros activos), y en que se distribuye con la licencia OpenMDW v1.1, lo que permite su despliegue en infraestructura propia tanto con vLLM en GPU Hopper/Blackwell como con llama.cpp en cuantizaciones GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Mixture-of-Experts (`NemotronHForCausalLM` / `nemotron_h`): 52 capas (23 Mamba, 23 MoE, 6 atención) |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K; BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW License Agreement v1.1 (`openmdw-1.1`) |
| Formato de pesos | GGUF (este repositorio); BF16 en el modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con capas de espacio de estado (Mamba) intercaladas con capas MoE y un pequeño número de capas de atención clásica: 23 capas Mamba, 23 capas MoE y 6 capas de atención sobre un total de 52. El bloque MoE dispone de 128 expertos enrutados con enrutamiento top-6 más un experto compartido, y las capas de atención usan 32 cabezas de consulta y 2 cabezas KV. Esta combinación busca reducir el coste computacional y de memoria en secuencias largas (hasta 1.048.576 tokens) manteniendo capacidad de razonamiento y de recuperación de información precisa.

El post-entrenamiento se realizó sobre NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16 mediante Cascade RL y destilación on-policy multidominio (MOPD), con casi un millón de entornos de entrenamiento que abarcan ingeniería de software, uso de terminal, programación front-end, ciberseguridad y creación 3D. El modelo está diseñado para integrarse con harnesses agénticos como `mini-swe-agent`, Claude Code, OpenCode y OpenHands, y en vLLM (`>=0.25.1`) se acompaña de un parser de razonamiento `nano_v3` y un parser de llamadas a herramientas `qwen3_coder`.

## Capacidades

- Generación de texto conversacional y razonamiento complejo, con modo de razonamiento explícito (etiquetas think) gestionado por el parser `nano_v3`.
- Programación agéntica: resolución de incidencias en repositorios reales (SWE Pro V2, SWE Verified, SWE Multilingual, NL2Repo).
- Uso de terminal y ejecución de comandos en entornos reales (Terminal Bench 2.1).
- Llamada a herramientas y function calling, con parser específico `qwen3_coder` en vLLM.
- Razonamiento matemático (AIME26) y de dominio científico (GPQA-Diamond).
- Ciberseguridad ofensiva/defensiva evaluada en CyberGym.
- Navegación web y tareas de búsqueda complejas (BrowseComp).
- Interacción multi-turno con herramientas y agentes (Tau3).
- Contexto largo de hasta 1.048.576 tokens, adecuado para repositorios completos o sesiones agénticas prolongadas.
- Capacidades multilingües: no disponible (los idiomas soportados no están documentados en la información proporcionada).

## Casos de uso

- Resolución automática de incidencias en repositorios: el modelo puede recibir un issue y el árbol del repositorio, localizar los ficheros afectados y proponer un parche verificable. Su puntuación de 75,7 en SWE Verified y 95,3 en SWE Pro V2 lo hace adecuado para pipelines de triaje y reparación de bugs.
- Agentes de línea de comandos: integrado en harnesses como `mini-swe-agent` o OpenHands, puede ejecutar comandos, interpretar la salida y corregir errores en bucle, con 85,3 en Terminal Bench 2.1 como referencia de fiabilidad en tareas de terminal.
- Asistentes de programación en IDE: con soporte de tool calling mediante el parser `qwen3_coder`, puede invocar funciones del editor (lectura de ficheros, ejecución de tests, aplicación de parches) en flujos de desarrollo asistido.
- Análisis de seguridad y auditoría de código: su rendimiento de 74,5 en CyberGym permite usarlo para detectar vulnerabilidades y razonar sobre exploits en entornos controlados.
- Migración y refactorización multilingüe: con 73,1 en SWE Multilingual, es útil para tareas que cruzan varios lenguajes de programación dentro de un mismo repositorio.
- Investigación web asistida: 70,5 en BrowseComp lo sitúa como candidato para agentes que navegan, extraen información y sintetizan respuestas con citas.
- Generación de código front-end y prototipos 3D: el entrenamiento incluye dominios de front-end y creación 3D, por lo que puede emplearse en generación de componentes UI o scripts de escena.
- Razonamiento matemático y científico en pipelines de análisis: 93,8 en AIME26 y 84,8 en GPQA-Diamond permiten usarlo como componente de razonamiento en herramientas de análisis técnico.
- Sesiones agénticas de contexto muy largo: la ventana de 1.048.576 tokens permite mantener en contexto repositorios completos, logs extensos o conversaciones prolongadas sin truncar.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| SWE Pro V2 | 95,3 |
| SWE Pro V2 (Hard) | 79,2 |
| SWE Verified | 75,7 |
| SWE Multilingual | 73,1 |
| Terminal Bench 2.1 | 85,3 |
| NL2Repo | 55,6 |
| CyberGym | 74,5 |
| BrowseComp | 70,5 |
| Tau3 | 72,9 |
| AIME26 | 93,8 |
| LiveCodeBench v6 | 84,2 |
| GPQA-Diamond | 84,8 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia según la cuantización GGUF disponible:
  - Q2_K: 17,9 GB
  - Q3_K_S: 17,9 GB; Q3_K_M: 19,8 GB; Q3_K_L: 20,7 GB
  - Q4_0: 18 GB; Q4_1: 19,9 GB; Q4_K_S: 21,9 GB; Q4_K_M: 24,5 GB
  - Q5_0: 21,9 GB; Q5_1: 23,8 GB; Q5_K_S: 23,8 GB; Q5_K_M: 26 GB
  - Q6_K: 33,5 GB
- En BF16 el modelo base ocupa aproximadamente 63 GB de pesos, por lo que requiere GPU de clase Hopper o Blackwell (H100, H200, B100/B200) o varias GPU.
- En cuantización Q4_K_M (24,5 GB) cabe en una GPU consumer de 24 GB (RTX 3090, RTX 4090) siempre que se reserve margen para la caché KV; con contexto muy largo será necesario offload a RAM o reducir la ventana efectiva.
- Las cuantizaciones Q3 y Q2 (17,9-20,7 GB) permiten ejecución en GPU de 24 GB con más holgura o en configuraciones parcialmente en CPU.
- Opciones de despliegue: vLLM (`>=0.25.1`) para BF16 en Hopper/Blackwell con parser `nano_v3` y `qwen3_coder`; llama.cpp para los ficheros GGUF; el repositorio está etiquetado como compatible con text-generation-inference y transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron-Labs Cascade-3-30B-A3B | 31,6B totales / ~3B activos | 1.048.576 | OpenMDW v1.1 | Pesos abiertos (BF16 y GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables de la misma categoría (MoE de ~30B con contexto de un millón de tokens y orientación agéntica) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica de tasas de alucinación; como modelo orientado a agentes, conviene validar las acciones ejecutadas (comandos, parches) antes de aplicarlas en producción.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingüe equilibrado fuera del inglés.
- Licencia OpenMDW v1.1: es una licencia de pesos abiertos con términos propios; antes de un uso comercial es necesario revisar el texto completo en https://openmdw.ai/license/1-1/ para confirmar obligaciones de atribución y restricciones.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_*) degradan notablemente la calidad; la propia model card las desaconseja salvo en entornos con recursos muy limitados.
- El contexto de 1.048.576 tokens es nominal; el rendimiento efectivo en ventanas extremas depende de la implementación (vLLM frente a llama.cpp) y del consumo de memoria de la caché KV.
- El despliegue en BF16 requiere hardware Hopper o Blackwell y vLLM `>=0.25.1`; versiones anteriores pueden no soportar la arquitectura híbrida Mamba/MoE.
- El uso de los parsers `nano_v3` y `qwen3_coder` es necesario para interpretar correctamente las etiquetas think y las llamadas a herramientas; sin ellos, la salida puede mezclar razonamiento y respuesta.
- El repositorio GGUF ocupa 289,9 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/NVIDIA-Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW v1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
