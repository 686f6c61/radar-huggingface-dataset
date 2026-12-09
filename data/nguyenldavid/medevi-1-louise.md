# nguyenldavid/medevi-1-louise

## Resumen

Medevi-1-Louise es un clasificador de texto (text-classification) especializado en el cribado de título y resumen (title-abstract screening) para revisiones sistemáticas biomédicas. Lo desarrolla el autor nguyenldavid y se distribuye como un artefacto ONNX de tipo dynamic-INT8 pensado para ejecutarse exclusivamente en CPU, sin PyTorch ni GPU. Forma parte de la familia Medevi-1, en la que los modelos de GPU reciben nombres de picos montañosos canadienses y los de CPU nombres de lagos y cursos de agua canadienses; Louise toma el nombre del lago Louise (Alberta).

El modelo combina dos codificadores destilados mediante una fusión Soft-OR orientada a la seguridad: un BioLinkBERT-12L con longitud máxima de 512 tokens (103,5 MB) y un ELECTRA-12L con longitud máxima de 256 tokens (13,4 MB). El resultado es un artefacto de 116,9 MB que prioriza la sensibilidad (capacidad de no descartar estudios relevantes) sobre la especificidad, un compromiso habitual en el cribado de revisiones sistemáticas, donde un falso negativo es mucho más costoso que un falso positivo.

Su relevancia radica en que ofrece cribado biomédico de grado Cochrane (objetivo de sensibilidad del 99 %) en hardware de consumo, de forma totalmente offline y con un coste de API nulo. Según la model card, supera en sensibilidad a modelos de razonamiento de frontera y a los modelos base pplx-decider sin ajustar en el benchmark Medevi-LLM-100, con un rendimiento de 7,3 minutos por cada 10 000 citas sobre 16 hilos de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fusion Soft-OR de dos codificadores transformer: BioLinkBERT-12L (max. 512 tokens) + ELECTRA-12L (max. 256 tokens); exportados a ONNX |
| Parametros totales | no disponible (el autor reporta tamano de artefacto, no recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (rama BioLinkBERT) y 256 tokens (rama ELECTRA) |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (INT8); incluye script auxiliar `medevi_lite.py` |
| Tamano del repositorio | 0,1 GB (116,9 MB de artefacto INT8) |
| Modelos base | michiyasunaga/BioLinkBERT-base, google/electra-small-discriminator |
| Pipeline | text-classification |
| Dependencias | onnxruntime, tokenizers, numpy, huggingface_hub |

## Arquitectura y entrenamiento

El modelo no es un transformer único, sino un ensamblado de dos codificadores preentrenados y destilados. La rama principal es BioLinkBERT-12L, un modelo de dominio biomédico preentrenado con conocimiento de grafos de citas, configurado a una longitud máxima de 512 tokens y con un peso de 103,5 MB tras la cuantización INT8. La rama secundaria es ELECTRA-12L a 256 tokens, con 13,4 MB. Ambas ramas producen puntuaciones que se combinan mediante una fusión Soft-OR, un operador que favorece la inclusión si cualquiera de las ramas detecta señal de relevancia, lo que explica el sesgo del sistema hacia la sensibilidad.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; esos datos figuran como no disponibles. Sí se documenta un proceso de calibración isotónica ajustada sobre validación, que reduce el error de calibración esperado (ECE) 24,2 veces (de 0,4575 a 0,0189), y la separación explícita entre la puntuación cruda (`raw_score`) y la probabilidad calibrada de inclusión (`calibrated_prob`), con ajuste opcional de prevalencia previa mediante un prior bayesiano. El sistema permite re-umbralizar sin reinferencia, es decir, recalcular puntos de operación sobre las puntuaciones crudas ya calculadas.

## Capacidades

- Clasificación binaria de relevancia (incluir/excluir) de citas biomédicas a partir de título y resumen.
- Cribado con umbrales ajustables de sensibilidad (0,50-0,999) o especificidad (0,05-0,95), además de presets bloqueados (`val_lcb_tau95`, `val_lcb_tau98`, `val_lcb_tau99`, `val_lcb_tau995`, `val_tauJ`).
- Re-umbralización sin reinferencia sobre puntuaciones crudas ya calculadas.
- Probabilidades calibradas de inclusión con ajuste opcional de prevalencia previa.
- Ejecución totalmente offline en CPU, sin PyTorch ni GPU.
- Procesamiento por lotes de grandes volúmenes de citas (miles por minuto según la configuración de hilos).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; es un clasificador, no un modelo generativo.

## Casos de uso

- Cribado inicial en revisiones sistemáticas Cochrane: el modelo puede filtrar miles de citas recuperadas de PubMed o Embase con un objetivo de sensibilidad del 99 %, reduciendo el volumen que llega a la revisión manual y manteniendo la garantía de no descartar estudios relevantes.
- Herramientas de evidencia viva (living evidence): al ejecutarse offline y sin coste de API, permite reejecutar el cribado periódicamente sobre nuevas publicaciones sin depender de servicios externos ni presupuestos recurrentes.
- Despliegue en portátiles de investigadores: con 21 minutos por 10 000 citas en 4 hilos, un investigador puede ejecutar el cribado completo en su propio equipo sin infraestructura de GPU.
- Precribado en pipelines de revisión rápida: usando el preset de sensibilidad al 95 % se obtiene un filtrado más agresivo para revisiones exploratorias o rápidas donde se tolera un pequeño riesgo de omisión.
- Integración en flujos con presupuesto cero: al no requerir API de pago, encaja en proyectos académicos con restricciones presupuestarias, sustituyendo llamadas a LLM de frontera cuyo coste por 10 000 citas oscila entre 5 y 227 dólares según el sistema.
- Auditoría y reproducibilidad: la separación entre puntuación cruda y probabilidad calibrada, junto con la re-umbralización sin reinferencia, facilita documentar y reproducir los puntos de operación elegidos en la metodología de una revisión.
- Filtrado previo en bases de datos bibliográficas institucionales: puede clasificar lotes de registros antes de pasarlos a revisores humanos, priorizando los que superan el umbral de inclusión.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el benchmark Medevi-LLM-100 (100 revisiones sistemáticas no vistas, 9 diseños clínicos, 3 208 citas). La tabla original del autor está truncada en la información disponible para la fila de Medevi-1-Louise; se recogen los datos completos de los sistemas comparables y los valores parciales disponibles de Louise.

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden J (%) | Revisiones <99% | Sp@99 global (%) |
|---|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 $ | 76,6 | 79,5 | 56,2 | 61/100 | no disponible |
| Kimi K3.1 Pro (NIM) | 0 $ | 80,8 | 79,4 | 60,2 | 51/100 | no disponible |
| GPT-6.2-Sol (xhigh) | 79,58 $ | 82,4 | 78,4 | 60,8 | 50/100 | no disponible |
| GPT-6.2-Astra (xhigh) | 227,44 $ | 83,7 | 77,2 | 60,8 | 46/100 | no disponible |
| pplx-decider-flash-v1.3 (4,5B) | 0 $ | 84,0 | 70,1 | 54,1 | 49/100 | 21,0 |
| pplx-decider-v1.3 (26,1B) | 0 $ | 84,8 | 75,2 | 60,0 | 42/100 | 21,9 |
| Medevi-1-Rideau (14 MB CPU) | 0 $ | 83,7 / 99,0 | 64,4 / 19,4 | 48,1 | 53 / 4 | 20,0 |
| Medevi-1-Louise (117 MB CPU) | 0 $ | no disponible (truncado) | no disponible (truncado) | 57,0 | 2/100 | 22,5 |

Según la tabla resumen de la familia, Medevi-1-Louise alcanza un 99,8 % de sensibilidad y un 22,5 % de especificidad en el corte ciego del 99 %, con solo 2 de 100 revisiones por debajo del umbral del 99 % y una J de Youden del 57,0 %. La fila detallada del benchmark principal está truncada en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto es INT8 ONNX de 116,9 MB y se ejecuta en CPU.
- CPU: 16 hilos procesan 10 000 citas en 7,3 minutos; 4 hilos (portátil) en 21,0 minutos.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU y no usa aceleración gráfica.
- Cabe en cualquier equipo de consumo: el requisito de memoria es del orden de cientos de MB, no de GB.
- Opciones de despliegue: `onnxruntime` con `tokenizers`, `numpy` y `huggingface_hub`; el autor proporciona el script `medevi_lite.py` con la clase `MedeviLiteScreener`.
- Latencia y throughput: aproximadamente 1 370 citas por minuto en 16 hilos y 476 citas por minuto en 4 hilos, según los tiempos reportados.

## Comparativa con modelos similares

| Modelo | Tier | Huella | Velocidad (10k citas) | Sens/Spec en corte 99 % | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Medevi-1-Rideau | CPU Edge | 14 MB INT8 ONNX | 1,1 min (16t) / 2,3 min (4t) | 99,0 / 19,4 | no disponible en la informacion | Hugging Face |
| Medevi-1-Louise | CPU Flagship | 117 MB INT8 ONNX | 7,3 min (16t) / 21,0 min (4t) | 99,8 / 22,5 | apache-2.0 | Hugging Face |
| Medevi-1-Robson | Single-GPU | 4,5B BF16 (adaptador 465 MB) | 12,5 min (1x L40S) | 99,4 / 24,1 | no disponible en la informacion | Hugging Face |
| Medevi-1-Logan | Flagship GPU | 26,1B BF16 (adaptador 1,66 GB) | 50,2 min (2x L40S) | 99,8 / 23,1 | no disponible en la informacion | Hugging Face |

Frente a los LLM de razonamiento de frontera (GPT-6-Luna, GPT-6.2-Sol, GPT-6.2-Astra, Kimi K3.1 Pro), Louise ofrece mayor sensibilidad en el corte del 99 % con coste de API nulo, a cambio de una especificidad menor y de no ser un modelo generativo. Frente a Rideau, Louise es más lenta y pesada pero mejora la sensibilidad (99,8 frente a 99,0) y la especificidad en el corte (22,5 frente a 19,4).

## Limitaciones y advertencias

- Solo admite inglés; las citas en otros idiomas no están cubiertas por el entrenamiento declarado.
- Es un clasificador binario, no un generador: no puede redactar justificaciones, extraer datos ni responder preguntas.
- El sesgo hacia la sensibilidad implica una especificidad baja en el corte del 99 % (22,5 %), por lo que se generarán muchos falsos positivos que requerirán revisión humana.
- La información disponible no detalla sesgos demográficos, geográficos ni de dominio clínico; deben evaluarse antes de producción.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en citas ambiguas o con resúmenes incompletos.
- La longitud de contexto está limitada a 512 tokens en la rama principal; resúmenes más largos se truncan.
- La licencia es apache-2.0, lo que permite uso comercial, pero las condiciones de los modelos base (BioLinkBERT y ELECTRA) deben verificarse por separado.
- El benchmark Medevi-LLM-100 es propiedad del autor y la fila detallada de Louise aparece truncada en la información disponible; conviene validar los resultados de forma independiente.
- El repositorio registra 0 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-1-louise
- Medevi-1-Rideau: https://huggingface.co/nguyenldavid/medevi-1-rideau
- Medevi-1-Robson: https://huggingface.co/nguyenldavid/medevi-1-robson
- Medevi-1-Logan: https://huggingface.co/nguyenldavid/medevi-1-logan
- Modelo base BioLinkBERT: https://huggingface.co/michiyasunaga/BioLinkBERT-base
- Modelo base ELECTRA: https://huggingface.co/google/electra-small-discriminator
