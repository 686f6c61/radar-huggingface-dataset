# nguyenldavid/medevi-1-logan

## Resumen

Medevi-1-Logan es un modelo especializado en el cribado (screening) de titulos y resumenes para revisiones sistematicas biomedicas, desarrollado por nguyenldavid. Es el modelo insignia de la familia Medevi-1, una coleccion de clasificadores organizados por escala de computo (los modelos GPU llevan nombres de picos montanosos canadienses y los CPU de masas de agua canadienses). Logan parte del modelo base perplexity-ai/pplx-decider-v1.3, un backbone de 26.1B parametros, y se afina mediante LoRA de rango 64 y alpha 128, fusionada posteriormente en PyTorch puro.

El problema que resuelve es concreto: la fase de cribado titulo-resumen en revisiones sistematicas consume enormes cantidades de tiempo humano, y los LLM de razonamiento comerciales resultan caros a escala (hasta 227 USD por cada 10.000 citas). Logan ofrece control continuo de sensibilidad bloqueado por validacion a coste de API cero, con una ventana de contexto de 1280 tokens estructurada en campos fijos (titulo de 96, objetivo de 144 y criterios de 416 tokens, hasta 16 criterios).

La relevancia actual radica en su combinacion de rendimiento y control operativo: alcanza un indice de Youden del 61,5 por ciento en el benchmark Medevi-LLM-100 y una sensibilidad del 99,8 por ciento en el punto de corte de validacion, superando a modelos de razonamiento de frontera en coste y en control de sensibilidad. Su licencia Apache 2.0 facilita la integracion en flujos de sintesis de evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid-attention backbone con atencion bidireccional completa no causal, ajuste LoRA (r=64, alpha=128) fusionado en PyTorch puro |
| Parametros totales | 26.1B (BF16); adaptador de 1.66 GB |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (titulo: 96, objetivo: 144, criterios: 416, hasta 16 criterios) |
| Tipos de cuantizacion | BF16 (pesos principales); no se documentan otras cuantizaciones para este modelo |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere transformers>=5.0, torch>=2.6) |

## Arquitectura y entrenamiento

Logan se construye sobre el backbone Qwen3.5 de 26.1B parametros con atencion hibrida, adaptado a una tarea de clasificacion binaria mediante atencion bidireccional completa no causal. El ajuste se realiza con LoRA de rango 64 y alpha 128, que se fusiona automaticamente en los pesos base en PyTorch puro, de modo que el modelo resultante no requiere la libreria peft para su uso. La entrada se estructura en campos de longitud fija (titulo, objetivo y criterios) con un maximo de 1280 tokens.

El entrenamiento se orienta al ranking entre revisiones (cross-review ranking) con enfasis en la cola de la distribucion, lo que permite un control de sensibilidad bloqueado por validacion. El modelo incorpora una calibracion isotonica ajustada sobre validacion que reduce el error de calibracion esperado (ECE) 16,8 veces (de 0.1979 a 0.0118), separando la puntuacion cruda de ranking (raw_score) de la probabilidad calibrada de inclusion (calibrated_prob). Ademas, admite un ajuste opcional de prevalencia previa mediante un prior bayesiano. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Cribado binario de titulos y resumenes para revisiones sistematicas biomedicas (inclusion/exclusion).
- Clasificacion con control continuo de sensibilidad (objetivos de 0.50 a 0.999) y de especificidad (0.05 a 0.95).
- Puntos de operacion bloqueados por validacion: val_lcb_tau95, val_lcb_tau98, val_lcb_tau99, val_lcb_tau995 y val_tauJ.
- Re-umbralizacion sin re-inferencia (rethreshold) sobre puntuaciones crudas para distintos objetivos de sensibilidad o especificidad.
- Probabilidades calibradas de inclusion (isotonic calibration) con ajuste opcional de prevalencia previa.
- Ranking entre revisiones con enfasis en la cola de la distribucion.
- Procesamiento de todos los disenos de estudio clinico (9 categorias) segun el benchmark Medevi-LLM-100.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Cribado inicial en revisiones sistematicas Cochrane-grade: el modelo permite fijar una sensibilidad objetivo del 0.99 y procesar lotes de citas, reduciendo el volumen que llega a revision manual con garantias de sensibilidad validadas.
- Revisiones rapidas con sensibilidad del 0.95: mediante rethreshold sobre las puntuaciones crudas ya calculadas, el equipo puede relajar el umbral sin volver a ejecutar inferencia, acelerando revisiones con plazos ajustados.
- Filtrado de literatura en pipelines de sintesis de evidencia: integrado como clasificador de primera etapa antes del cribado humano, con coste de API cero frente a los LLM de razonamiento comerciales.
- Priorizacion de citas para revisores: el ranking entre revisiones con enfasis en la cola ayuda a ordenar las citas mas probables de inclusion, optimizando el tiempo de los revisores.
- Calibracion de probabilidades para decisiones de triaje: las probabilidades calibradas (con reduccion de ECE de 16,8 veces) permiten establecer umbrales operativos con significado probabilistico y ajustar por la prevalencia esperada de cada revision.
- Investigacion metodologica en automatizacion de revisiones: sirve como referencia de alto rendimiento para comparar estrategias de cribado automatizado frente a LLM de frontera en el benchmark Medevi-LLM-100.

## Benchmarks y rendimiento

Resultados en Medevi-LLM-100 (100 revisiones no vistas, 9 disenos clinicos, 3.208 citas):

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden J (%) | Revisiones <99% |
|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5.28 USD | 76.6 | 79.5 | 56.2 | 61 / 100 |
| Kimi K3.1 Pro (NIM) | 0 USD | 80.8 | 79.4 | 60.2 | 51 / 100 |
| GPT-6.2-Sol (xhigh) | 79.58 USD | 82.4 | 78.4 | 60.8 | 50 / 100 |
| GPT-6.2-Astra (xhigh) | 227.44 USD | 83.7 | 77.2 | 60.8 | 46 / 100 |
| pplx-decider-flash-v1.3 (4.5B, sin ajuste) | 0 USD | 84.0 | 70.1 | 54.1 | 49 / 100 |
| pplx-decider-v1.3 (26.1B, sin ajuste) | 0 USD | 84.8 | 75.2 | 60.0 | 42 / 100 |
| Medevi-1-Rideau (14 MB CPU) | 0 USD | 83.7 / 99.0 | 64.4 / 19.4 | 48.1 | 53 / 4 |
| Medevi-1-Louise (117 MB CPU) | 0 USD | 84.4 / 99.8 | 72.7 / 22.5 | 57.0 | 45 / 2 |
| Medevi-1-Robson (4.5B GPU) | 0 USD | 82.4 / no disponible | no disponible | no disponible | no disponible |
| Medevi-1-Logan (26.1B GPU) | 0 USD | no disponible / 99.8 | no disponible / 23.1 | 61.5 | no disponible / 1 |

Los valores separados por barra corresponden a los puntos de operacion tau_J y tau_lcb_99 respectivamente. La informacion disponible no detalla la sensibilidad y especificidad de Logan en el punto tau_J de forma aislada.

## Requisitos de hardware

- VRAM estimada: el modelo en BF16 de 26.1B parametros requiere aproximadamente 52 GB solo para pesos, mas memoria para activaciones y cache; se recomienda un dispositivo de 80 GB.
- GPU recomendadas: 1x H100, H200 o A100 de 80 GB; alternativa con 2x L40S o 2x A100 de 48 GB mediante device_map="auto".
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en BF16 sin cuantizacion adicional no documentada.
- Opciones de despliegue: transformers>=5.0 con torch>=2.6, safetensors, huggingface_hub y accelerate; no requiere peft.
- Throughput: 50,2 minutos para 10.000 citas en 2x L40S segun la model card.
- Almacenamiento: repositorio de 1,8 GB (adaptador de 1.66 GB sobre el modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Youden J (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medevi-1-Logan | 26.1B | 1280 | 61.5 | Apache 2.0 | Hugging Face |
| Medevi-1-Robson | 4.5B | no disponible | no disponible (60.0 en tau_J segun tabla) | no disponible | Hugging Face |
| pplx-decider-v1.3 (base sin ajuste) | 26.1B | no disponible | 60.0 | no disponible | Hugging Face |
| GPT-6.2-Astra (xhigh) | no disponible | no disponible | 60.8 | propietaria | API comercial |

Logan supera en Youden J (61,5 por ciento) tanto a su modelo base sin ajuste (60,0) como al LLM de razonamiento comercial de mayor coste de la comparativa (60,8), con coste de API cero y control de sensibilidad adicional.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Ventana de contexto muy limitada (1280 tokens) y con estructura de campos fija; entradas fuera de ese formato pueden degradar el rendimiento.
- Es un clasificador especializado en cribado titulo-resumen; no es un modelo generativo general ni sirve para otras tareas.
- Riesgo de sesgo derivado de los datos de entrenamiento y del modelo base, no cuantificado en la informacion disponible.
- Las metricas de sensibilidad y especificidad dependen del punto de operacion elegido; usar umbrales sin validar sobre el dominio propio puede alterar el comportamiento esperado.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo del autor del modelo.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte.
- El rendimiento reportado procede del benchmark del propio autor (Medevi-LLM-100); no se dispone de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-1-logan
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Medevi-1-Rideau (CPU Edge): https://huggingface.co/nguyenldavid/medevi-1-rideau
- Medevi-1-Louise (CPU Flagship): https://huggingface.co/nguyenldavid/medevi-1-louise
- Medevi-1-Robson (Single-GPU): https://huggingface.co/nguyenldavid/medevi-1-robson
