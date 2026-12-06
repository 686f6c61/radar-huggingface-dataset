# roman220220/Qwen4-35B-A3B-gptq-mlx-jang

## Resumen

Qwen4-35B-A3B-gptq-mlx-jang es una cuantizacion del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario roman220220 (IPSupport). Se trata de un modelo de mezcla de expertos (MoE) con 256 expertos enrutados, de los cuales 8 estan activos por token, lo que resulta en aproximadamente 3.000 millones de parametros activos sobre un total de 55.960 millones de parametros reales segun los safetensors del repositorio. El modelo base combina atencion lineal hibrida, hiper-conexiones, embeddings n-gram por capa y un codificador de vision.

La relevancia de esta publicacion reside en la receta de cuantizacion: GPTQ con bits por componente (8 bits para atencion completa, 6 bits para atencion lineal Gated DeltaNet y experto compartido, 4 bits para expertos enrutados y tablas de embeddings n-gram), que reduce el modelo de 114 GB en bf16 a 33,4 GB en formato MLX, con un incremento de perplejidad de solo el 1,0 por ciento en texto y el 1,8 por ciento en codigo. El codificador de vision se conserva a 8 bits.

El modelo esta pensado para ejecutarse localmente en Apple Silicon mediante la libreria MLX y el fork ipsupport-llc/mlx-lm, con soporte de vision que requiere dicho fork en el commit bcb039c o posterior. El modelo base no esta publicado de forma abierta en el momento de redactar esta ficha, por lo que los datos de arquitectura y entrenamiento provienen de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida (Gated DeltaNet + atencion completa), hiper-conexiones, embeddings n-gram por capa y codificador de vision |
| Parametros totales | 55.960.571.376 (55,96 mil millones) |
| Parametros activos | Aproximadamente 3 mil millones por token (256 expertos enrutados, 8 activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ con receta por componente: 8 bits (atencion completa, proyecciones de embedding, embeddings y head, vision), 6 bits (atencion lineal Gated DeltaNet, experto compartido), 4 bits (expertos enrutados, tablas n-gram), bf16 (mixers de hiper-conexion, router, gates) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 bits, tamano de repo 33,3 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 256 expertos enrutados por capa, de los cuales se activan 8 por token, lo que da unos 3.000 millones de parametros activos. Incorpora atencion lineal hibrida: 30 de las 40 capas usan Gated DeltaNet (atencion lineal) y 10 usan atencion completa con un indexador QSA. Ademas incluye hiper-conexiones, embeddings n-gram por capa y un codificador de vision. La capa de prediccion multi-token del modelo base no esta incluida en esta build de MLX porque MLX aun no la ejecuta para Qwen4.

El proceso de cuantizacion lo detalla el autor: GPTQ calibrado con compensacion de error Hessiano sobre la rejilla afina de MLX, con 128 fragmentos de 512 tokens (mitad wikitext-2 de entrenamiento y mitad codigo fuente Python), capa por capa, sobre una A100. Cada experto enrutado se calibro con los tokens que el router le asigna, aproximadamente mil tokens de media por experto. Los ficheros MLX conservan los codigos, escalas y sesgos propios de GPTQ en lugar de recuantizar sobre la rejilla derivada de minimos y maximos, que habria cambiado el 17,7 por ciento de las palabras de codigo empaquetadas. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo, incluida la escritura de funciones Python segun el ejemplo de la model card.
- Razonamiento matematico (capacidad del modelo base; no verificada en esta cuantizacion).
- Vision e imagen-a-texto: el codificador de vision se conserva a 8 bits y la model card reporta una similitud coseno de 0,992 frente a HF transformers en las caracteristicas del encoder.
- Modo thinking activado por defecto, con parametros de muestreo especificos (temperatura 1,0, top_p 0,95, top_k 20 en thinking; temperatura 0,7, top_p 0,8, top_k 20, presence_penalty 1,5 en no-thinking).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Servidor compatible con API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar el modelo en un Mac con MLX y el fork ipsupport-llc/mlx-lm, manteniendo las tablas de embeddings n-gram en disco con `--mmap-lookup-tables` para dejar unos 22 GB de pesos en memoria.
- Asistente de codigo en local: usar el modelo con `mlx_lm.generate` para generar funciones y scripts (por ejemplo, parseo de fechas ISO-8601) sin enviar codigo a servicios externos.
- Servicio de API compatible con OpenAI: levantar `mlx_lm.server` en el puerto 8080 y conectar agentes de programacion y aplicaciones que hablen el protocolo de OpenAI.
- Descripcion de imagenes y tareas imagen-a-texto: aprovechar el codificador de vision a 8 bits para tareas de captioning o analisis visual con el fork de MLX que incluye el encoder de Qwen4.
- Prototipado de pipelines de cuantizacion: reutilizar la receta GPTQ por componente (8/6/6/4 bits) y los scripts de rromenskyi/quant-ternary como referencia para cuantizar otros modelos MoE.
- Despliegue en Windows o con llama.cpp: usar el hermano GGUF (roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix) con LLMTray para Windows, que ademas incluye la capa de prediccion multi-token para decodificacion especulativa.
- Evaluacion de modelos MoE con vision en entornos con memoria limitada: el formato de 33,4 GB permite probar un MoE de 56.000 millones de parametros en hardware donde el bf16 de 114 GB no cabria.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de perplejidad del cuantizador, no benchmarks estandar:

| Metrica | bf16 (HF transformers) | Esta cuantizacion (MLX) | Diferencia |
|---|---|---|---|
| Tamano | 114 GB | 33,4 GB | -70,7 % |
| Perplejidad texto (wikitext-2 test, 40 x 512 tokens) | 9,036 | 9,130 | +1,0 % |
| Perplejidad codigo (biblioteca estandar Python, 40 x 512 tokens) | 2,408 | 2,450 | +1,8 % |

El autor indica que los benchmarks de la model card del modelo base son de Qwen para el modelo bf16 y no se han vuelto a ejecutar sobre esta cuantizacion. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. Tampoco se midieron velocidad ni memoria en Mac para esta build.

## Requisitos de hardware

- VRAM/RAM estimada: 33,4 GB de pesos en disco; con `--mmap-lookup-tables` quedan unos 22 GB de pesos en memoria (las tablas n-gram de 11,5 GB permanecen en disco).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para alojar los pesos; la calibracion se hizo en una A100, pero no se documenta inferencia en GPU NVIDIA para este formato MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 32 GB o mas de memoria unificada; no se especifican modelos concretos de Mac.
- Opciones de despliegue: MLX con el fork ipsupport-llc/mlx-lm (`mlx_lm.generate`, `mlx_lm.server`); LLMTray para macOS; para Windows o llama.cpp, usar el hermano GGUF con LLMTray for Windows.
- Latencia y throughput: no medidos para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-gptq-mlx-jang (este) | 55,96 mil millones totales, ~3 mil millones activos | no disponible | Apache 2.0 | safetensors MLX, 33,4 GB | Cuantizacion GPTQ 8/6/6/4 con vision a 8 bits |
| Qwen4-35B-A3B-GGUF-jang-imatrix (hermano) | 55,96 mil millones totales, ~3 mil millones activos | no disponible | Apache 2.0 | GGUF | Incluye capa de prediccion multi-token para decodificacion especulativa en llama.cpp |
| Qwen/Qwen4-35B-A3B (modelo base) | 55,96 mil millones totales, ~3 mil millones activos | no disponible | Apache 2.0 | bf16, 114 GB | Referencia sin cuantizar; benchmarks en su model card |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de las perplejidades reportadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; se remite a la model card del modelo base.
- Riesgo de alucinacion: no cuantificado para esta build; aplican las limitaciones del modelo base.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las limitaciones de uso previsto del modelo base se aplican sin cambios.
- La capa de prediccion multi-token no esta incluida en esta build de MLX, por lo que no se puede usar decodificacion especulativa con ella; si esta en el hermano GGUF.
- La entrada de imagen requiere el fork ipsupport-llc/mlx-lm en el commit bcb039c o posterior; el `mlx-lm` estandar carga el modelo solo como texto.
- Los benchmarks del modelo base no se han reejecutado sobre esta cuantizacion; los unicos datos propios son perplejidades.
- No se han medido velocidad ni memoria en Mac para esta build.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roman220220/Qwen4-35B-A3B-gptq-mlx-jang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Hermano GGUF: https://huggingface.co/roman220220/Qwen4-35B-A3B-GGUF-jang-imatrix
- Fork de MLX: https://github.com/ipsupport-llc/mlx-lm
- Pipeline y scripts de cuantizacion: https://github.com/rromenskyi/quant-ternary
- LLMTray para macOS: https://www.ipsupport.us/llmtray/
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- Descarga de LLMTray: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- IPSupport: https://www.ipsupport.us
