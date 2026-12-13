# tirab/medgemma2-e4b-ctg-mlx-4bit

## Resumen

MedGemma 2 E4B-CTG es una adaptación de dominio del modelo multimodal médico MedGemma 2 E4B-it de Google, cuantizada a 4 bits en formato MLX para su ejecución en Apple Silicon. La desarrolla Avi Barit, del Departamento de Obstetricia y Ginecología de la Universidad de Witwatersrand (Johannesburgo), y está especializada en la interpretación de cardiotocografías (CTG) y en el triaje obstétrico según las guías FIGO 2015 y NICE NG229. El modelo resuelve dos fallos documentados de los LLM multimodales sin ajustar en este dominio: la ceguera a las rejillas de medición térmica (1 cm/min, 20 lpm/cm) y la tendencia al hedging de la capa intermedia inducida por RLHF, que clasifica como "Suspicious" incluso cuando describe rasgos patológicos.

El ajuste se realizó mediante QLoRA (r=32, alpha=64, 259 capas Linear/proyector, 69,87 M de parámetros entrenables, 2 épocas) sobre 4.097 ventanas multimodales de CTG con partición estricta por embarazo y balance 1:1:1 entre clases, armonizadas a partir de 23.737 registros de acceso abierto (JNU-CTG, CTU-UHB, FHRMA, UCI). El resultado es un modelo de 7.941.100.874 parámetros totales (8B) que ocupa 5,2 GB en el repositorio y 4,8 GB en pesos cuantizados a 5,22 bits por peso.

Es relevante ahora porque demuestra que un modelo de 8B cuantizado a 4 bits puede ejecutarse íntegramente offline en hardware de consumo Apple (M5) con una latencia media de 14,63 s por inferencia, manteniendo un rendimiento clínico medido sobre madres no vistas (88,3% de exactitud en tres clases, kappa cuadrática ponderada de 0,92, sensibilidad anormal del 100%). No obstante, es estrictamente una herramienta de investigación y prototipado de apoyo a la decisión, no un dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto), base Gemma 4 / MedGemma 2 E4B |
| Parámetros totales | 7.941.100.874 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX (5,22 bits/peso); pesos BF16 completos disponibles en el repo base `tirab/medgemma2-e4b-ctg` |
| Idiomas soportados | en (inglés) |
| Licencia | other — Health AI Developer Foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (MLX), librería `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-2-E4B-it`, un transformer multimodal de la familia Gemma 4 orientado a imagen-texto, y se adapta mediante QLoRA con rango 32, alpha 64 y 69,87 M de parámetros entrenables sobre 259 capas Linear y proyector, durante 2 épocas. El conjunto de entrenamiento son 4.097 ventanas multimodales de CTG con partición estricta por embarazo (sin solapamiento de pacientes entre train y test) y balance 1:1:1 entre clases, armonizadas desde 23.737 registros de acceso abierto de las fuentes JNU-CTG, CTU-UHB, FHRMA y UCI. Se cuarentenaron de forma permanente 12 partos intraparto de CTU-UHB con pH de cordón entre 6,87 y 7,38, que se usan como conjunto de ablación controlada.

La innovación técnica principal es el ajuste específico para superar la ceguera geométrica ante rejillas térmicas de 1 cm/min y 20 lpm/cm, y para eliminar el hedging post-RLHF que empuja las predicciones hacia la clase intermedia. El modelo produce una clasificación FIGO/NICE de tres clases (Normal, Suspicious, Pathological) junto con una acuidad de triaje (L1_STAT_Immediate, L2_Emergent_10min, L3_Urgent_30min, L4_Low_Acuity_Routine) y una justificación clínica. La cuantización MLX a 4 bits (5,22 bits/peso) reduce el peso a 4,8 GB manteniendo el rendimiento clínico medido. El autor recomienda emparejar la tira renderizada a 1 cm/min con mediciones de forma de onda digitalizadas neutras (FHR basal en reposo, ancho de banda de oscilación mediano a 1 minuto, recuento de aceleraciones, duraciones y nadires de desaceleraciones con puenteo de dropout, y frecuencia de contracciones) para obtener la máxima precisión cuantitativa.

## Capacidades

- Generación de texto clínico y razonamiento estructurado sobre imágenes de CTG.
- Interpretación de tiras de cardiotocografía renderizadas digitalmente a 1 cm/min (formato europeo/UK FIGO).
- Clasificación de tres clases según FIGO 2015 / NICE NG229: Normal, Suspicious, Pathological.
- Asignación de acuidad de triaje obstétrico en cuatro niveles (L1 a L4).
- Salida estructurada en JSON con campos `figo_nice_classification` y `triage_acuity`.
- Medición cuantitativa de la FHR basal (MAE de 0,67 lpm en el conjunto de ablación).
- Detección de bradicardias prolongadas fragmentadas por dropout mediante puenteo de la señal.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Conversación multi-turno (etiqueta `conversational`).
- Ejecución 100% offline en Apple Silicon mediante MLX.
- Capacidades multilingües: solo inglés (en).

## Casos de uso

- Apoyo a la decisión clínica en obstetricia: el modelo recibe la imagen de una tira de CTG de 30 minutos y devuelve una clasificación FIGO/NICE junto con una justificación clínica, útil como segunda opinión en entornos con recursos limitados donde no hay especialista disponible de inmediato.
- Triaje obstétrico automatizado en urgencias: la asignación de acuidad L1-L4 permite priorizar la revisión de tiras en una sala de partos con múltiples monitorizaciones simultáneas, derivando los casos Pathological a revisión inmediata.
- Formación y simulación clínica: al ejecutarse offline en un portátil Apple Silicon, permite construir simuladores de interpretación de CTG para residentes sin depender de infraestructura cloud ni exponer datos de pacientes.
- Prototipado de investigación en interpretación automatizada de CTG: el modelo sirve como línea base ajustada frente a la que comparar variantes sin ajustar (el autor documenta una mejora de 41,7% a 100% de exactitud en el conjunto de ablación).
- Despliegue en dispositivos de borde: con 4,8 GB de pesos y 14,63 s de latencia media en un M5, es viable en portátiles y estaciones de trabajo Apple Silicon sin GPU dedicada, lo que facilita prototipos en entornos clínicos con conectividad limitada.
- Integración en pipelines de investigación con salida JSON: la respuesta estructurada con clasificación y acuidad permite alimentar sistemas de registro o alertas en estudios observacionales, siempre con revisión humana en el bucle.
- Análisis retrospectivo de cohortes: el modelo puede procesar lotes de tiras renderizadas para etiquetar fenotipos de CTG en estudios de investigación, con la advertencia de que no sustituye la lectura experta.

## Benchmarks y rendimiento

Madres no vistas en el conjunto de test (n = 60, 20 por clase, sin solapamiento de pacientes, salida cruda del modelo):

| Métrica | MedGemma 2 E4B-CTG | IC 95% Clopper-Pearson |
|---|---|---|
| Exactitud exacta en 3 clases | 88,3% (53/60) — 89,8% (53/59) sin truncamiento | 77,4–95,2% |
| Kappa de Cohen cuadrática ponderada | 0,92 (kappa no ponderada 0,85) | — |
| Sensibilidad de cribado anormal (Suspicious/Pathological ≠ Normal) | 100,0% (40/40), 0/40 clasificadas como Normal | 91,2–100,0% |
| Recall exacto / PPV de Pathological | 80,0% (16/20) / 100,0% (16/16) | 56,3–94,3% |
| Recall de Suspicious | 95,0% (19/20) | 75,1–99,9% |
| Especificidad de Normal | 90,0% (18/20) | 68,3–98,8% |

Ablación controlada sobre 12 tiras intraparto cuarentenadas de CTU-UHB (pH de cordón 6,87–7,38):

| Configuración | Exactitud 3 clases | Recall Pathological (pH 6,87–7,02) | Sensibilidad anormal | MAE FHR basal | Latencia media (Apple M5) |
|---|---|---|---|---|---|
| Exp A: MedGemma 2 E4B sin ajustar (solo imagen) | 41,7% (5/12) | 0/4 (0%) | 50,0% (4/8) | 6,33 lpm | 20,75 s |
| Exp B: sin ajustar + digitalizador PNG sin puenteo | 66,7% (8/12) | 1/4 (25%) | 100,0% (8/8) | 0,67 lpm | 20,75 s |
| Exp C: MedGemma 2 E4B-CTG (4-bit MLX, crudo) | 100,0% (12/12) (Q de Cochran = 9,25; p = 0,0098) | 4/4 (100%) | 100,0% (8/8) | 0,67 lpm (Wilcoxon p = 0,0020) | 14,63 s (1,93 s de carga en GPU) |

## Requisitos de hardware

- VRAM/espacio de pesos: 4,8 GB en cuantización 4-bit MLX (5,22 bits/peso); el repo ocupa 5,2 GB. La versión BF16 completa requiere aproximadamente 16 GB.
- Hardware objetivo: Apple Silicon con soporte MLX (validado en Apple M5). No está pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: Apple M-series (M1/M2/M3/M4/M5 y variantes Pro/Max/Ultra). No se documentan requisitos para A100, H100 ni RTX 4090 porque el formato MLX no las soporta.
- Cabe en GPU de consumo: sí, en cualquier Mac Apple Silicon con memoria unificada suficiente (16 GB o más recomendable).
- Opciones de despliegue: `mlx-vlm` (librería oficial del repo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta versión MLX; la versión BF16 del repo base `tirab/medgemma2-e4b-ctg` está pensada para PyTorch/Transformers/vLLM.
- Latencia medida: 14,63 s de media por inferencia (512 tokens máximos, temperatura 0,0) en Apple M5, incluyendo 1,93 s de carga del modelo en GPU. El modelo sin ajustar tarda 20,75 s en el mismo hardware.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en CTG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-CTG (4-bit MLX) | 7,94B | no disponible | 88,3% exactitud 3 clases; kappa 0,92; sensibilidad anormal 100% (n=60) | HAI-DEF | Hugging Face (MLX y BF16) |
| MedGemma 2 E4B-it sin ajustar | 7,94B | no disponible | 41,7% exactitud 3 clases; recall Pathological 0% (n=12) | HAI-DEF | Hugging Face (Google) |
| MedGemma 2 E4B sin ajustar + digitalizador PNG | 7,94B | no disponible | 66,7% exactitud 3 clases; recall Pathological 25% (n=12) | HAI-DEF | Hugging Face (Google) |

No se dispone de datos de benchmarks frente a otros modelos médicos multimodales (por ejemplo, variantes de LLaVA-Med o Med-Flamingo) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico autorizado: el autor lo declara estrictamente para investigación, simulación educativa y prototipado de apoyo a la decisión con humano en el bucle. Nunca debe usarse como herramienta diagnóstica autónoma ni como sustituto del juicio obstétrico a pie de cama.
- Entrenado y validado solo con tiras PNG renderizadas digitalmente y limpias a 1 cm/min (formato europeo/UK FIGO). No se ha validado con fotos de smartphone de tiras impresas (inclinación, brillos, sombras, pliegues) según la información disponible.
- Solo soporta inglés (en); no hay capacidades multilingües documentadas.
- Riesgo de alucinación inherente a los LLM: aunque el ajuste reduce el hedging, las justificaciones clínicas generadas deben verificarse siempre contra la tira original y las mediciones cuantitativas.
- La sensibilidad anormal del 100% se midió sobre n=40 en un conjunto de test pequeño (n=60); los intervalos de confianza son amplios (por ejemplo, recall de Pathological 56,3–94,3%) y el rendimiento en poblaciones más diversas no está establecido.
- Dependencia del emparejamiento con mediciones digitalizadas neutras para la máxima precisión (MAE de 0,67 lpm); sin ellas, el rendimiento cae (Exp A: MAE de 6,33 lpm).
- Licencia HAI-DEF con términos específicos de uso; es necesario revisar las condiciones para uso comercial y clínico antes de cualquier despliegue.
- Formato MLX exclusivo para Apple Silicon: no es desplegable en infraestructura NVIDIA/CUDA sin recurrir a la versión BF16 del repo base.
- El conjunto de entrenamiento se armonizó desde cuatro fuentes de acceso abierto (JNU-CTG, CTU-UHB, FHRMA, UCI); los sesgos de esas cohortes pueden propagarse al modelo.
- Latencia de 14,63 s por inferencia en M5: aceptable para prototipado, pero no para monitorización en tiempo real en sala de partos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- Pesos BF16 completos (PyTorch/Transformers/vLLM): https://huggingface.co/tirab/medgemma2-e4b-ctg
- Front-end óptico para fotos de CTG en smartphone (TinyCTGUNet v3, MLX): https://huggingface.co/tirab/ctg-photo-unet-mlx
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- ORCID del autor: https://orcid.org/0009-0007-2967-4825
