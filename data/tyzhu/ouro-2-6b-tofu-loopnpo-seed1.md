# tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1

## Resumen
Ouro-2.6B-TOFU-LoopNPO-seed1 es un checkpoint experimental de *machine unlearning* derivado del modelo ByteDance/Ouro-2.6B, un transformer con pesos compartidos entre capas recurrentes (looped transformer). El autor, tyzhu (Tongyao Zhu), lo entrena para olvidar el conjunto `forget10` del dataset TOFU (fictional authors) mediante la tecnica LoopNPO, que promedia la perdida NPO en los bucles de salida 1, 2, 3 y 4 durante 130 pasos con semilla de desaprendizaje 1.

El modelo pesa 2.667.974.657 parametros y se almacena en safetensors en FP32, con codigo personalizado (`custom_code`) para cargar la arquitectura Ouro. Acompaña al articulo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models" (arXiv:2612.49111) y sirve como artefacto de investigacion para estudiar si el desaprendizaje se propaga de forma uniforme entre bucles cuando los pesos estan compartidos.

Es relevante porque documenta el phenomena de "olvido desigual" entre capas recurrentes: el residual de conocimiento de la informacion a olvidar es 0.002 en el bucle 1, 0.022 en el 2, 0.028 en el 3 y 0.035 en el 4, lo que muestra una clara degradacion en funcion de la profundidad de computo. Licencia Apache-2.0, idioma ingles, uso previsto exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (transformer con pesos compartidos entre bucles recurrentes), con exit gate lineal adaptativo; `custom_code` de Ouro |
| Parametros totales | 2.667.974.657 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; los pesos se distribuyen en FP32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32), libreria `transformers` con `trust_remote_code=True` |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Ouro de ByteDance, un transformer de tipo "looped" en el que un mismo bloque de pesos se aplica de forma iterativa en varios bucles de computo (en este checkpoint, los readouts relevantes son los bucles 1 a 4). La innovacion tecnica mas destacable del articulo es el entrenamiento con Loss/Objective NPO promediado sobre los bucles (LoopNPO), que evita que el olvido se concentre en las primeras capas y obliga al modelo a olvidar en los cuatro bucles simultaneamente.

El entrenamiento se realiza sobre el conjunto de desaprendizaje `locuslab/TOFU` (`forget10`), que contiene informacion de autores ficticios, durante 130 pasos con semilla 1. Los autores documentan un "residual knowledge" (fraccion de la ventaja original sobre el modelo retain que permanece en el conjunto forget) medio de 0.002 en el bucle 1, 0.022 en el 2, 0.028 en el 3 y 0.035 en el 4; denominan "bucle limpio" (cleared) a un bucle cuyo promedio sobre semillas es ≤ 0.10. Todos los bucles cumplen este criterio en el experimento. Tras el LoopNPO se reajusta el exit gate (una unica capa lineal) para que su distribucion de salida coincida con la del modelo original, de modo que las salidas a bucles fijos 1-4 corresponden al run LoopNPO del articulo, mientras que la salida ponderada por el gate y el exit adaptativo difieren de ese run.

Los pesos se almacenan en FP32 y el modelo se probo con `transformers==4.57.1`. La model card indica que las etiquetas think y la informacion de tokens de entrenamiento no se detallan en la documentacion suministrada.

## Capacidades
- Generacion de texto en ingles mediada por el flujo autoregresivo estandar de `transformers`.
- Razonamiento sobre bucles multiples: la salida del modelo expone logits en cada bucle de computo (readouts 1 a 4), lo que permite analizar como evoluciona la prediccion con la profundidad.
- Desaprendizaje selectivo: olvido del subconjunto `forget10` del dataset TOFU manteniendo, segun la documentacion, el comportamiento del modelo retenedor (`retain90`) sobre el resto.
- Uso de exit adaptativo: la arquitectura incluye un exit gate que pondera la salida a distintos bucles.
- Compatibilidad con el paquete `looped-unlearning` para obtener logits por bucle (`readouts(model, "ouro", input_ids, attention_mask, [1,2,3,4])`).
- No consta soporte de tool calling, agentes, vision, audio ni modo thinking en la documentacion suministrada.
- Modelo conversacional (`conversational`) segun los tags del Hub, orientado a la investigacion del comportamiento post-desaprendizaje.

## Casos de uso
- Estudio academico de *machine unlearning*: comparar los residuales por bucle del checkpoint frente a sus hermanos `NPO4` y `retain90` para medir sesgo de olvido entre capas recurrentes.
- Benchmark de robustez de tecnicas NPO sobre modelos con pesos compartidos: reproducir el experimento con las tres semillas publicadas y comparar el residual 0.002-0.035 en los bucles 1-4.
- Analisis mecanistico de representaciones: usar `readouts` para inspeccionar los logits por bucle y estudiar en que profundidad persiste la informacion "olvidada".
- Auditoria de privacidad: verificar si un modelo al que se le ha aplicado desaprendizaje permite reconstruir informacion de autores ficticios mediante ataques de extraccion.
- Docencia y formacion: material de ejemplo para explicar arquitecturas looped y tecnicas de desaprendizaje en cursos de ML.
- Validacion de codigo de terceros: servir como checkpoint de referencia para probar el paquete `looped-unlearning` y el `custom_code` de Ouro con `transformers==4.57.1`.
- No se recomienda para despliegue en produccion: la propia model card advierte de que son artefactos de investigacion.

## Benchmarks y rendimiento
La documentacion suministrada solo publica la metrica de residual knowledge por bucle (fraccion de la ventaja original que permanece en el conjunto forget), descrita como el criterio principal del articulo:

| Metrica | Loop 1 | Loop 2 | Loop 3 | Loop 4 |
|---|---:|---:|---:|---:|
| Residual knowledge | 0.002 | 0.022 | 0.028 | 0.035 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en BF16/FP16: aproximadamente 5,3 GB para los 2.67 B parametros; el checkpoint en FP32 ocupa alrededor de 10,7 GB en disco (tamano de repo reportado), por lo que en FP32 requiere ~10,7 GB de VRAM.
- Cabe en GPUs consumer: si, en tarjetas con 12-16 GB (RTX 3060 12 GB, RTX 4070 Super, RTX 4080) en BF16; en FP32 se recomienda RTX 3090/4090 (24 GB) o superior.
- GPU recomendadas para investigacion: A100 40/80 GB, H100 80 GB, L40S, RTX 4090 con `torch.bfloat16`.
- Veredicto de despliegue: no esta optimizado para vLLM, TGI u Ollama en la documentacion suministrada; la carga requiere `trust_remote_code=True` y el paquete `looped-unlearning` para los readouts por bucle.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible.
- Nota: la inferencia con exit adaptativo puede ejecutar menos bucles, con la advertencia de que la salida ponderada por el gate difiere del run LoopNPO del articulo.

## Comparativa con modelos similares
La documentacion suministrada incluye los checkpoints hermanos dentro de la misma bateria experimental Ouro-2.6B-TOFU; se muestran a continuacion como comparables directos. No se dispone de datos para comparar con modelos de desaprendizaje de otros autores.

| Modelo | Base | Metodo | Residual (bucle 1 / 4) | Licencia |
|---|---|---|---|---|
| Ouro-2.6B-TOFU-original | Ouro-2.6B | Fine-tuning sin desaprendizaje | Referencia | Apache-2.0 (heredada) |
| Ouro-2.6B-TOFU-retain90 | Ouro-2.6B | Retencion sobre retain90 | Referencia (retain) | Apache-2.0 |
| Ouro-2.6B-TOFU-NPO4-seed0/1/2 | Ouro-2.6B | NPO en bucle 4 | No disponible | Apache-2.0 |
| Ouro-2.6B-TOFU-LoopNPO-seed0/1 | Ouro-2.6B | NPO promediado en bucles 1-4 | 0.002 / 0.035 | Apache-2.0 |

La comparativa textual del articulo se limita a este linaje; no se dispone de modelos externos comparables publicados en la informacion suministrada.

## Limitaciones y advertencias
- Modelo de investigacion: la model card indica explicitamente que no esta destinado a despliegue en produccion.
- Idiomas: solo ingles; no se garantiza ningun comportamiento en castellano u otros idiomas.
- Sesgos: no se ha documentado un analisis de sesgos; el checkpoint proviene de un modelo base de ByteDance sin analisis especifico en la documentacion suministrada.
- Riesgo de alucinacion: no se reporta evaluacion de fidelidad ni de alucinacion tras el desaprendizaje.
- Desigualdad del olvido: el residual 0.002 en el bucle 1 indica un olvido casi total, pero en el bucle 4 es 0.035 (17,5 veces mayor que en el bucle 1), por lo que la informacion "olvidada" no es igualmente inaccesible en todos los caminos de computo.
- Exit gate reajustado: la salida ponderada por el gate y el exit adaptativo difieren del run LoopNPO del articulo, lo que puede confundir a quien intente reproducir resultados sin leer la model card.
- Sin datos de contexto, cuantizacion ni throughput: cualquier estimacion de inferencia a partir del checkpoint debe medirse localmente.
- Licencia Apache-2.0: permite uso comercial, pero el caracter de artefacto de investigacion desaconseja su uso en productos.
- Requires `trust_remote_code=True`: la carga ejecuta codigo personalizado del repositorio Ouro, por lo que conviene auditar el codigo antes de cargarlo en entornos no confiables.
- Dependencia de versiones: probado con `transformers==4.57.1`; otras versiones pueden no funcionar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
- Articulo: https://arxiv.org/abs/2612.49111 (titulo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models", Zhu, Teh, Baldwin y Kan, 2026)
- Codigo y mediciones: https://github.com/tongyao-zhu/looped-unlearning
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset: https://huggingface.co/datasets/locuslab/TOFU
- Checkpoint original (sin desaprendizaje): https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Checkpoint retain90: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- Checkpoints NPO4 (seed0, seed1, seed2): https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0 — https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1 — https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- Checkpoint LoopNPO seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
