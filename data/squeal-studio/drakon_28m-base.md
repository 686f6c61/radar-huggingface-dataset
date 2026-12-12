# Squeal-Studio/drakon_28m-base

## Resumen

drakon_28m-base es un modelo de lenguaje compacto de aproximadamente 28,5 millones de parametros, preentrenado desde cero sobre texto en ruso por el autor Squeal-Studio. Se presenta como un modelo base (solo preentrenamiento), sin ajuste por instrucciones; su variante SFT se distribuye por separado. Su interes reside en la arquitectura hibrida que propone, denominada Drakon, que combina convolucion causal en profundidad, MinGRU y atencion causal completa con RoPE, intercalando un bloque de atencion cada tres bloques.

El modelo resuelve un nicho muy concreto: la experimentacion con arquitecturas recurrentes-convolucionales hibridas de bajo coste computacional para lenguas eslavas. Con 12 capas, un hidden size de 448 y una ventana de contexto de 1024 tokens, esta pensado como banco de pruebas para investigadores que quieran validar ideas de arquitectura sin grandes presupuestos de GPU. El autor lo etiqueta explicitamente como modelo de investigacion y experimental, con rendimiento limitado en tareas complejas.

La relevancia actual es doble: por un lado, ofrece un punto de comparacion empirico frente a transformers puros del mismo tamano en ruso; por otro, su licencia Apache 2.0 y su huella de 0,2 GB lo hacen trivial de desplegar en hardware modesto. El checkpoint real en safetensors contiene 39.233.600 parametros, cifra superior a los ~28,5M declarados en la model card, probablemente por el recuento de embeddings y parametros de tokenizer o buffers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drakon: Depthwise Causal Conv + MinGRU + Causal Attention con RoPE (hibrida) |
| Parametros totales | 39.233.600 (safetensors); ~28,5M declarados en la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp16; cuantizaciones de terceros no publicadas) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB), requiere trust_remote_code |

## Arquitectura y entrenamiento

La arquitectura Drakon organiza 12 capas con un patron repetido de cuatro veces: dos bloques ConvMinGRU seguidos de un bloque de atencion, lo que da 8 capas MinGRU y 4 capas de atencion completa. Cada bloque usa RMSNorm en pre-norm, un FFN con ratio 2,0, dropout de 0,1 y convolucion causal en profundidad con kernel de 4. La atencion es causal completa con 8 cabezas y embeddings posicionales RoPE; el hidden size es 448. El tokenizer es un BPE propio con vocabulario de 24.001 tokens. La combinacion busca el coste lineal de las capas recurrentes-convolucionales con la capacidad de recuperacion de contexto de las capas de atencion.

El preentrenamiento uso unos 10 GB de texto ruso, con aproximadamente 1.500 millones de tokens unicos y unos 3.000 millones de tokens procesados en 2 epocas, secuencias de 1024 tokens, batch efectivo de 128, learning rate 4e-4 con schedule coseno y warmup de 1500 pasos, weight decay 0,01, grad clipping a 1,0, precision fp16 y semilla 42, durante 22.924 pasos. Las fuentes incluyen cultura_ru_edu (649.700 documentos), fineweb2_ru (649.493), wikipedia (642.803), taiga_proza (549.206), habr (499.169), ru_news (329.573) y opensubtitles (199.970). El pipeline de limpieza aplica normalizacion Unicode NFKC, filtrado por ratio de cirilico, filtrado de repeticiones degeneradas y de ratios de digitos y puntuacion, chunking a nivel de parrafo, agrupacion de enunciados cortos y deduplicacion exacta (SHA-256) y aproximada (MinHash/LSH). No se menciona RLHF ni DPO; es un modelo puramente base.

## Capacidades

- Generacion de texto en ruso con continuacion de prompts narrativos, divulgativos y conversacionales.
- Modelado de lenguaje causal para investigacion: calculo de perplejidad y evaluacion de arquitecturas hibridas.
- Razonamiento basico y coherencia local en tramos cortos; el contexto de 1024 tokens limita el seguimiento de dependencias largas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma fiable.
- Capacidad multilingue practicamente nula: el entrenamiento es exclusivamente en ruso.
- No incluye modo thinking, vision ni audio.
- Sirve como base para fine-tuning SFT (existe drakon_28m-instruct) y para experimentos de destilacion o adaptacion a otras lenguas eslavas.

## Casos de uso

- Investigacion en arquitecturas hibridas: comparar perplejidad y curvas de entrenamiento de Drakon frente a transformers puros del mismo tamano en ruso, usando el checkpoint como referencia reproducible con semilla 42.
- Generacion de texto creativo corto en ruso: continuacion de relatos, microrrelatos o parrafos divulgativos con temperature 0,8 y top_k 50, aprovechando su entrenamiento en taiga_proza y opensubtitles.
- Prototipado de asistentes de texto en entornos con GPU muy limitadas: el modelo cabe en menos de 1 GB en fp16, lo que permite iterar en portatiles o instancias pequenas.
- Base para fine-tuning supervisado en dominios rusos especializados (noticias, foros tecnicos, educacion) con datasets pequenos, dado su bajo coste de ajuste.
- Educacion y docencia: ejemplo didactico de implementacion de MinGRU y atencion hibrida con codigo personalizado en Hugging Face.
- Generacion de datos sinteticos de bajo coste para aumentar corpus rusos en tareas de clasificacion o etiquetado debil, siempre con revision humana.
- Benchmark de infraestructura: medir latencia y throughput de un modelo recurrente-convolucional frente a transformers en vLLM, llama.cpp u otros runners con soporte de codigo custom.

## Benchmarks y rendimiento

La model card solo publica perdida de evaluacion y perplejidad a lo largo del entrenamiento; no hay resultados en tareas estandar como MMLU, HumanEval o GSM8K.

| Paso | Eval loss | Perplejidad |
|---|---|---|
| 5.000 | 3,4508 | 31,5 |
| 10.000 | 3,2175 | 25,0 |
| 15.000 | 3,1293 | 22,9 |
| 22.924 | 3,0893 | 22,0 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en fp16 (0,2 GB de repo); en cuantizaciones de 8 bits o 4 bits cabria en menos de 0,5 GB, aunque no se distribuyen cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con suficiente memoria unificada. Para entrenamiento o fine-tuning, una RTX 3090 o A100 acelera las iteraciones.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: transformers con trust_remote_code=True (requiere el codigo custom del repo); llama.cpp, Ollama o vLLM solo si existe soporte para la arquitectura Drakon, que no esta confirmado.
- Latencia y throughput: no disponibles; por tamano, la generacion en GPU consumer deberia ser de decenas a cientos de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drakon_28m-base | ~28,5M (39,2M en safetensors) | 1024 | Hibrida Conv+MinGRU+Attention | Apache 2.0 | Hugging Face |
| ruGPT-3 Small | ~125M | 2048 | Transformer puro | MIT/otros segun version | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2048 | Transformer puro | Apache 2.0 | Hugging Face |

La comparacion directa es limitada: no hay benchmarks comunes publicados para drakon_28m-base frente a estos modelos. ruGPT-3 Small es un transformer ruso de mayor tamano y TinyLlama un transformer multilingue mucho mayor; ambos carecen de arquitectura hibrida, que es el principal diferenciador de Drakon. Los datos de rendimiento comparativo se consideran no disponibles.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable; para uso conversacional debe emplearse la variante instruct.
- Tamano muy reducido: coherencia limitada, deriva tematica y repeticiones en generaciones largas.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Entrenado solo en ruso: el rendimiento en castellano u otras lenguas es practicamente nulo.
- Riesgo alto de alucinacion en hechos, fechas, cifras y entidades; los ejemplos de la model card ya muestran incoherencias factuales.
- Sesgos desconocidos: no se documenta analisis de sesgos; las fuentes incluyen habr, noticias y subtitulos, con posibles sesgos de dominio y estilo.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del autor; auditar antes de usar en produccion.
- El autor lo describe como arquitectura en fase prototipo, con asperezas esperables.
- Licencia Apache 2.0 permite uso comercial, pero sin garantias del autor; la responsabilidad sobre el contenido generado recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squeal-Studio/drakon_28m-base
- Version instruct: https://huggingface.co/Squeal-Studio/drakon_28m-instruct
