# wolframko/Strelka-V2

## Resumen

Strelka-V2 es un adaptador ligero de tipo "System-One" publicado por Roman Khomutov (Winvestor & DSTU) y Artem Parshin (DSTU) sobre el modelo multimodal base `Qwen/Qwen4-35B-A3B`, con 35.000 millones de parámetros totales y 3.000 millones activos. No es un modelo autónomo: es un delta LoRA en INT8 por canal más una cabeza `JointSchemaHead` de 6 capas que se ejecuta sobre el backbone congelado y resuelve un esquema completo de entre 4 y 20 preguntas en un único prefill causal, con `output_tokens = 0`.

Su relevancia está en la eficiencia y en la compatibilidad: el adaptador ocupa 210,8 MiB en formato `.pt` (211,95 MiB en el binario nativo `.sv2`), es unas 340 veces más pequeño que un modelo independiente equivalente, y al usar prefill causal estándar mantiene intacta la compatibilidad con la caché KV de un chat abierto. Según la model card, empaquetar todas las preguntas en un solo prefill ofrece aceleraciones de 3,07x a 3,85x frente a prefills separados, con exactitud en `eval_600` del 92,00 % en INT8 (FP16/BF16) y del 91,83 % en IQ3_XXS de 3 bits servido en una RTX 3090.

El repositorio incluye además un adaptador complementario (`strelka_v2_box_60m.kjl`, 65 MiB) para grounding espacial con cajas de 128 bins, orientado a computer-use y GUI grounding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA causal de tipo System-One (250 deltas LoRA adaptativos por energía, rango medio 80,29, más 60 deltas 1D en FP16) y cabeza `JointSchemaHead` de 6 capas sobre backbone transformer MoE congelado (Qwen4-35B-A3B) |
| Parametros totales | Backbone: 35B (Qwen4-35B-A3B); adaptador: no disponible en número de parámetros, 210,8 MiB en INT8 |
| Parametros activos | 3B (backbone MoE); adaptador no disponible |
| Longitud de contexto | Longitud del backbone `Qwen4-35B-A3B` (no disponible en la información proporcionada); compatible con prefill causal estándar y caché KV de chat abierto (`kjev=0`, 0,000 ms de sobrecarga) |
| Tipos de cuantizacion | INT8 por canal (producción, 210,8 MiB), FP16 (410 MiB) y cuantización de 3 bits `IQ3_XXS` del backbone para el modo servido en RTX 3090 |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (bundle PyTorch INT8), `.sv2` (binario nativo CUDA de Strata v10) y `.kjl` (adaptador complementario de grounding) |

## Arquitectura y entrenamiento

El adaptador sustituye el esquema anterior de Strelka-S1-30M (atención top-8 no causal con lectura de vector único `h[T-1]`) por un flujo de prefill causal 100 % estándar. Sobre el backbone multimod以往的 `Qwen4-35B-A3B` congelado se aplican 250 deltas LoRA de rango adaptativo seleccionados por energía (rango medio 80,29, que concentran el 95 % de la energía), 60 deltas 1D exactos en FP16 y una cabeza `JointSchemaHead` de 6 capas con configuración `2R+4D`, ancho 1024, 16 cabezas y feed-forward de 4096, más una temperatura plegada de `s=1,080`. Todo ello resuelve las preguntas del esquema en paralelo dentro del mismo pase de prefill.

La model card documenta explícitamente correcciones de implementación relevantes para la reproducibilidad: aislamiento del scratch de GDN sin estado y permutación de la cabeza V del GDN al cargar de HF `[16,2]` a GGUF `[2,16]` en 150 tensores. Según esas notas, el modo servido en 3 bits `IQ3_XXS` iguala al BF16 de 70 GB con una diferencia de −0,17 pp, sin QAT, un error de calibración `ECE` de 0,0378 en `eval_600` y determinismo bit-exacto en cuatro ejecuciones (`max_diff = 0.000000`). No se detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO.

El adaptador complementario `strelka_v2_box_60m.kjl` aplica grounding espacial con 128 bins y cuatro aristas (cajas) y se describe con `IoU@50 = 94,0 %`, `ScreenSpot-v2 click = 95,62 %` y `CU-Octopus = 100,0 %`.

## Capacidades

- Clasificación y decisión multi-pregunta en un solo pase de prefill sobre un esquema de 4 a 20 preguntas, sin generación de tokens de salida (`output_tokens = 0`).
- Grounding visual y de interfaz: localización espacial con cajas de 128 bins orientada a computer use y GUI grounding.
- Soporte multimodológico a través del backbone `Qwen4-35B-A3B` (visión y texto), con la capa de decisión añadida por el adaptador.
- Operación en dos idiomas, ruso e inglés, con evaluación específica para empresa en ruso (`ru_ent`, `T1-RU`).
- Calibración de confianza: la model card reporta `ECE` de 0,018 en INT8 y predicción selectiva con `Acc@80% coverage = 98,12 %` y `AURC = 0,01068`.
- Cumplimiento y seguridad: suites A2UI y `agent_desktop_takeover` con 96,11 % en BF16 y 95,56 % en IQ3_XXS servido.
- Compatibilidad con patrón de chat abierto: el prefill causal estándar mantiene la caché KV intacta, de modo que el adaptador puede convivir con generación libre sin recalcular el prefijo.
- No se declara tool calling, function calling ni descomposición multi-paso de agentes en la información proporcionada.

## Casos de uso

- Triage automatizado de tickets con varios campos: un ticket ruso de empresa con 4 preguntas se resuelve en un único prefill en 85,4 ms frente a 328,8 ms con prefills separados (3,85x), con un 94,17 % de exactitud en BF16 y un 95,0 % en IQ3_XXS servido. Adecuado por el empaquetado del esquema completo y el bajo coste de latencia.
- Agentes de interfaz de escritorio: localización de elementos y comprobación de política en aplicaciones reales (se reporta 64,58 % en Ubuntu Desktop AT-SPI, con 77,5 % en Thunderbird, 63,75 % en VLC y 52,5 % en VS Code). Útil donde se prioriza la precisión de clic (`ScreenSpot-v2 click = 95,62 %`).
- Triage de pantallas con visión: el benchmark `cu_screen_triage` pasa de 371,0 ms a 120,7 ms (3,07x) con un 100,0 % de exactitud y 3,4 preguntas por prefill, lo que permite clasificar capturas dentro de un bucle de automatización.
- Asistentes con umbral de confianza: gracias a la calibración (`ECE` de 0,018 en INT8) y a la predicción selectiva (`Acc@80% coverage = 98,12 %`), el modelo puede derivar al humano las decisiones de menor confianza en flujos de moderación o validación documental.
- Despliegue en una única GPU de gama alta para consumidores: el adaptador pesa 214,5 MiB en VRAM y se ejecuta sobre la variante `IQ3_XXS` del backbone en una RTX 3090, con una diferencia de −0,17 pp respecto al BF16 de 70 GB; viable en entornos de laboratorio o prototipado con presupuesto de memoria muy ajustado.
- Cumplimiento de políticas en escritorios gestionados: las pruebas de A2UI y `agent_desktop_takeover` al 95,56 % en el modo cuantizado permiten integrar una capa de decisión previa a la ejecución de acciones en entornos de automatización.
- Evaluación de validación de paquetes de preguntas en ruso con selector de rango: los deltas LoRA seleccionados por energía y el 94,17 % en `ru_ent` lo hacen apto para clasificación de documentos empresariales rusos con requisitos de latencia por debajo de 100 ms.

## Benchmarks y rendimiento

Resultados en particiones de test estrictamente reservadas y deduplicadas por hash frente a todas las fuentes de entrenamiento, según la model card:

| Modelo / modo de servicio | Tamaño extra | `eval_600` | `Brier` | `MMLU-Pro` | `BANKING77` | `HellaSwag` | `ru_ent` | `T1-RU` | `A2UI+Safe` | `CU-Octopus` | `Jev-Vis` (`ECE`) | `RedTeam` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `T-Decision-1-27B` (independiente) | 51,96 GiB | 88,73 % | no disponible | 73,33 % | no disponible | no disponible | no disponible | 64,48 % | no disponible | no disponible | 84,76 (0,044) | 96,67 % |
| `Clef-2` (BF16 completa) | ~70 GiB | 93,50 % | 0,0470 | 87,50 % | 100,0 % | 99,17 % | 90,83 % | 68,80 % | 86,67 % | no disponible | 91,25 (0,035) | 99,22 % |
| `Strelka-S1-30M` (v1) | 29,5 MiB | 90,00 % | 0,0747 | 69,17 % | 96,67 % | 98,33 % | 91,67 % | 79,00 % | 100,0 % | 96,70 % | 92,50 (0,023) | 93,33 % |
| `Strelka-V2-Box-60M` (`.kjl`) | 65,0 MiB | 89,83 % | 0,0727 | 72,50 % | 95,00 % | 98,33 % | 91,67 % | 77,00 % | 99,33 % | 100,0 % | 91,25 (0,048) | 93,33 % |
| `Strelka-V2` (FP16) | 410,0 MiB | 91,67 % | 0,0609 | 76,67 % | 97,50 % | 100,0 % | 94,17 % | 70,00 % | 96,11 % | 97,22 % | 91,88 (0,020) | 96,88 % |
| `Strelka-V2` INT8 (BF16) | 210,8 MiB | 92,00 % | 0,0582 | 78,33 % | 98,33 % | 99,17 % | 94,17 % | 71,20 % | 96,11 % | 97,22 % | 91,88 (0,018) | 96,88 % |
| `Strelka-V2` live (RTX 3090, `IQ3_XXS`) | 214,5 MiB | 91,83 % | 0,1212 | 75,83 % | 99,17 % | 98,33 % | 95,00 % | 73,00 % | 95,56 % | no disponible | no disponible | no disponible |

Aceleración por empaquetado en un solo prefill:

| Benchmark | Preguntas por prefill | Prefills separados | Un solo prefill empaquetado | Aceleración | Exactitud |
|---|---:|---:|---:|---:|---:|
| `ru_enterprise` (4 preguntas por ticket) | 4,0 | 328,8 ms | 85,4 ms | 3,85x | 94,17 % (95,0 % live IQ3) |
| `cu_screen_triage` (visión) | 3,4 | 371,0 ms | 120,7 ms | 3,07x | 100,0 % |

Datos adicionales reportados: paridad de la versión live `IQ3_XXS` frente a BF16 de 70 GB con −0,17 pp en `eval_600` (`ECE = 0,0378`), +1,80 pp en `T1-RU` (`ECE = 0,1020`), 87,00 % en `cal_323` sobre 40 dominios (`ECE = 0,0294`), similitud coseno de la cabeza `H_cos` de 0,9119 de media y 0,9682 en el último token, y latencia de cabeza de 2,01 ms con `max |Δz| = 1e-6` en el binario `.sv2`.

## Requisitos de hardware

- VRAM del adaptador: 214,48 MiB en formato `.sv2` (211,95 MiB en disco) y 210,8 MiB para el bundle `.pt` en INT8; 410 MiB en FP16. A esto hay que sumar la memoria del backbone `Qwen4-35B-A3B`.
- El adaptador por sí solo cabe en cualquier GPU de consumo; el requisito real lo impone el backbone: la model card reporta el modo completo BF16 con unos 70 GB, mientras que la variante de 3 bits `IQ3_XXS` se sirvió íntegra en una única RTX 3090 (24 GB de VRAM).
- GPU de referencia en la evaluación: RTX 3090 con `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS` bajo `Strata v10`. No se aportan mediciones en A100, H100 ni RTX 4090.
- El modo servido se ejecuta sobre el runtime nativo CUDA `Strata v10` (ficheros `cuda/strelka_v2.{cu,hpp}` y `cuda/kordon_jev`), no se menciona soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia: 2,01 ms de cabeza en `.sv2`; 85,4 ms para un prefill empaquetado de 4 preguntas en `ru_enterprise`; 120,7 ms para 3,4 preguntas en `cu_screen_triage`. No se publica throughput en tokens por segundo.
- Determinismo: `max_diff = 0.000000` en cuatro ejecuciones consecutivas en el modo de 3 bits.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño extra | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Strelka-V2` | 35B / 3B activos en backbone MoE + 210,8 MiB adaptador | el del backbone `Qwen4-35B-A3B` (no disponible) | `eval_600` 92,00 %; `MMLU-Pro` 78,33 %; `ECE` 0,018 | Apache 2.0 | HF `wolframko/Strelka-V2` |
| `Strelka-V2-Box-60M` | 65,0 MiB (adaptador complementario único) | el del backbone | `eval_box IoU@50` 94,0 %; `ScreenSpot-v2 click` 95,62 %; `CU-Octopus` 100,0 % | Apache 2.0 | HF `wolframko/Strelka-V2-Box-60M` |
| `Strelka-S1-30M` (v1) | 29,5 MiB | el del backbone | `eval_600` 90,00 %; `T1-RU` 79,00 %; `A2UI+Safe` 100,0 %; `ECE` 0,023 | no disponible en la información proporcionada | HF `wolframko/Strelka-S1-30M` |
| `Clef-2` (independiente, BF16) | ~70 GiB | no disponible | `eval_600` 93,50 %; `MMLU-Pro` 87,50 %; `Brier` 0,0470; `RedTeam` 99,22 % | no disponible en la información proporcionada | no disponible |
| `T-Decision-1-27B` (independiente) | 51,96 GiB | no disponible | `eval_600` 88,73 %; `MMLU-Pro` 73,33 %; `Jev-Vis` 84,76 | no disponible en la información proporcionada | no disponible |

La ventaja de Strelka-V2 frente a `Clef-2` es de tamaño (210,8 MiB frente a ~70 GiB, unas 340 veces menor) y de coste de prefill empaquetado, a cambio de 1,5 pp menos en `eval_600` y 9,17 pp menos en `MMLU-Pro`. Frente a su predecesor `Strelka-S1-30M` gana en `eval_600` (+2,00 pp), `MMLU-Pro` (+9,16 pp), `T1-RU` (−7,80 pp), y en calibración de la versión cuantizada (`ECE` 0,018 frente a 0,023), pero pierde en `A2UI+Safe` (96,11 % frente a 100,0 %).

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el backbone `Qwen4-35B-A3B` y el runtime o loader proporcionados (`strelka_v2_joint.py`, `Strata v10`); cargarlo fuera de ese entorno exige respetar las correcciones de GDN documentadas (aislamiento de scratch y permutación de la cabeza V).
- Cobertura idiomática limitada a ruso e inglés; el resto de idiomas no están evaluados.
- Al ser de tipo System-One y no generar tokens de salida, no sirve para generación libre, redacción abierta ni diálogo; para eso hay que usar el backbone Qwen4 por separado.
- La exactitud cae en el modo cuantizado en algunas métricas: `Brier` pasa de 0,0582 en INT8 a 0,1212 en live `IQ3_XXS`, y `MMLU-Pro` baja de 78,33 % a 75,83 %. En `T1-RU`, la calibración empeora hasta `ECE = 0,1020`.
- El grounding en escritorio real es el punto más débil reportado: 64,58 % en Ubuntu Desktop AT-SPI, con un 52,5 % en VS Code, muy por debajo de los resultados de ScreenSpot-v2.
- Riesgo de alucinación no cuantificado de forma específica en la información proporcionada; la model card solo aporta métricas de calibración mediante `ECE` y `Brier`, no estudios de tasas de error factual.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar la licencia del backbone `Qwen4-35B-A3B` y del runtime `Strata v10`, que no se detallan en el repositorio.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta y el tamaño total declarado es de 0,5 GB, mientras que la model card describe ficheros que suman más de 280 MiB solo en pesos: conviene verificar la integridad del repositorio antes de usarlo en producción.
- Los resultados de benchmarks proceden del propio autor y no se ha publicado replicación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Strelka-V2
- Adaptador complementario de grounding: https://huggingface.co/wolframko/Strelka-V2-Box-60M
- Versión anterior de la familia: https://huggingface.co/wolframko/Strelka-S1-30M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper (PDF): ./paper/strelka_v2_paper.pdf
- Paper (LaTeX): ./paper/strelka_v2_paper.tex
- Paper (Markdown): ./paper/strelka_v2_paper.md
- Paquete arXiv: ./paper/strelka_v2_arxiv_bundle.tar.gz
- Código CUDA: `cuda/strelka_v2.{cu,hpp}` y `cuda/kordon_jev`
- Loader y cabeza en PyTorch: `strelka_v2_joint.py`
