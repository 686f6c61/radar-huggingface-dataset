# tyzhu/Ouro-2.6B-TOFU-NPO4-seed1

## Resumen

Ouro-2.6B-TOFU-NPO4-seed1 es un checkpoint de investigacion derivado de ByteDance/Ouro-2.6B, un transformer con pesos compartidos entre iteraciones (looped transformer) de 2.667.974.657 parametros. El autor, tyzhu (Tongyao Zhu y colaboradores), lo publica como artefacto del articulo "Shared Weights, Uneven Forgetting: Unlearning in Looped Language Models" (arXiv 2612.49111), centrado en el olvido selectivo de conocimiento en modelos con pesos recurrentes.

El modelo aplica optimizacion por preferencia negativa (NPO) durante 130 pasos y unicamente en el loop 4 de la red, sobre el conjunto forget10 del dataset locuslab/TOFU, que contiene autores ficticios. El resultado es un olvido desigual entre loops: el modelo olvida en la cuarta iteracion (conocimiento residual 0.035) mientras que los loops 1, 2 y 3 conservan parte de la informacion (0.307, 0.266 y 0.090 respectivamente).

Su relevancia es metodologica, no de producto: demuestra que en arquitecturas con pesos compartidos el conocimiento no se distribuye de forma homogenea entre iteraciones y que el olvido puede aplicarse de manera selectiva por loop. No esta pensado para despliegue en produccion, sino para reproducir y estudiar tecnicas de machine unlearning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (pesos compartidos entre loops; arquitectura Ouro) |
| Parametros totales | 2.667.974.657 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se publican en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,7 GB; pesos en FP32) |

## Arquitectura y entrenamiento

El checkpoint parte de ByteDance/Ouro-2.6B, un modelo con arquitectura de transformer por loops en el que un mismo bloque de pesos se reutiliza a lo largo de varias iteraciones de computo, de modo que la profundidad efectiva se obtiene iterando en lugar de apilando capas con pesos independientes. La inferencia expone lecturas (readouts) por cada loop, lo que permite analizar la representacion en cada iteracion por separado.

El entrenamiento de olvido usa NPO (optimizacion por preferencia negativa) aplicado exclusivamente en el loop 4, durante 130 pasos, con la semilla 1 y sobre el subconjunto forget10 de locuslab/TOFU. La model card reporta conocimiento residual como la fraccion de la ventaja del modelo original sobre el modelo retain que permanece en el conjunto forget: 0.307 en loop 1, 0.266 en loop 2, 0.090 en loop 3 y 0.035 en loop 4. El autor considera un loop "limpio" cuando la media entre semillas es igual o inferior a 0.10, umbral que solo cumple el loop 4 en este checkpoint. No se documentan detalles del dataset de entrenamiento del modelo base, numero de tokens, ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla del modelo base Ouro.
- Lectura de logits y representaciones por loop individual (loops 1 a 4) mediante la libreria looped-unlearning.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun los metadatos del Hub.
- Capacidad especial: exhibit de unlearning selectivo por loop, con olvido concentrado en el loop 4 y retencion parcial en los anteriores.
- Requiere `trust_remote_code=True` y el codigo personalizado de la version original de Ouro; probado con transformers 4.57.1.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como referencia reproducible del efecto de aplicar NPO solo en el ultimo loop de un transformer recurrente, para comparar con las variantes LoopNPO, retain90 y las semillas 0 y 2.
- Analisis de distribucion del conocimiento por capa logica: mediante `readouts()` se pueden extraer logits en cada loop y medir como cambia la prediccion de una pregunta antes y despues del olvido, algo util para estudiar donde reside un hecho dentro de la red.
- Evaluacion de metricas de retencion y olvido: el conocimiento residual reportado (0.307, 0.266, 0.090, 0.035) permite validar pipelines propios de evaluacion de unlearning contra cifras publicadas del articulo.
- Reproduccion de articulos academicos: el codigo de tongyao-zhu/looped-unlearning y los siete checkpoints de la familia permiten recomponer el experimento completo y comprobar resultados.
- Estudio de robustez de mecanismos de privacidad en LLM: aunque TOFU usa autores ficticios, la metodologia de NPO por loop es transferible a escenarios de eliminacion de datos sensibles, y el checkpoint sirve como banco de pruebas controlado.
- Docencia y formacion: es un caso concreto y de tamano manejable (2,6B parametros) para ilustrar conceptos de looped transformers, pesos compartidos y optimizacion por preferencia negativa en un curso o seminario.
- No se recomienda para atencion al cliente, generacion de codigo en produccion ni ninguna aplicacion desplegada, segun advierte expresamente el autor.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las cifras de conocimiento residual por loop, no benchmarks estandar como MMLU o HumanEval.

| Metrica | Loop 1 | Loop 2 | Loop 3 | Loop 4 |
|---|---:|---:|---:|---:|
| Conocimiento residual (fraccion de la ventaja sobre retain) | 0.307 | 0.266 | 0.090 | 0.035 |

Un valor menor implica mayor olvido; el autor marca un loop como limpio cuando la media entre semillas es igual o inferior a 0.10. No se han publicado resultados de benchmarks de tareas generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia de peso, 2,67B parametros en FP32 ocupan unos 10,7 GB, que coinciden con el tamano del repo; en bfloat16 serian aproximadamente 5,3 GB.
- El ejemplo de la model card carga el modelo en bfloat16 sobre CUDA y ejecuta una entrada corta en modo inferencia.
- GPU recomendadas: no especificadas por el autor. Por tamano de pesos, una GPU consumer de 16 GB o mas (por ejemplo RTX 4080 o RTX 4090) permitiria cargar la version en bfloat16 con margen, aunque no hay mediciones publicadas.
- Si cabe en consumer GPU: previsiblemente si en bfloat16 con 16 GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: transformers con `trust_remote_code=True` (probado con la version 4.57.1) y el paquete looped-unlearning para acceso a readouts. vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-2.6B-TOFU-NPO4-seed1 (este) | 2.667.974.657 | No disponible | Unlearning NPO solo en loop 4 | Apache 2.0 | Hub publico |
| Ouro-2.6B-TOFU-NPO4-seed0 / seed2 | 2.667.974.657 | No disponible | Misma receta, otras semillas | Apache 2.0 | Hub publico |
| Ouro-2.6B-TOFU-LoopNPO-seed0 / seed1 | No disponible | No disponible | Unlearning distribuido entre loops | Apache 2.0 | Hub publico |
| Ouro-2.6B-TOFU-retain90 | No disponible | No disponible | Entrenamiento solo en retain | Apache 2.0 | Hub publico |
| ByteDance/Ouro-2.6B | 2.667.974.657 | No disponible | Modelo base looped transformer | No disponible | Hub publico |

La comparativa mas directa es dentro de la propia familia de checkpoints TOFU del autor, que comparten arquitectura, tamano y licencia. No se dispone de datos de rendimiento comparado con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card declara explicitamente que estos checkpoints no estan destinados a despliegue.
- Comportamiento de olvido desigual: los loops 1 a 3 conservan conocimiento parcial del conjunto forget, por lo que el olvido no es completo en el modelo.
- Sesgos conocidos: no documentados; el modelo base y el dataset TOFU usan autores ficticios, lo que limita la extrapolacion a datos reales.
- Riesgo de alulicionacion: no evaluado en la informacion disponible; al estar parcialmente olvidado, es esperable que las respuestas sobre el conjunto forget y sobre temas relacionados sean inconsistentes entre loops.
- Limitacion de idioma: solo ingles.
- Longitud de contexto no documentada, lo que impide garantizar su comportamiento en entradas largas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio en el entorno de inferencia.
- Licencia Apache 2.0, sin restricciones adicionales conocidas para uso comercial, aunque el autor desaconseja su uso en produccion.
- El checkpoint forma parte de una serie de semillas (0, 1 y 2); las conclusiones sobre olvido limpio se definen sobre la media, no sobre este checkpoint aislado.

## Enlaces

- Hugging Face: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed1
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset: https://huggingface.co/datasets/locuslab/TOFU
- Articulo: https://arxiv.org/abs/2612.49111
- Codigo y mediciones: https://github.com/tongyao-zhu/looped-unlearning
- Checkpoint original TOFU: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-original
- Checkpoint retain90: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-retain90
- NPO4 seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed0
- NPO4 seed2: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-NPO4-seed2
- LoopNPO seed0: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed0
- LoopNPO seed1: https://huggingface.co/tyzhu/Ouro-2.6B-TOFU-LoopNPO-seed1
