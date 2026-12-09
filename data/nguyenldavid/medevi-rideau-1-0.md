# nguyenldavid/medevi-rideau-1.0

## Resumen

Medevi-Rideau-1.0 es un clasificador de texto en inglés para el cribado de citas bibliográficas (título y resumen) en revisiones sistemáticas biomédicas. Lo desarrolla el autor independiente nguyenldavid como parte de la familia Medevi 1.0, un conjunto de modelos destilados de un ensemble docente (Medevi 1.0) cuyo objetivo es automatizar la fase de title-abstract screening del flujo PRISMA, una de las etapas más costosas en tiempo de cualquier revisión sistemática.

El modelo se construye sobre ELECTRA-small (google/electra-small-discriminator) con una longitud máxima de 256 tokens y se distribuye como un único fichero ONNX cuantizado dinámicamente a INT8 de 13,4 MB. Está diseñado explícitamente para inferencia en CPU sin GPU ni PyTorch, con dependencias mínimas (onnxruntime, tokenizers, numpy, huggingface_hub). Según la model card, procesa 10.000 citas en 1,1 minutos con 16 hilos de CPU y en 2,3 minutos con 4 hilos.

Su relevancia práctica reside en la relación entre coste computacional y utilidad operativa: permite umbrales de sensibilidad ajustables (desde 0,50 hasta 0,999) con recálculo sin reinferencia, y ofrece probabilidades calibradas mediante calibración de Platt. En la comparativa publicada por el autor sobre el benchmark Medevi-Screen-100, el modelo alcanza una sensibilidad del 99,0 % con una especificidad del 19,4 % en el punto de operación orientado a sensibilidad, con coste de API nulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ELECTRA-small (discriminador, 12 capas, 256 tokens) |
| Parametros totales | 13,4 MB en INT8 (modelo base ELECTRA-small, orden de 14M parametros en el checkpoint original; no confirmado en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | INT8 dinamica (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX de fichero unico (13,4 MB), mas script auxiliar medevi_lite.py |

## Arquitectura y entrenamiento

El modelo es un ELECTRA-small discriminador (12 capas, entrada de 256 tokens) destilado desde el ensemble docente Medevi 1.0. La model card no detalla el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; se trata de un clasificador supervisado de cribado, no de un modelo generativo, por lo que el paradigma de alineacion no aplica del mismo modo. La innovacion tecnica principal es la destilacion sobre una arquitectura muy pequena combinada con cuantizacion dinamica INT8, que reduce el artefacto a 13,4 MB.

El componente diferencial es la capa de umbralizacion: el modelo expone una curva de operacion ajustable con presets bloqueados (val_lcb_tau95, val_lcb_tau98, val_lcb_tau99, val_lcb_tau995, val_tauJ) y permite fijar sensibilidad o especificidad objetivo. Ademas, separa raw_score (puntuacion de fusion/logit sin calibrar) de calibrated_prob (calibracion de Platt ajustada en validacion, que segun el autor reduce el ECE 13,5 veces, de 0,3259 a 0,0241), con ajuste opcional de prevalencia previa mediante un prior bayesiano. El rethreshold permite recalcular umbrales sobre las mismas puntuaciones sin volver a ejecutar la inferencia.

## Capacidades

- Clasificacion binaria de citas (titulo y resumen) como incluir o excluir en una revision sistematica.
- Cribado con sensibilidad o especificidad objetivo configurables en el momento de la llamada.
- Recalibracion de umbrales sin reinferencia (rethreshold) sobre puntuaciones en bruto.
- Probabilidades de inclusion calibradas (calibrated_prob) con ajuste opcional de prevalencia previa.
- Procesamiento por lotes de grandes volumenes de citas en CPU (10.000 citas en 1,1 minutos con 16 hilos).
- Ejecucion sin GPU y sin PyTorch, solo con onnxruntime, tokenizers, numpy y huggingface_hub.
- Cubre los nueve disenos de estudio clinico contemplados en el benchmark Medevi-Screen-100.
- Capacidades multilingues: limitadas al ingles.
- No dispone de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Cribado inicial en revisiones sistematicas Cochrane: el modelo filtra titulos y resumenes con sensibilidad objetivo del 99 %, reduciendo el volumen que llega a revision manual y manteniendo una tasa de falsos negativos controlada (4 de 100 revisiones por debajo del 99 % de sensibilidad segun la model card).
- Triaje en pipelines de evidencia viva (living reviews): al ejecutarse en CPU y sin coste de API, puede reejecutarse periodicamente sobre nuevas citas indexadas en PubMed sin infraestructura GPU.
- Despliegue en portatiles de investigadores: con 4 hilos de CPU procesa 10.000 citas en 2,3 minutos, lo que permite cribar lotes completos en un equipo de sobremesa convencional.
- Prefiltrado antes de un revisor humano en equipos con recursos limitados: la curva de umbrales ajustable permite elegir un punto de operacion agresivo (por ejemplo, sensibilidad 0,95) para reducir carga manual cuando el presupuesto de revision es bajo.
- Integracion en flujos automatizados de gestion bibliografica: el script medevi_lite.py expone una API de Python (MedeviLiteScreener.from_pretrained y screen) que se puede encadenar con exportadores de RIS/BibTeX.
- Docencia y prototipado de metodologias de cribado automatizado: el tamano de 13,4 MB y la licencia Apache 2.0 facilitan su uso en entornos academicos y en experimentos reproducibles.
- Clasificacion por lotes en servidores sin acelerador: el formato ONNX permite servir el modelo con onnxruntime en contenedores ligeros, sin dependencias de CUDA.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Medevi-Screen-100 (100 revisiones sistematicas no vistas, 3.208 citas, 9 disenos clinicos). Se comparan dos puntos de operacion de Medevi-Rideau-1.0 (J de Youden y umbral de sensibilidad 99 %) con modelos frontera y con los modelos base sin ajustar:

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | J de Youden (%) | Revisiones <99% |
|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 USD | 76,6 | 79,5 | 56,2 | 61/100 |
| Kimi K3.1 Pro (NIM) | 0 USD | 80,8 | 79,4 | 60,2 | 51/100 |
| GPT-6.2-Sol (xhigh) | 79,58 USD | 82,4 | 78,4 | 60,8 | 50/100 |
| GPT-6.2-Astra (xhigh) | 227,44 USD | 83,7 | 77,2 | 60,8 | 46/100 |
| pplx-decider-flash-v1.3 (4,5B, sin ajuste) | 0 USD | 84,0 | 70,1 | 54,1 | 49/100 |
| pplx-decider-v1.3 (26,1B, sin ajuste) | 0 USD | 84,8 | 75,2 | 60,0 | 42/100 |
| Medevi-Rideau-1.0 (J de Youden) | 0 USD | 83,7 | 64,4 | 48,1 | 53/100 |
| Medevi-Rideau-1.0 (umbral 99 %) | 0 USD | 99,0 | 19,4 | no disponible | 4/100 |

El modelo tambien reporta una especificidad global en el punto de 99 % de sensibilidad (Global Sp@99) del 20,0 %. La calibracion de Platt reduce el ECE de 0,3259 a 0,0241 (factor 13,5). No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 0 MB de VRAM.
- GPU recomendadas: ninguna; el modelo esta disenado para CPU.
- Cabe en cualquier portatil: el artefacto INT8 ocupa 13,4 MB y la RAM necesaria es minima (orden de decenas de MB con onnxruntime).
- Opciones de despliegue: onnxruntime en CPU (via medevi_lite.py), contenedores ligeros, integracion en scripts de Python. No se documenta soporte para vLLM, llama.cpp ni Ollama, al no ser un modelo generativo.
- Rendimiento: 10.000 citas en 1,1 minutos con 16 hilos de CPU y 2,3 minutos con 4 hilos, segun la model card. La latencia por cita no se detalla de forma explicita, pero se deduce del throughput anterior (del orden de miles de citas por minuto con 16 hilos).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto | Sens/Spec en el punto 99 % | Licencia | Coste API |
|---|---|---|---|---|---|---|
| Medevi-Rideau-1.0 | ELECTRA-small INT8 ONNX (CPU) | 13,4 MB | 256 tokens | 99,0 / 19,4 | Apache 2.0 | 0 USD |
| Medevi-Louise-1.0 | CPU flagship INT8 ONNX | 117 MB | no disponible | 99,8 / 22,5 | no disponible en la informacion | 0 USD |
| Medevi-Robson-1.0 | Adaptador sobre modelo de 4,5B BF16 (GPU) | 465 MB adaptador | no disponible | 99,4 / 24,1 | no disponible en la informacion | 0 USD |
| Medevi-Logan-1.0 | Adaptador sobre modelo de 26,1B BF16 (GPU) | 1,66 GB adaptador | no disponible | 99,8 / 23,1 | no disponible en la informacion | 0 USD |

Frente a los modelos frontera de razonamiento (GPT-6.2-Astra, GPT-6.2-Sol, Kimi K3.1 Pro), Medevi-Rideau-1.0 iguala o supera la sensibilidad en el punto de 99 % a coste cero y con una fraccion minima del computo, a cambio de una especificidad mucho menor (19,4 % frente a 77,2-79,5 %). Dentro de la propia familia Medevi, Louise mejora la sensibilidad (99,8 %) y la especificidad (22,5 %) a costa de un artefacto 8,7 veces mayor y un throughput 6,6 veces menor en el mismo hardware.

## Limitaciones y advertencias

- Solo admite ingles; las citas en otros idiomas no estan cubiertas.
- La ventana de contexto es de 256 tokens, por lo que resumenes largos se truncan y pueden perder informacion relevante para la decision.
- La especificidad en el punto de operacion de alta sensibilidad es baja (19,4 %), lo que implica que el modelo reduce poco el volumen de revision manual cuando se prioriza no perder estudios.
- En el punto de J de Youden la sensibilidad cae al 83,7 %, por debajo de varios modelos frontera, y en 53 de 100 revisiones no alcanza el 99 % de sensibilidad.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea: el modelo puede excluir estudios relevantes, con el coste metodologico que ello tiene en una revision sistematica.
- La calibracion de Platt y los umbrales estan ajustados sobre el conjunto de validacion del autor; su transferencia a otros dominios clinicos o a otras bases de datos no esta verificada en la informacion disponible.
- El autor es independiente y el modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/electra-small-discriminator.
- El benchmark Medevi-Screen-100 es propiedad del autor; no se dispone de resultados en benchmarks publicos de terceros.
- No sustituye la revision humana en contextos regulatorios o de salud; debe usarse como herramienta de triaje con supervision metodologica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-rideau-1.0
- Modelo base: https://huggingface.co/google/electra-small-discriminator
- Medevi-Louise-1.0 (CPU flagship): https://huggingface.co/nguyenldavid/medevi-louise-1.0
- Medevi-Robson-1.0 (single-GPU): https://huggingface.co/nguyenldavid/medevi-robson-1.0
- Medevi-Logan-1.0 (flagship GPU): https://huggingface.co/nguyenldavid/medevi-logan-1.0
