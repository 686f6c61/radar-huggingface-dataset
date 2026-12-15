# wandererupak/modern-transformer-en-de

## Resumen

`wandererupak/modern-transformer-en-de` es un modelo de traduccion automatica ingles-aleman entrenado desde cero por el autor `wandererupak`. Se trata de un experimento de investigacion que combina una pila decoder-only con tecnicas modernas: Pre-RMSNorm, RoPE (rotary position embeddings), grouped-query attention, QK-norm y una mezcla de expertos top-2 con activacion SwiGLU. El entrenamiento se realizo sobre 200.000 pares del corpus WMT14 ingles-aleman.

El modelo es relevante como referencia educativa y de investigacion sobre arquitecturas transformer modernas aplicadas a traduccion, no como solucion de produccion. Su tamano de repositorio es de 0,2 GB, lo que sugiere un modelo pequeno (probablemente por debajo de 100 millones de parametros, aunque el dato exacto no esta disponible). La licencia MIT facilita su reutilizacion y estudio.

No se dispone de informacion sobre el pipeline de inferencia ni de la longitud de contexto, y las metricas publicadas (BLEU 0,6676, chrF 17,895) indican un rendimiento modesto, coherente con un entrenamiento desde cero sobre un conjunto de datos reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Pre-RMSNorm, RoPE, grouped-query attention, QK-norm y MoE top-2 con SwiGLU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE top-2, pero sin cifra publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria `pytorch`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea una pila decoder-only con normalizacion Pre-RMSNorm, embeddings posicionales rotatorios (RoPE), atencion con grouped-query attention y normalizacion QK para estabilizar el entrenamiento. La capa de alimentacion hacia delante es una mezcla de expertos (MoE) con seleccion top-2 y activacion SwiGLU, una combinacion poco habitual en modelos de traduccion de este tamano.

El entrenamiento se realizo desde cero sobre 200.000 pares de frases del dataset WMT14 ingles-aleman. No se indica el numero total de tokens procesados, la composicion detallada del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Las curvas de entrenamiento estan disponibles publicamente en Weights & Biases (enlaces en la seccion final).

## Capacidades

- Traduccion automatica de ingles a aleman (y potencialmente en sentido inverso, aunque la model card no lo especifica).
- Generacion de texto autoregresiva en el dominio de traduccion.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a los dos idiomas declarados (en, de).
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Estudio de arquitecturas modernas: el modelo sirve como referencia para analizar el efecto de Pre-RMSNorm, RoPE, GQA, QK-norm y MoE top-2 en tareas de traduccion, comparando curvas de entrenamiento publicas.
- Experimentos academicos de traduccion automatica: util como linea base desde cero sobre WMT14 para comparar con modelos preentrenados.
- Prototipado de pipelines de traduccion en entornos de investigacion con licencia MIT.
- Analisis de mezclas de expertos en tareas seq2seq: permite estudiar el enrutamiento top-2 en un contexto controlado y de bajo coste computacional.
- Docencia y formacion: ejemplo reproducible de entrenamiento desde cero con registro publico en Weights & Biases.
- Evaluacion de metricas: util para practicar con BLEU, chrF, chrF++ y METEOR sobre un modelo propio.
- No se recomienda su uso en produccion de traduccion por su rendimiento modesto y la falta de documentacion sobre contexto y cuantizacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| BLEU | 0,6676 |
| chrF | 17,8950 |
| chrF++ | 16,3248 |
| METEOR | 0,0866 |
| Perplejidad | 417,9556 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio (0,2 GB) sugiere que el modelo cabe holgadamente en GPU consumer, pero no se especifica la precision de los pesos.
- GPU recomendadas: no disponible; por el tamano del repositorio, previsiblemente cualquier GPU con al menos 1-2 GB de VRAM seria suficiente.
- Cabe en GPU consumer: probablemente si, aunque no se confirma.
- Opciones de despliegue: no se documentan; al usar PyTorch puro, seria necesario cargar los pesos con la libreria `pytorch` y el codigo de arquitectura del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia cualitativa, modelos de traduccion en-de populares como MarianMT o NLLB son preentrenados y de mayor tamano, pero no se han encontrado cifras en esta busqueda para comparar directamente.

## Limitaciones y advertencias

- Entrenado desde cero sobre solo 200.000 pares, lo que limita la calidad y generalizacion de la traduccion.
- Perplejidad alta (417,9556) y BLEU bajo (0,6676 en escala 0-1, equivalente a 66,76 si se expresara en porcentaje), indicativos de un rendimiento modesto.
- No se documenta la longitud de contexto soportada, lo que impide conocer el limite de frases o parrafos.
- No se documentan sesgos; al entrenarse solo con WMT14, puede heredar sesgos del corpus.
- Riesgo de alucinacion en traducciones fuera de dominio.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias.
- No se documenta cuantizacion ni formatos GGUF, por lo que el despliegue en herramientas como llama.cpp u Ollama no esta soportado de forma directa.
- No hay informacion sobre el pipeline de inferencia ni sobre el codigo de carga del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/wandererupak/modern-transformer-en-de
- Curvas de entrenamiento (run): https://wandb.ai/rupaktiwari-kathmandu-university/transformer-scratch/runs/3yd8wmzn
- Proyecto Weights & Biases: https://wandb.ai/rupaktiwari-kathmandu-university/transformer-scratch
