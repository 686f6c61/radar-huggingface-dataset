# Soulfate24/AutoRound-ASHQ1_Double-Quantization_Suite

## Resumen

AutoRound-ASHQ1_Double-Quantization_Suite es un conjunto de artefactos GGUF publicados por el usuario Soulfate24 bajo el paraguas de la herramienta Paretrix (v3.3.1), una suite empirica de cuantizacion activation-aware para modelos GGUF orientada a llama.cpp. El modelo base declarado es `wepiqx/ASHQ1`, del que se derivan las distintas escalas de cuantizacion planificadas mediante un enfoque de Pareto y mochila exacta (knapsack) sobre mediciones de divergencia KL frente a los logits en BF16. No se trata de un modelo entrenado desde cero, sino de una familia de pesos cuantizados con metodologia propia.

La propuesta tecnica central es que, en lugar de aplicar una familia de bits uniforme a toda la red, Paretrix mide la respuesta de cada clase de tensores a cada movimiento de cuantizacion (que clases son caras de recortar, cuales son casi gratis y cuales compensan una inversion de bits) y reparte el presupuesto donde las mediciones muestran mayor retorno. Cada escala de la escalera Mod-3 aterriza en un multiplo del 3 por ciento del peso BF16 original, con nombres del tipo `model-Paretrix-<Tier>-<XX>pc.gguf` y una tolerancia de ±1,5 puntos porcentuales.

La relevancia actual del repositorio es metodologica: documenta un pipeline reproducible de planificacion, duelos contra campeones previos y compilacion de priors entre modelos de la misma familia. No obstante, la informacion disponible no incluye detalles sobre el modelo base `wepiqx/ASHQ1` (parametros, contexto, datos de entrenamiento), y el repositorio registra 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo base `wepiqx/ASHQ1`; el pipeline soporta arquitecturas tipo qwen35 GDN y dense SWA segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los duelos de evaluacion se realizan a ctx 4096×8) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure como bases; escaleras Paretrix en 48%, 42%, 36%, 33%, 30%, 27%, 24% y 21% del peso BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp; build 12420 referenciado) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino pesos cuantizados. El modelo base es `wepiqx/ASHQ1`, del que no se proporcionan datos de arquitectura, numero de parametros ni composicion del dataset de entrenamiento en la informacion disponible. El pipeline Paretrix parte de cuatro bases de cuantizacion (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensores, la mueve de forma aislada a cada tipo disponible midiendo la divergencia KL frente a los logits BF16 de referencia. Con esas celdas de sensibilidad, una mochila exacta planifica cada escala y un duelo a regimen de veredicto (ctx 4096×8) decide si el plan sustituye al campeon de la escala.

La innovacion destacable es el sistema de transferencia de conocimiento entre modelos: las celdas se almacenan en unidades de la sensibilidad del modelo (σ = KLD de IQ4_XS-imx menos KLD de Q8_0), de modo que checkpoints de distintos tamanos y fidelidades comparten escala. Se definen tres niveles superpuestos: cache del modelo (`model-paretrix.json`), linea de familia (`arch-paretrix/<arch>-paretrix.json`) y prior universal (`arch-paretrix/generic-paretrix.json`). Segun la model card, las celdas FFN de familias distintas (NeoHorse con qwen35 GDN y Spark con dense SWA) coinciden en un 10-20% mientras que la atencion difiere entre 3 y 5 veces, lo que sugiere que los precios FFN transfieren entre familias y la atencion permanece como ley de familia. Tambien se menciona soporte para modulos de decodificacion especulativa (draft), vision, audio y decision models.

## Capacidades

- Generacion de texto en formato GGUF compatible con llama.cpp, heredando las capacidades del modelo base `wepiqx/ASHQ1`.
- Cuantizacion con preservacion de fidelidad medible: escalas desde 48% (archivo de alta fidelidad, KLD 0,0025 en la referencia OvisOCR3 0,8B) hasta 21% (KLD 0,2947 en la misma referencia).
- Planificacion especifica por clase de tensores, con ajuste local de un paso arriba y abajo por clase tras el duelo contra el campeon.
- Soporte declarado en los tags para modulos de decodificacion especulativa (draft), vision, audio y decision models, aunque no se detalla que artefactos concretos los implementan en este repositorio.
- Evaluacion de modelos de decision mediante dos niveles de estrellas: dos estrellas conserva las respuestas del BF16 y una estrella conserva su calidad.
- Transferencia de conocimiento entre checkpoints de la misma familia mediante priors en unidades σ.
- No se documentan capacidades de tool calling, agentes, multilingueismo ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Despliegue en llama.cpp con presupuesto de VRAM ajustado: seleccionar la escala Mini (30%) o Nano (27%) para modelos de 9B o mas en GPUs de 8 GB, segun la guia de la model card.
- Archivo de alta fidelidad: usar la escala Fidelity (48%) planificada desde Q8_0 cuando se requiere maxima proximidad a los logits BF16, con KLD de referencia 0,0025 en el modelo de prueba.
- Servicio de produccion general: la escala Quality (36%) esta pensada como nivel de produccion general, con KLD de referencia 0,0139.
- Codigo y matematicas: la escala Precision (42%) se orienta a codigo, matematicas y razonamiento de alta entropia, con KLD de referencia 0,0047.
- Despliegue en el borde: las escalas Pico (24%) y Femto (21%) cubren presupuestos de borde, con KLD de referencia 0,1702 y 0,2947 respectivamente.
- Evaluacion de metodologias de cuantizacion: el repositorio sirve como caso de estudio reproducible del pipeline Paretrix (`python Paretrix.py ladder ./MyModel`), util para investigadores que quieran replicar la planificacion Pareto + knapsack sobre sus propios checkpoints.
- Reutilizacion de priors en finetunes: copiar el cache `model-paretrix.json` de este modelo como prior para un finetune del mismo `model_type`, remedindo solo las celdas sobre las que se apoyan los planes.

## Benchmarks y rendimiento

La model card incluye mediciones de KLD para la escalera de referencia sobre OvisOCR3 (0,8B), no sobre el modelo base de este repositorio. Se reproducen a continuacion como datos de la metodologia:

| Escala | Ratio | KLD (OvisOCR3 0,8B) |
|---|---:|---:|
| Fidelity | 48% | 0,0025 |
| Precision | 42% | 0,0047 |
| Quality | 36% | 0,0139 |
| Compact | 33% | 0,0292 |
| Mini | 30% | 0,0527 |
| Nano | 27% | 0,0824 |
| Pico | 24% | 0,1702 |
| Femto | 21% | 0,2947 |

Los umbrales de recomendacion por tamano de modelo son: 16B o mas con KLD inferior a 0,10 y objetivo top-p del 87%; de 8B a menos de 16B con KLD inferior a 0,08 y 88,5%; de 4B a menos de 8B con KLD inferior a 0,06 y 90%; de 2B a menos de 4B con KLD inferior a 0,04 y 91,5%; y por debajo de 2B con KLD inferior a 0,02 y 93%. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para este repositorio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa, ya que depende del tamano del modelo base `wepiqx/ASHQ1`, que no se especifica. Como referencia, la model card indica que la escala Mini (30%) esta pensada para modelos de 9B o mas en 8 GB de VRAM.
- GPU recomendadas: no disponibles para este repositorio concreto. El pipeline se evalua con llama.cpp build 12420.
- Cabe en GPU de consumo: la propia metodologia contempla despliegue en 8 GB de VRAM en la escala Mini para modelos de 9B o mas; para el resto de escalas depende del tamano del modelo base.
- Opciones de despliegue: llama.cpp (motor principal), con pesos en formato GGUF. La model card referencia `gguf-py` como herramienta auxiliar. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con parametros, contexto y rendimiento verificables. La unica referencia cuantitativa es la comparacion interna de la model card entre familias de arquitectura (qwen35 GDN y dense SWA) en unidades σ, que no constituye una comparativa de modelos publicos.

## Limitaciones y advertencias

- El repositorio registra 0 descargas y 5 likes, lo que sugiere una validacion externa practicamente nula.
- No se dispone de informacion sobre el modelo base `wepiqx/ASHQ1`: parametros, contexto, datos de entrenamiento e idiomas son desconocidos, lo que impide evaluar sus sesgos y su calidad intrinseca.
- Las mediciones de KLD publicadas corresponden a OvisOCR3 (0,8B), no al modelo de este repositorio, por lo que no garantizan el comportamiento de estas escalas en `ASHQ1`.
- La recomendacion de escala depende de umbrales de KLD y objetivos top-p definidos por el autor; no hay validacion independiente de esos criterios.
- Los tags declaran soporte para vision, audio, decision models y decodificacion especulativa, pero no se detalla que artefactos concretos los implementan; conviene verificar la presencia real de dichos modulos antes de usarlos en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuya licencia y procedencia no se documentan en la informacion disponible, debe verificarse la licencia de `wepiqx/ASHQ1` antes de redistribuir.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible; dependen enteramente del modelo base.
- La metodologia asume que las celdas de sensibilidad transferibles entre familias son validas en un rango del 10-20% para FFN; desviaciones mayores en arquitecturas no medidas pueden degradar la planificacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Soulfate24/AutoRound-ASHQ1_Double-Quantization_Suite
- Modelo base: https://huggingface.co/wepiqx/ASHQ1
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper referenciado (arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arxiv:2605.00649): https://arxiv.org/abs/2605.00649
- Paper referenciado (arxiv:2503.01840): https://arxiv.org/abs/2503.01840
