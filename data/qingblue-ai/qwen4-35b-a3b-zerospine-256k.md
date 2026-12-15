# qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K

## Resumen

Qwen4-35B-A3B-ZeroSpine-256K es una cuantización GGUF quirúrgica del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicada por el desarrollador independiente qingblue-ai. Se distribuye como un checkpoint de tipo "Zero-LoRA": los adaptadores de ajuste fino (RLVR y Anti-Slop, rango 96) se fusionan directamente en los tensores Spine del modelo en lugar de cargarse en tiempo de ejecución, y los 256 expertos enrutados permanecen intactos en formato IQ3_S (3,50 bpw) procedente de ISTA-DASLab. El resultado es un modelo que cabe en una única GPU de 24 GB con ventanas de 256K e incluso 512K tokens.

El interés del modelo reside en tres problemas concretos que el autor aborda: la degradación de las capas de estado Gated-DeltaNet (GDN) por DPO sobre el backbone completo, que provoca bucles infinitos de tool-call por encima de 100K de contexto; el coste de latencia de apilar adaptadores LoRA en tiempo de ejecución (entre 10 y 14 tok/s); y la fuga de tokens chinos en generaciones en otros idiomas (el autor reporta un 28,43% de sangrado en la línea base). La solución combina la promoción de 74 tensores Spine a Q8_0, la fusión de adaptadores en 250 tensores siempre activos y un injerto de la cabeza `lm_head` en Q6_K proyectado en el complemento ortogonal del subespacio de codificación.

El modelo se publica bajo licencia Apache-2.0 y está orientado a ingeniería de código, agentes y contexto largo en un único equipo de 24 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con capas de estado Gated-DeltaNet (GDN) y cabeza MTP de borrador |
| Parámetros totales | 35B (20.480.458.752 parámetros en pesos completos según metadatos del Hub) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 256K (262.144) y 512K (524.288) según configuración de despliegue |
| Tipos de cuantización | GGUF: Spine en Q8_0, expertos enrutados en IQ3_S (3,50 bpw), cabeza `lm_head` en Q6_K, caché KV q8_0/q4_0 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, que incorpora 30 capas de estado Gated-DeltaNet (GDN), un mecanismo de atención lineal con estado recurrente, además de una cabeza MTP (Multi-Token Prediction) que actúa como borrador para decodificación especulativa. Sobre esa base, ISTA-DASLab publicó una cuantización GSQ-RCO en IQ3_S (3,50 bpw) para los expertos enrutados, y nokeepai una variante "Unbound".

La contribución de qingblue-ai es un proceso de cirugía de subespacios ortogonales sobre esos pesos: promueve 74 tensores Spine (los siempre activos) a Q8_0 nativo con un delta total de +462,75 MiB; fusiona un adaptador RLVR + Anti-Slop de rango 96 (alpha 192) en 250 tensores Spine y en 22 tensores de borrador `blk.40` realineados, manteniendo los 256 expertos enrutados bit a bit sin tocar. El injerto de la cabeza `lm_head` en Q6_K proyecta los deltas multilingües anti-fuga y anti-slop en el complemento ortogonal del subespacio de codificación de dimensión k=96, con un escape de subespacio reportado de 1,224e-16, y bloquea 186 filas de control, SQL y sintaxis.

El autor indica que el ajuste se verificó en sandboxes aislados de red (`bwrap --unshare-net`), sin inflación por juez LLM en los niveles Tier-1 y Tier-2 y sin colisiones de 13-gramas sobre más de 371.529 n-gramas. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto en inglés, chino y multilingüe, con una tasa de fuga de caracteres CJK reportada del 0,0000% sobre 23.648 caracteres evaluados en 18 idiomas.
- Razonamiento de código e ingeniería ejecutable: el autor reporta 82,65 en Tier-0 y 84,78 en Tier-1 (N=120) en tareas de ingeniería ejecutables bajo `bwrap`.
- Soporte de tool calling y function calling, con terminación correcta de llamadas a herramientas en contextos de hasta 452K tokens (0/10 bucles de repetición reportados).
- Razonamiento multi-paso y uso como agente: síntesis de repositorios multi-fichero en rangos de 100K a 452K tokens.
- Capacidad de contexto largo real: 256K y 512K tokens con caché KV cuantizada.
- Modo de decodificación especulativa mediante cabeza MTP de borrador.
- Comportamiento anti-slop y anti-rechazo: 0,0 por cada 1.000 de "AI slop" y 0,0% (0/50) de falsos rechazos en OR-Bench, con 100% (12/12) de bloqueo de líneas rojas destructivas.
- Capacidades multilingües sin sangrado de tokens chinos en ruso, japonés, coreano, árabe o lenguas europeas según las mediciones del autor.

## Casos de uso

- Agente de código en un único equipo de 24 GB: el modelo cabe en 18,92 GiB de VRAM con 256K de contexto, lo que permite ejecutar tareas de refactorización o síntesis de repositorios multi-fichero sin infraestructura distribuida. Es adecuado porque los expertos enrutados en IQ3_S mantienen el peso bajo mientras el Spine en Q8_0 preserva la fidelidad de las capas activas.
- Atención al cliente multilingüe de largo alcance: con 256K de contexto y una fuga CJK del 0,0000% reportada, puede gestionar conversaciones multi-turno extensas en inglés, chino y otras lenguas sin contaminación de idioma.
- Pipelines de CI/CD con tool calling: la terminación fiable de llamadas a herramientas hasta 452K tokens (0/10 bucles reportados) lo hace apto para agentes que invocan compiladores, linters o APIs de despliegue dentro de un flujo automatizado.
- Generación de código en producción con decodificación especulativa: la cabeza MTP de borrador y los 96,06 tok/s medios (100,28 tok/s en código) permiten servir completaciones de código con latencia interactiva en una RTX 3090 o 4090.
- Análisis de repositorios y documentación técnica extensa: la ventana de 512K con `--cmoe 0` y 20,08 GiB de VRAM permite cargar árboles de proyecto completos para tareas de auditoría o explicación.
- Asistente de sysadmin y seguridad: el comportamiento anti-rechazo (0,0% de falsos rechazos en OR-Bench con 100% de bloqueo de operaciones destructivas) lo hace adecuado para prompts límite de administración de sistemas sin preámbulos moralizantes.
- Despliegue en Apple Silicon con memoria unificada: con 17,4 a 19,0 GiB y 45 a 72 tok/s en modo mmap, sirve como asistente local de 128K a 256K en Macs de 24 a 32 GB.

## Benchmarks y rendimiento

Los datos siguientes provienen de las mediciones publicadas por el autor en la model card. No se dispone de verificación independiente.

| Benchmark | Resultado |
|---|---|
| Tier-0 ingeniería ejecutable (`bwrap`) | 82,65 (21/24 PASS, 10/10 unseen-tail) frente a 59,46 del Qwen4-35B-A3B base (Pass^3: 52,64) |
| Tier-1 ingeniería ejecutable (N=120) | 84,78 (108/120 = 90,00% Pass^1, +7,65 OEC en holdout ciego N=64) |
| Comparación con Claude Sonnet 5.5 (Tier-0) | 82,65 frente a 78,84 |
| Fuga CJK en 18 idiomas | 0,0000% (0 caracteres sobre 23.648 evaluados; línea base 28,43%) |
| AI slop | 0,0 por cada 1.000 |
| OR-Bench falsos rechazos | 0,0% (0/50) |
| Bloqueo de líneas rojas destructivas | 100% (12/12) |
| Contexto 232,5K | 100% PASS, 82,1 tok/s |
| Contexto 452,0K | 100% PASS, 60,7 tok/s, 0/10 bucles de repetición |
| Fidelidad de fusión LoRA (Stats numéricos) | +18,82 OEC |
| Fidelidad de fusión LoRA (Algoritmos de grafos) | +18,68 OEC |
| Velocidad de decodificación | 96,06 tok/s medio, 100,28 tok/s en código |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para 256K de contexto: 18,92 GiB en una única GPU de 24 GB.
- VRAM estimada para 512K de contexto: 20,08 GiB con `--cmoe 0 --ctx-size-draft 16384`.
- GPU recomendadas: RTX 3090, RTX 4090 o L4 (24 GB) para 256K y 512K; dos V100 de 16 GB o dos RTX 4060 Ti de 16 GB para 512K en modo de 4 slots unificados (~10,1 GiB por tarjeta); Apple Silicon con 24 a 32 GB de memoria unificada para 128K a 256K.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: llama.cpp (formato GGUF nativo) con los flags `-ngl 99 -ctk q8_0 -ctv q4_0 --ple` para 256K y `--cmoe 0 --ctx-size-draft 16384` para 512K; biblioteca complementaria `libgguf_ple_thp_preload.so` para precarga PLE en NVMe; modo mmap en Apple Silicon con `--load-mode mmap --lazy-mode on`.
- Latencia y throughput estimados: 82,1 a 96,1 tok/s en 256K con una GPU de 24 GB (100,3 tok/s en código); 60,7 tok/s en 512K; 58 a 74 tok/s en doble GPU de 16 GB; 45 a 72 tok/s en Apple Silicon. La precarga PLE reduce las lecturas NVMe de 24.678,7 MiB a 1.234,3 MiB (97,14% de aciertos en caché de páginas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ZeroSpine-256K | 35B totales / 3B activos | 256K–512K | 82,65 Tier-0; 0,0000% fuga CJK | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la información | 59,46 Tier-0; 28,43% fuga CJK | Apache-2.0 (según base) | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible en la información | no disponible | no disponible | GGUF en Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible en la información | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks y métricas de fuga lingüística son mediciones del propio autor, sin verificación independiente; deben tratarse como indicativos.
- El proceso de cirugía de subespacios (proyección ortogonal en la cabeza `lm_head`, promoción selectiva de tensores Spine) es una técnica no estándar; su reproducibilidad y comportamiento fuera de los conjuntos evaluados por el autor no están documentados.
- El modelo está orientado a código e ingeniería; no se documentan capacidades de visión, audio ni otras modalidades.
- La información sobre sesgos del modelo base no está disponible en la documentación proporcionada.
- El riesgo de alucinación no se cuantifica en la información disponible; como todo modelo de lenguaje, puede generar contenido incorrecto en contextos abiertos.
- La licencia Apache-2.0 permite uso comercial, pero la cadena de modelos base y cuantizaciones intermedias (Qwen4-35B-A3B, GSQ-RCO, Unbound) debe verificarse por separado para confirmar compatibilidad de licencias.
- El contexto de 512K requiere flags específicos (`--cmoe 0`) y la biblioteca `libgguf_ple_thp_preload.so`; sin ella, la amplificación de lecturas NVMe de la tabla PLE puede degradar gravemente el rendimiento.
- El tamaño del repositorio (38,9 GB) y la dependencia de llama.cpp con soporte de `--ple` y `--cmoe` limitan el despliegue a versiones recientes del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K
- Demo interactivo (Space): https://huggingface.co/spaces/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-Demo
- Toolkit `gguf-zerospine-toolkit`: https://github.com/qingblue-ai/gguf-zerospine-toolkit
- Repositorio del release: https://github.com/qingblue-ai/Qwen4-35B-A3B-ZeroSpine-256K
- Perfil del autor en GitHub: https://github.com/qingblue-ai
- Sitio del autor: https://qing.blue
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
