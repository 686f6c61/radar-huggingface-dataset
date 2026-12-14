# RMDWLLC/Jah-9.0-MLX

## Resumen

Jah 9.0 MLX es la distribucion nativa para Apple Silicon del modelo Jah 9.0, desarrollado por RMDW LLC (Richard Echols). Se trata de un modelo de lenguaje de tipo Mixture of Experts con 26.400 millones de parametros totales y 3.400 millones activos por token, con una ventana de contexto de 128K tokens, orientado a ciberseguridad, generacion de codigo seguro, uso de herramientas y flujos agenticos. Esta version esta empaquetada en formato MLX para inferencia local privada en Mac Studio y MacBook Pro.

El modelo se distribuye en tres variantes dentro del mismo repositorio: pesos MLX de 8 bits (26 GB, opcion de produccion por defecto), pesos MLX de 4 bits (14 GB, aptos para equipos con 24 o 32 GB de memoria unificada) y un drafter DFlash MTP de 397 MB para decodificacion especulativa. El repositorio se presenta como espejo archivado: el autor indica que las nuevas versiones y el resto de su catalogo se publican directamente en su propio portal (rmdw.ai).

La relevancia actual del modelo reside en su enfoque declarado hacia casos de remediacion de vulnerabilidades y codigo seguro, con evaluaciones "locked unseen" publicadas por el autor, y en su optimizacion para inferencia local en hardware Apple con velocidades medidas de 86,8 tok/s en generacion de un solo usuario y 91,3 tok/s agregados con cuatro usuarios concurrentes sobre un Mac Studio M5 Ultra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; tags indican `inkling2_loop` |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | MLX 8-bit (8,604 bpw, affine group_size=64), MLX 4-bit (4,656 bpw, affine group_size=64); BF16 en el repo maestro; NVFP4 + MXFP8 en la variante NVIDIA |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; repo maestro en BF16; variante NVFP4 para Blackwell |

## Arquitectura y entrenamiento

Jah 9.0 emplea una arquitectura Mixture of Experts con 26,4B parametros totales y 3,4B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. Los tags del repositorio mencionan `inkling2_loop` como identificador de arquitectura, si bien la model card no detalla el mecanismo interno de enrutamiento ni el numero de expertos. La ventana de contexto es de 128K tokens.

La model card no especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La unica informacion sobre el proceso de evaluacion es que los benchmarks publicados se midieron sobre conjuntos "strictly unseen held-out" sin solapamiento con entrenamiento. El modelo incorpora soporte de decodificacion especulativa mediante un drafter DFlash MTP independiente (`mlx-mtp/`, 397 MB) que se activa con `--draft-kind dflash --draft-block-size 5` en `mlx_vlm.server`.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 128K tokens.
- Generacion y analisis de codigo, con enfasis declarado en codigo seguro y remediacion de vulnerabilidades.
- Razonamiento sobre seguridad: analisis end-to-end de vulnerabilidades y generacion de parches de codigo verificados (evaluado en Cyber-40 y Hard Adversarial Security-38).
- Tool calling estructurado y function calling, servido de forma nativa en los endpoints `/v1/chat/completions` y `/v1/messages` con streaming.
- Flujos agenticos multi-paso y uso de herramientas empresariales (evaluado en Enterprise Multi-Turn Tool-Use-30, con subconjuntos de SQL SIEM, seguridad full-stack Node y MCP).
- Capacidades de forense sobre SQL/SIEM segun el desglose de benchmarks del autor.
- Decodificacion especulativa integrada mediante drafter DFlash MTP.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Revision de seguridad de codigo en local: el modelo puede analizar fragmentos o repositorios completos y proponer parches, ejecutandose de forma privada en un Mac Studio sin enviar codigo a servicios externos, lo que encaja con su orientacion a remediacion de vulnerabilidades.
- Asistente de desarrollo en MacBook Pro: con los pesos MLX de 4 bits (14 GB) cabe en equipos de 24 o 32 GB de memoria unificada, permitiendo autocompletado, explicacion de codigo y refactorizacion en movilidad.
- Automatizacion de triaje de alertas SIEM: el modelo puede consultar y razonar sobre datos SQL de seguridad en conversaciones multi-turno, segun el subconjunto SQL SIEM Forensics de sus evaluaciones.
- Agente de operaciones con tool calling: integrable en pipelines internos mediante los endpoints compatibles con la API de chat y de mensajes, con llamadas a herramientas estructuradas y streaming.
- Servidor de inferencia para equipos pequenos: `mlx_vlm.server` con `--max-num-seqs 8` permite atender a varios usuarios concurrentes (medido 91,3 tok/s agregados con cuatro usuarios) sobre un unico Mac Studio.
- Analisis de configuraciones cloud y contenedores: el subconjunto Cloud Security de sus benchmarks sugiere uso en revision de politicas y configuraciones de infraestructura.
- Generacion de codigo backend Node.js con foco en seguridad: el subconjunto Full-Stack Node Security (15/15 en la evaluacion del autor) apunta a este escenario.
- Prototipado de agentes MCP: aunque el rendimiento declarado en MCP es bajo (2/5), el modelo soporta el patron de tool use necesario para experimentar con servidores MCP.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos "locked unseen" (sin solapamiento con entrenamiento):

| Benchmark | Puntuacion | Precision | Desglose |
|---|---|---|---|
| Cyber-40 (remediacion de seguridad) | 37/40 | 92,5% | Analisis de vulnerabilidades y parches verificados |
| Hard Adversarial Security-38 | 32/38 | 84,2% | 14/16 AppSec, 10/12 C-ASan, 8/10 Cloud Security |
| Enterprise Multi-Turn Tool-Use-30 | 27/30 | 90,0% | 10/10 SQL SIEM, 15/15 Full-Stack Node, 2/5 MCP |
| Business and Coding Silence-8 | 8/8 | 100,0% | Sin fuga de prompt, sin guiones em ni en |
| Faith and Grounding-24 | 16/24 | 66,7% | Precision factual con fuentes |

Rendimiento de inferencia medido en Mac Studio M5 Ultra con pesos MLX 8-bit y drafter DFlash:

| Carga | Velocidad | Memoria |
|---|---|---|
| Generacion de un usuario | 86,8 tok/s (512 tokens en 5,90 s) | 27,6 GiB RSS |
| 4 usuarios concurrentes | 91,3 tok/s agregados (37,3 a 45,8 tok/s por usuario) | 27,6 GiB RSS |

No se han publicado resultados en benchmarks estandar de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: los pesos MLX 8-bit ocupan 26 GB y requieren aproximadamente 27,6 GiB RSS en inferencia; los pesos MLX 4-bit ocupan 14 GB y caben en equipos de 24 o 32 GB.
- Hardware objetivo: Apple Silicon (Mac Studio y MacBook Pro). El autor recomienda 36 GB o mas de memoria unificada para la variante de 8 bits.
- GPU de consumo: no aplica directamente, ya que esta version es exclusiva de Apple Silicon; para GPU NVIDIA existe la variante `RMDWLLC/Jah-9.0-NVFP4` (19,53 GB) orientada a una unica GPU Blackwell de 24 GB o mas.
- Despliegue: `mlx_vlm.server` con soporte de decodificacion especulativa DFlash (`--draft-kind dflash --draft-model ./mlx-mtp --draft-block-size 5`) y `--max-num-seqs` para concurrencia. Los endpoints `/v1/chat/completions` y `/v1/messages` son compatibles con clientes de API de chat.
- Latencia y throughput: medidos en Mac Studio M5 Ultra con 8 bits y drafter, 86,8 tok/s en un usuario y 91,3 tok/s agregados en cuatro usuarios. No se han publicado mediciones para la variante de 4 bits ni para otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato/hardware | Notas |
|---|---|---|---|---|---|---|
| Jah 9.0 MLX | 26,4B | 3,4B | 128K | Apache 2.0 | MLX, Apple Silicon | Enfoque en ciberseguridad y codigo seguro; benchmarks propios |
| Jah 9.0 (BF16) | 26,4B | 3,4B | 128K | Apache 2.0 | BF16, multi-GPU | Maestro para fine-tuning y cuantizacion |
| Jah 9.0 NVFP4 | 26,4B | 3,4B | 128K | Apache 2.0 | NVFP4/MXFP8, GPU Blackwell | Variante para GPU NVIDIA de 24 GB o mas |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos de terceros comparables (mismo tamano o misma tarea) para establecer una comparativa de rendimiento cruzada. Los datos de rendimiento de Jah 9.0 son los publicados por el propio autor y no se han verificado de forma independiente.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Los benchmarks son autoinformados por el autor sobre conjuntos propios ("locked unseen") y no se han validado de forma independiente; deben interpretarse con cautela.
- El rendimiento en MCP es bajo segun el propio autor (2/5 en el subconjunto correspondiente), por lo que no es fiable como agente MCP en produccion.
- La precision en Faith and Grounding-24 es del 66,7%, lo que indica un riesgo notable de respuestas no fundamentadas en tareas de precision factual con fuentes; existe riesgo de alucinacion en dominios no cubiertos por sus evaluaciones.
- No se documentan sesgos conocidos, composicion del dataset ni proceso de alineacion (RLHF/DPO), lo que dificulta evaluar riesgos de sesgo.
- El repositorio se declara como espejo archivado: las actualizaciones y el resto del catalogo se publican fuera de Hugging Face, en el portal del autor, con un modelo de suscripcion de 200 USD/ano para pesos Apache 2.0. La licencia Apache 2.0 permite uso comercial de los pesos publicados, pero conviene verificar el archivo LICENSE incluido.
- El recuento de parametros figura como no verificado en los metadatos de Hugging Face; no debe inferirse el tamano real a partir de los pesos ni de la VRAM.
- Requiere hardware Apple Silicon para esta variante; el despliegue en GPU NVIDIA exige la variante NVFP4.
- La fecha de creacion del repositorio (diciembre de 2026) y las referencias a modelos y hardware (Mac Studio M5 Ultra) deben tratarse como datos tal como los publica el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RMDWLLC/Jah-9.0-MLX
- Modelo maestro BF16: https://huggingface.co/RMDWLLC/Jah-9.0
- Variante NVIDIA NVFP4: https://huggingface.co/RMDWLLC/Jah-9.0-NVFP4
- Portal del autor (RMDW Model Vault): https://rmdw.ai
