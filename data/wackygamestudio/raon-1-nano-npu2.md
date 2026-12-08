# WackyGameStudio/Raon-1-nano-NPU2

## Resumen

Raon-1-nano-NPU2 es un checkpoint pre-cuantizado en formato Q4NX del modelo KRAFTON/Raon-1-nano, adaptado y compilado por WackyGameStudio para ejecutarse sobre la NPU AMD Ryzen AI XDNA 2 (npu2 / aie2p) mediante una extension personalizada de FastFlowLM. El modelo base es un transformer hibrido de 24 capas y 3,13B parametros totales, de los cuales 1,60B corresponden a embeddings por capa y solo 1,53B son pesos activos de computo, lo que lo situa en la categoria de modelos "nano" optimizados para inferencia local en hardware de consumo.

La relevancia de esta publicacion radica en que demuestra la viabilidad de ejecutar un LLM con contexto largo (hasta 262.144 tokens) sobre la NPU integrada de los procesadores AMD Ryzen AI, sin GPU dedicada. El checkpoint incorpora decodificacion especulativa transparente mediante una cabeza draft MTP (k=1), kernels XDNA 2 personalizados y una cache de arbol de prefijos que acelera el TTFT en conversaciones multi-turno. El modelo base esta orientado a coreano e ingles y emplea plantillas de chat compatibles con OpenAI para tool calling.

El paquete pesa aproximadamente 3,2 GB (2,99 GiB) y requiere el bundle de extension Raon-1-nano-npu v0.3.0 para funcionar. Esta pensado para escenarios de inferencia en el borde (edge), como NPCs de videojuegos, asistentes locales y RAG fundamentado, donde la latencia y el consumo energetico importan mas que el rendimiento bruto en benchmarks academicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 18 capas Raon Delta Attention (RDA, atencion lineal con decaimiento vectorial) + 6 capas NoPE Gated Multi-Head Latent Attention (MLA), con Raon-mHC (hyper-connections de 4 flujos) y PLE (Per-Layer Embeddings, mapeados con mmap) |
| Parametros totales | 3,13B (1,60B en embeddings por capa + 1,53B activos) |
| Parametros activos | 1,53B (1,13B nucleo + 0,40B lm_head Q4_K) + 54,8M en cabeza draft Raon1NanoMTP |
| Longitud de contexto | 262.144 tokens (256K) maximo en las capas MLA |
| Tipos de cuantizacion | Q4NX (Q4_K para lm_head; checkpoint pre-cuantizado de ~2,99 GiB) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Q4NX (formato propio de FastFlowLM para XDNA 2); repo de 6,6 GB |

## Arquitectura y entrenamiento

El modelo base Raon-1-nano emplea una columna vertebral hibrida de 24 capas que combina 18 capas de Raon Delta Attention (una variante de atencion lineal con decaimiento vectorial, eficiente en memoria y computo para secuencias largas) con 6 capas de NoPE Gated Multi-Head Latent Attention (MLA) que soportan el contexto extendido de hasta 262.144 tokens. Incorpora ademas Raon-mHC, un mecanismo de hyper-connections de 4 flujos, y Per-Layer Embeddings (PLE) respaldados por mmap, lo que reduce la huella de memoria en inferencia. Esta publicacion concreta no entrena el modelo desde cero, sino que parte de KRAFTON/Raon-1-nano y lo compila para la NPU XDNA 2 mediante kernels IRON personalizados.

La adaptacion para NPU incluye varias innovaciones tecnicas: kernels de prefill y decode especificos (raon_mla_prefill.xclbin, mm_rtm2_glu.xclbin, kernels unificados M=2 en modos 4/5), decodificacion especulativa transparente con la cabeza MTP (k=1, con una tasa de aceptacion del 75,16% global y del 96,77% dentro de tool_call), una cache de arbol de prefijos interna para conversaciones multi-turno y un modo RAON_GAME_MODE=1 que aísla los nucleos E Zen 5c. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think) configurable y presupuesto de tokens ajustable.
- Tool calling / function calling con plantilla nativa qwen_xml y salida JSON compatible con OpenAI (etiquetas tool_call); se recomienda limitar a 2-4 herramientas por turno y usar enum obligatorio en parametros de ID.
- Razonamiento multi-paso y agentes: soporta patrones de lectura y validacion (R1 Read-Gate v2, R2) y descomposicion secuencial de comandos compuestos.
- Capacidades multilingues limitadas a coreano e ingles.
- RAG local fundamentado: 100% de acierto en prueba NIAH con 11,8K tokens de contexto.
- Generacion de JSON estructurado con 100% de cumplimiento sintactico en modo think=False y temperatura 0.
- Clasificacion de intencion con hasta 3-4 clases gruesas (precision cae por debajo del 60% con 10 o mas clases finas).
- Micro-copy y "barks" para NPCs de videojuegos con latencias de 0,36-0,50 s.
- Decodificacion especulativa integrada (MTP k=1) transparente para el usuario.

## Casos de uso

- NPCs de videojuegos con micro-copy y barks: el modelo genera lineas cortas de dialogo en 0,36-0,50 s con think=False, temperatura 0,8 y max_tokens=80, adecuado para turnos de NPC con presupuesto de 512 tokens y latencia inferior a 1 s en la NPU Ryzen AI.
- RAG local fundamentado y resumen: al recibir 150-800 tokens de texto fuente directamente y con think=False y temperatura 0,1, logra un 100% de acierto en NIAH a 11,8K tokens, lo que lo hace util para asistentes documentales en el borde.
- Tool calling con alcance limitado: con 2-4 herramientas por turno, prompt de sistema de hasta 220 tokens y enum obligatorio en IDs, permite construir agentes locales que invocan funciones del sistema sin GPU dedicada.
- Clasificacion de intencion y enrutamiento: con 3-4 clases gruesas y salida JSON (cumplimiento sintactico del 100% a temperatura 0), sirve para enrutar peticiones en pipelines de atencion al cliente o asistentes de voz.
- Reescritura de tono y registro: manteniendo la verdad factica en el codigo de la aplicacion y usando el modelo solo para renderizar tono (think=False, temperatura 0,75), es adecuado para sistemas de dialogo con control estricto de contenido.
- Asistentes conversacionales multi-turno en local: la cache de arbol de prefijos acelera el TTFT entre 4,4x y 8,7x en contextos de 4K-12K tokens, lo que viabiliza chat sostenido en hardware de consumo.
- Inferencia en el borde sin GPU: al ejecutarse sobre la NPU XDNA 2 de un Ryzen AI 7 350, permite desplegar generacion de texto en portatiles y mini-PCs con bajo consumo energetico.

## Benchmarks y rendimiento

Resultados medidos en AMD Ryzen AI 7 350 (XDNA 2 npu2, Zen 5 8C/16T, 64 GB RAM, Windows 11, FastFlowLM v1.0.14):

| Carga de trabajo | Modo por defecto | RAON_GAME_MODE=1 | Notas |
|---|---:|---:|---|
| Prefill (L = 512 / 4096 / 8192) | 884,89 / 763,01 / 734,20 tok/s | — | Kernels raon_mla_prefill.xclbin + mm_rtm2_glu.xclbin |
| Decode C++ offline (64 tok, ctx=512) | 46,23 / 52,10 tok/s | 42,01 / 48,67 tok/s | MTP k=1 transparente (75,16% aceptacion; 96,77% en tool_call) |
| flm.exe serve en vivo (256 tok / tool_call) | 42,55 / 48,48 tok/s | 40,87 / 46,20 tok/s | Turnos de NPC con budget_512: 0,89 s (53,6 tok/s) |
| Cache de arbol de prefijos (4K-12K multi-turno) | — | 2.533-2.618 tok/s | Aceleracion de TTFT de 4,4x a 8,7x (cos = 1,0) |
| CLIcK-100 (coreano) / IFBench-300 (ingles) | — | 62,00% / 63,00% | IFBench Turn-1: 76,38% (frente al 75,9% del BF16 oficial) |

## Requisitos de hardware

- NPU AMD Ryzen AI XDNA 2 (npu2 / aie2p); probado en Ryzen AI 7 350 con 64 GB de RAM.
- Almacenamiento: el checkpoint Q4NX ocupa aproximadamente 3,2 GB (2,99 GiB); el repo completo pesa 6,6 GB.
- Requiere el bundle de extension Raon-1-nano-npu v0.3.0 y FastFlowLM v1.0.14 o superior.
- No se ejecuta sobre GPU convencional ni sobre CPU generica: depende de los kernels XDNA 2 personalizados.
- Despliegue mediante flm.exe serve (FastFlowLM); no se mencionan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Throughput de decode en vivo de 42-48 tok/s y prefill de 734-885 tok/s segun longitud de contexto.
- El modo RAON_GAME_MODE=1 aísla nucleos E Zen 5c y reduce ligeramente el throughput a cambio de menor latencia en cargas de juego.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-NPU2 (este) | 3,13B totales / 1,53B activos | 262.144 | Apache 2.0 | NPU AMD XDNA 2 | Checkpoint Q4NX optimizado para Ryzen AI; coreano/ingles |
| KRAFTON/Raon-1-nano (base) | 3,13B totales / 1,53B activos | 262.144 | Apache 2.0 | GPU/CPU generico | Modelo original en BF16; IFBench Turn-1 75,9% |
| Otros modelos nano de ~1,5B activos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo base tiene solo 1,53B pesos activos: el estilo de prompting afecta mucho mas que en modelos de 7B-70B; prompts inflados con roleplay degradan la calidad.
- Evitar personas pesadas y chat de rol libre (C1/C2): con prompts de ~1,8K tokens y think=True se producen stubs cortos en las etiquetas think, alto TTFT y bucles de apertura.
- El role prompting del tipo "You are a ... agent" reduce la eficacia en 1,5B: en la ablacion de 28 llamadas, eliminarlo y usar reglas de mapeo y limites positivos/negativos redujo la longitud de think un 41,5% y acelero el rechazo fuera de catalogo 3,5x.
- La clasificacion de intencion pierde precision con 10 o mas clases finas (cae al 60%): limitar a 3-4 clases gruesas.
- Idiomas limitados a coreano e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos pequenos; para RAG se recomienda suministrar la fuente directamente y usar temperatura baja.
- Dependencia estricta del bundle Raon-1-nano-npu v0.3.0 y de hardware AMD XDNA 2: no es portable a otras plataformas sin recompilacion.
- Aunque la licencia es Apache 2.0, el uso comercial requiere verificar las condiciones del modelo base KRAFTON/Raon-1-nano y de los kernels personalizados.
- No se han publicado datos sobre sesgos del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WackyGameStudio/Raon-1-nano-NPU2
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio GitHub: https://github.com/WackyGameStudio/Raon-1-nano-npu
- Release v0.3.0: https://github.com/WackyGameStudio/Raon-1-nano-npu/releases/tag/v0.3.0
- Documentacion de optimizacion: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/06-v3-optimization-plan.md
- Estudio de prompting y decodificacion: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/09-prompt-decoding-study.md
- Estudio de prompting por persona: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/docs/13-persona-role-prompting-study.md
- Licencia: https://github.com/WackyGameStudio/Raon-1-nano-npu/blob/main/LICENSE
