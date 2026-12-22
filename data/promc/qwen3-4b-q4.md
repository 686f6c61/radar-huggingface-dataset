# promc/qwen3-4b-q4

## Resumen

`promc/qwen3-4b-q4` es una distribucion de pesos cuantizados a INT4 derivada del checkpoint oficial `Qwen/Qwen3-4B` de Alibaba Qwen. No es un modelo nuevo ni un fine-tuning: es una reempaquetado de los pesos originales en BF16 a un formato INT4 asimetrico con cuantizacion por grupos de 128 canales de entrada, manteniendo embeddings y normalizacion en FP16. El autor es `promc`, un usuario independiente, y la licencia heredada es Apache 2.0.

Su rasgo diferencial no es el rendimiento sino la modularidad: los pesos se serializan en ficheros separados por bloques de capas (`layers-01-09`, `layers-10-18`, etc.) junto con un `manifest.json` que describe dependencias y checksums. Esto permite descargas parciales para casos de uso concretos, como acondicionamiento de modelos de difusion (FLUX.2 Klein 4B, Z-Image) que solo necesitan los hidden states intermedios de ciertas capas, o generacion de texto completa con las 36 capas.

El repositorio ocupa 2.7 GB y esta orientado a runtimes WebGPU nativos, aunque el formato declarado es independiente del runtime. Es relevante para desarrolladores que quieran ejecutar Qwen3-4B en entornos con memoria limitada o reutilizar sus representaciones internas como encoder de texto para pipelines de difusion, siempre teniendo en cuenta que no es un checkpoint cargable directamente con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4B (modelo base); no se indica el recuento exacto tras cuantizacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 asimetrica por grupos de 128 canales (pesos lineales); FP16 en embeddings y normalizacion |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors modulares (U8 para pesos INT4 empaquetados, F16 para escalas, U8 para zeros) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B: un transformer decoder-only denso de 4.000 millones de parametros con 36 capas de transformer, embeddings de tokens atados a la proyeccion de salida y normalizacion RMS. El autor no ha reentrenado ni hecho fine-tuning: parte de la revision `1cfa9a7208912126459214e8b04321603b3df60c` del checkpoint oficial en BF16 y aplica unicamente una transformacion de cuantizacion.

La cuantizacion es asimetrica min/max por grupos de 128 canales de entrada consecutivos. Cada matriz lineal `[N, K]` se representa con tres tensores: `weights` en U8 con forma `[N, K/128, 64]` (dos valores de 4 bits por byte, nibble bajo primero), `scales` en F16 con forma `[N, K/128]` y `zeros` en U8 con forma `[N, K/256]` (los puntos cero se empaquetan igual entre grupos adyacentes). La dequantizacion es `w = (q - zero) * scale`. El autor indica explicitamente que no es GPTQ, ni AWQ, ni un layout tileado especifico de hardware. Los embeddings de tokens y los parametros de normalizacion se mantienen en FP16.

La serializacion modular divide el modelo en `embedding.safetensors`, cinco ficheros de capas (1-9, 10-18, 19-27, 28-35 y 36), `output.safetensors` con la normalizacion RMS final, y un `manifest.json` con tamanos, hashes SHA-256, procedencia y dependencias de capacidades. Segun el manifest, el acondicionamiento de FLUX.2 Klein 4B requiere las capas 1-27 (2.205 GB), el de Z-Image las capas 1-35 (2.625 GB) y la generacion completa de Qwen3 las 36 capas mas la normalizacion final (2.677 GB).

## Capacidades

- Generacion de texto autoregresiva (capacidad heredada de Qwen3-4B, aunque el autor marca la generacion completa como "pendiente de validacion en runtime").
- Acondicionamiento de modelos de difusion: exposicion de hidden states en las capas 9, 18 y 27 para FLUX.2 Klein 4B, validado en WebGPU nativo.
- Acondicionamiento para Z-Image (requiere prompt y adaptador de hidden states propios; validacion pendiente).
- Descargas parciales por bloques de capas para reducir huella en disco y memoria.
- Compatibilidad con runtimes WebGPU nativos; el formato se declara independiente del runtime.
- Razonamiento, codigo, matematicas, tool calling y capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base Qwen3-4B, no documentadas en esta ficha).

## Casos de uso

- Acondicionamiento de texto para FLUX.2 Klein 4B: descargando solo `embedding.safetensors` y `layers-01-09` a `layers-19-27` (2.205 GB) se obtienen los hidden states de las capas 9, 18 y 27 que el pipeline de difusion necesita, sin cargar las 36 capas ni la cabeza de salida.
- Generacion de texto en navegador con WebGPU: el formato esta pensado para runtimes WebGPU nativos, de modo que un cliente web puede cargar los bloques de capas necesarios y ejecutar inferencia local sin backend Python.
- Despliegue en dispositivos con VRAM o RAM limitada: al reducir los pesos lineales a 4 bits con escalas FP16, la huella del modelo baja a unos 2.7 GB en disco, lo que permite ejecutarlo en GPUs de consumo de 8 GB o en equipos con 4-6 GB de RAM libre.
- Reutilizacion de representaciones internas como encoder de texto: al exponer hidden states intermedios por capa, el modelo sirve como backbone de embeddings para tareas de recuperacion o clasificacion que no necesitan decodificacion autoregresiva.
- Investigacion sobre cuantizacion asimetrica por grupos: el formato documenta de forma explicita la formula de dequantizacion y el empaquetado de nibbles, lo que lo hace util como referencia reproducible para comparar con GPTQ o AWQ.
- Prototipado de pipelines multimodales texto-difusion: combinando el bloque de acondicionamiento con un transformer de difusion y un VAE externos (no incluidos en el repo) se puede montar un pipeline completo de generacion de imagen a partir de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.7 GB para los pesos completos en INT4; hay que sumar la cache KV, que depende de la longitud de contexto (no disponible) y del batch. Para acondicionamiento de FLUX.2 Klein 4B, unos 2.2 GB de pesos.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, cabe en GPUs de consumo con 8 GB o mas (RTX 3060 8 GB, RTX 4060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con 8 GB o mas de VRAM, y en equipos con 4-6 GB de RAM libre si se ejecuta en CPU o WebGPU.
- Opciones de despliegue: el autor indica que no es un checkpoint cargable con Transformers estandar ni un motor de inferencia; requiere un runtime compatible con el formato modular descrito en `manifest.json`. Se ha probado WebGPU nativo para el acondicionamiento de FLUX.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| promc/qwen3-4b-q4 | 4B (INT4) | no disponible | safetensors modulares INT4 | Apache 2.0 | Cuantizacion asimetrica por grupos de 128; descargas parciales; orientado a WebGPU |
| Qwen/Qwen3-4B | 4B (BF16) | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Checkpoint oficial, cargable con Transformers; mayor huella de memoria |
| Qwen3-4B en GPTQ o AWQ | 4B (INT4) | no disponible en esta ficha | safetensors GPTQ/AWQ | Apache 2.0 | Formatos de cuantizacion ampliamente soportados por vLLM y TGI; el autor descarta explicitamente que su formato sea GPTQ o AWQ |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint cargable con Transformers estandar ni un motor de inferencia: requiere un runtime que implemente la dequantizacion descrita en el README.
- La generacion completa de lenguaje y el acondicionamiento de Z-Image estan marcados como "pendientes de validacion en runtime"; solo el acondicionamiento de FLUX.2 Klein 4B esta validado en WebGPU nativo.
- La cualificacion numerica y visual frente al checkpoint BF16 original esta en curso, por lo que puede haber degradacion de calidad no cuantificada.
- El repositorio no incluye transformer de difusion ni VAE; no es un pipeline de generacion de imagen autonomo.
- La compatibilidad con WebGPU no implica optimizacion de pesos especifica para WebGPU.
- La cuantizacion asimetrica min/max por grupos de 128 puede introducir error en capas con distribuciones de pesos muy dispersas; no se han publicado metricas de perplejidad ni de benchmarks.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/promc/qwen3-4b-q4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Revision de origen citada en el README: `1cfa9a7208912126459214e8b04321603b3df60c`
