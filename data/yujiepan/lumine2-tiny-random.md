# yujiepan/lumine2-tiny-random

## Resumen

`yujiepan/lumine2-tiny-random` es un checkpoint de tamaño reducido con pesos inicializados de forma aleatoria, construido a partir de la arquitectura de `LumineResearch/Lumine2`. No es un modelo entrenado ni utilizable para tareas reales: su proposito es servir como banco de pruebas para validar infraestructura de inferencia, en concreto el soporte de SGLang para la arquitectura hibrida de atencion de Qwen3.5 con torre de vision.

El repositorio reproduce fielmente la estructura del modelo original (identificadores de token, cadencia de atencion lineal/completa, secciones de mRoPE 3D, torre de vision y bloque MTP), pero reduce drasticamente las dimensiones: 4,13 millones de parametros frente a los 9,65 mil millones del checkpoint fuente. Esto permite ejecutar el pipeline completo de serving en hardware modesto y depurar integraciones sin coste computacional.

Es relevante para desarrolladores que trabajan con SGLang, con arquitecturas hibridas Gated DeltaNet/atencion completa o con modelos vision-lenguaje multimodales, ya que ofrece un caso de prueba verificado del camino de ejecucion completo. La model card indica que el repositorio fue generado por GPT-6.1-Sol y que el serving con SGLang esta verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet y atencion completa (Qwen3.5), torre de vision y bloque MTP |
| Parametros totales | 4.127.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens en el ejemplo de serving (valor de configuracion, no limite arquitectonico declarado) |
| Tipos de cuantizacion | no disponible (pesos serializados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (model.safetensors, 8,27 MB) |

## Arquitectura y entrenamiento

El checkpoint replica la arquitectura Qwen3.5 para modelos vision-lenguaje: una torre de texto con atencion hibrida que alterna capas de atencion lineal (Gated DeltaNet) y capas de atencion completa, con una cadencia de tres capas lineales por cada capa completa en el modelo fuente. En esta version reducida se mantiene un unico ciclo completo. La torre de texto tiene 4 capas y anchura oculta de 8, con 8 cabezas Q, 4 cabezas KV y dimension de cabeza 32 en la atencion completa; en la atencion lineal, 4 cabezas de clave, 8 de valor y dimension 32. La MLP densa tiene anchura 32. Se conservan las secciones de mRoPE 3D y un bloque MTP (multi-token prediction), que SGLang omite durante el serving ordinario.

La torre de vision se reduce a 4 capas de profundidad, anchura 32, 4 cabezas y salida de 8 dimensiones, frente a 27 capas, anchura 1.152 y salida 4.096 del modelo original. El vocabulario se mantiene identico (248.320 entradas, sin embeddings atados) al igual que los identificadores especiales de imagen, video e inicio de vision (248.056, 248.057 y 248.053). No ha habido entrenamiento: los pesos son aleatorios, por lo que no existe informacion sobre dataset, tokens de entrenamiento ni fases de RLHF o DPO.

## Capacidades

- No dispone de capacidades funcionales reales: al tener pesos aleatorios, la generacion de texto, razonamiento, codigo o matematicas no produce resultados significativos.
- La arquitectura soporta entrada multimodal imagen-texto (`image-text-to-text`), incluyendo el pipeline de procesamiento de imagenes y los tokens especiales de vision.
- Estructura compatible con tool calling y function calling a nivel de plantilla y tokenizador, aunque sin comportamiento aprendido.
- Incluye tensores de bloque MTP para decodificacion especulativa, aunque SGLang los ignora en serving convencional.
- Compatible con el backend Triton de atencion y con ejecucion multi-GPU mediante tensor parallelism (TP=4 en el ejemplo verificado).
- Capacidades multilingues: no disponible.

## Casos de uso

- Validacion de despliegue en SGLang: permite comprobar que una instalacion de SGLang arranca correctamente con la arquitectura Qwen3.5 hibrida y vision, usando el comando de serving documentado, antes de pasar al checkpoint completo de 9,65B.
- Pruebas de integracion de API compatible con OpenAI: el endpoint `/v1/chat/completions` con mensajes multimodales se puede ejercitar con este modelo para verificar clientes, proxies y esquemas de peticion sin coste de GPU.
- Depuracion de pipelines multimodales: sirve para validar el preprocesado de imagenes en base64, la codificacion de tokens especiales de vision y el flujo de respuesta del servidor.
- CI/CD de infraestructura de inferencia: al ocupar 8,27 MB, se puede incluir en tests automatizados que levanten un servidor SGLang y verifiquen el contrato de la API en cada commit.
- Pruebas de tensor parallelism: con TP=4 y `--mem-fraction-static 0.2`, permite validar la comunicacion entre GPUs y el reparto de cabezas en un entorno controlado.
- Benchmarking de overhead de servidor: mide latencia de red, serializacion y gestion de peticiones del stack de serving aislando el coste del modelo, que es despreciable.
- Formacion y desarrollo de tooling: util para quien implemente soporte de nuevas arquitecturas (Gated DeltaNet, mRoPE 3D) y necesite un checkpoint ligero con la misma firma de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios, cualquier metrica de calidad seria carente de significado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para los pesos en BF16 (8,27 MB de safetensors); el consumo real lo determina el runtime de SGLang y las cache KV, no el modelo.
- GPU recomendadas: cualquier GPU con soporte BF16; el ejemplo verificado usa TP=4, lo que implica cuatro dispositivos, aunque por tamaño cabria en una sola GPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con al menos unos pocos GB de VRAM; tambien podria ejecutarse en CPU con el runtime adecuado.
- Opciones de despliegue: SGLang es la via verificada (`sglang serve` con `--attention-backend triton`, `--enable-multimodal`, `--trust-remote-code`). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este checkpoint.
- Latencia y throughput: no disponibles; al ser un modelo diminuto, el coste dominante sera el overhead del servidor y del preprocesado de imagen.
- Nota: el ejemplo requiere `opencv-python-headless` para el procesamiento de imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Proposito |
|---|---|---|---|---|
| yujiepan/lumine2-tiny-random | 4,13 M | 2.048 (config. de ejemplo) | no disponible | Pruebas de infraestructura |
| LumineResearch/Lumine2 | 9,65 B | no disponible | no disponible | Modelo base real (vision-lenguaje) |
| Otros checkpoints "tiny-random" de la familia Qwen | variable (millones) | variable | habitualmente Apache 2.0 | Pruebas de arquitectura |

La comparacion relevante es con el modelo fuente: este checkpoint conserva la topologia pero reduce capas, anchuras y cabezas en dos o tres ordenes de magnitud, manteniendo vocabulario y tokens especiales. No se dispone de datos de rendimiento para comparar con alternativas funcionales.

## Limitaciones y advertencias

- Pesos inicializados aleatoriamente: el modelo no produce salidas coherentes y no debe usarse en produccion ni para evaluacion de calidad.
- Sesgos conocidos: no aplicable, al no haber entrenamiento; no obstante, hereda el vocabulario y los tokens especiales del modelo fuente.
- Riesgo de alucinacion: total, cualquier salida es ruido estadistico.
- Limitaciones de contexto o idioma: no documentadas; el ejemplo fija `--context-length 2048`, que no debe interpretarse como limite arquitectonico.
- Licencia no disponible: no se puede asumir uso comercial; hay que consultar la licencia del modelo base `LumineResearch/Lumine2` antes de reutilizar derivados.
- Requiere `--trust-remote-code` en SGLang, lo que implica ejecutar codigo del repositorio; conviene auditar el contenido antes de desplegarlo en entornos sensibles.
- El bloque MTP se ignora en serving convencional, por lo que no se ejercita esa ruta de decodificacion especulativa.
- El repositorio indica haber sido generado por GPT-6.1-Sol; verificar la procedencia de los scripts en `.meta/` antes de confiar en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yujiepan/lumine2-tiny-random
- Modelo base: https://huggingface.co/LumineResearch/Lumine2
- Script de creacion: `.meta/create_model.py` (dentro del repositorio)
- Log de estructura del modelo: `.meta/model.log` (dentro del repositorio)
- Entorno de generacion: `.meta/env.json` (dentro del repositorio)
