# nguyenldavid/medevi-screen-26b-flagship

## Resumen

Medevi-Screen 26B Flagship es un modelo especializado en el cribado de titulos y resumenes (title-and-abstract screening) para revisiones sistematicas biomedicas. Lo desarrolla el usuario nguyenldavid y se presenta como el modelo insignia de la familia Medevi-Screen, construido mediante fine-tuning del modelo base perplexity-ai/pplx-decider-v1.3, un backbone de texto Qwen3.5 de 26,1B parametros con atencion hibrida.

El modelo resuelve una tarea concreta y acotada: clasificar citas bibliograficas como relevantes o no relevantes para una revision sistematica, dadas unas preguntas de investigacion y unos criterios de elegibilidad. No es un modelo generativo de proposito general, sino un extractor de caracteristicas y clasificador binario con dos cabezas de clasificacion y atencion bidireccional no causal sobre una ventana de 1280 tokens.

Su relevancia radica en el rendimiento reportado: ROC-AUC de 0,8926 externo y 0,9019 interno sobre 4636 revisiones no vistas, con una tasa de fallo por debajo del 99% de sensibilidad del 1,8% externo y 0,8% interno. El adaptador y las cabezas ocupan 1,66 GB y se fusionan automaticamente con el modelo base al cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 hybrid-attention text backbone (26,1B) con atencion bidireccional no causal; LoRA r=64, alpha=128 + dos cabezas de clasificacion |
| Parametros totales | 26,1B |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (presupuestos: titulo 96, objetivo 144, criterios total 416, por criterio 80, hasta 16 criterios) |
| Tipos de cuantizacion | BF16 (inferencia reportada); no se detallan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (medevi_adapter.safetensors, 1660,2 MiB; fusion automatica con el modelo base en carga) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5 de 26,1B parametros con atencion hibrida. Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128, junto con dos cabezas de clasificacion duales, que se fusionan automaticamente en PyTorch puro al cargar, sin necesidad de la libreria peft. La atencion es bidireccional completa no causal, lo que permite que el modelo considere conjuntamente el titulo, el resumen, el objetivo y los criterios en una misma pasada.

El entrenamiento emplea una perdida hibrida: focal asimetrica centrada en la cola (tail-focused focal) combinada con una perdida de ranking global listwise distribuida entre GPUs, ademas de un calentamiento EMA. La longitud maxima de secuencia es de 1280 tokens. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, mas alla de que se evalua sobre revisiones sistematicas no vistas. El modelo se presenta como un clasificador de una sola pasada, no como un generador autoregresivo.

## Capacidades

- Clasificacion binaria de citas (relevante / no relevante) para cribado de titulos y resumenes en revisiones sistematicas.
- Extraccion de caracteristicas (feature-extraction) sobre texto biomedico.
- Procesamiento conjunto de objetivo de revision y hasta 16 criterios de elegibilidad con presupuestos de tokens definidos.
- Evaluacion por lotes (batch) de multiples registros en una sola llamada mediante el metodo screen.
- Punto de operacion configurable (por ejemplo, val_lcb_tau99 para sensibilidad igual o superior al 99%).
- No soporta tool calling, agentes, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Cribado inicial en revisiones sistematicas: el modelo clasifica miles de citas recuperadas de bases de datos como PubMed o Embase, reduciendo el volumen que los revisores humanos deben examinar, gracias a su ROC-AUC de 0,8926 en datos externos.
- Priorizacion con alta sensibilidad: usando el punto de operacion val_lcb_tau99 (sensibilidad del 99,76% externo), el equipo puede descartar de forma segura citas claramente irrelevantes y reservar la revision manual para el resto.
- Revisiones rapidas con plazos ajustados: con un throughput de 3,32 citas por segundo en 2x L40S, procesa 10.000 citas en unos 50 minutos, adecuado para sintesis de evidencia con plazos cortos.
- Control de calidad de cribados existentes: reejecutar el modelo sobre un conjunto ya cribado para detectar posibles falsos negativos humanos en la fase de title-abstract.
- Revisiones vivas (living reviews): reaplicar el modelo periodicamente sobre nuevas citas publicadas para actualizar el conjunto de estudios elegibles de forma automatizada.
- Investigacion metodologica en automatizacion de sintesis de evidencia: usar el modelo como referencia en estudios comparativos de herramientas de cribado, dado su protocolo de evaluacion sin fugas de datos.
- Filtrado previo en pipelines de mineria de literatura biomedica: integrar la extraccion de caracteristicas en sistemas que alimentan modelos posteriores de extraccion de datos.

## Benchmarks y rendimiento

Resultados reportados bajo protocolo de desenmascaramiento pre-registrado y sin ajuste de umbrales:

| Split (no visto, sin fugas) | ROC-AUC por revision | Oracle Spec@99 | WSS@95 | Global Spec@95 | Global Spec@99 | Global Spec@99.5 | J_max global | Sens/Spec val_lcb_tau99 |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| titan_test (3.635 revisiones / 428.596 registros) | 0,8926 | 0,7114 | 0,5030 | 0,6407 | 0,3977 | 0,3356 | 0,6648 | 99,76% / 28,34% |
| internal_test (1.001 revisiones / 63.098 registros) | 0,9019 | 0,7468 | 0,5305 | 0,6666 | 0,4121 | 0,3601 | 0,6825 | 99,86% / 26,53% |
| val (326 revisiones / 24.508 registros) | 0,8911 | 0,7443 | 0,5270 | 0,6419 | 0,3761 | 0,3039 | 0,6551 | 99,56% / 29,27% |

Rendimiento estandarizado (1.000 citas reales no vistas, 2x NVIDIA L40S 48 GB, device_map auto, batch_size 16, max_seq_len 1280):

| Hardware y precision | Latencia (ms/cita) | Throughput (citas/s) | Tiempo por 10.000 citas | VRAM pico |
|---|---:|---:|---:|---:|
| 2x NVIDIA L40S (BF16) | 301,23 ms | 3,32 citas/s | 50,20 min | 27,34 / 27,40 GB |

## Requisitos de hardware

- VRAM estimada en BF16: cabe en 1x H100/H200/A100 (80-141 GB) o en 2x A100/L40S (40-48 GB cada una) con device_map auto; VRAM pico reportada de 27,4 GB por GPU en 2x L40S.
- GPU recomendadas: H100, H200, A100 de 80 GB en una sola tarjeta; A100 o L40S de 40-48 GB en configuracion de dos tarjetas.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB) en BF16 segun los requisitos indicados; no se documentan cuantizaciones alternativas.
- Opciones de despliegue: transformers (version 5.0 o superior), torch 2.6 o superior, safetensors, huggingface_hub y accelerate; flash-linear-attention opcional para acelerar los kernels GatedDeltaNet en CUDA.
- Latencia y throughput: 301,23 ms por cita y 3,32 citas por segundo en 2x L40S con batch 16.

## Comparativa con modelos similares

Comparacion dentro de la familia Medevi-Screen, segun datos de la model card:

| Modelo | Tamano / huella | Computo | Tiempo por 10.000 citas | ROC-AUC externo | Sens/Spec val_lcb_tau99 |
|---|---|---|---:|---:|---|
| Lite-Edge | 13,4 MB INT8 ONNX | CPU (4-16 hilos) | 2,26 min (4t) / 1,09 min (16t) | 0,8278 | 99,37% / 23,98% |
| Lite-Flagship Full | 116,9 MB INT8 ONNX | CPU (4-16 hilos) | 20,96 min (4t) / 7,30 min (16t) | 0,8736 | 99,57% / 28,21% |
| Medevi-4.5B Trust | 4,5B BF16 (adaptador 465 MB) | 1 GPU (16 GB o mas) | 12,54 min (1x L40S) | 0,8840 | 99,61% / 30,62% |
| Medevi-26B Flagship | 26,1B BF16 (adaptador 1,66 GB) | 1x 80 GB o 2x 48 GB | 50,20 min (2x L40S) | 0,8926 | 99,76% / 28,34% |

No se dispone de comparacion con modelos externos a la familia en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: disenado exclusivamente para cribado de titulos y resumenes biomedicos; no es un modelo generativo de proposito general.
- Solo ingles: la unica lengua declarada es en, lo que limita su uso con literatura en otros idiomas.
- Ventana de contexto de 1280 tokens: titulos y resumenes largos o con muchos criterios pueden truncarse; el presupuesto por criterio es de 80 tokens y se admiten hasta 16 criterios.
- Tasa de fallo del 1,8% externo y 0,8% interno por debajo del 99% de sensibilidad: implica que una fraccion de estudios relevantes puede descartarse, por lo que en produccion conviene operar en puntos conservadores y mantener revision humana.
- Riesgo de alucinacion no aplica del mismo modo al ser un clasificador, pero si existe riesgo de falsos negativos y de sesgo derivado de los datos de entrenamiento, no documentado en la model card.
- Requisitos de hardware elevados: no cabe en GPU de consumo en BF16 y no se documentan cuantizaciones ligeras para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (perplexity-ai/pplx-decider-v1.3) debe verificarse por separado; la model card indica que tambien es Apache 2.0.
- Requiere trust_remote_code y transformers 5.0 o superior, lo que implica ejecutar codigo del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-screen-26b-flagship
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Medevi-Screen Lite-Edge: https://huggingface.co/nguyenldavid/medevi-screen-lite-edge
- Medevi-Screen Lite-Flagship Full: https://huggingface.co/nguyenldavid/medevi-screen-lite-flagship-full
- Medevi-Screen 4.5B Trust: https://huggingface.co/nguyenldavid/medevi-screen-4.5b-trust
