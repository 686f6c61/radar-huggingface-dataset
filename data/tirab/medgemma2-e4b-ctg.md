# tirab/medgemma2-e4b-ctg

## Resumen

MedGemma 2 E4B-CTG es un ajuste fino multimodal de dominio médico construido sobre `google/medgemma-2-E4B-it`, el modelo de fundamento médico de Google basado en la arquitectura Gemma 4. Lo desarrolla Avi Barit, del Departamento de Obstetricia y Ginecología de la Universidad de Witwatersrand (Johannesburgo), y está especializado en la interpretación de cardiotocografía (CTG) conforme a las guías FIGO 2015 y NICE NG229, además de triaje obstétrico. El modelo recibe una tira de CTG renderizada como imagen y devuelve una clasificación clínica estructurada (Normal, Suspicious o Pathological) junto con un nivel de acuity de triaje.

El problema que aborda es concreto: la lectura de CTG es subjetiva y varía entre clínicos, y los modelos médicos generalistas no interpretan bien estas tiras sin un ajuste específico. El autor reporta que el modelo base sin ajustar acierta solo el 41,7% de una muestra controlada de 12 tiras, mientras que este ajuste alcanza el 100% en esa misma muestra. El modelo tiene 8,01B parámetros totales con aproximadamente 4B activos (arquitectura MoE), se distribuye en BF16 Safetensors (15 GB) y dispone de una cuantización MLX de 4 bits (4,8 GB) para Apple Silicon.

La relevancia actual radica en que demuestra un patrón de adaptación de dominio barato y reproducible: QLoRA sobre un modelo médico abierto, con solo un 0,87% de parámetros entrenables, y una validación estricta por separación de pacientes. No obstante, se trata de un artefacto de investigación, no de un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), image-text-to-text, con mezcla de expertos |
| Parametros totales | 8,01B |
| Parametros activos | ~4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (completo); MLX 4 bits (4,8 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use) |
| Formato de pesos | safetensors (BF16); MLX para la versión cuantizada |
| Modelo base | google/medgemma-2-E4B-it |
| Metodo de ajuste | QLoRA (r=32, alpha=64, dropout 0.05) |
| Parametros entrenables | 69.869.568 (0,87%) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gemma 4 multimodal del modelo base: un backbone de lenguaje con mezcla de expertos (8,01B totales, ~4B activos) más un proyector multimodal que conecta las representaciones visuales con el espacio del lenguaje. El ajuste se realizó con QLoRA sobre 259 capas `torch.nn.Linear`/`Linear4bit` repartidas entre el backbone de lenguaje y el proyector multimodal, con r=32, alpha=64 y dropout de 0,05. El entrenamiento consistió en 2 épocas y 414 pasos sobre una NVIDIA L4, tras lo cual los adaptadores se fusionaron de vuelta a pesos BF16 completos en Safetensors.

Los datos de entrenamiento se construyeron armonizando 23.737 registros de CTG de acceso abierto (JNU-CTG, CTU-UHB, FHRMA y UCI) en 4.097 ventanas multimodales de 30 minutos, con partición estricta por embarazo y balanceo de clases 1:1:1 (3.304 de entrenamiento, 409 de validación, 384 de prueba). Se pusieron en cuarentena 12 partos intraparto de CTU-UHB con pH de cordón entre 6,87 y 7,38, que se usaron después como conjunto de ablación controlada. La pérdida de validación sobre 409 madres no vistas descendió de forma monótona (0,00378 → 0,00313 → 0,00252). No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Interpretación de tiras de cardiotocografía de 30 minutos renderizadas digitalmente a 1 cm/min (formato europeo/UK), con clasificación FIGO 2015 / NICE NG229 en tres clases: Normal, Suspicious y Pathological.
- Asignación de nivel de triaje obstétrico: L1_STAT_Immediate, L2_Emergent_10min, L3_Urgent_30min y L4_Low_Acuity_Routine.
- Generación de una justificación clínica concisa seguida de salida JSON estructurada, lo que facilita su integración en pipelines.
- Estimación de la línea base de frecuencia cardíaca fetal (FHR), con un error absoluto medio de 0,67 bpm en el conjunto de ablación.
- Procesamiento multimodal imagen-texto: acepta la imagen de la tira junto con una instrucción textual en el mismo turno.
- Conversación multi-turno mediante plantilla de chat de tipo conversacional.
- Capacidades generales heredadas del modelo base (razonamiento médico, texto), aunque no se documentan explícitamente en la información disponible.
- No se documenta soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Triaje obstétrico asistido en investigación: el modelo clasifica la tira en Normal/Suspicious/Pathological y propone un nivel de acuity, lo que permite estudiar cómo se comportaría un sistema de apoyo a la decisión antes de validarlo clínicamente.
- Segunda lectura automatizada en estudios retrospectivos: procesar cohortes históricas de CTG para comparar la clasificación del modelo con los desenlaces neonatales registrados (pH de cordón, Apgar) y detectar discrepancias.
- Formación y simulación clínica: generar justificaciones FIGO/NICE sobre tiras de ejemplo para que residentes comparen su lectura con la del modelo en un entorno educativo.
- Prototipado de sistemas de alerta: integrar la salida JSON estructurada en un prototipo que marque tiras sospechosas para revisión humana prioritaria, usando el campo `triage_acuity` como señal de ordenación.
- Investigación en equidad y variabilidad: medir la concordancia del modelo frente a distintos observadores y estudiar si la clasificación es estable entre subgrupos de la cohorte.
- Evaluación de pipelines de digitalización: comparar el rendimiento con tiras renderizadas limpias frente a fotos de papel, para cuantificar la degradación que introduce la captura con smartphone (el autor advierte de que el modelo se entrenó solo con tiras digitales limpias).
- Despliegue local en portátil Mac: la versión MLX de 4 bits (4,8 GB) permite ejecutar el modelo en Apple Silicon sin conexión, útil para demos y prototipos en entornos con restricciones de red.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre madres no vistas (n=60, 20 por clase, sin solapamiento de pacientes, salida cruda del modelo):

| Metrica | MedGemma 2 E4B-CTG | IC 95% Clopper-Pearson |
|---|---|---|
| Exactitud exacta 3 clases | 88,3% (53/60); 89,8% (53/59) sin truncar | 77,4–95,2% |
| Kappa de Cohen ponderada cuadrática | 0,92 (kappa sin ponderar 0,85) | — |
| Sensibilidad de cribado anormal | 100,0% (40/40) | 91,2–100,0% |
| Recall exacto Pathological / PPV | 80,0% (16/20) / 100,0% (16/16) | 56,3–94,3% |
| Recall Suspicious | 95,0% (19/20) | 75,1–99,9% |
| Especificidad Normal | 90,0% (18/20) | 68,3–98,8% |

Ablación controlada sobre 12 tiras intraparto de CTU-UHB con pH de cordón 6,87–7,38:

| Configuracion | Exactitud 3 clases | Recall Pathological (pH 6,87–7,02) | Sensibilidad anormal | MAE FHR base |
|---|---|---|---|---|
| A: MedGemma 2 E4B sin ajustar (solo imagen) | 41,7% (5/12) | 0/4 (0%) | 50,0% (4/8) | 6,33 bpm |
| B: Sin ajustar + digitalizador PNG sin puente | 66,7% (8/12) | 1/4 (25%) | 100,0% (8/8) | 0,67 bpm |
| C: MedGemma 2 E4B-CTG (crudo) | 100,0% (12/12); Q de Cochran p=0,0098 | 4/4 (100%) | 100,0% (8/8) | 0,67 bpm (Wilcoxon p=0,0020) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16–18 GB considerando pesos (15 GB) y overhead de activaciones y caché.
- VRAM estimada en MLX 4 bits: unos 4,8 GB de pesos, más overhead; apto para portátiles Mac con Apple Silicon.
- GPU recomendadas: NVIDIA L4 (usada en el entrenamiento) para BF16; A100 o H100 para mayor throughput; RTX 4090 (24 GB) puede alojar la versión BF16 completa.
- Cabe en GPU de consumo: sí, en RTX 4090 con BF16; en GPUs de 8–12 GB solo mediante cuantización (no se documentan GGUF en la información disponible).
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `device_map="auto"`; MLX para Apple Silicon. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-CTG (este) | 8,01B totales / ~4B activos | no disponible | CTG FIGO/NICE | HAI-DEF | Hugging Face |
| google/medgemma-2-E4B-it | 8,01B totales / ~4B activos | no disponible | Médico general multimodal | HAI-DEF | Hugging Face |
| MedGemma 2 E4B sin ajustar (ablación) | 8,01B totales / ~4B activos | no disponible | Médico general, sin especialización CTG | HAI-DEF | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos especializados en CTG en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico homologado: el autor lo restringe explícitamente a investigación, simulación educativa y prototipado de apoyo a la decisión con humano en el bucle. No debe usarse como herramienta diagnóstica autónoma ni como sustituto del juicio obstétrico a pie de cama.
- Entrenado y validado solo con tiras PNG digitales limpias a 1 cm/min (formato europeo/UK). Las fotos de smartphone de tiras impresas (perspectiva, sombras, reflejos, arrugas) y las tiras a 3 cm/min (formato norteamericano) quedan fuera del dominio de entrenamiento y degradan el rendimiento.
- El conjunto de prueba es pequeño (60 madres no vistas; 12 tiras en la ablación), con intervalos de confianza amplios en varias métricas (por ejemplo, especificidad Normal 68,3–98,8%).
- Riesgo de alucinación clínica: el modelo genera justificaciones textuales que pueden sonar plausibles sin estar respaldadas por la imagen; requiere validación humana.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Licencia HAI-DEF: impone términos específicos de uso (Google Health AI Developer Foundations); es necesario revisar las condiciones para uso comercial y clínico antes de cualquier despliegue.
- No se documentan sesgos demográficos evaluados; la composición de las cohortes de origen (JNU-CTG, CTU-UHB, FHRMA, UCI) condiciona la generalización.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño reportado es de 0,0 GB pese a que la model card indica 15 GB de pesos; conviene verificar la integridad de los artefactos antes de usarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/medgemma2-e4b-ctg
- Versión MLX 4 bits: https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- ORCID del autor: https://orcid.org/0009-0007-2967-4825
