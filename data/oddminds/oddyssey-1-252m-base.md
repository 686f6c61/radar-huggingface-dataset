# oddminds/oddyssey-1-252m-base

## Resumen

Oddyssey-1 252M (Base) es un modelo de lenguaje denso de aproximadamente 252 millones de parametros, entrenado desde cero por oddminds sobre texto en kannada e ingles. Emplea una arquitectura transformer decoder-only de 18 capas con atencion de consultas agrupadas (GQA), SwiGLU, RMSNorm, embeddings posicionales rotatorios y embeddings de entrada/salida atados. Su vocabulario es de 48.000 tokens, con un tokenizador propio entrenado tambien desde cero, y una longitud de contexto de 2.048 tokens.

El modelo es relevante como ejemplo de entrenamiento de un LLM bilingue de bajo recurso (kannada) en hardware modesto (2 x NVIDIA T4), lo que lo convierte en una referencia practica para quienes quieren reproducir o estudiar el entrenamiento de modelos pequenos desde cero. No obstante, el entrenamiento sigue en curso: los pesos publicados corresponden al checkpoint del paso 6.292 de 9.536 (unos 3,3.000 millones de tokens vistos) y se actualizaran conforme avance. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 18 capas, hidden size 1024, 16 cabezas de atencion y 4 cabezas KV (GQA), feed-forward 2816 con SwiGLU, RMSNorm, RoPE, embeddings de entrada/salida atados |
| Parametros totales | 252.089.344 (~252,1 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16; el repositorio usa safetensors) |
| Idiomas soportados | Kannada (kn) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso con 18 capas, dimension oculta de 1024, 16 cabezas de atencion con 4 cabezas de clave/valor (atencion de consultas agrupadas), capa feed-forward de 2816 con activacion SwiGLU, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE) y embeddings de entrada y salida atados. El tokenizador es personalizado, con un vocabulario de 48.000 tokens entrenado desde cero. Los pesos se almacenan en fp16.

El entrenamiento se realiza desde cero sobre datos en kannada (FineWeb-2 Kannada, Sangraha verificado y no verificado, Wikipedia en kannada) e ingles (FineWeb-Edu). Aproximadamente el 55 % de los lotes de entrenamiento provienen de kannada y el 45 % de ingles. La configuracion usa un tamano de lote de 524.288 tokens por paso, optimizador AdamW con tasa de aprendizaje maxima de 6e-4 y decaimiento coseno, sobre 2 x NVIDIA T4. El checkpoint publicado corresponde al paso 6.292 de 9.536 (unos 3,3.000 millones de tokens procesados). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion; es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva en kannada e ingles.
- Modelo base: no esta ajustado por instrucciones, por lo que no sigue instrucciones de forma fiable.
- Capacidad de modelado de lenguaje bilingue entrenado con mezcla 55/45 kannada/ingles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento (thinking).
- No se documentan capacidades multilingues fuera de kannada e ingles.

## Casos de uso

- Investigacion sobre entrenamiento desde cero: util como referencia reproducible para estudiar el entrenamiento de LLMs pequenos bilingues con hardware limitado (2 x T4), incluyendo la curva de perdida de validacion en kannada e ingles.
- Fine-tuning posterior para tareas en kannada: punto de partida para ajuste supervisado en tareas como clasificacion, resumen o generacion controlada en kannada, aprovechando su vocabulario especifico de 48.000 tokens.
- Experimentos de tokenizacion: permite evaluar un tokenizador propio entrenado desde cero para kannada e ingles frente a tokenizadores multilingues genericos.
- Prototipado de modelos de bajo coste: su tamano de 252 M permite iterar rapidamente en entornos con GPU consumer o T4 para probar pipelines de entrenamiento y evaluacion.
- Generacion de texto en ingles como linea base: util para comparar el comportamiento de un modelo bilingue de 252 M frente a modelos monolingues de tamano similar.
- Estudio de mezclas de datos: la proporcion 55/45 kannada/ingles y las curvas de validacion por idioma sirven para analizar el equilibrio linguistico en el entrenamiento.
- No es adecuado para despliegue en produccion orientado a usuarios finales en su estado actual, al ser un checkpoint intermedio sin ajuste por instrucciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el modelo no ha sido evaluado en ningun benchmark. Los unicos datos de rendimiento son las perdidas de validacion durante el entrenamiento:

| Paso | Perdida validacion kannada | Perdida validacion ingles |
|---|---|---|
| 2000 | 3,98 | 3,33 |
| 2500 | 3,91 | 3,25 |
| 3000 | 3,84 | 3,20 |
| 3500 | 3,79 | 3,15 |
| 4000 | 3,74 | 3,11 |
| 4500 | 3,70 | 3,08 |
| 5000 | 3,67 | 3,05 |
| 5500 | 3,64 | 3,03 |
| 6000 | 3,62 | 3,01 |

La ultima evaluacion registrada es en el paso 6.000; el checkpoint publicado corresponde al paso 6.292.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (252 M x 2 bytes), mas la memoria de activaciones y la cache KV, que con 2.048 tokens de contexto es pequena; en la practica cabe con holgura en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo RTX 3060, RTX 4090) o GPUs de datacenter como T4, A100 o H100; el propio entrenamiento se realizo en 2 x NVIDIA T4.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM; tambien es viable en CPU para pruebas.
- Opciones de despliegue: al ser pesos safetensors en fp16 con arquitectura transformer estandar (GQA, RoPE, SwiGLU), es compatible con frameworks de inferencia habituales como PyTorch/transformers; no se documenta soporte especifico en la informacion disponible para vLLM, llama.cpp, Ollama o TGI, aunque la arquitectura es compatible con ellos si se convierte el formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de comparativas oficiales con otros modelos. La siguiente tabla recoge solo los datos conocidos de este modelo y deja como no disponible la comparacion con alternativas de la misma categoria:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Benchmarks |
|---|---|---|---|---|---|
| Oddyssey-1 252M (Base) | 252,1 M | 2.048 | Kannada, ingles | Apache-2.0 | No disponibles |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable y no debe usarse directamente como asistente conversacional.
- Es un checkpoint intermedio (paso 6.292 de 9.536): el autor advierte que las salidas pueden ser repetitivas o incoherentes.
- No ha sido evaluado en ningun benchmark, por lo que no hay evidencia cuantitativa de su calidad en tareas concretas.
- Longitud de contexto limitada a 2.048 tokens.
- Cobertura linguistica restringida a kannada e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Riesgo de alucinacion y sesgos: no se documentan analisis de sesgos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache-2.0 para el modelo, pero las fuentes de datos de entrenamiento (FineWeb-2, Sangraha, FineWeb-Edu, Wikipedia) tienen sus propias licencias que deben revisarse para uso comercial.
- El repositorio se actualizara con nuevos checkpoints, por lo que los pesos pueden cambiar sin aviso.
- No se documentan restricciones adicionales de uso comercial mas alla de las de la licencia Apache-2.0 y las de los datasets de origen.

## Enlaces

- Hugging Face: https://huggingface.co/oddminds/oddyssey-1-252m-base
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
