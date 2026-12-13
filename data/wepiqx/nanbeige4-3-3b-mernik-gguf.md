# wepiqx/Nanbeige4.3-3B-MERNIK-GGUF

## Resumen

Nanbeige4.3-3B-MERNIK-GGUF es una coleccion de cuantizaciones GGUF del modelo base Nanbeige4.3-3B, publicada por el usuario wepiqx bajo licencia Apache 2.0. El modelo base, desarrollado por Nanbeige, es un transformer de aproximadamente 4.170 millones de parametros (etiquetado comercialmente como "3B") orientado a generacion de texto conversacional en ingles y chino. Esta publicacion no es un modelo nuevo, sino un conjunto de pesos cuantizados listos para su uso con llama.cpp y ecosistemas compatibles.

La relevancia de esta ficha reside en el metodo de cuantizacion empleado: MERNIK, una herramienta del propio autor que aplica cuantizacion de precision mixta por tensor, con asignacion de niveles (Q3, Q4, Q5, Q6, Q8, IQ*) basada en analisis de divergencia KL y perplejidad. El repositorio ofrece seis variantes con presupuestos de tamano distintos (desde 1,8 GB hasta 4,2 GB) y documenta metricas de calidad (PPL, KLD, RMS delta-p y coincidencia top-p) frente a una referencia Q8_0, lo que permite elegir la variante adecuada segun las restricciones de VRAM.

El interes practico es inmediato para quienes despliegan modelos pequenos en GPU de consumo: las variantes de 2,5 GB y 3,5 GB buscan un equilibrio entre fidelidad respecto al modelo de referencia y huella de memoria, con datos medidos en lugar de estimaciones genericas. No obstante, conviene subrayar que las metricas publicadas son de compresion (PPL/KLD) y no de capacidad aguas abajo (salvo un chequeo parcial de HumanEval en la variante SMSE-2000).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B, 22 capas, 201 tensores en BF16) |
| Parametros totales | 4.169.800.704 (dato real en safetensors del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M, Q8_0, mezclas MERNIK SMSE (Q4/Q5/Q6/Q8), SMSE-1800-Q3 (IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4, Q5, Q6, Q8), Gnom-2500-Q4, Gnom-3500-Q6 (Waterfill); normas en F32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer denso de 22 capas y 201 tensores en BF16, con 4.170 millones de parametros totales. La informacion disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de RLHF o DPO; estos datos deben consultarse en la model card del modelo base. La publicacion aqui descrita corresponde exclusivamente al proceso de cuantizacion, no al entrenamiento.

La innovacion tecnica de esta publicacion es MERNIK v1.0, un pipeline de cuantizacion de precision mixta que asigna un nivel de cuantizacion a cada tensor segun su sensibilidad medida. El repositorio documenta dos familias de asignacion: SMSE (con presupuestos de 1800, 2000 y 2500 MiB) y Gnom (v5.3.1, esquema v53, familia rl4b, con presupuestos de 2500 y 3500 MiB). La variante Gnom-3500-Q6 emplea un algoritmo denominado Waterfill para repartir el presupuesto de bits entre tensores. Las normas se mantienen siempre en F32. Los sufijos Q3, Q4 y Q6 de los nombres de fichero son marcadores de nombre, no garantias de que la salida contenga solo ese nivel.

## Capacidades

- Generacion de texto conversacional en ingles y chino, segun la model card del modelo base.
- Razonamiento y generacion de codigo: la publicacion incluye una medicion parcial de HumanEval (HE y HE+) para la variante SMSE-2000, lo que sugiere evaluacion en tareas de codigo, aunque no se documentan resultados completos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a ingles y chino.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con servicios de inferencia compatibles con la API de llama.cpp.

## Casos de uso

- Despliegue en GPU de consumo para asistentes conversacionales: la variante Q4_K_M (2.455 MiB) o la SMSE-2500 (2.502 MiB) caben en tarjetas de 8 GB de VRAM junto con la cache KV, lo que permite ejecutar un chatbot local en ingles o chino sin infraestructura dedicada.
- Prototipado rapido de aplicaciones de texto: la variante SMSE-1800-Q3 (1.806 MiB) permite cargar el modelo en GPUs de 4-6 GB o incluso en CPU, adecuada para pruebas de concepto y entornos de desarrollo con recursos limitados.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica PPL, KLD, RMS delta-p y coincidencia top-p para cada variante, lo que lo convierte en un banco de pruebas util para investigadores que comparan metodos de precision mixta (SMSE frente a Gnom, Waterfill frente a asignacion convencional).
- Generacion de codigo en local: aunque las metricas de HumanEval solo se publican parcialmente, el modelo base y las variantes de mayor presupuesto (Gnom-3500-Q6, 3.500 MiB) pueden emplearse para autocompletado y generacion de fragmentos de codigo en flujos de trabajo sin conexion.
- Procesamiento de texto en chino e ingles en pipelines por lotes: con llama.cpp se puede ejecutar la variante Q8_0 (4.229 MiB) para tareas de clasificacion, resumen o extraccion donde prima la fidelidad respecto al modelo original y no la latencia.
- Investigacion sobre degradacion por cuantizacion: la tabla comparativa de KLD (por ejemplo, SMSE-2500 con KLD medio 0,1449 frente a Q4_K_M con 0,2477) permite estudiar como afecta la asignacion de bits por tensor a la distribucion de salida, un caso de uso academico concreto y medido.
- Servicio de inferencia ligero con llama.cpp server: la etiqueta endpoints_compatible y el formato GGUF permiten exponer el modelo mediante una API compatible con OpenAI en un contenedor con limites de memoria ajustados.

## Benchmarks y rendimiento

Los datos publicados miden fidelidad de cuantizacion sobre wiki.test.raw (292 muestras, n_ctx=1024, seed 7, -ngl 99) usando llama-perplexity con referencia Q8_0. No se han publicado resultados de MMLU, GSM8K ni GPQA en la informacion disponible.

| Variante | PPL | KLD medio | KLD mediana | KLD 99% | RMS delta-p % | Same top p % |
|---|---:|---:|---:|---:|---:|---:|
| Q4_K_M | 39,877 | 0,2477 | 0,0771 | 3,938 | 10,324 | 81,082 |
| Q8_0 (referencia) | 35,972 | 0 | 0 | 0 | 0 | 100 |
| SMSE-2500 | 35,936 | 0,1449 | 0,0417 | 2,194 | 7,809 | 85,594 |
| Gnom-2500-Q4 | 35,233 | 0,1508 | 0,0456 | 2,277 | 8,047 | 85,106 |
| SMSE-1800-Q3 | 49,132 | 0,9612 | 0,4745 | 8,493 | 20,996 | 61,152 |
| Gnom-3500-Q6 (Waterfill) | 35,783 | 0,0629 | 0,0220 | 0,635 | 5,464 | 89,734 |

En el chequeo de tamano pequeno, la variante SMSE-2000 obtuvo PPL 45,35 y KLD 0,744, con HumanEval de 38,41 y HE+ de 37,20; la cuantizacion Q3_K estandar obtuvo PPL 38,88, KLD 0,487, HumanEval 50,61 y HE+ 50,00 con 61 MiB adicionales. El autor concluye que Q3_K supera a SMSE-2000 en HumanEval y en KLD/PPL en esa comparacion concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB (SMSE-1800-Q3), 2,5 GB (Q4_K_M, SMSE-2500, Gnom-2500-Q4), 3,5 GB (Gnom-3500-Q6) y 4,2 GB (Q8_0) solo para pesos, a los que hay que sumar la cache KV segun contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para las variantes de mayor presupuesto; A100 y H100 no son necesarias para un modelo de este tamano y su uso seria ineficiente.
- Cabe en GPU de consumo: si, todas las variantes caben en tarjetas de 8 GB o mas; las de 1,8 GB y 2,5 GB pueden ejecutarse en GPUs de 6 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama mediante importacion de GGUF, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor solo advierte de que los ficheros cuantizados pueden tardar un momento en cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MERNIK-GGUF (esta publicacion) | 4.170 M | no disponible | Apache 2.0 | GGUF | Cuantizacion de precision mixta con metricas KLD/PPL publicadas |
| Nanbeige4.3-3B (modelo base) | 4.170 M | no disponible | Apache 2.0 | safetensors (BF16) | Referencia de maxima fidelidad, mayor huella de memoria |
| Cuantizaciones GGUF estandar del mismo modelo base (Q3_K, Q4_K_M) | 4.170 M | no disponible | Apache 2.0 | GGUF | El autor compara SMSE-2000 frente a Q3_K; Q3_K gana en HumanEval y KLD/PPL en ese presupuesto |
| MiMo (variantes citadas en la model card) | no disponible | no disponible | no disponible | GGUF | El autor advierte que MiMo y Nanbeige no son intercambiables; no se ofrecen datos comparativos completos |

No se dispone de comparaciones con modelos de otros desarrolladores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas publicadas (PPL, KLD, RMS delta-p, same top p) miden fidelidad de compresion respecto a Q8_0, no capacidad real en tareas; el propio autor advierte que KLD/PPL no equivalen a capacidad y recomienda verificar HumanEval.
- La variante SMSE-1800-Q3 muestra una degradacion notable (PPL 49,132, KLD medio 0,9612, same top p 61,152 %), por lo que no es recomendable para produccion sensible a la calidad.
- Los sufijos Q3, Q4 y Q6 de los nombres de fichero son marcadores, no garantias de pureza del nivel de cuantizacion.
- Los objetivos de tamano (size=...) no estan garantizados como tamano real de salida.
- El modelo base solo declara soporte de ingles y chino; no hay evidencia de capacidades multilingues adicionales.
- No se documentan sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base por si existieran terminos adicionales.
- El repositorio tiene muy baja adopcion (955 descargas y 1 like en el momento de la consulta), lo que reduce la validacion comunitaria.
- No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, GPQA) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wepiqx/Nanbeige4.3-3B-MERNIK-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Herramienta MERNIK: https://github.com/wepiqx/MERNIK
