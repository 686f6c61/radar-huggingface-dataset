# YouxAI-Labs/youxai-apply-4b-bonsai2-lora

## Resumen

YouxAI Apply 4B LoRA es un adaptador PEFT LoRA de rango 32 (10 módulos, 116,30 MiB en FP16) desarrollado por YouxAI-Labs sobre el tronco ternario congelado prism-ml/Ternary-Bonsai-2-4B-gguf. Su propósito es especializar ese modelo de 4.000 millones de parámetros en tareas de búsqueda de empleo: extracción de JSON de candidaturas, adaptación de currículums, rellenado de formularios ATS y redacción de mensajes a reclutadores, todo ejecutándose de forma local en el navegador mediante WebGPU con el motor youxai-webgpu 0.4.0.

El adaptador se entrenó con 2 épocas (84 pasos, semilla 42) sobre un corpus sintético equilibrado de 672 filas y 651.835 tokens, con pérdida solo en el turno del asistente y longitud máxima de 3.072 tokens. El modelo base Qwen/Qwen3.5-4B aporta la arquitectura híbrida (incluye 72 módulos Gated DeltaNet), y el adaptador se aplica en espacio de activaciones sin rotar junto al tronco ternario rotado con Hadamard, lo que permite ejecutarlo en el tronco PTQ1_0 de 949,5 MB sin pérdida de precisión declarada.

Su relevancia radica en el nicho: demuestra que un adaptador de ~116 MiB puede mejorar de forma medible (hasta +21,67 puntos porcentuales en recruiter_outreach) a un modelo de 2B ya desplegado en el navegador, con verificación en vivo en Chrome WebGPU sobre Apple M1 y decodificación especulativa con un drafter MTP Q4_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (r=32, alpha=64) sobre tronco ternario híbrido Qwen3.5-4B con módulos Gated DeltaNet |
| Parametros totales | 4B (modelo base); adaptador de 121.950.976 bytes en safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | 3.072 tokens (max_len de entrenamiento y maxContext en el motor) |
| Tipos de cuantizacion | Tronco ternario PTQ1_0 (949,5 MB) y Q2_0; adaptador en FP16 y simulación Q4 g=32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (adapter_config.json + adapter_model.safetensors); tronco en GGUF |

## Arquitectura y entrenamiento

El adaptador es un PEFT LoRA con r=32, alpha=64, sin DoRA ni rsLoRA y con dropout 0,0, aplicado a los 10 módulos de proyección de las 32 capas del tronco (200 módulos lineales, 400 tensores). Entre ellos se incluyen 72 módulos Gated DeltaNet (in_proj_qkv, in_proj_z, out_proj) además de q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. El tronco base es prism-ml/Ternary-Bonsai-2-4B-gguf, un modelo ternario derivado de Qwen/Qwen3.5-4B con pesos rotados mediante Hadamard; el motor youxai-webgpu aplica el adaptador en espacio de activaciones sin rotar para mantener la compatibilidad.

El entrenamiento empleó una única semilla (seed=42), 2 épocas y 84 pasos con batch_seqs=16, tasa de aprendizaje coseno de 1,5e-4 y longitud máxima de 3.072 tokens, con pérdida calculada únicamente sobre las respuestas del asistente. El corpus es un conjunto sintético equilibrado de 672 filas (ninguna descartada, longitud máxima de secuencia de 2.264 tokens, 651.835 tokens totales). No se documenta uso de RLHF, DPO ni datos reales de candidaturas.

## Capacidades

- Extracción estructurada de JSON a partir de ofertas de empleo y currículums (jd_gap_json, ats_form_json).
- Adaptación de currículums a una oferta concreta (resume_tailoring).
- Redacción de mensajes de contacto a reclutadores (recruiter_outreach).
- Respuestas de criba o screening (screening_qa).
- Comportamiento anti-alucinación: 60/60 en la categoría anti_hallucination de Apply-Bench v2.
- Ejecución local en navegador mediante WebGPU, con carga y cambio en caliente del adaptador (947,1 ms de carga, 0,1 ms mediana en setActiveLora).
- Compatibilidad con decodificación especulativa MTP Q4_0 (42,52 tok/s frente a 31,71 tok/s sin drafter en Apple M1).
- Soporte de restauración de prefijo mediante OPFS para generación de campos JSON con prefijo compartido de 1.401 tokens.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso general; el alcance declarado es específico de tareas de candidatura.

## Casos de uso

- Rellenado automático de formularios ATS en el navegador: el adaptador genera los campos JSON del formulario a partir del currículum y la oferta, con 2.252,3 ms de mediana end-to-end para 6 campos sobre un prefijo compartido de 1.401 tokens, lo que permite integrarlo en una extensión de Chrome sin enviar datos a servidores.
- Extracción de requisitos y brechas de una oferta (jd_gap_json): el modelo compara currículum y descripción del puesto y devuelve un JSON con las carencias detectadas; aunque su precisión es la más baja de la suite (65,00%), sirve como primer filtro antes de la revisión humana.
- Redacción de mensajes a reclutadores: con un 96,67% de acierto en recruiter_outreach (frente al 75,00% del baseline 2B), es el caso de uso donde el adaptador aporta más valor, generando mensajes breves y anclados en la oferta.
- Adaptación de currículums por oferta: reescribe secciones del CV para alinear palabras clave con el puesto, con un 96,67% en F16 y un 98,33% en Q4 g=32, prácticamente a la par del baseline.
- Respuestas de criba para candidaturas: genera respuestas a preguntas de preselección (75,00% en F16), útil para preparar borradores que el candidato revisa antes de enviar.
- Asistente de candidatura totalmente local y privado: al ejecutarse en WebGPU con el tronco PTQ1_0 de 949,5 MB y el drafter de 1,017 GB, el currículum y la oferta nunca salen del dispositivo, lo que encaja con requisitos de privacidad de datos personales.
- Evaluación de calidad de pipelines de extracción JSON: el adaptador y su suite Apply-Bench v2 (360 ítems) sirven como banco de pruebas reproducible para medir regresiones al cambiar de cuantización o de motor.

## Benchmarks y rendimiento

Resultados declarados por el autor en Colab con bfloat16 y simulación Q4 g=32, comparados con el baseline desplegado YouxAI-Labs/youxai-apply-2b-webgpu-q4f16 (Apply-2B v2):

| Benchmark | Apply-2B v2 | Adaptador F16 | Adaptador Q4 g32 sim | Diferencia vs 2B v2 |
|---|---:|---:|---:|---|
| Apply-Bench v2 total (n=360) | 290/360 (80,56%) | 309/360 (85,83%) | 307/360 (85,28%) | +5,28 pp F16 (p=0,0226); +4,72 pp Q4 (p=0,0396) |
| anti_hallucination (n=60) | 56/60 (93,33%) | 60/60 (100,00%) | 60/60 (100,00%) | +6,67 pp |
| ats_form_json (n=60) | 49/60 (81,67%) | 49/60 (81,67%) | 49/60 (81,67%) | paridad |
| jd_gap_json (n=60) | 38/60 (63,33%) | 39/60 (65,00%) | 39/60 (65,00%) | +1,67 pp |
| recruiter_outreach (n=60) | 45/60 (75,00%) | 58/60 (96,67%) | 58/60 (96,67%) | +21,67 pp |
| resume_tailoring (n=60) | 59/60 (98,33%) | 58/60 (96,67%) | 59/60 (98,33%) | -1,67 pp F16 / paridad Q4 |
| screening_qa (n=60) | 43/60 (71,67%) | 45/60 (75,00%) | 42/60 (70,00%) | +3,33 pp F16 |
| Apply-Bench v1 total (n=200) | 161/200 (80,50%) | 176/200 (88,00%) | no ejecutado | +7,50 pp (p=0,0201) |
| Apply-Bench v1 YouxAI (n=120) | 97/120 (80,83%) | 102/120 (85,00%) | no ejecutado | +4,17 pp (p=0,3833) |
| Apply-Bench v1 General-80 (n=80) | 64/80 (80,00%) | 74/80 (92,50%) | no ejecutado | +12,50 pp (p=0,0213) |

Rendimiento en vivo en Chrome 159 con WebGPU sobre Apple M1 (youxai-webgpu 0.4.0, tronco PTQ1_0 + drafter MTP Q4_0, 0 errores de Dawn/device/consola, 0 llamadas WASM):

- Decodificación con MTP Q4_0 (K=1, 4 prompts, 3 rondas): 42,52 tok/s de media ON frente a 31,71 tok/s OFF, con un speedup mediano pareado de 1,381x y aceptación media de 0,854 (0,829 agrupada); 4/4 prompts con SHA-256 idéntico a OFF.
- Cambio en caliente (Base, Apply, DOM-PI, Base): 947,1 ms de carga del adaptador, 0,1 ms de mediana (0,4 ms máximo) en setActiveLora, restauración bit-exacta de Base en 5/5 ciclos.
- Restauración de prefijo OPFS + generateFields (6 campos JSON, prefijo compartido de 1.401 tokens): 2.252,3 ms de mediana end-to-end, 3/3 rondas con JSON válido y 6/6 flujos de campo con SHA-256 igual al modo individual.
- Límites por defecto de WebGPU 1.0 (deviceLimits: 'floor'): 0 errores, 0 WASM, 9/9 comprobaciones SHA-256 y JSON iguales al nivel rápido (2.273,95 ms en generateFields, 43,19 tok/s en apply-form, 35,80 tok/s en apply-cover).

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco ternario PTQ1_0 ocupa 949,5 MB en disco y el drafter MTP Q4_0 suma 1,017 GB conjuntos; el adaptador añade 116,30 MiB en FP16. No se publica una cifra explícita de VRAM en tiempo de ejecución.
- GPU recomendadas: el autor solo ha verificado en Apple M1 con Chrome 159 y WebGPU 1.0; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, al menos en Apple M1 (GPU integrada) con WebGPU; no se han verificado otras GPU de consumo.
- Opciones de despliegue: youxai-webgpu 0.4.0 (WebGPU, navegador) con loadGguf y loadLoraAdapter; el adaptador también es un PEFT LoRA estándar utilizable con bibliotecas PEFT/PyTorch sobre Qwen/Qwen3.5-4B, aunque el autor solo documenta el flujo WebGPU.
- Latencia y throughput: 42,52 tok/s con MTP ON y 31,71 tok/s OFF en Apple M1; 43,19 tok/s en apply-form y 35,80 tok/s en apply-cover con límites WebGPU 1.0 por defecto; 947,1 ms para cargar el adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Apply-Bench v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YouxAI Apply 4B LoRA (este) | 4B base + LoRA r=32 | 3.072 tokens | 309/360 (85,83%) F16; 307/360 (85,28%) Q4 sim | Apache 2.0 | Hugging Face, WebGPU |
| YouxAI-Labs/youxai-apply-2b-webgpu-q4f16 (Apply-2B v2) | 2B | no disponible | 290/360 (80,56%) | no disponible en la información | Hugging Face, WebGPU |
| prism-ml/Ternary-Bonsai-2-4B-gguf (tronco sin adaptador) | 4B | no disponible | no disponible | no disponible en la información | Hugging Face, GGUF |
| Qwen/Qwen3.5-4B (modelo original) | 4B | no disponible | no disponible | no disponible en la información | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables fuera de la suite propia del autor, por lo que la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Entrenamiento con una sola semilla (seed=42): no se ha medido la varianza entre semillas.
- Los benchmarks completos de calidad (Apply-Bench v2 de 360 ítems y v1 de 200) se ejecutaron en Colab con PyTorch bfloat16 y simulación Q4 g=32, no de extremo a extremo dentro de Chrome WebGPU; las pruebas en navegador solo verificaron corrección funcional y rendimiento.
- El corpus de entrenamiento es sintético (672 filas) y específico de candidaturas; el comportamiento fuera de ese dominio no está evaluado.
- jd_gap_json obtiene solo un 65,00% y screening_qa un 75,00% en F16: son las tareas más débiles y requieren supervisión humana.
- resume_tailoring empeora ligeramente en F16 (-1,67 pp) frente al baseline 2B, aunque iguala en Q4 g=32.
- No se documentan idiomas soportados; el corpus y las evaluaciones son en inglés, por lo que el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 se declara en la model card y en los metadatos, pero no se detallan restricciones adicionales del tronco prism-ml/Ternary-Bonsai-2-4B-gguf ni de Qwen/Qwen3.5-4B; conviene revisar ambas licencias antes de uso comercial.
- El adaptador depende de una versión concreta del motor (youxai-webgpu 0.4.0) y de un tronco GGUF concreto (PTQ1_0 o Q2_0 con SHA-256 específicos); otras combinaciones no están verificadas.
- Riesgo de alucinación: aunque la categoría anti_hallucination obtiene 60/60, el modelo puede inventar datos en currículums u ofertas fuera de la distribución de entrenamiento.
- El repo es pequeño (0,1 GB) y tiene 13 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/YouxAI-Labs/youxai-apply-4b-bonsai2-lora
- Modelo base ternario: https://huggingface.co/prism-ml/Ternary-Bonsai-2-4B-gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor WebGPU: https://github.com/Ar5en1c/youxai-webgpu
- Drafter MTP Q4_0: https://huggingface.co/YouxAI-Labs/bonsai-2-4b-mtp-q4-sideload
- Baseline Apply-2B v2: https://huggingface.co/YouxAI-Labs/youxai-apply-2b-webgpu-q4f16
