# tirab/medgemma2-e4b-ctg-mlx-4bit

## Resumen

MedGemma 2 E4B-CTG (MLX 4-bit) es una cuantizacion de 4 bits para Apple Silicon del modelo multimodal medico MedGemma 2 E4B-CTG, un ajuste fino de dominio derivado de google/medgemma-2-E4B-it. Lo desarrolla Avi Barit (Department of Obstetrics and Gynaecology, University of the Witwatersrand, Johannesburgo), y esta especializado en la interpretacion de cardiotocografias (CTG) conforme a las guias FIGO 2015 y NICE NG229, con salida de clasificacion clinica y triaje obstetrico estructurado en JSON.

El modelo aborda dos fallos tipicos de los modelos multimodales sin ajustar sobre trazas CTG: la ceguera en la medicion geometrica de las rejillas termicas (1 cm/min, 20 bpm/cm) y la tendencia del RLHF a refugiarse en la categoria intermedia "Suspicious". Para ello se entreno con QLoRA sobre 4.097 ventanas multimodales de CTG equilibradas por clase y separadas estrictamente por embarazo, armonizadas a partir de 23.737 registros de acceso abierto.

La relevancia de esta ficha es doble: por un lado, demuestra que un ajuste fino pequeno (69,87 M de parametros entrenables) puede corregir sesgos sistematicos de un modelo medico de proposito general; por otro, ofrece una distribucion de 4 bits (4,8 GB, 5,22 bits por peso) ejecutable en portatiles con chip de Apple, lo que facilita prototipado clinico sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; ajuste QLoRA sobre MedGemma 2 E4B-it |
| Parametros totales | 7.941.100.874 (pesos safetensors); 69,87 M entrenables en el ajuste |
| Parametros activos | no disponible (no se documenta como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (5,22 bits por peso); pesos BF16 completos en el repo base tirab/medgemma2-e4b-ctg |
| Idiomas soportados | ingles (en) |
| Licencia | other — Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX); BF16 en PyTorch/Transformers/vLLM en el repo base |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-2-E4B-it, un modelo multimodal de la familia Gemma 4 que procesa imagen y texto, y se ajusta mediante QLoRA con rango r=32, alpha=64, sobre 259 capas Linear/proyector exactas. El entrenamiento consta de 2 epocas y 69,87 M de parametros entrenables. El conjunto de entrenamiento son 4.097 ventanas multimodales de CTG con reparto 1:1:1 entre clases, divididas estrictamente por embarazo para evitar fuga de pacientes, y armonizadas a partir de 23.737 registros de acceso abierto (JNU-CTG, CTU-UHB, FHRMA, UCI). Se pusieron en cuarentena permanente 12 partos intraparto de CTU-UHB con pH de cordon entre 6,87 y 7,38, que se usaron como conjunto de ablacion controlada.

La innovacion principal no es arquitectonica sino de adaptacion de dominio: el ajuste corrige la "ceguera de rejilla" ensenando al modelo a medir sobre la rejilla termica estandar y elimina el hedging de la categoria intermedia mediante ejemplos balanceados con caracteristicas patologicas explicitas. La cuantizacion MLX de 4 bits reduce el peso a 4,8 GB manteniendo, segun el autor, el rendimiento del modelo BF16 en el conjunto de ablacion. El modelo genera una justificacion clinica FIGO/NICE seguida de JSON estructurado con clasificacion y nivel de triaje.

## Capacidades

- Interpretacion de trazas CTG de 30 minutos en formato europeo/britanico de 1 cm/min, con clasificacion Normal, Suspicious o Pathological segun FIGO 2015 y NICE NG229.
- Generacion de racional clinico en texto seguido de salida JSON estructurada con figo_nice_classification y triage_acuity (L1_STAT_Immediate, L2_Emergent_10min, L3_Urgent_30min, L4_Low_Acuity_Routine).
- Medicion cuantitativa de linea base de FHR (MAE de 0,67 bpm en el conjunto de ablacion) y deteccion de desaceleraciones con puenteo de dropout.
- Entrada multimodal imagen-texto: acepta la imagen de la tira CTG junto con un prompt textual.
- Modo conversacional con plantilla de chat (apply_chat_template de mlx-vlm).
- Ejecucion 100% offline en Apple Silicon, sin llamadas a servicios externos.
- Capacidad de triaje obstetrico con niveles de acuity explicitos.

## Casos de uso

- Prototipado de soporte a la decision clinica en obstetricia: el modelo clasifica tiras CTG y propone un nivel de triaje, lo que permite construir interfaces de ayuda al clinico con validacion humana en el bucle.
- Formacion y simulacion educativa: residentes de obstetricia pueden contrastar su lectura de una CTG con la clasificacion FIGO/NICE del modelo y su racional, en un entorno offline.
- Investigacion retrospectiva sobre cohortes CTG: el modelo permite reclasificar grandes volumenes de trazas de acceso abierto (JNU-CTG, CTU-UHB, FHRMA, UCI) de forma reproducible y con salida JSON parseable.
- Auditoria de calidad de lecturas: comparar la clasificacion del modelo con la del clinico sobre las mismas tiras para detectar discrepancias sistematicas en la aplicacion de FIGO 2015.
- Desarrollo de pipelines de triaje automatizado en entornos con conectividad limitada: al ejecutarse en un portatil Apple Silicon sin red, encaja en escenarios de baja infraestructura.
- Evaluacion comparativa de modelos medicos: sirve como referencia de ajuste de dominio frente a MedGemma 2 E4B sin ajustar en tareas de medicion geometrica sobre rejillas.
- Integracion en herramientas de investigacion con mlx-vlm: el formato MLX y la API de generate permiten incorporar el modelo en cuadernos y scripts de analisis sin GPU dedicada.

## Benchmarks y rendimiento

Conjunto retenido de madres no vistas (n = 60, 20 por clase, sin solapamiento de pacientes, salida cruda del modelo):

| Metrica | MedGemma 2 E4B-CTG | IC 95% Clopper-Pearson |
|---|---|---|
| Exactitud exacta de 3 clases | 88,3% (53/60); 89,8% (53/59) sin truncamiento | 77,4–95,2% |
| Kappa de Cohen ponderada cuadratica | 0,92 (kappa sin ponderar 0,85) | — |
| Sensibilidad de cribado anormal (Suspicious/Pathological distinto de Normal) | 100,0% (40/40); 0/40 clasificadas como Normal | 91,2–100,0% |
| Recall exacto / PPV de Pathological | 80,0% (16/20) / 100,0% (16/16) | 56,3–94,3% |
| Recall de Suspicious | 95,0% (19/20) | 75,1–99,9% |
| Especificidad de Normal | 90,0% (18/20) | 68,3–98,8% |

Ablacion controlada sobre 12 tiras CTU-UHB intraparto con pH de cordon en cuarentena (pH 6,87–7,38):

| Configuracion | Exactitud 3 clases | Recall Pathological (pH 6,87–7,02) | Sensibilidad anormal | MAE de FHR basal | Latencia media (Apple M5) |
|---|---|---|---|---|---|
| Exp A: MedGemma 2 E4B sin ajustar (solo imagen) | 41,7% (5/12) | 0/4 (0%); la tira #1104 (pH 6,92) clasificada como Normal | 50,0% (4/8) | 6,33 bpm | 20,75 s |
| Exp B: sin ajustar + digitalizador PNG sin puenteo | 66,7% (8/12) | 1/4 (25%); fragmentacion por dropout y hedging | 100,0% (8/8) | 0,67 bpm | 20,75 s |
| Exp C: MedGemma 2 E4B-CTG (MLX 4-bit, crudo) | 100,0% (12/12) (Q de Cochran = 9,25, p = 0,0098) | 4/4 (100%) | 100,0% (8/8) | 0,67 bpm (Wilcoxon p = 0,0020) | 14,63 s (1,93 s de carga en GPU) |

## Requisitos de hardware

- VRAM/ memoria unificada: el repo ocupa 5,2 GB y los pesos cuantizados 4,8 GB a 5,22 bits por peso; en Apple Silicon se comparte memoria unificada, por lo que se recomienda al menos 8 GB libres.
- GPU recomendadas: Apple Silicon (validado en Apple M5); no se documenta soporte CUDA para esta version MLX. Para BF16 se dispone del repo tirab/medgemma2-e4b-ctg en PyTorch/Transformers/vLLM.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se aportan datos de encaje en RTX 4090 u otras GPU de consumo para el formato MLX.
- Opciones de despliegue: mlx-vlm (libreria declarada); el repo base BF16 soporta PyTorch, Transformers y vLLM.
- Latencia y throughput: latencia media de 14,63 s por inferencia en Apple M5 con 1,93 s de carga en GPU; el modelo sin ajustar tarda 20,75 s en la misma plataforma. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CTG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B-CTG (MLX 4-bit) | 7,94 B (69,87 M entrenables) | no disponible | 88,3% exactitud 3 clases; 100% sensibilidad anormal (n=60) | HAI-DEF | Hugging Face |
| MedGemma 2 E4B-CTG (BF16) | mismos pesos en BF16 | no disponible | mismos resultados del ajuste | HAI-DEF | Hugging Face |
| MedGemma 2 E4B-it sin ajustar | 7,94 B | no disponible | 41,7% exactitud 3 clases; 50% sensibilidad anormal (n=12) | HAI-DEF | Hugging Face (google) |
| MedGemma 2 E4B-it + digitalizador PNG | 7,94 B | no disponible | 66,7% exactitud 3 clases; 100% sensibilidad anormal (n=12) | HAI-DEF | no disponible como artefacto publicado |

## Limitaciones y advertencias

- No es un dispositivo medico homologado: el autor lo restringe a investigacion, simulacion educativa y prototipado de soporte a la decision con humano en el bucle; nunca como herramienta diagnostica autonoma.
- Entrenado y validado sobre tiras PNG digitales limpias a 1 cm/min en formato europeo/britanico; fotografias de movil de tiras impresas (inclinacion, reflejos, sombras, arrugas) o papel a 3 cm/min norteamericano requieren de-warping homografico, normalizacion de iluminacion, calibracion de velocidad de papel y control de confianza optico antes de uso clinico.
- Validacion retrospectiva: no se documentan resultados prospectivos multicentricos en la informacion disponible.
- Idioma limitado al ingles; no se declara soporte multilingue.
- Riesgo de alucinacion en la justificacion clinica y en las mediciones si la imagen no cumple las condiciones de entrenamiento.
- Licencia HAI-DEF con terminos especificos de Google para IA sanitaria; revisar las condiciones antes de cualquier uso comercial o clinico.
- El autor advierte que el modelo puede verse afectado por sesgos de los datasets de origen (JNU-CTG, CTU-UHB, FHRMA, UCI), cuya composicion poblacional no se detalla.
- La cuarentena de 12 partos con pH de cordon extremo reduce el riesgo de fuga, pero el tamano de la ablacion (n=12) limita la potencia estadistica de esas comparaciones.
- No se publican datos de longitud de contexto ni de rendimiento en GPU distintas de Apple Silicon para esta version MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- Pesos BF16 (PyTorch/Transformers/vLLM): https://huggingface.co/tirab/medgemma2-e4b-ctg
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Terminos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- ORCID del autor: https://orcid.org/0009-0007-2967-4825
