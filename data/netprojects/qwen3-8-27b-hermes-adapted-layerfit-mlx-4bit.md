# netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit

## Resumen

Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits del modelo harness-hub/Qwen3.8-27B-hermes-adapted (a su vez una adaptacion del Qwen3.8-27B de Alibaba para el agente Hermes), publicada por netprojects y optimizada para Apple Silicon mediante la tecnica LayerFit. La arquitectura de la familia se etiqueta como qwen3_5 e incluye bloques de atencion lineal junto con atencion estandar, un tower de vision y una cabeza de prediccion multi-token (MTP). El modelo ocupa 16,5 GB en disco y esta pensado para Macs con 32 GB de memoria unificada.

La propuesta de valor de esta build es el reparto no uniforme de bits por capa: en lugar de asignar la misma precision a todas las capas, LayerFit mide la sensibilidad de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) y concentra el presupuesto de bits donde mas reduce el error. Segun la model card, con el mismo tamano que un 4-bit estandar, la concordancia Top-1 con bf16 sube del 92,6 % al 94,0 % y la divergencia KL baja un 34 % (de 0,0359 a 0,0238). Es relevante ahora porque permite ejecutar un modelo de 27B con vision y contexto de 262K en hardware de consumo Apple con 32 GB, manteniendo el tower de vision en bf16 y la cabeza MTP en 8 bits.

El pipeline declarado es image-text-to-text, la libreria es mlx y la licencia es Apache-2.0. El modelo base no es de desarrollo propio: netprojects solo publica la cuantizacion y no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion lineal (familia qwen3_5), tower de vision y cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 4-bit mixto (LayerFit); builds alternativas en 2, 2.5, 3, 6 y 8 bits |
| Idiomas soportados | no disponible (la model card menciona pasajes de evaluacion en ingles, otros idiomas, codigo, tool calls y matematicas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 16,5 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia qwen3_5 e incorpora atencion lineal combinada con atencion estandar, lo que reduce el coste de contexto largo y hace viable la ventana de 262K tokens. Ademas integra un tower de vision (mantenido en bf16 en esta cuantizacion) y una cabeza de prediccion multi-token (MTP) que se conserva en 8 bits y puede usarse como modelo borrador para decodificacion especulativa con `--draft-kind mtp`.

La adaptacion "hermes-adapted" del modelo base esta orientada a uso como agente y a generacion de codigo, segun los tags de la ficha. Esta build concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento. LayerFit ejecuta una busqueda por capa para asignar precision mixta; la receta exacta esta en `layerfit-recipe.json` del repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo, con pruebas declaradas de tool call y coding (3/3 en la model card).
- Matematicas: la model card reporta 45/50 en GSM8K-50 con el modo thinking desactivado.
- Modo thinking: la card indica "Thinking 2/2: pass"; el modelo usa etiquetas think para el razonamiento interno.
- Entrada de imagen: pipeline image-text-to-text con tower de vision funcional ("Image input: pass").
- Tool calling y function calling, orientado a flujos de agente (tags agent y harness-adapter).
- Razonamiento multi-paso y uso como agente Hermes.
- Decodificacion especulativa mediante la cabeza MTP incluida en la build.
- Capacidades multilingues: no disponibles como lista cerrada, aunque la evaluacion de la cuantizacion incluyo pasajes en varios idiomas.

## Casos de uso

- Asistente de codigo local en Mac: con 27B y 4-bit en 16,5 GB, se puede integrar en LM Studio o mlx-lm para autocompletado, refactorizacion y generacion de funciones sin depender de la nube; el soporte de tool calling permite conectar el modelo a herramientas de build y test.
- Agente autonomo con contexto largo: la ventana de 262K tokens permite mantener en memoria repositorios completos, historiales de conversacion extensos o documentacion tecnica, y el adaptador Hermes esta pensado para bucles de agente con multiples pasos.
- Analisis de imagenes y documentos escaneados: el tower de vision en bf16 permite describir imagenes, extraer texto de capturas o interpretar diagramas dentro del mismo modelo que genera la respuesta textual.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local en Apple Silicon, los datos no salen del equipo; el contexto largo reduce la perdida de informacion en conversaciones multi-turno.
- Generacion aumentada por recuperacion (RAG) local: la combinacion de 262K de contexto y tool calling permite consultar indices documentales y sintetizar respuestas con citas.
- Evaluacion e investigacion de cuantizacion: la receta LayerFit y las metricas de concordancia Top-1 y KL permiten reproducir el estudio de precision mixta por capa en modelos de la familia Qwen.
- Prototipado de pipelines de vision-lenguaje en portatiles: con mlx-vlm se pueden probar tareas image-text-to-text sin GPU dedicada.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K-50 (thinking off) | 45/50 | Model card de esta build |
| Tool call y coding | 3/3 pass | Model card de esta build |
| Thinking | 2/2 pass | Model card de esta build |
| Image input | pass | Model card de esta build |
| Concordancia Top-1 con bf16 (4-bit estandar) | 92,6 % | Harness de NetProjects |
| Concordancia Top-1 con bf16 (LayerFit 4-bit) | 94,0 % | Harness de NetProjects |
| Error KL (4-bit estandar) | 0,0359 | Harness de NetProjects |
| Error KL (LayerFit 4-bit) | 0,0238 (-34 %) | Harness de NetProjects |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base; la model card remite a la ficha de harness-hub/Qwen3.8-27B-hermes-adapted para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,5 GB en disco para esta build 4-bit; la model card recomienda 32 GB de memoria unificada en Mac para dejar margen a macOS y prompts largos (el tamano de descarga es como maximo ~60 % de la memoria).
- GPU recomendadas: Apple Silicon con 32 GB o mas (M-series Pro/Max/Ultra). No esta pensada para GPU NVIDIA: el formato es MLX y la libreria es mlx.
- Cabe en GPU de consumo: si, en Macs de 32 GB. Existen builds para 16 GB (2-bit, 9,1 GB, solo texto; 2.5-bit, 11,5 GB) y 24 GB (3-bit, 13,1 GB). Para 48 GB o mas hay builds 6-bit y 8-bit.
- Opciones de despliegue: mlx-lm, mlx-vlm, LM Studio. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La decodificacion especulativa con la cabeza MTP puede reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit (este) | 27B | 262K | MLX 4-bit | Apache-2.0 | 16,5 GB, Apple Silicon, vision + MTP |
| Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit | 27B | 262K | MLX 3-bit | Apache-2.0 | 13,1 GB, para Macs de 24 GB |
| Qwen3.8-27B-hermes-adapted-MLX-6bit | 27B | 262K | MLX 6-bit | Apache-2.0 | Para Macs de 48 GB o mas; LayerFit aporta poco a partir de 6 bits |
| harness-hub/Qwen3.8-27B-hermes-adapted | 27B | 262K | safetensors (bf16) | Apache-2.0 | Modelo base sin cuantizar; requiere mucha mas memoria |

No se dispone de comparativa con modelos de otros proveedores (Llama, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion a 4 bits: aunque LayerFit reduce la perdida frente a un 4-bit estandar, sigue existiendo degradacion respecto a bf16 (94,0 % de concordancia Top-1, no 100 %).
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado en la ficha.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros formatos sin reconversion.
- La build 4-bit requiere 32 GB de memoria unificada; en Macs de 16 GB hay que usar las builds 2-bit o 2.5-bit, con mayor perdida de calidad (la 2-bit es solo texto).
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar del modelo base Qwen, cabe esperar los sesgos tipicos de modelos entrenados con datos web, pero no se documentan.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; como cualquier LLM de 27B, puede generar contenido incorrecto, especialmente con contexto muy largo.
- Idiomas soportados: no se detalla la lista oficial; la evaluacion de la cuantizacion incluyo varios idiomas, pero no hay garantia de calidad uniforme.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio.
- LayerFit es una marca registrada de NetProjects; el modelo no esta afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub.
- La cabeza MTP en 8 bits es opcional; su uso como modelo borrador requiere soporte de mlx-vlm con `--draft-kind mtp`.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
