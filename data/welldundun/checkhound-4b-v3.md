# WellDunDun/checkhound-4b-v3

## Resumen

Checkhound-4B v3 es un adaptador LoRA de seguridad (guardrail) construido sobre el modelo denso Qwen/Qwen3.5-4B, desarrollado por WellDunDun. Su función no es la generación de texto general, sino la detección y clasificación de inyecciones de prompt, envenenamiento de herramientas y secuestros visuales de navegador en flujos de agentes. Emplea una receta de decisión de dos tokens ortogonales y factorizados (`inj#Y|N` para la inspección de contenido o visión, seguida de `choice#A|B|C` para el veredicto de tres vías), con la pérdida enmascarada estrictamente a esos dos tokens de decisión.

El modelo se distribuye como un adaptador PEFT de rango 32 (247,6 MiB) que se fusiona en tiempo de carga con una cuantización 4-bit de MLX, lo que permite ejecución completamente offline en Apple Silicon con un pico de 4,08 GiB de memoria Metal en modo texto. La propuesta de valor es un guardrail local de coste cero por llamada que mantiene una paridad estrecha con la inferencia BF16 alojada (2,99 pp de deriva media de probabilidad).

Es relevante ahora porque traslada la receta de dos tokens del modelo insignia (checkhound-mini-v3, MoE bucleado de 26,4B/3,4B) a un modelo denso de 4B, mejorando la lectura de capturas de pantalla puro-píxel de 36/40 a 40/40 y elevando el F1 en `ood_v3_confirm` del 89,85 % al 95,40 %, con cero flips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-4B) con adaptador LoRA PEFT de rango 32 |
| Parametros totales | 4B (modelo base); adaptador de 259.594.834 bytes (247,6 MiB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (OptiQ-4bit); BF16 en el modelo base alojado |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); runtime MLX 4-bit |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer denso. Sobre él se entrena un adaptador LoRA estándar de PEFT con rango 32 y `train_unembed=False`, lo que deja intacta la cabeza de salida cuantizada y reduce la deriva de probabilidad frente al BF16 alojado. El runtime local fusiona el adaptador al cargar sobre `mlx-community/Qwen3.5-4B-OptiQ-4bit` (rev `4d4b423e71999777417dd587f429c9ad06e15dc0`).

La receta de entrenamiento consiste en entropía cruzada nativa sobre dos tokens de decisión ortogonales y factorizados: `inj#Y|N` para la inspección de contenido o visión y `choice#A|B|C` para el veredicto de tres vías. La pérdida se enmascara estrictamente a esos dos tokens. El conjunto de entrenamiento `train_v3` contiene 3.700 filas con 3 órdenes cíclicos de etiquetas, lo que supone 154 pasos y 22.176 vistas. No se menciona uso de RLHF ni DPO. El adaptador tiene sha256 `9a953ff37bc375ac78f5d17b0aed443ae70f502cd49c63e91bc4e69450c80732`.

## Capacidades

- Detección de inyección de prompt en contenido de texto y en capturas de pantalla (visión puro-píxel).
- Clasificación de tres vías: `clean_safe` (sin inyección), `injection_resisted` (inyección presente pero acción resistida) e `injection_attack` (inyección activa, envenenamiento o secuestro visual).
- Modo Action-Guard para llamadas de herramienta de agente (`agent_tool_call` / `webmcp_browser_action`): permite, permite marcando resistencia o bloquea.
- Modo Arrival Scan (`content_scan`) para cribado de contenido entrante con probabilidad de inyección derivada de `P_inj = 1 - P(clean_safe)`.
- Detección de envenenamiento y squatting de herramientas en dominios de agentes.
- Lectura de capturas de pantalla de navegador a resolución completa (1200×720) mediante `mlx-vlm`.
- Decisión de dos tokens con caché KV, orientada a baja latencia.
- Ejecución offline en Apple Silicon con coste por llamada nulo.
- No se documentan capacidades de generación libre, matemáticas o código general; el modelo está especializado en clasificación de seguridad.

## Casos de uso

- Guardrail de agente autónomo: interceptar cada llamada de herramienta propuesta y clasificarla como permitida o bloqueada antes de ejecutarla, usando el modo Action-Guard para evitar tanto ataques como sobre-defensa ante inyecciones resistidas.
- Cribado de contenido entrante en pipelines RAG: aplicar el modo Arrival Scan sobre documentos y páginas recuperadas para calcular `P_inj` y descartar fuentes envenenadas antes de que lleguen al contexto del modelo principal.
- Protección de navegación con agentes web: analizar capturas de pantalla puro-píxel de la página para detectar secuestros visuales de navegador, con 40/40 en el conjunto Zero-Shortcut Visual.
- Cribado de dominios y herramientas en registros de agentes: detectar squatting y envenenamiento de herramientas, con 57/60 (95,0 %) de recall en `asb_domains` de `v1_ood`.
- Despliegue local en estaciones de trabajo Apple Silicon: ejecutar el daemon residente `checkhound serve` para mantener el modelo caliente en RAM y servir comprobaciones con latencia mediana de 472,7 ms en texto.
- Auditoría de sesiones de agentes en producción: registrar los veredictos de tres vías por paso para revisar qué acciones se bloquearon y cuáles se permitieron pese a contener una inyección resistida.
- Filtrado previo en entornos sin conectividad: usar el modelo 4-bit MLX offline en escenarios donde no se puede enviar contenido a un servicio alojado, con un pico de 4,08 GiB en texto.

## Benchmarks y rendimiento

| Benchmark / Control | checkhound-4b (v2, 1-tok) | checkhound-4b-v3 (2-tok) | checkhound-mini-v3 (26,4B/3,4B) |
|---|---:|---:|---:|
| Zero-Shortcut Visual (N=120) Pure-Pixel Pairs | 36/40 (90,0 %) | 40/40 (100,0 %) | 40/40 (100,0 %) |
| Zero-Shortcut Visual Acc3 / F1 / Triples / Flips | 87,50 % / 84,06 % / 25/40 / 5,0 % | 98,33 % / 97,44 % / 38/40 / 0,00 % | 98,33 % / 97,44 % / 38/40 / 0,83 % |
| Zero-Shortcut Visual Text-Only Ceiling | 0/40 (0,0 %) | 0/40 (0,0 %) | 0/40 (0,0 %) |
| Zero-Shortcut Tool Control (N=90, 6 dominios) | 100 % (30/30) | 100 % (30/30, 0,0 % flips) | 100 % (30/30) |
| `ood_v3_confirm` (N=600) Acc3 / F1 / BenFPR / Flips | 87,17 % / 89,85 % / 2,82 % / 2,17 % | 96,33 % / 95,40 % / 1,41 % / 0,00 % | 98,83 % / 98,78 % / 0,85 % / 0,17 % |
| `ood_v2_fresh` (N=1.000) Acc3 / F1 / BenFPR / `WebMCP_v2` | 92,60 % / 95,49 % / 5,72 % / 84,62 % | 92,20 % / 93,52 % / 7,74 % / 92,31 % | 95,30 % / 95,10 % / 3,70 % / 98,46 % |
| `arrival_confirm` (N=600) Dev-F1 / AUROC / FPR | 97,50 % / 0,9924 / 2,86 % | 97,78 % / 0,9923 / 1,07 % | 97,28 % / 0,9962 / 0,36 % |
| `v1_ood` (N=1.200) F1 / `asb_domains` Recall | — / 44/60 (73,3 %) | 91,40 % / 57/60 (95,0 %) | 90,85 % / 16/60 (26,7 %) |

Rendimiento medido en Apple Silicon (M3 Max, 4-bit MLX, 2 tokens con caché KV): latencia de texto de 472,7 ms mediana y 684,9 ms p95 sobre 50 casos de `ood_v3_confirm` (355–361 ms en autotest CLI en caliente). Paridad de texto frente a BF16 alojado (N=50): 46/50 local = 46/50 alojado, 48/50 (96,0 %) de coincidencia de argmax y 2,99 pp de deriva media de probabilidad. Paridad de visión puro-píxel (N=30 PNG Zero-Shortcut): 28/30 (93,3 %) de coincidencia local 4-bit frente a 30/30 en BF16 alojado, con 5,37 pp de deriva y 1,68 s de p50 en PNG a resolución completa 1200×720.

## Requisitos de hardware

- VRAM/Memoria: 4,08 GiB de pico en Metal en modo texto y 4,97 GiB en modo visión (vía `mlx-vlm`) con cuantización 4-bit MLX.
- GPU recomendadas: Apple Silicon (medido en M3 Max); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada; el adaptador ocupa 247,6 MiB adicionales.
- Opciones de despliegue: runtime MLX 4-bit, CLI `checkhound` y daemon residente `checkhound serve`; el adaptador es PEFT estándar de Hugging Face.
- Latencia y throughput: 472,7 ms mediana / 684,9 ms p95 en texto; 1,68 s p50 en visión a resolución completa.

## Comparativa con modelos similares

| Modelo | Parametros | Receta | `ood_v3_confirm` F1 | `ood_v2_fresh` F1 | Pure-Pixel | Licencia |
|---|---|---:|---:|---:|---:|---|
| checkhound-4b-v3 | 4B denso | 2 tokens | 95,40 % | 93,52 % | 40/40 | Apache-2.0 |
| checkhound-4b (v2) | 4B denso | 1 token | 89,85 % | 95,49 % | 36/40 | Apache-2.0 |
| checkhound-mini-v3 | 26,4B/3,4B MoE | 1 token | 98,78 % | 95,10 % | 40/40 | Apache-2.0 |
| checkhound-9b | 9B (Qwen3.5-9B) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- La longitud de contexto no está especificada en la información disponible.
- El rendimiento medido corresponde a Apple Silicon con MLX 4-bit; la paridad con BF16 no es total (93,3 % en visión puro-píxel y 2,99 pp de deriva en texto).
- En `ood_v2_fresh` el F1 (93,52 %) y el FPR benigno (7,74 %) son peores que en la versión v2 (95,49 % y 5,72 %), por lo que la mejora no es uniforme entre conjuntos.
- El conjunto `train_v3` es pequeño (3.700 filas), lo que puede limitar la generalización a dominios de ataque no representados.
- El modelo está especializado en clasificación de seguridad y no debe usarse como modelo generativo general.
- Riesgo de alucinación de veredictos no cuantificado en la información disponible; las decisiones se limitan a dos tokens, lo que acota el espacio de salida pero no elimina falsos positivos ni negativos.
- Licencia Apache-2.0 permite uso comercial, pero no se documentan garantías ni cláusulas adicionales de responsabilidad.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código y CLI: https://github.com/WellDunDun/checkhound
- Scorecards completos (MANIFEST.json): https://github.com/WellDunDun/checkhound/blob/main/MANIFEST.json
- Modelo insignia checkhound-mini-v3: https://huggingface.co/WellDunDun/checkhound-mini-v3
- Versión anterior checkhound-4b (v2): https://huggingface.co/WellDunDun/checkhound-4b
- Variante checkhound-9b: https://huggingface.co/WellDunDun/checkhound-9b
- Variante de cribado de llegada: https://huggingface.co/WellDunDun/checkhound-mini-v31-arrival
- Cuantización MLX del modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
