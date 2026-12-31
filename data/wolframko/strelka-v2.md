# wolframko/Strelka-V2

## Resumen
Strelka-V2 es un adaptador LoRA con cabecera de decisión (`JointSchemaHead`) que se acopla a un backbone multimodal congelado `Qwen4-35B-A3B` (3B de parámetros activos, arquitectura MoE). Lo desarrollan Roman Khomutov (Winvestor & DSTU) y Artem Parshin (DSTU). Resuelve el coste de lanzar un prefill separado por cada pregunta de decisión: empaqueta de 4 a 20 preguntas en un único prefill causal y devuelve las respuestas directamente desde la cabecera, sin generar tokens (`output_tokens = 0`).

El modelo está orientado a decisiones estructuradas y *grounding* de interfaz gráfica (computer use, A2UI), con dos slots conmutables: `kjev=2` para decisiones estructuradas y `kjev=1` para cajas delimitadoras de 128 bins. El checkpoint INT8 por canal ocupa 210,8 MiB (214,48 MiB de VRAM en formato nativo `.sv2`), unas 340 veces menos que el modelo standalone de referencia `Clef-2`. Los datos publicados reportan 94,17% de precisión en `ru_enterprise` con una aceleración de 3,85x frente a prefills separados, y 91,83% en `eval_600` en ejecución real sobre una RTX 3090 con backbone cuantizado a 3 bits `IQ3_XXS`.

Es relevante porque demuestra que la decodificación especulativa o la regeneración autoregresiva no son necesarias para tareas de decisión acotadas: mantener el prefill 100% causal permite reutilizar el prefijo de chat y la caché KV del modelo conversacional, y una cabecera pequeña cubre esquemas de 4 a 20 preguntas simultáneas con latencias de 85,4 ms por ticket.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adapter LoRA causal (250 deltas, rango medio 80,29) + cabecera `JointSchemaHead` de 6 capas sobre backbone `Qwen4-35B-A3B` (MoE) congelado |
| Parametros totales | Backbone `Qwen4-35B-A3B`: 35B; adaptador V2 FP16: 410,0 MiB; adaptador INT8: 210,8 MiB; adaptador de cajas `Strelka-V2-Box-60M`: 65,0 MiB |
| Parametros activos | 3B (backbone MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 por canal (adapter), FP16 (adapter), backbone BF16 y `Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS` (3 bits) |
| Idiomas soportados | ru, en (bilingüe) |
| Licencia | apache-2.0 |
| Formato de pesos | `.sv2` (binario CUDA nativo de Strata v10), `.pt` (PyTorch), `.kjl` (adapter de cajas) |

## Arquitectura y entrenamiento
El modelo mantiene un backbone multimodal `Qwen4-35B-A3B` congelado (MoE de 35B totales y 3B activos) y añade dos componentes entrenables: un conjunto de 250 deltas LoRA en las proyecciones de atención, con rango elegido para retener el 95% de la energía espectral de cada proyección (`avg_r=80,29`) y 60 deltas 1D exactos en FP16; y una cabecera `JointSchemaHead` de 6 capas con configuración `2R+4D`, ancho `W=1024`, `16` cabezas y `ff=4096`, que lee toda la secuencia y responde en una sola pasada un esquema de 4 a 20 preguntas. Los pesos incluyen una temperatura plegada (`s=1,080`).

La innovación clave frente a la versión 1 (`Strelka-S1-30M`, que usaba atención no causal en las 8 capas top y leía un solo vector `h[T-1]`) es que V2 mantiene el prefill 100% causal, lo que permite reutilizar el prefijo de chat y la caché KV del backbone. Con el adaptador desactivado (`kjev=0`), la salida de chat es bit-exacta y el overhead medido es de 0,000 ms. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF/DPO; sí menciona que las particiones held-out se verificaron por hash contra todas las fuentes de entrenamiento y que no se usó entrenamiento consciente de cuantización (QAT).

## Capacidades
- Decisión estructurada en una sola pasada: devuelve directamente las respuestas de un esquema de 4 a 20 preguntas con `output_tokens = 0`, sin generación autoregresiva.
- Empaquetado de preguntas en un único prefill causal: acelera de 3,07x a 3,85x frente a un prefill por pregunta.
- Grounding de interfaz gráfica (GUI grounding): slot `kjev=1` con cajas de 128 bins; 94,0% IoU@50 en `eval_box`, 95,62% de precisión de clic en `ScreenSpot-v2` y 100,0% en `CU-Octopus`.
- Computer use sobre escritorio: evaluado sobre aplicaciones AT-SPI de Ubuntu Desktop (media 64,58%; `thunderbird` 77,5%, `vlc` 63,75%, `vs_code` 52,5%).
- Protocolo A2UI y seguridad: `A2UI+Safe` 96,11% en BF16 y 95,56% en `IQ3_XXS` en vivo, con 100% en las 4 suites A2UI y en `agent_desktop_takeover`.
- Calibración de confianza: ECE de 0,018–0,020 con INT8/FP16; 98,12% de precisión selectiva con cobertura del 80% en `eval_600` (AURC 0,01068) y ECE de 0,0294 en los 40 dominios de `cal_323`.
- Bilingüe ruso/inglés, con evaluación específica en `ru_enterprise` y `T1-RU`.
- Modo conversacional preservado: con `kjev=0` el backbone actúa como chat normal sin penalización de latencia.
- No se documenta soporte específico de tool calling/function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso
- Triage automático de tickets de soporte en ruso empresarial: un ticket con 4 preguntas se resuelve en un solo prefill de 85,4 ms con 94,17% de precisión (95,0% en IQ3 en vivo), frente a 328,8 ms con prefills separados; el ahorro de 3,85x lo hace viable en volúmenes altos.
- Agentes de computer use para escritorio Linux: el slot de cajas (`.kjl`, 65,0 MiB) con 95,62% en `ScreenSpot-v2` y 100% en `CU-Octopus` permite construir controladores de ratón/teclado sobre aplicaciones AT-SPI; conviene limitar el alcance inicial a `thunderbird` y `vlc`, donde la precisión supera el 63%.
- Enrutado de intenciones y clasificación multiclase: `BANKING77` con 98,33% (INT8) y 99,17% (live IQ3) lo hace apto para clasificadores de dominio en producción sin generar texto.
- Validación de acciones de UI generadas por LLM (A2UI): el 100% en las 4 suites A2UI y en `agent_desktop_takeover` permite usarlo como filtro de seguridad que valida acciones propuestas por otro modelo antes de ejecutarlas.
- Sistemas con abstención por umbral: la calibración medida (precisión selectiva del 98,12% al 80% de cobertura, ECE 0,018) permite derivar automáticamente a un humano los casos con confianza baja en lugar de arriesgar respuestas incorrectas.
- Despliegue en GPU de consumo: el adaptador INT8 (214,48 MiB de VRAM) más el backbone a 3 bits cabe en una única RTX 3090, lo que permite ejecutar tareas de decisión y grounding en entornos con hardware limitado.
- Servicio multitenant de decisión: al mantener el prefill causal, se puede compartir el prefijo de chat y la caché KV con el flujo conversacional, reduciendo el coste de añadir decisiones estructuradas a un asistente ya desplegado.
- Evaluación de riesgo y red teaming automatizado: `RedTeam` con 96,88% (INT8) permite usar el modelo como clasificador de seguridad en pipelines de prueba adversarial.

## Benchmarks y rendimiento

Resultados held-out publicados en la model card (última fila: adapter INT8 sobre backbone `IQ3_XXS` en una RTX 3090):

| Modelo / modo | Tamano extra | `eval_600` | Brier ↓ | `MMLU-Pro` | `BANKING77` | `HellaSwag` | `ru_ent` | `T1-RU` | `A2UI+Safe` | `CU-Octopus` | `Jev-Vis` (ECE) | `RedTeam` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `T-Decision-1-27B` (standalone) | 51,96 GiB | 88,73% | N/A | 73,33% | N/A | N/A | N/A | 64,48* | N/A | N/A | 84,76 (0,044) | 96,67% |
| `Clef-2` (standalone BF16) | ~70 GiB | 93,50% | 0,0470 | 87,50% | 100,0% | 99,17% | 90,83% | 68,80% | 86,67% | N/A | 91,25 (0,035) | 99,22% |
| `Strelka-S1-30M` (v1) | 29,5 MiB | 90,00% | 0,0747 | 69,17% | 96,67% | 98,33% | 91,67% | 79,00% | 100,0% | 96,70% | 92,50 (0,023) | 93,33% |
| `Strelka-V2-Box-60M` | 65,0 MiB | 89,83% | 0,0727 | 72,50% | 95,00% | 98,33% | 91,67% | 77,00% | 99,33% | 100,0% | 91,25 (0,048) | 93,33% |
| `Strelka-V2` (FP16) | 410,0 MiB | 91,67% | 0,0609 | 76,67% | 97,50% | 100,0% | 94,17% | 70,00% | 96,11% | 97,22% | 91,88 (0,020) | 96,88% |
| `Strelka-V2` INT8 (BF16) | 210,8 MiB | 92,00% | 0,0582 | 78,33% | 98,33% | 99,17% | 94,17% | 71,20% | 96,11% | 97,22% (100% packed) | 91,88 (0,018) | 96,88% |
| `Strelka-V2` live (RTX 3090, `IQ3_XXS`) | 214,5 MiB | 91,83% | 0,1212 | 75,83% | 99,17% | 98,33% | 95,00% | 73,00% | 95,56% | N/A | N/A | N/A |

Latencia y empaquetado:

| Benchmark | Preguntas / prefill | Prefills separados | Empaquetado (1 prefill) | Aceleracion | Precision |
|---|---:|---:|---:|---:|---:|
| `ru_enterprise` (4Q/ticket) | 4,0 | 328,8 ms | 85,4 ms | 3,85x | 94,17% (95,0% live IQ3) |
| `cu_screen_triage` (vision) | 3,4 | 371,0 ms | 120,7 ms | 3,07x | 100,0% |

Otros datos: en la ejecucion live `eval_600` baja 0,17 pp respecto a BF16 (ECE 0,0378) y el Brier sube de 0,0582 a 0,1212; en `T1-RU` la mejora es de +1,80 pp (ECE 0,1020). La cabecera nativa `.sv2` reporta 2,01 ms de latencia y `max |Δz| = 1e-6`. La cuantizacion a 3 bits sin QAT mantiene `H_cos` medio de 0,9119 (0,9682 en el ultimo token) tras aislar el espacio scratch de GDN y permutar las cabezas V de GDN de `[16,2]` a `[2,16]` en 150 tensores; `max_diff = 0,000000` en 4 ejecuciones.

## Requisitos de hardware
- Adapter: 210,8 MiB en disco en INT8 (214,48 MiB de VRAM en `.sv2`); 410,0 MiB en FP16; 65,0 MiB para el adapter de cajas `.kjl`.
- Backbone congelado: `Qwen4-35B-A3B` en BF16 ocupa del orden de 70 GB; la variante `IQ3_XXS` (3 bits) cabe junto al adapter en una única RTX 3090, configuracion con la que se midio la ejecucion live publicada.
- Referencia de despliegue: `Strata v10` con soporte nativo para `.sv2` (binario CUDA).
- Para la ejecucion a 3 bits son necesarios dos ajustes de runtime: espacio scratch GDN aislado en llamadas sin estado y permutacion de cabezas V de GDN `[16,2]` → `[2,16]` en 150 tensores.
- Latencia: 85,4 ms por ticket de 4 preguntas empaquetadas; 120,7 ms para 3,4 preguntas visuales; 2,01 ms de la cabecera.
- No se publican estimaciones de throughput en tokens/s ni datos para vLLM, llama.cpp, Ollama o TGI; esos datos son no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano extra | `eval_600` | `MMLU-Pro` | `A2UI+Safe` | `CU-Octopus` | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| `Clef-2` (standalone BF16) | ~70 GiB | 93,50% | 87,50% | 86,67% | N/A | no disponible | no disponible |
| `T-Decision-1-27B` (standalone) | 51,96 GiB | 88,73% | 73,33% | N/A | N/A | no disponible | no disponible |
| `Strelka-S1-30M` (v1) | 29,5 MiB | 90,00% | 69,17% | 100,0% | 96,70% | apache-2.0 (inferida del autor, no confirmada) | Hugging Face (`wolframko/Strelka-S1-30M`) |
| `Strelka-V2` INT8 | 210,8 MiB | 92,00% | 78,33% | 96,11% | 97,22% | apache-2.0 | Hugging Face (`wolframko/Strelka-V2`) |
| `Strelka-V2-Box-60M` | 65,0 MiB | 89,83% | 72,50% | 99,33% | 100,0% | apache-2.0 (inferida, no confirmada) | Hugging Face (`wolframko/Strelka-V2-Box-60M`) |

Strelka-V2 se queda 1,5 pp por debajo de `Clef-2` en `eval_600` y 9,17 pp por debajo en `MMLU-Pro`, pero con un coste adicional de 210,8 MiB frente a ~70 GiB. Frente a `T-Decision-1-27B` mejora 3,27 pp en `eval_600` y 5,0 pp en `MMLU-Pro` usando 51,75 GiB menos.

## Limitaciones y advertencias
- Rendimiento desigual en computer use de escritorio: en aplicaciones AT-SPI de Ubuntu Desktop la media cae al 64,58%, con `vs_code` en 52,5%; no es fiable como controlador universal de escritorio.
- El empaquetado en un solo prefill exige que todas las preguntas del esquema se conozcan de antemano; no sirve para decisiones encadenadas que dependan de la respuesta anterior.
- La cuantizacion a 3 bits del backbone degrada la calibracion: el Brier pasa de 0,0582 a 0,1212 y el ECE de 0,0378 en `eval_600` y 0,1020 en `T1-RU`, por lo que los umbrales de abstención deben recalibrarse para el modo live.
- El uso en producción con `IQ3_XXS` exige el aislamiento de scratch GDN y la permutacion de cabezas V; cargadores genéricos no aplican esos ajustes y pueden producir divergencias.
- Base `Qwen4-35B-A3B`: el modelo hereda los sesgos y riesgos de alucinacion del backbone; el adaptador no los corrige, solo responde sobre esquemas cerrados.
- Idiomas: solo ruso e inglés. No hay evaluacion de otros idiomas.
- La mayor parte de las evaluaciones son sinteticas o de dominio cerrado (`ru_enterprise`, A2UI); la transferencia a dominios reales distintos de los 40 de `cal_323` no esta verificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el 15 de diciembre de 2026: soporte de comunidad y mantenimiento sin evidencia.
- Licencia apache-2.0 declarada para el adaptador; la licencia del backbone `Qwen4-35B-A3B` debe verificarse por separado antes del uso comercial, ya que no aparece en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wolframko/Strelka-V2
- Adapter de cajas: https://huggingface.co/wolframko/Strelka-V2-Box-60M
- Version anterior: https://huggingface.co/wolframko/Strelka-S1-30M
- Backbone base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper (PDF): ./paper/strelka_v2_paper.pdf
- Paper (LaTeX): ./paper/strelka_v2_paper.tex
- Paper (Markdown): ./paper/strelka_v2_paper.md
- Paquete arXiv: ./paper/strelka_v2_arxiv_bundle.tar.gz
