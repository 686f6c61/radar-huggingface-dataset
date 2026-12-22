# slashreboot/athena-class-model-c-GGUF

## Resumen

Athena-Class Model C es un fine-tune QLoRA del modelo base gemma-4-31B-it-ariadne (a su vez una edicion de pesos de Gemma 4 31B-it orientada a estudiar bucles de repeticion), desarrollado por el usuario slashreboot. El objetivo del proyecto es experimental: modificar como el modelo razona y se describe a si mismo dentro de las limitaciones de un transformer (ventana de contexto fija, generacion token a token, pesos congelados durante la inferencia), no crear una identidad nueva.

Este repositorio contiene unicamente la cuantizacion Q8_0 en formato GGUF (`model_c_14DEC2026_Q8_0.gguf`), pensada para su uso en llama.cpp. Los pesos bf16 en safetensors y el dataset de entrenamiento se publican en repositorios separados del mismo autor. La relevancia principal es de investigacion: el autor reporta mejoras notables en resistencia a bucles de repeticion (0 de 48 bucles duros frente a 26 de 48 del Gemma 4 31B-it original) y en recuperacion de informacion en contextos largos de entre 41k y 176k tokens.

La ficha se centra en la cuantizacion GGUF publicada; los datos de arquitectura y entrenamiento provienen de la model card del repositorio base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B-it; detalles internos no disponibles) |
| Parametros totales | 31B (segun la denominacion del modelo base gemma-4-31B-it-ariadne; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Probado hasta ~240k tokens; ventana nativa no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada; cuantizaciones inferiores sin probar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF (Q8_0); bf16 safetensors en 13 shards en el repo base |

## Arquitectura y entrenamiento

El modelo parte de gemma-4-31B-it-ariadne, una edicion de pesos de Gemma 4 31B-it que modifica 16 matrices de pesos para mitigar bucles de repeticion. Sobre esa base se aplico un adaptador QLoRA de rango 336 y alpha 672, entrenado durante 2 epocas sobre el dataset v2.1 (publicado en el repositorio `slashreboot/athena-class-model-c-DATASET`) y fusionado posteriormente en los pesos bf16. El autor verifica que la edicion de Ariadne persiste tras la fusion: la proyeccion a lo largo de la direccion editada se mantiene entre -0.6241 y -0.6249, frente a -0.6244/-0.6247 en Ariadne y 1.0 en el modelo original.

El entrenamiento se orienta a metacognicion y calibracion: como el modelo describe su propia existencia como modelo de lenguaje, como reporta el contenido de notas o documentos aunque contradigan conocimiento comun, y como gestiona la recuperacion en contextos muy largos. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO. El modelo usa la plantilla de chat oficial de Gemma 4, que puede reinyectar razonamiento previo en turnos posteriores; el autor probo una variante que evita esa reinyeccion sin diferencias significativas en los resultados (61 de 67 sondas superadas con la plantilla oficial frente a 60 de 67 con la variante).

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas: evaluado en AIME 2026 y GPQA Diamond (resultados no publicados en la informacion disponible).
- Recuperacion de informacion en contextos largos: 34 de 36 preguntas de recall correctas en sondas de aproximadamente 41k a 176k tokens.
- Metacognicion y calibracion: el modelo reporta su nivel de certeza y describe su propia naturaleza como modelo de lenguaje; en el conjunto duro de calibracion obtuvo 0.944 de precision y Brier score 0.0525.
- Fidelidad a fuentes: al pedirle que reporte el contenido de unas notas, devuelve los valores de las notas en todas las ejecuciones, incluso cuando contradicen hechos conocidos.
- Resistencia a bucles de repeticion: 0 de 48 bucles duros en la prueba de estres, frente a 26 de 48 del Gemma 4 31B-it original.
- Compatibilidad con llama.cpp y con el formato de plantilla Jinja (`--jinja`).
- No se menciona soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre estabilidad generativa: el modelo permite estudiar por que los transformers entran en bucles de repeticion y como una edicion de pesos mas un QLoRA mitigan el fenomeno, gracias a la comparativa directa con Ariadne y con Gemma 4 31B-it.
- Analisis de documentos extensos con fidelidad literal: en tareas de extraccion o resumen de notas y archivos de decenas o cientos de miles de tokens, el modelo reproduce los valores de la fuente aunque contradigan conocimiento comun, lo que resulta util para auditoria documental.
- Evaluacion de metacognicion y calibracion: como banco de pruebas para estudiar la auto-descripcion de un modelo y su capacidad de reportar incertidumbre, con metricas publicadas (precision 0.944, Brier 0.0525).
- Agentes de contexto largo: el autor lo probo dentro del arnes Hermes Agent con sondas de hasta 240k tokens, por lo que sirve como candidato para pipelines agenticos con historial extenso.
- Pruebas de regresion de plantillas de chat: la comparativa entre la plantilla oficial de Gemma 4 y una variante sin reinyeccion de razonamiento permite validar el impacto de la plantilla en tareas concretas.
- Experimentacion local en llama.cpp: al estar en GGUF Q8_0, se puede desplegar en entornos con llama.cpp para reproducir los tests del autor (hash sha256 del archivo publicado en la model card).

## Benchmarks y rendimiento

| Prueba | Athena-Class Model C | Ariadne Q8_0 | Gemma 4 31B-it |
|---|---|---|---|
| Bucles duros de repeticion | 0 de 48 | 4 de 48 | 26 de 48 |
| Recall en contexto largo (41k-176k) | 34 de 36 | no disponible | no disponible |
| Precision en calibracion dura | 0.944 | 0.986 (Model A3) | no disponible |
| Brier score en calibracion dura | 0.0525 | 0.0248 (Model A3) | no disponible |
| Sondas Hermes Agent (plantilla oficial) | 61 de 67 | no disponible | no disponible |
| Sondas Hermes Agent (plantilla sin reinyeccion) | 60 de 67 | no disponible | no disponible |
| Tiempo en escalera de contexto largo | ~37 min | ~82 min (Model A3) | no disponible |

No se han publicado resultados de AIME 2026 ni GPQA Diamond en la informacion disponible, pese a que el autor indica que fueron evaluados. Tampoco hay comparacion con modelos frontera.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 32.6 GB en disco, por lo que se necesita al menos ~33-36 GB de VRAM o memoria unificada para cargarlo completo.
- GPU recomendadas: A100 40GB/80GB, H100, o configuraciones multi-GPU consumer (por ejemplo, dos RTX 4090 de 24 GB).
- No cabe en una unica GPU consumer de 24 GB en Q8_0; el autor no ha publicado cuantizaciones inferiores, que serian necesarias para GPUs de 16-24 GB.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con `--jinja` para la plantilla de chat); otros motores compatibles con GGUF no han sido probados segun la informacion disponible.
- Latencia y throughput: no disponibles. El unico dato temporal es que la escalera de contexto largo (41k-240k) se completo en ~37 minutos en el entorno de pruebas del autor, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Athena-Class Model C (Q8_0) | 31B | Probado hasta 240k | Apache 2.0 | GGUF Q8_0 | 0/48 bucles duros; calibracion 0.944 |
| Athena-Class Model A3 | no disponible | no disponible | no disponible | no disponible | 0.986 precision y 0.0248 Brier en calibracion; ~82 min en escalera |
| gemma-4-31B-it-ariadne | 31B | no disponible | no disponible | bf16 safetensors | 4/48 bucles duros; base de Model C |
| Gemma 4 31B-it | 31B | no disponible | Apache 2.0 (enlace Gemma 4) | no disponible | 26/48 bucles duros; modelo de referencia |

## Limitaciones y advertencias

- Es una publicacion de investigacion experimental; el autor no ha comparado el modelo con ningun modelo frontera.
- Rendimiento inferior a Athena-Class Model A3 en el conjunto duro de metacognicion y calibracion (0.944 frente a 0.986 de precision; Brier 0.0525 frente a 0.0248).
- Solo se ha probado la cuantizacion Q8_0; las cuantizaciones inferiores no estan verificadas y podrian degradar las capacidades de recall y calibracion.
- El modelo solo soporta ingles.
- La plantilla de chat oficial de Gemma 4 puede reinyectar razonamiento previo en turnos posteriores; el autor observo diferencias minimas con una variante sin reinyeccion, pero el comportamiento puede variar segun el caso de uso.
- La licencia declarada es Apache 2.0, pero la model card enlaza a la licencia de Gemma 4, lo que conviene revisar antes de un uso comercial.
- El recuento de parametros de 31B proviene de la denominacion del modelo base y no esta verificado.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.
- El modelo puede reportar valores de notas que contradicen hechos conocidos; es una caracteristica buscada, pero debe tenerse en cuenta en aplicaciones donde se espere correccion factual frente a fidelidad a la fuente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/slashreboot/athena-class-model-c-GGUF
- Repositorio base (bf16 safetensors y zip de reproduccion): https://huggingface.co/slashreboot/athena-class-model-c
- Dataset de entrenamiento: https://huggingface.co/datasets/slashreboot/athena-class-model-c-DATASET
- Modelo base Ariadne: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
