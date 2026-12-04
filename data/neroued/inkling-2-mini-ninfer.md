# neroued/Inkling-2-Mini-NInfer

## Resumen

Inkling-2-Mini-NInfer es un artefacto nativo del motor NInfer v3 construido sobre el modelo multimodal thinkingmachines/Inkling-2-Mini. Lo desarrolla el autor independiente neroued y su proposito es empaquetar el checkpoint original en un unico fichero `.ninfer` de 18,89 GiB que conserva las codificaciones nativas de cuantizacion del modelo base (NVFP4_MUL y MXFP8 en los expertos MoE), el codificador de vision PE-Lang de 23 capas y el modelo borrador especulativo DSpark de 3 capas. No es un modelo nuevo, sino una distribucion optimizada para ejecucion local en GPU Blackwell.

La arquitectura subyacente es `Inkling2ForCausalLM`: un backbone MoE con atencion por bloques (Block-AttnRes) de 24 capas fisicas y 48 logicas, con 6 capas de preludio, 12 capas nucleo repetidas 3 pasadas con compuertas de mensaje de rango 64 y 6 capas de coda. Incorpora atencion hibrida (ventana deslizante local de W=1024 y atencion global con sesgo relativo), convoluciones cortas causales y 128 expertos enrutados con top-8 sigmoide. El contexto maximo configurado en el ejemplo de despliegue es de 131.072 tokens.

Su relevancia actual es practica: demuestra el despliegue de un MoE multimodal con cuantizacion FP4/FP8 nativa y decodificacion especulativa sobre una unica RTX 5090 (sm_120a), con servidor HTTP compatible con OpenAI y Anthropic. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque la informacion publicada sobre el modelo base es limitada en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion por bloques (Block-AttnRes), 24 capas fisicas / 48 logicas, atencion hibrida local (W=1024) y global con sesgo relativo, convoluciones cortas causales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (128 expertos enrutados, top-8 sigmoide) |
| Longitud de contexto | 131.072 tokens (max_context en la configuracion de referencia) |
| Tipos de cuantizacion | NVFP4_MUL (W4A4) en expertos MoE de capas 0-19; MXFP8 (W8A8) en expertos de capas 20-23; BF16 en proyecciones y vision; FP32 en normas y routers |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero unico de 18,89 GiB / 20.281.047.044 bytes) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con un backbone de 24 capas fisicas que se ejecutan como 48 capas logicas mediante tres pasadas sobre 12 capas nucleo, con compuertas de mensaje de rango 64 que controlan la informacion entre pasadas. La atencion combina una ventana deslizante local de 1024 tokens con atencion global basada en sesgo relativo, complementada por convoluciones cortas causales. El enrutamiento usa 128 expertos con activacion top-8 sigmoide. El codificador de vision PE-Lang tiene 23 capas y se ejecuta en BF16.

El artefacto NInfer no reentrena el modelo: importa sin recuantizar las codificaciones nativas NVFP4_MUL (con escalas de bloque k16 y m128x4) y MXFP8 (escalas por grupo de filas) del checkpoint original, y anade una calibracion offline de activaciones W4A4 con multiplicadores FP32 por visita y por experto (88 tensores, `min_expert_elements=36864`). Incluye ademas un modelo borrador especulativo DSpark de 3 capas con `block_size=8` y cabeza RNN de Markov recurrente, que comparte embeddings y cabeza de salida con el modelo principal. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento de nivel experto en dominios cientificos (evaluado en GPQA-Diamond).
- Razonamiento multimodal imagen-texto: comprension de imagenes y respuesta textual (pipeline `image-text-to-text`, evaluado en MMMU-Pro).
- Seguimiento estricto de instrucciones complejas (evaluado en IFBench).
- Recuperacion en contextos muy largos, hasta 524K tokens en la evaluacion MRCR de 8 agujas.
- Decodificacion especulativa integrada mediante DSpark para acelerar la generacion.
- Servido mediante API compatible con OpenAI y Anthropic a traves de NInfer.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos cientificos y tecnicos extensos: con contexto de hasta 131.072 tokens en la configuracion de referencia y buen rendimiento en recuperacion de agujas multiples, permite resumir o extraer datos de articulos, informes y patentes de cientos de paginas en una sola pasada.
- Asistencia en investigacion cientifica: el resultado de 87,88 en GPQA-Diamond lo hace adecuado para responder preguntas de nivel posgrado en fisica, quimica y biologia dentro de flujos de trabajo de laboratorio o revision bibliografica.
- Procesamiento de documentacion escaneada y graficos: el codificador de vision de 23 capas y el resultado de 75,66 en MMMU-Pro permiten extraer informacion de tablas, diagramas y figuras en informes tecnicos y financieros.
- Agentes que siguen instrucciones de formato estricto: con 71,33 de precision estricta en IFBench, es util para generar salidas JSON, plantillas o respuestas con restricciones rigurosas en pipelines automatizados.
- Despliegue local en estaciones de trabajo con RTX 5090: el artefacto cabe en 18,89 GiB y se sirve con NInfer mediante API compatible con OpenAI, lo que permite prototipar asistentes privados sin depender de la nube.
- Atencion al cliente con contexto largo: la ventana de 131.072 tokens y la conmutacion de KV en FP8 permiten mantener historiales de conversacion extensos y multiples sesiones concurrentes (max_concurrency=4 en la configuracion de referencia).
- Evaluacion y benchmarking reproducible: el artefacto incluye manifiesto, sumas SHA-256 y configuracion de evaluacion (EvalScope 1.10.0), lo que facilita replicar resultados en entornos de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), ejecutados con NInfer / EvalScope 1.10.0:

| Benchmark | Metrica | Resultado |
|---|---|---|
| IFBench | Precision estricta a nivel de prompt (0-shot, regla) | 71,33 |
| IFBench | Precision laxa a nivel de prompt (0-shot, regla) | 76,00 |
| GPQA-Diamond | Precision (0-shot, regla) | 87,88 |
| MMMU-Pro (standard, 10 opciones) | Precision (0-shot, regla) | 75,66 |
| OpenAI MRCR (8 agujas, 262K-524K) | Puntuacion global | 51,52 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos ni datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 18,89 GiB en disco; en ejecucion hay que sumar la cache KV (FP8 en atencion completa, BF16 en ventana deslizante), el presupuesto de vision (1 GiB en la configuracion de referencia) y el modelo borrador DSpark. La configuracion publicada esta pensada para una RTX 5090 (32 GB).
- GPU recomendadas: RTX 5090 (sm_120a) es el objetivo explicito del artefacto; no se documenta soporte para A100, H100 ni otras arquitecturas en la informacion disponible.
- GPU de consumo: si cabe en una RTX 5090; no se indica compatibilidad con GPUs de gama inferior.
- Opciones de despliegue: NInfer (compilado con el preset `rtx5090-release`), con CLI (`ninfer`) y servidor HTTP (`ninfer-serve`) compatible con OpenAI y Anthropic. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de referencia: `max_context = 131072`, `max_concurrency = 4`, prefill en trozos de 4.096 tokens, CUDA Graph en decodificacion, decodificacion especulativa DSpark con 7 tokens borrador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos alternativos de la misma categoria con los que comparar de forma rigurosa. Como referencia estructural, el modelo base thinkingmachines/Inkling-2-Mini es la alternativa directa (sin cuantizar y sin el empaquetado NInfer), pero no se dispone de sus especificaciones ni resultados en esta ficha.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; conviene tratarlos con cautela hasta su replicacion independiente.
- El artefacto esta optimizado para una unica GPU (RTX 5090, sm_120a) y depende del motor NInfer; no es un checkpoint portable a otros runners como vLLM o llama.cpp.
- La cuantizacion W4A4 en los expertos de capas 0-19 puede introducir degradacion adicional frente al modelo base en BF16; no se aportan comparativas de calidad entre ambas versiones.
- El rendimiento en recuperacion de contexto muy largo decae: 51,52 en MRCR con 262K-524K tokens frente a ventanas menores.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas en esta ficha.
- La configuracion por defecto anuncia el identificador `Inkling2ForCausalLM` si no se especifica `--model-id`, lo que puede afectar a clientes que esperen un alias concreto.
- El contexto maximo publicado en el ejemplo es de 131.072 tokens, aunque los benchmarks de recuperacion llegan a 524K; no queda claro el limite real del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neroued/Inkling-2-Mini-NInfer
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Instrucciones de compilacion: https://github.com/Neroued/ninfer#build
- Configuracion de ejemplo para RTX 5090: https://github.com/Neroued/ninfer/blob/master/examples/configs/rtx5090-inkling2-mini.toml
- Resultados de evaluacion: https://github.com/Neroued/ninfer/blob/master/model-cards/Inkling-2-Mini-NInfer/evaluation.json
- Recetas de conversion: https://github.com/Neroued/ninfer/blob/master/tools/convert/official_recipes.py
