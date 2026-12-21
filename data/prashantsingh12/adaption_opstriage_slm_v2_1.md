# prashantsingh12/adaption_opstriage_slm_v2_1

## Resumen

`adaption_opstriage_slm_v2_1` es un adaptador LoRA publicado por Prashant Kumar Singh (usuario `prashantsingh12`) sobre el modelo base `Qwen/Qwen3-4B-Base`. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma Adaption AutoScientist para especializar el modelo en triaje de incidentes de infraestructura TI empresarial: clasificacion de prioridad, identificacion de causa raiz probable, correlacion de alertas, evaluacion de impacto de negocio y generacion de recomendaciones de escalado.

El proyecto, denominado OpsTriage-SLM v2.1, es un prototipo de investigacion orientado a equipos NOC (Network Operations Centre), Observabilidad y SRE. Se trata de un adaptador PEFT de rango 16 (LoRA alpha 32) entrenado sobre 789 filas de datos en formato chat, con un 100% de la distribucion en dominio tecnologico. Su relevancia radica en que explora el ajuste fino de modelos pequenos (4B) para tareas operativas muy estructuradas, donde la conformidad con un esquema JSON estricto puede ser mas importante que el rendimiento bruto del modelo base.

El adaptador no esta fusionado con el modelo base: se distribuye como pesos LoRA en safetensors (tamano del repositorio 0,1 GB) y debe combinarse con `Qwen/Qwen3-4B-Base` en tiempo de carga o fusionarse mediante `merge_and_unload()`. La evaluacion publicada por el autor muestra una mejora clara en conformidad JSON estricta (0/6 a 6/6) pero un descenso en precision semantica de prioridad (6/6 a 3/6), por lo que el adaptador no demuestra superioridad global frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Base) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; el adaptador LoRA no reporta numero exacto de parametros entrenables (rango r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Base) |
| Tipos de cuantizacion | Adaptador almacenado en FP32 sin cuantizar; el modelo base soporta las cuantizaciones habituales de Qwen3 (no especificadas en la ficha) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (licencia personalizada, no se detalla el texto) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |
| Modelo base | `Qwen/Qwen3-4B-Base` |
| Metodo de entrenamiento | SFT con LoRA (r=16, alpha=32, dropout=0, lr=5e-5, 3 epocas, cosine scheduler, warmup 5%, weight decay 0.01) |
| Modulos LoRA entrenados | `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj`, `gate_proj` |
| Precision de entrenamiento | BF16 mixed precision con pesos maestros FP32 |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 53 descargas, 0 likes |
| Fecha de creacion | 2026-12-17 |

## Arquitectura y entrenamiento

El adaptador se construye sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parametros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation) con rango 16 y alpha 32, aplicado a los modulos de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento emplea SFT en formato chat, con `train_on_inputs=false`, tres epocas, tasa de aprendizaje 5e-5, scheduler coseno con 0,5 ciclos, warmup del 5%, weight decay de 0,01 y grad clipping de 1,0. Los pesos entrenables se mantienen como maestros FP32 y el adaptador se exporta en FP32 sin cuantizar, mientras que el entrenamiento usa BF16 en precision mixta.

El conjunto de datos consta de 789 filas adaptadas (el proyecto menciona un dataset aumentado de 1.000 ejemplos), con una distribucion de dominio de 100% tecnologia y 0% ciencia. No se documenta composicion detallada del dataset, numero de tokens de entrenamiento, ni si hubo fases de RLHF o DPO. La innovacion tecnica principal es el uso de la plataforma Adaption AutoScientist para orquestar el ajuste fino y la evaluacion comparativa, no una innovacion arquitectonica propia del adaptador.

## Capacidades

- Generacion de texto en ingles orientada a triaje de incidentes TI.
- Clasificacion de prioridad de incidentes empresariales.
- Identificacion de causa raiz probable.
- Correlacion de alertas de infraestructura.
- Evaluacion de impacto de negocio.
- Recomendaciones de diagnostico y de escalado.
- Generacion de triaje estructurado con salida JSON estricta (6/6 de conformidad estricta frente a 0/6 del modelo base en la evaluacion del autor).
- Razonamiento multi-paso limitado al dominio de operaciones (no se reportan capacidades de agentes ni tool calling).
- Capacidades multilingues: solo ingles segun la model card.
- No se reportan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Triaje automatico de alertas en un NOC: el adaptador puede recibir alertas de monitorizacion (SolarWinds, Prometheus, etc.) y devolver una clasificacion de prioridad y causa raiz probable en JSON estructurado, lo que facilita su integracion en pipelines de ticketing.
- Generacion de resumenes estructurados para SRE: a partir de logs y metricas, el modelo produce un objeto JSON con campos como prioridad, impacto y recomendacion de escalado, util para alimentar dashboards o runbooks automatizados.
- Clasificacion de severidad en colas de soporte: el adaptador puede etiquetar incidentes entrantes con una prioridad consistente segun una politica explicita, reduciendo la variabilidad en la asignacion manual.
- Correlacion de alertas conflictivas: en escenarios con multiples alertas simultaneas, el modelo puede agruparlas y proponer una causa comun, aunque la evaluacion del autor muestra que el modelo base puntua mejor en calidad global en estos casos.
- Asistente de primera respuesta para operadores junior: el modelo puede generar borradores de diagnostico y pasos siguientes, siempre con revision humana dado el riesgo de alucinacion en causas raiz.
- Prototipado de agentes de operaciones: al estar basado en Qwen3-4B-Base, puede combinarse con frameworks de agentes para experimentar con tool calling, aunque el adaptador no ha sido entrenado especificamente para ello.
- Evaluacion comparativa de estrategias de fine-tuning: el propio adaptador sirve como caso de estudio de como el SFT con LoRA mejora la conformidad de formato a costa de precision semantica.

## Benchmarks y rendimiento

El autor publica una evaluacion comparativa manual sobre seis escenarios de incidentes empresariales, ejecutada en Kaggle con NVIDIA Tesla T4 x2 en FP16 y un maximo de tokens generados (el valor aparece truncado en la informacion disponible).

| Escenario | Modelo base | OpsTriage-SLM v2.1 |
|---|---:|---:|
| Fallo del motor de polling de SolarWinds | 9 | 9 |
| Degradacion critica de aplicacion de pagos | 9 | 8 |
| Agotamiento de memoria en servidor Windows | 9 | 4 |
| Flapping de interfaz de red | 8 | 7,5 |
| Agotamiento del pool de conexiones de base de datos | 8 | 7 |
| Alertas de monitorizacion conflictivas | 9 | 8 |
| Puntuacion total | 52/60 | 43,5/60 |
| Puntuacion global del rubric | 86,67% | 72,50% |

| Capacidad | Modelo base | Modelo adaptado |
|---|---:|---:|
| Precision semantica de prioridad | 6/6 | 3/6 |
| Conformidad JSON estricta | 0/6 | 6/6 |
| Claves requeridas en JSON parseado | 0/6 | 6/6 |
| Latencia media de inferencia | 21,25 s | 27,13 s |
| Tokens por segundo medios | 12,58 | 8,18 |

La model card reporta ademas una win rate del 85% en dominio tecnologia frente al modelo base, metrica generada por la plataforma Adaption AutoScientist. El propio autor advierte que esta cifra es una metrica comparativa de plataforma y no una medida independiente de precision. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B-Base en FP16 requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA anade una cantidad marginal (0,1 GB en disco). En cuantizacion 4-bit podria caber en torno a 3-4 GB, aunque no se documentan cuantizaciones especificas del adaptador.
- GPU recomendadas: NVIDIA Tesla T4 (usada por el autor en Kaggle), A100, H100 o RTX 4090 para mayor throughput. En consumer GPU, una RTX 3090 o RTX 4090 en FP16 es suficiente; GPUs de 8 GB pueden requerir cuantizacion del modelo base.
- Cabe en consumer GPU: si, en GPUs de 8 GB o mas con cuantizacion del modelo base; en FP16 se recomienda 12 GB o mas.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor con `merge_and_unload()`), vLLM, TGI o llama.cpp tras convertir el modelo fusionado a GGUF. El adaptador en si no es directamente compatible con llama.cpp sin fusion previa.
- Latencia y throughput estimados: segun la evaluacion del autor en Tesla T4 x2, 27,13 s de latencia media y 8,18 tokens/s para el modelo adaptado, frente a 21,25 s y 12,58 tokens/s del modelo base. El adaptador es mas lento que el base en ese entorno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `adaption_opstriage_slm_v2_1` (adaptador LoRA) | 4B (base) | No disponible | Triaje de incidentes TI | `other` | Hugging Face (53 descargas) |
| `Qwen/Qwen3-4B-Base` | 4B | No disponible en esta ficha | Modelo base generalista | Licencia Qwen3 | Hugging Face |
| Adaptadores LoRA similares para SRE/NOC | No disponible | No disponible | Triaje operativo | Variable | No disponible en la informacion proporcionada |

El unico comparable directo documentado es el propio modelo base `Qwen/Qwen3-4B-Base`, frente al cual el adaptador mejora la conformidad JSON pero empeora la precision semantica y la latencia. No se dispone de informacion sobre otros adaptadores especializados en triaje de incidentes para establecer una comparativa mas amplia.

## Limitaciones y advertencias

- El adaptador no supera al modelo base en calidad global de triaje: 43,5/60 frente a 52/60 en la evaluacion manual del autor.
- La precision semantica de prioridad cae de 6/6 a 3/6, lo que indica que el ajuste puede degradar la comprension del dominio.
- La win rate del 85% reportada por la plataforma no es una medida independiente y no debe interpretarse como precision real.
- Las puntuaciones manuales son subjetivas, asistidas por IA y aprobadas por el autor; no son ground truth validado.
- La validacion de claves requeridas en JSON no garantiza conformidad completa con el esquema ni seguridad operativa.
- Riesgo de alucinacion en causas raiz y recomendaciones de escalado, especialmente en escenarios fuera de la distribucion de entrenamiento.
- Entrenado solo en ingles y con un dataset muy pequeno (789 filas), lo que limita la generalizacion.
- Licencia `other`: no se detallan los terminos, por lo que el uso comercial requiere revision legal del texto de licencia.
- El adaptador debe fusionarse con el modelo base antes de usarse en motores de inferencia que no soporten PEFT.
- El autor advierte explicitamente que el modelo es un prototipo de investigacion y no un sistema listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/prashantsingh12/adaption_opstriage_slm_v2_1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Informe de evaluacion en GitHub: https://github.com/prashantsingh12/opstriage-slm/blob/main/EVALUATION.md
- Repositorio del proyecto: https://github.com/prashantsingh12/opstriage-slm
- Plataforma Adaption: https://adaptionlabs.ai
