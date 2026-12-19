# saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter

## Resumen

Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter es un adaptador LoRA de 372 MB publicado por saadkamal que aplica una edicion de pesos de tipo abliteration sobre el modelo base mlx-community/Qwen4-35B-A3B-4bit. El objetivo es eliminar el comportamiento de rechazo (refusal) del modelo original proyectando fuera de los pesos un subespacio de rechazo, sin fine-tuning adicional. El adaptador se carga sobre el modelo base en formato MLX y es reversible: sin el adaptador se recupera el modelo original.

El modelo subyacente, Qwen4-35B-A3B, es un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, disenado para generacion de texto y razonamiento. La variante aqui presentada esta cuantizada a 4 bits para Apple Silicon y requiere un Mac con al menos 48 GB de memoria unificada para funcionar con comodidad.

La relevancia de esta ficha radica en que documenta un caso de uso muy especifico: adaptadores de abliteration en formato MLX para modelos MoE de gran tamano en hardware Apple. Es un ejemplo de ecosistema emergente de herramientas locales (MonstarX Studio) que permiten cargar modelo base mas adaptador sin terminal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, segun el modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | aproximadamente 3.000 millones (modelo base, nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base mlx-community/Qwen4-35B-A3B-4bit); el adaptador se almacena a precision completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA de 372 MB sobre base MLX 4-bit) |

## Arquitectura y entrenamiento

El adaptador no implica entrenamiento: es una edicion directa de los pesos del modelo base mediante abliteration, una tecnica que identifica y proyecta fuera de las matrices de pesos un subespacio de rechazo. Segun la model card, el adaptador modifica 105 capas del modelo base y se almacena a precision completa para evitar la perdida del 1-5 % que ocurre al fusionar la edicion en pesos de 4 u 8 bits.

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo original. La unica innovacion tecnica documentada en esta ficha es el propio mecanismo de abliteration y la decision de distribuir la edicion como adaptador reversible en lugar de como modelo fusionado.

## Capacidades

- Generacion de texto en ingles y otros idiomas no especificados (idiomas no disponibles en la model card).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Comportamiento sin rechazo: el adaptador elimina las negativas del modelo original, incluidas peticiones daninas.
- Carga de archivos e imagenes en la interfaz MonstarX Studio (segun la model card, se pueden adjuntar archivos e imagenes a un mensaje).
- Reversibilidad: el adaptador se puede activar o desactivar sin cambiar el modelo base en disco.
- Compatibilidad con mlx-lm mediante `--adapter-path` y con MonstarX Studio.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el adaptador permite comparar el comportamiento del modelo base con y sin la edicion de abliteration en el mismo hardware, lo que facilita estudios controlados sobre refusal y sesgos.
- Evaluacion de robustez de filtros: investigadores pueden medir que peticiones acepta el modelo abliterado frente al original para disenar mejores capas de moderacion externas.
- Despliegue local en Apple Silicon: al ser un adaptador MLX de 372 MB sobre una base 4-bit, encaja en flujos de trabajo en Mac con 48 GB o mas de memoria unificada, sin necesidad de GPU dedicada.
- Desarrollo de aplicaciones de escritorio: MonstarX Studio permite cargar modelo base mas adaptador en dos clics, util para prototipos que necesitan alternar entre modelo censurado y no censurado.
- Pruebas de jailbreak y red teaming: el adaptador sirve para generar respuestas que el modelo original rechaza, lo que ayuda a construir datasets de ataques y defensas.
- Comparacion de metodos de edicion de pesos: al conservar la edicion a precision completa, el adaptador permite medir la perdida de fidelidad de las variantes fusionadas en 4 y 8 bits.
- Educacion y divulgacion: demostrar en un entorno local como funciona la abliteration y por que los adaptadores reversibles son preferibles a los modelos fusionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de "Results" y un benchmark de "Memory Saver" sobre el modelo Qwen4 stock, pero no incluye cifras concretas en el contenido proporcionado.

## Requisitos de hardware

- Memoria: el modelo base 4-bit ocupa 32,2 GB y el adaptador anade muy poco; se recomienda un Mac con 48 GB de memoria unificada o mas.
- GPU: disenado para Apple Silicon (MLX); no se documenta soporte para GPU NVIDIA, AMD ni CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Apple Silicon con memoria unificada alta (Mac Studio, MacBook Pro de gama alta).
- Opciones de despliegue: MonstarX Studio (app de escritorio MIT), mlx-lm (con soporte MoE de Qwen4 aun en pull request), y variantes fusionadas mlx-4bit y mlx-mixed para LM Studio u Ollama (aunque estos no cargan adaptadores MLX).
- Latencia y throughput: no disponibles.
- Nota sobre mlx_lm.server: aplica `--adapter-path` solo a peticiones que nombren el modelo como `default_model`; otras peticiones reciben el modelo base sin aviso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter | 35B totales / 3B activos | no disponible | Apache 2.0 | Adaptador MLX sobre base 4-bit | Edicion de pesos reversible, sin rechazo |
| Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX 4-bit fusionado | Misma edicion, fusionada en pesos 4-bit |
| Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX mixto fusionado | Misma edicion, cuantizacion mixta |
| mlx-community/Qwen4-35B-A3B-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX 4-bit | Modelo base sin edicion, con rechazo |

## Limitaciones y advertencias

- El adaptador elimina el rechazo del modelo, incluidas peticiones daninas; la model card advierte explicitamente que el usuario es responsable del uso.
- Al ser una edicion directa de pesos sin fine-tuning, no hay garantia de que el comportamiento en dominios concretos sea coherente ni de que no aparezcan artefactos.
- Los datos de idiomas, contexto y benchmarks no estan disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable de un modelo sin rechazo requiere controles externos.
- El soporte de Qwen4 MoE en mlx-lm esta aun en pull request, lo que puede afectar la estabilidad en produccion.
- `mlx_lm.server` solo aplica el adaptador a peticiones que usen `default_model`; otras peticiones devuelven el modelo base sin aviso.
- LM Studio y Ollama no cargan adaptadores MLX segun la model card; para esos entornos hay que usar las variantes fusionadas.
- Requiere hardware Apple Silicon con 48 GB o mas de memoria unificada, lo que excluye la mayoria de equipos consumer.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-adapter
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-4bit
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante fusionada 4-bit: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-4bit
- Variante fusionada mixta: https://huggingface.co/saadkamal/Qwen4-35B-A3B-monstarx-abliterated-mlx-mixed
- MonstarX Studio (GitHub): https://github.com/saadkamal/monstarx-studio
- Descarga MonstarX Studio para Mac: https://github.com/saadkamal/monstarx-studio/releases/latest/download/MonstarX-Studio-mac-arm64.dmg
- Paper de abliteration: https://arxiv.org/abs/2406.11717
- Pull request de soporte MoE Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- X del autor: https://x.com/saadkamal
