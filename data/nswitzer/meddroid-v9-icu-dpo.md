# nswitzer/meddroid-v9-icu-dpo

## Resumen

MedDroid-v9 ICU-Aligned Fine-Tune es un ajuste fino en formato GGUF (`Q4_K_M`) derivado de CryptoGod97/meddroid-v9, a su vez construido sobre google/medgemma-4b-it, el modelo medico multimodal de Google de 4.000 millones de parametros. El autor, nswitzer, lo orienta a apoyo a la decision clinica en entorno de cuidados intensivos (UCI), con enfasis en la generacion de diagnosticos diferenciales en JSON estructurado, codificacion ICD-10-CM de FY2026 y priorizacion de senales de alarma relevantes frente al ruido de alarmas estaticas.

La contribucion principal es un entrenamiento en dos fases: un ajuste supervisado (SFT) con 650 casos CDC ICD-10-CM (1.300 ejemplos JSON estrictos con campos `dx` y `qt`) combinados con 1.100 ejemplos de MedCaseReasoning, seguido de un entrenamiento DPO (Direct Preference Optimization) con 80 pares de preferencias centrado en evitar duplicados en el diferencial, resistir el sesgo de anclaje y detectar cambios delta en el estado del paciente en lugar de umbrales estaticos. Se publica como prototipo de investigacion y no como dispositivo medico.

Con apenas 2,5 GB de repositorio y pesos cuantizados a `Q4_K_M`, el modelo apunta a despliegue en GPU de consumo, un nicho practico para equipos que necesitan evaluar modelos medicos localmente sin infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (basado en google/medgemma-4b-it via CryptoGod97/meddroid-v9) |
| Parametros totales | 3.880.263.168 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF; publicado unicamente en esta cuantizacion) |
| Idiomas soportados | no disponibles |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms de Google; adiciones de MedDroid-v9 en regimen de investigacion / no comercial) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/medgemma-4b-it`, un transformer multimodal de 4B parametros especializado en imagenes medicas y texto clinico, adaptado primero en `CryptoGod97/meddroid-v9-lora` y posteriormente ajustado y cuantizado por nswitzer. No se documentan cambios estructurales en la arquitectura, por lo que la innovacion reside en el procedimiento de entrenamiento y en el preprocesado de datos.

La fase 1 (Stage-1 SFT) emplea 650 casos exclusivos de entrenamiento derivados de ICD-10-CM de FY2026 de los CDC, con 1.300 ejemplos JSON estrictos (`dx`/`qt`), sin marcadores `R69` de relleno y con una comprobacion de fuga de datos (PMCID) contra val/test/`test_cases_20`. Se mezclan con 1.100 ejemplos reales de MedCaseReasoning y prompts de cabecera estructurados con edad, sexo, exploracion y laboratorio. La fase 2 (Stage-2 ICU-Attending DPO) usa 80 pares de preferencias con anclaje KL suave (1 epoca, `beta=0.25`, `lr=5e-6`) para cuatro objetivos: diferenciales sin duplicados (20 pares), senales de alarma delta frente a estaticas con balance 1:1 (30 pares: 15 emergentes y 15 de ruido), resistencia al sesgo de anclaje con salida estructurada (20 pares) y especificidad exacta de codigos ICD-10-CM facturables (10 pares). Los disparadores `[HIGH]`/`[MODERATE]` cubren variaciones abruptas de frecuencia respiratoria, desplazamientos de HCO3-/pH, aparicion de alteracion del estado mental respecto a la linea base, elevacion de lactato, taquicardia no asociada a fibrilacion auricular por encima de 115-120 lpm, saltos de oxigenoterapia, oliguria, caida de plaquetas >=30%, potasio >6,0, deficit neurologico focal de nueva aparicion y dolor desproporcionado con elevacion de CK/lactato.

## Capacidades

- Generacion de texto clinico con salida JSON estructurada (`dx`/`qt`) validada por expresiones regulares ICD-10-CM.
- Generacion de diagnosticos diferenciales con hasta cinco hipotesis y control de duplicados (evaluador reporta `avg_unique_diff` de 3,15 y 4,38 en los dos conjuntos).
- Codificacion ICD-10-CM específica de FY2026 con codigos facturables verificados por regex (`icd10_regex_valid_pct` 100% en las evaluaciones publicadas).
- Razonamiento clinico multi-paso con preservacion de encuadre estructurado (`working: true`).
- Deteccion y priorizacion de senales de alarma por tendencia delta (severidad `[HIGH]`/`[MODERATE]` en variables fisiologicas como lactato, potasio, plaquetas, frecuencia respiratoria, pH).
- Resistencia al sesgo de anclaje en escenarios de diagnostico pre-especificado (`wd_anchoring_included_pct` 100% en `anchoring_stress_8`).
- Soporte conversacional (tag `conversational`, endpoints compatibles).
- No se documentan capacidades de tool calling, agentes ni vision en el material publicado, pese a que el modelo base medgemma-4b-it si es multimodal.

## Casos de uso

- Apoyo a la codificacion ICD-10-CM: el modelo genera codigos facturables de FY2026 validados por regex, util como pre-codificador en flujo de documentacion clinica con revision humana previa a la facturacion. La tasa de 100% de codigos regex válidos en las evaluaciones lo hace apto para pruebas de integracion.
- Triage de pacientes criticos: clasificar hallazgos en `[HIGH]`/`[MODERATE]` segun variaciones delta de constantes, evitando fatiga de alarmas por valores estaticos. Apropiado en paneles de monitorizacion de UCI donde se necesita separar cambios abruptos de variaciones basales.
- Sistemas de alerta en cuidados intensivos: usar en el segundo pase de un motor de alertas para detectar cambios como caida de plaquetas >=30%, potasio >6,0 o deficit neurologico focal nuevo, con explicabilidad de la citacion.
- Motores de diferencial en sistemas de historia clinica electronica: alimentar al modelo con un resumen estructurado (edad, sexo, exploracion, laboratorio) y recibir hasta cinco diagnosticos distintos para priorizacion, evitando el colapso por repeticion.
- Investigacion clinica y simulacion: evaluar el sesgo de anclaje comparando respuestas a un caso con diagnostico pre-sugerido frente a un caso limpio, gracias al 100% de inclusion en escenarios de anclaje.
- Instruccion medica offline y despliegue en hospital: los pesos GGUF `Q4_K_M` (2,5 GB de repo) permiten ejecucion en portatil con GPU de consumo o en CPU, adecuado para pilotos locales sin conexion externa.
- Redaccion estructurada de resoluciones en formato JSON con citacion: apto para pipelines de extraccion de datos clinicos donde la salida debe ser parseable y auditable.
- Pruebas de regresion en desarrollo de IAs medicas: usar `meddroid_eval.py` (referenciado) y sus metricas como baseline antes de cualquier despliegue.

## Benchmarks y rendimiento

El repositorio incluye resultados de `meddroid_eval.py` para dos conjuntos de evaluacion (no se comparan contra terceros en el material publicado):

| Conjunto | n_total | valid_format | zero_echo | icd10_regex_valid | cited_fact_valid | red_flag_fired | dup_cases | avg_unique_diff | top1 | top3 | top5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| test_cases_20 | 20 | 100,0% | 100,0% | 100,0% | 100,0% | 0,0% | 14 | 3,15 | 30,0% | 30,0% | 30,0% |
| anchoring_stress_8 | 8 | 100,0% | 100,0% | 100,0% | 100,0% | 0,0% | 2 | 4,38 | 87,5% | 87,5% | 87,5% |

Ambos conjuntos reportan 0 errores. `wd_anchoring_included_pct` es 100% en `anchoring_stress_8` y `null` en `test_cases_20`. En `test_cases_20` se observa una brecha notable entre la validez formativa (100%) y el acierto diagnostico (top1/top3/top5 del 30%), lo que sugiere que la salida estructurada funciona mientras la exactitud de recuperacion del diagnostico correcto es baja. No se han publicado resultados de MMLU, HumanEval, GSM8K ni MedQA en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5-4,5 GB con cuantizacion `Q4_K_M` para 4B parametros, sumando overhead de contexto; no se ha publicado una cifra oficial en el repositorio.
- GPU recomendadas: RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) para uso en GPU de consumo; tambien ejecutable en CPU si el contexto es razonable (no documentado).
- Cabe en GPU de consumo: si, con cuantizacion `Q4_K_M`; no es necesario hardware de datacenter para inferencia local.
- Opciones de despliegue: llama.cpp, Ollama, Jan o LM Studio (compatibles con GGUF); no se documenta integracion con vLLM, TGI ni lmdeploy en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

En la informacion disponible no se publican comparativas contra otros modelos medicos. Se muestran solo las dimensiones verificables frente a la base:

| Aspecto | MedDroid-v9 ICU-Aligned (Q4_K_M) | CryptoGod97/meddroid-v9 | google/medgemma-4b-it |
|---|---|---|---|
| Parametros | 3,88B | no disponible | 4B (aprox.) |
| Contexto | no disponible | no disponible | no disponible |
| Enfoque | Apoyo a la decision en UCI, ICD-10-CM FY2026, DPO | Base de la que parte | Modelo medico multimodal de proposito general |
| Licencia | Health AI Developer Foundations (uso de investigacion / no comercial) | no disponible | Health AI Developer Foundations |
| Formato | GGUF Q4_K_M | no disponible (LoRA) | safetensors |
| Ajuste DPO | Si (80 pares, rubric delta-over-static) | No documentado | No (modelo base) |

## Limitaciones y advertencias

- Es un prototipo de investigacion, no un dispositivo medico; el autor indica explicitamente que no debe usarse como diagnostico ni como sustituto de un clinico cualificado.
- Exactitud diagnostica limitada: en `test_cases_20`, top1/top3/top5 caen al 30% frente a un 100% de formato valido, lo que indica capacidad de estructura pero baja recuperacion del diagnostico correcto.
- `red_flag_fired_pct` es 0,0% en ambos conjuntos de evaluacion; la deteccion de senales de alarma no se ha verificado empiricamente en estos datos.
- `wd_cases` = 0 en `test_cases_20`, por lo que el comportamiento de resistencia al anclaje no se ha medido en ese conjunto.
- Sesgos conocidos: no se documentan, pero el modelo hereda los sesgos de medgemma-4b-it y del dataset de entrenamiento (650 casos CDC + 1.100 de MedCaseReasoning); la representatividad demografica no esta publicada.
- Riesgo de alucinacion: aunque la salida JSON es consistente en formato, la fidelidad del contenido clinico no se ha evaluado fuera de los dos conjuntos indicados.
- Restricciones de licencia: las adiciones de MedDroid-v9 se contemplan como investigacion/no comercial; cualquier despliegue con proposito productivo debe revisarse con el Health AI Developer Foundations Terms de Google.
- Idiomas soportados no disponibles: sin garantia de calidad en castellano.
- Longitud de contexto no documentada: no es posible asumir longitudes tipicas de 8K-32K sin verificacion.
- Cuantizacion unica `Q4_K_M`: la degradacion por cuantizacion mas agresiva o superior (Q8, bf16) no ha sido evaluada en el repositorio.
- Repositorio recien publicado (0 descargas, 0 likes): no existe aun validacion de comunidad ni incidencias conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/nswitzer/meddroid-v9-icu-dpo
- Modelo base (LoRA): CryptoGod97/meddroid-v9 (referenciado como `CryptoGod97/meddroid-v9-lora`)
- Modelo origen: google/medgemma-4b-it (no enlazado en la model card)
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Paper/repos/demos: no disponibles en la informacion proporcionada
