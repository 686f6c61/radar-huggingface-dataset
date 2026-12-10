# tiny-random/flint-v1.1

## Resumen

`tiny-random/flint-v1.1` es un checkpoint de juguete con inicializacion aleatoria, derivado de la arquitectura de `RecursiveSI/flint-v1.1`, publicado por el usuario `tiny-random` con fines de prueba y depuracion. No es un modelo entrenado: sus pesos son aleatorios, por lo que no genera texto coherente ni puede utilizarse en produccion. Su interes es puramente tecnico: replica la estructura del modelo original (MoE con expertos enrutados, attention sinks aprendidos, router sigmoide, capas sin RoPE y atencion de ventana deslizante) en un tamano de 10,99 millones de parametros, lo que permite validar pipelines de despliegue, plantillas de chat, parsers y configuraciones de serving sin necesidad de GPUs de gran capacidad.

La arquitectura reproduce fielmente el diseno de Flint v1.1: 8 capas decoder, hidden size de 32, MLP denso de 128, 4 cabezas de atencion y 4 de KV con dimension de cabeza 32, 64 expertos enrutados con top-k 6, expertos compartidos y capas densas antes del bloque MoE. Mantiene el vocabulario de 150.144 tokens y las capas sin RoPE en las posiciones [0, 1, 5], asi como la ventana deslizante de 513 tokens.

El modelo resulta relevante para desarrolladores que necesiten probar la integracion de `flint_sglang` (wheel 0.1.4) con SGLang 0.5.16, incluyendo los parsers de tool calling y razonamiento, el backend de gramatica `flint` y la configuracion de tensor parallelism, antes de desplegar el checkpoint completo de 39,79 mil millones de parametros en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE con attention sinks aprendidos, router sigmoide, expertos compartidos y capas sin RoPE |
| Parametros totales | 10.994.752 |
| Parametros activos | no disponible (top-k 6 sobre 64 expertos enrutados, mas expertos compartidos) |
| Longitud de contexto | 2.048 tokens en el ejemplo de serving; ventana deslizante de 513 tokens |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con mezcla de expertos (MoE). Consta de 8 capas decoder con hidden size 32 y MLP denso de 128. Las dos primeras capas (indices 0 y 1) son densas; a partir de ahi se introduce el bloque MoE con 64 expertos enrutados, top-k 6, anchura intermedia de experto de 32 y expertos compartidos de anchura 64. La atencion usa 4 cabezas Q y 4 cabezas KV con dimension de cabeza 32, e incorpora attention sinks aprendidos por cabeza (`softmax_offset`) y un router con activacion sigmoide. Las capas en posiciones [0, 1, 5] carecen de RoPE, y se aplica una ventana deslizante de 513 tokens. El vocabulario es de 150.144 tokens con embeddings no atados.

No hay entrenamiento: los pesos son inicializados aleatoriamente, tal como indica la model card. Se conservan el tokenizer, la plantilla de chat, la configuracion de generacion y el paquete `flint_sglang` del modelo original. El checkpoint se serializa en BF16 en un unico archivo `model.safetensors` de 22,13 MB. La model card indica que el repositorio fue generado por GPT-6.1-Sol.

## Capacidades

- Generacion de texto: nominalmente soportada por el pipeline `text-generation`, pero al tener pesos aleatorios no produce salida coherente.
- Conversacional: incluye plantilla de chat heredada del modelo base.
- Tool calling: dispone de parser `flint` para tool calls en SGLang.
- Razonamiento: dispone de parser `flint` de razonamiento (etiquetas think).
- Gramaticas: backend de gramatica `flint` para decodificacion restringida.
- Multilingue: no disponible.
- Vision, audio: no soportados.

## Casos de uso

- Pruebas de integracion de SGLang: validar que la version 0.5.16 con el wheel `flint_sglang-0.1.4` arranca correctamente y sirve peticiones en `/v1/chat/completions` sin errores de importacion.
- Depuracion de parsers: comprobar el funcionamiento de los parsers `flint` de tool calling y razonamiento sobre respuestas generadas, verificando el formato de salida esperado.
- Validacion de plantillas de chat y tokenizer: al conservar el tokenizer y la plantilla del modelo original, sirve para verificar el formateo de mensajes multi-turno antes de desplegar el modelo grande.
- Pruebas de tensor parallelism: el checkpoint permite ejecutar con `--tp-size 4` en GPUs de 80 GB para validar la configuracion de sharding y el backend MoE Triton.
- CI/CD de infraestructura de inferencia: usar este modelo como fixture ligero en tests automatizados que comprueben el arranque del servidor, la configuracion de flags y la respuesta de la API.
- Validacion de backend de gramaticas: probar el backend `flint` en escenarios de decodificacion restringida (JSON, expresiones regulares) sin coste computacional elevado.
- Pruebas de memoria y `mem-fraction-static`: ajustar parametros de memoria estatica en SGLang con un modelo de 22 MB antes de replicar la configuracion en el modelo de 79,58 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 22,13 MB en BF16; con overhead de serving, unos pocos cientos de MB.
- GPU recomendadas: cualquier GPU compatible con SGLang 0.5.16 y FlashInfer; el ejemplo del autor usa TP=4 sobre GPUs de clase 80 GB (A100/H100), aunque por tamano cabria en una sola GPU consumer.
- GPU consumer: si, cabe en cualquier GPU con al menos 1-2 GB de VRAM (RTX 3060, RTX 4090, etc.), siempre que se ajuste `--tp-size` y `--mem-fraction-static`.
- Despliegue: SGLang 0.5.16 con el wheel `flint_sglang-0.1.4`; requiere `SGLANG_EXTERNAL_MODEL_PACKAGE=flint_sglang`, `FLASHINFER_USE_CUDA_NORM=1`, backend de atencion `fa3` y backend MoE `triton`. No compatible con llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (checkpoints de juguete para pruebas de serving) en la informacion proporcionada.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no ha sido entrenado y no genera texto coherente; no debe usarse en produccion ni para evaluacion de calidad.
- Sesgos: no disponibles (sin datos de entrenamiento).
- Alucinacion: total por construccion, al no haber aprendizaje.
- Contexto limitado: 2.048 tokens en el ejemplo de serving, con ventana deslizante de 513.
- Compatibilidad estricta: solo carga con SGLang 0.5.16 y el wheel `flint_sglang-0.1.4`; versiones mas recientes de SGLang cambian imports internos y rompen la carga.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles.
- El repositorio es generado automaticamente y tiene 0 descargas y 0 likes; no hay garantia de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/flint-v1.1
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Codigo de creacion: `.meta/create_model.py` (dentro del repo)
- Estructura del modelo: `.meta/model.log` (dentro del repo)
- Entorno: `.meta/env.json` (dentro del repo)
