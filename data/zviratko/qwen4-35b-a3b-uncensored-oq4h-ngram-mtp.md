# zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp

## Resumen

Este repositorio contiene una cuantizacion de 4 bits del modelo Qwen4-35B-A3B-Uncensored, una variante del Qwen4-35B-A3B original de Qwen a la que se le han eliminado los rechazos mediante ablacion direccional. La cuantizacion la ha realizado el usuario zviratko para el runtime oMLX sobre Apple Silicon, empleando un esquema trellis-coded denominado oQh que requiere soporte especifico en oMLX 0.8.6 o superior; ni mlx-lm ni mlx-vlm estandar pueden cargarla.

El modelo base es un MoE de 35B parametros totales con 3B activos, 256 expertos (8 activos por token), 40 capas, ventana de contexto de 1M tokens, torre de vision y cabeza de prediccion multi-token (MTP). Esta variante concreta mantiene la tabla de embeddings n-gram (PLE) en BF16 original en lugar de cuantizarla, lo que eleva el peso en disco a 63,4 GB pero no incrementa la memoria residente si se usa offload de la tabla a SSD.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion poco habitual (trellis-coded con rotacion Hadamard e imatrix) sobre un MoE multimodal; por otro, ilustra el ecosistema de variantes "uncensored" derivadas de modelos abiertos, con las implicaciones de licencia y seguridad que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (attention + DeltaNet), vision tower y cabeza MTP |
| Parametros totales | 28.080.351.963 (segun safetensors del repo); el modelo base se describe como 35B |
| Parametros activos | 3B (8 de 256 expertos por token) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | Trellis-coded t5/t4/t6, affine 8-bit grupo 64, affine 6-bit en lm_head, affine 4/8-bit en cabeza MTP; tabla PLE y torre de vision en BF16 |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oMLX oQh v2, trellis-coded) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, 256 expertos enrutados y 8 activos por token, lo que da 3B parametros activos sobre 35B totales. Incorpora atencion hibrida con proyecciones DeltaNet, un indexador de atencion dispersa, expertos compartidos y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Tambien incluye una torre de vision, lo que lo convierte en un modelo image-text-to-text.

Sobre el modelo original, OpenUncensored aplico ablacion direccional sobre 78 tensores residual-writer en las capas 8 a 33 para eliminar rechazos, dejando el resto de pesos, incluida la cabeza MTP, byte-identicos a los de Qwen. La cuantizacion de este repo aplica codificacion trellis (t5 en 23 capas, t4 en 17 capas para los expertos enrutados; t6 para proyecciones de atencion, DeltaNet, indexador, expertos compartidos y claves/valores de PLE), rotacion Hadamard y calibracion imatrix con el dataset `oqe_code_multilingual` (128 muestras de 512 tokens, cobertura del 99,96% de los expertos). La cabeza MTP se sustituyo por la version actualizada de Qwen de diciembre de 2026 ("1207"). La tabla PLE se copio byte a byte desde el modelo original de Qwen en BF16.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision en BF16.
- Generacion de codigo y matematicas, segun las capacidades del modelo base Qwen4.
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de esta cuantizacion).
- Capacidades de agente y razonamiento multi-paso propias del modelo base.
- Modo "uncensored": los rechazos han sido eliminados por ablacion, por lo que responde a peticiones que el modelo original rechazaria.
- Multilingue limitado: la model card declara unicamente ingles.

## Casos de uso

- Investigacion sobre ablacion y alineacion: permite estudiar como la eliminacion direccional de rechazos afecta al comportamiento del modelo en tareas de seguridad y evaluacion de sesgos, comparando con el Qwen4 original.
- Despliegue local en Apple Silicon: con 22 GiB de memoria residente y offload de la tabla PLE a SSD, cabe en Macs con 32 GB o mas y permite inferencia multimodal sin GPU dedicada.
- Procesamiento de documentos largos con imagenes: la ventana de 1M tokens y la torre de vision permiten analizar informes, contratos o papers con figuras en una sola pasada.
- Generacion de codigo en pipelines locales: la calibracion imatrix se hizo sobre un dataset de codigo multilingue, lo que favorece este dominio; puede integrarse en herramientas de desarrollo sobre macOS.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para medir el impacto de mantener la tabla PLE en BF16 frente a cuantizarla (comparativa con la build hermana oQ4h-mtp).
- Experimentacion con decodificacion especulativa: la cabeza MTP actualizada permite probar tecnicas de aceleracion en el runtime oMLX.
- Creacion de contenido sin filtros en entornos controlados: util para estudios de generacion creativa o simulacion de dialogos donde los rechazos del modelo base interfieren con la evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta build concreta. La model card indica explicitamente que esta variante no se midio por separado: todas las metricas de la seccion de resultados corresponden a la build hermana `zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp`, con tabla PLE en 4 bits. El autor espera que la precision de la tabla afecte poco, citando una medicion de jundot con Aya KL de 0,043 (tabla BF16) frente a 0,0435 (tabla 4-bit) en su oQ6h.

## Requisitos de hardware

- Memoria residente: 22,0 GiB en oMLX con offload de la tabla PLE a SSD.
- Espacio en disco: 63,4 GB (41,0 GB corresponden a la tabla PLE en BF16 y 0,9 GB a la torre de vision).
- Hardware objetivo: Apple Silicon. La build se genero en un M5 Max de 128 GB; el consumo residente de 22 GiB sugiere que funciona en equipos con 32 GB o mas.
- GPU CUDA: no aplicable para inferencia, ya que el formato oQh v2 solo lo carga oMLX; las GPUs CUDA se usaron unicamente para acelerar la busqueda trellis durante la construccion.
- Runtime: oMLX 0.8.6 o superior con soporte oQh v2 (trellis-coded). mlx-lm y mlx-vlm estandar no pueden cargar estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Este modelo (oQ4h-ngram-mtp) | 28,1B (3B activos) | 1M | Trellis oQh 4-bit, PLE BF16 | Apache 2.0 | oMLX 0.8.6+ |
| zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 28,1B (3B activos) | 1M | Trellis oQh 4-bit, PLE 4-bit | Apache 2.0 | oMLX 0.8.6+ |
| Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp | 35B (3B activos) | 1M | oQh 6-bit, PLE BF16 | Apache 2.0 | oMLX |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B (3B activos) | 1M | BF16 (base) | Apache 2.0 | mlx-lm / mlx-vlm |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | 1M | BF16 (original) | Apache 2.0 | mlx-lm / mlx-vlm / vLLM |

La diferencia principal entre las builds de zviratko es la precision de la tabla PLE (BF16 frente a 4-bit), que afecta al tamano en disco (63,4 GB frente a 35,2 GB) pero no a la memoria residente con offload. No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- Modelo "uncensored": los rechazos se han eliminado por ablacion direccional, lo que elimina las salvaguardas del modelo original. No es apto para despliegues publicos sin moderacion adicional.
- La ablacion puede degradar capacidades generales o introducir comportamientos no deseados; no se han publicado evaluaciones de calidad tras la edicion.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion presente, como en cualquier LLM; la ausencia de rechazos puede aumentar la confianza en respuestas incorrectas.
- Requiere un runtime especifico (oMLX 0.8.6+) y no funciona con las herramientas estandar del ecosistema MLX; esto limita la portabilidad.
- El offload de la tabla PLE a SSD introduce dependencia del almacenamiento y puede afectar a la latencia si el SSD es lento.
- La licencia Apache 2.0 permite uso comercial, pero el autor del modelo base (Qwen) no respalda esta variante; la responsabilidad legal del uso recae en el desplegador.
- No se han publicado benchmarks de esta build; las metricas citadas provienen de una build hermana con tabla PLE cuantizada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-ngram-mtp
- Build hermana (PLE 4-bit): https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de Qwen con la cabeza MTP actualizada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Variante abliterated alternativa: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Build oQ6h de referencia de jundot: https://huggingface.co/Jundot/Qwen4-35B-A3B-oQ6h-ngram-mtp
- Runtime oMLX: https://github.com/jundot/omlx
- Issue de soporte oQh v2: https://github.com/jundot/omlx/issues/6211
- Issue de aceleracion CUDA para busqueda trellis: https://github.com/jundot/omlx/issues/6304
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
