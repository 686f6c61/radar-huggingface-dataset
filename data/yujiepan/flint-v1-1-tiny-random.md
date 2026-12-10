# yujiepan/flint-v1.1-tiny-random

## Resumen

`yujiepan/flint-v1.1-tiny-random` es un checkpoint de juguete (tiny) generado a partir de `RecursiveSI/flint-v1.1`, un modelo MoE de gran escala. Lo publica el usuario yujiepan con fines exclusivos de prueba y depuracion: no es un modelo entrenado, sino una inicializacion aleatoria que replica la estructura del modelo original a escala reducida. Con 10.994.752 parametros totales y un unico fichero `model.safetensors` de 22,1 MB, su utilidad es verificar pipelines de carga, plantillas de chat, parsers y backends de inferencia sin necesidad de movilizar los 79,58 GB del checkpoint completo.

El interes tecnico esta en que conserva intactas las decisiones de diseno del modelo original: atencion con attention sinks aprendidos, router sigmoide, expertos compartidos, capas sin RoPE y atencion de ventana deslizante combinada con atencion completa. Ademas mantiene el tokenizador, la plantilla de chat, la configuracion de generacion y el paquete `flint_sglang` (wheel 0.1.4) que el autor original distribuye para servir el modelo con SGLang 0.5.16.

Es relevante ahora porque permite a desarrolladores validar integraciones con el ecosistema Flint (grammar backend, tool-call parser y reasoning parser propios) en hardware modesto, antes de escalar a despliegues multi-GPU del modelo real. No debe confundirse con un modelo funcional: sus pesos son aleatorios y su salida no tiene valor semantico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only MoE con attention sinks aprendidos, router sigmoide, expertos compartidos y capas sin RoPE |
| Parametros totales | 10.994.752 |
| Parametros activos | 6 expertos enrutados de 64 (top-k = 6) sobre 64 expertos enrutados totales; parametros activos exactos no disponibles |
| Longitud de contexto | 2.048 (configurada en el ejemplo de servido; la ventana deslizante del modelo base es 513) |
| Tipos de cuantizacion | no disponible (checkpoint serializado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El checkpoint replica la topologia del modelo base a escala minima: 8 capas decoder (frente a 49), hidden size 32 (frente a 2.048), MLP denso de 128 (frente a 6.144), 4 cabezas de atencion y 4 cabezas KV con dimension de cabeza 32 (frente a 32/4/128). Mantiene 64 expertos enrutados con top-k = 6 y anchuras de experto de 32 y de experto compartido de 64. Las dos primeras capas son densas antes del bloque MoE, igual que en el original. La lista de capas sin RoPE se reduce a [0, 1, 5] y la ventana deslizante se fija en 513 tokens.

Las innovaciones del modelo base se conservan a nivel estructural: offsets de softmax aprendidos por cabeza como attention sinks, enrutamiento con funcion sigmoide en lugar de softmax, expertos compartidos junto a los enrutados y capas libres de RoPE. El vocabulario es de 150.144 tokens con embeddings no atados. No hay entrenamiento: los pesos se inicializan aleatoriamente, por lo que no existen datos de preentrenamiento, RLHF ni DPO asociados a este repositorio. El tokenizador, la plantilla de chat y la configuracion de generacion se heredan del modelo base.

## Capacidades

- Generacion de texto: tecnicamente operativa, pero sin valor semantico por la inicializacion aleatoria.
- Tool calling / function calling: el servidor expone `--tool-call-parser flint`, por lo que el pipeline de parseo es verificable aunque las llamadas generadas no sean coherentes.
- Razonamiento multi-paso: dispone de `--reasoning-parser flint` para validar el flujo de etiquetas think en el servidor.
- Gramaticas restringidas: soporte del backend `flint` para constrained decoding.
- Multilingue: no disponible; el vocabulario de 150.144 tokens se hereda del base, pero no hay evaluacion.
- Capacidades especiales: ninguna adicional; el interes es exclusivamente estructural y de integracion.

## Casos de uso

- Pruebas de integracion de SGLang: validar que la version 0.5.16 con el wheel `flint_sglang-0.1.4` arranca correctamente con los flags `--attention-backend fa3`, `--moe-runner-backend triton` y `--enable-fp32-lm-head` antes de desplegar el modelo completo.
- CI/CD de pipelines de inferencia: ejecutar tests de humo en cada cambio de imagen o de configuracion sin consumir 141 GB de VRAM por replica.
- Validacion de plantillas de chat y tokenizador: comprobar que el template y el vocabulario de 150.144 tokens se serializan y renderizan igual que en el checkpoint original.
- Desarrollo de parsers de herramientas y razonamiento: probar `--tool-call-parser flint` y `--reasoning-parser flint` con respuestas controladas para verificar el formateo de etiquetas think y de llamadas a funciones.
- Benchmarking de infraestructura: medir latencia de arranque, tiempo de carga del safetensors y overhead del servidor con TP=4 sin depender de pesos grandes.
- Formacion y demos: ilustrar la topologia MoE con expertos compartidos y attention sinks en charlas o materiales docentes con un fichero de 22 MB facil de inspeccionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el checkpoint completo ocupa 22,1 MB en BF16 y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el ejemplo del autor usa TP=4 sobre GPUs de clase 80 GB, pero es una herencia del despliegue del modelo grande; con este checkpoint basta una sola GPU, incluida una RTX 3060 o superior.
- GPU consumer: si, cabe en cualquier GPU con al menos 1 GB de VRAM libre, e incluso en CPU mediante reimplementacion, aunque el camino soportado es SGLang.
- Opciones de despliegue: SGLang 0.5.16 con el paquete `flint_sglang` 0.1.4 (unico camino verificado); versiones mas recientes de SGLang cambiaron imports internos y no cargan el wheel. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yujiepan/flint-v1.1-tiny-random | 10,99 M | 2.048 configurados | no disponible | Hugging Face, 0 descargas |
| RecursiveSI/flint-v1.1 (base) | 39,79 B (BF16) | ventana deslizante 513 | no disponible | Hugging Face |
| Otros checkpoints tiny de prueba | variable | variable | variable | no disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: las salidas carecen de coherencia y no deben usarse en produccion ni evaluarse como si fueran un modelo entrenado.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base `RecursiveSI/flint-v1.1` antes de cualquier despliegue.
- Dependencia estricta de version: solo funciona con SGLang 0.5.16 y el wheel `flint_sglang-0.1.4`; arboles mas recientes rompen la carga por cambios en imports internos.
- Contexto limitado a 2.048 tokens en el ejemplo de servido; la ventana deslizante del base es de 513 tokens, lo que restringe pruebas de contexto largo.
- Idiomas no documentados: no hay evaluacion multilingue ni garantia de comportamiento del tokenizador en idiomas distintos del ingles.
- Riesgo de confusion: el nombre puede llevar a error; no es una version reducida destilada ni un modelo tiny entrenado, sino un artefacto de depuracion.
- Sin garantias de soporte: 0 descargas y 0 likes en el momento de la consulta; el repositorio se genera automaticamente y no hay mantenimiento documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yujiepan/flint-v1.1-tiny-random
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Script de creacion: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura: `.meta/model.log` (dentro del repositorio)
- Entorno de generacion: `.meta/env.json` (dentro del repositorio)
