# netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit

## Resumen

Qwen3.6-35B-A3B LayerFit MLX 2.5-bit es una cuantizacion mixta de precision del modelo Qwen/Qwen3.6-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La cuantizacion la publica netprojects (Paris Michalas, NetProjects) en formato MLX, pensada para ejecucion local en Apple Silicon.

El valor diferencial es el metodo LayerFit: en lugar de aplicar un numero uniforme de bits a todas las capas, mide la sensibilidad de cada componente (expertos enrutados, experto compartido, bloques de atencion lineal y atencion, embeddings y cabeza de salida) y distribuye un presupuesto fijo de bits donde mas lo necesita. El resultado ocupa 13,7 GB en disco, conserva la torre de vision en bf16 y mantiene una ventana de contexto de 262.000 tokens, con el modo de razonamiento activado por defecto.

Es relevante porque permite ejecutar un MoE multimodal de 35.000 millones de parametros en Macs de 24 GB de memoria unificada, con una fidelidad al modelo original bf16 notablemente superior a la de una cuantizacion mixta convencional del mismo tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion lineal y atencion completa; tipo `qwen3_5_moe` segun el repo |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo y la model card |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | 2.5-bit mixta (LayerFit); enrutador y puerta del experto compartido en bf16; torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (formato estandar MLX, compatible con mlx-vlm y mlx-lm) |
| Tamano del repo | 13,7 GB |
| Modelo base | Qwen/Qwen3.6-35B-A3B (revision `345d467`) |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo `qwen3_5_moe` con 35.000 millones de parametros totales y unos 3.000 millones activos por token. La model card de esta cuantizacion menciona explicitamente bloques de atencion lineal y bloques de atencion convencional, expertos enrutados y un experto compartido con su puerta, lo que indica una arquitectura hibrida de atencion dentro de un diseno MoE. Tambien incluye una torre de vision que aqui se conserva en bf16 para no degradar la capacidad multimodal.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La cuantizacion de netprojects no reentrena el modelo: aplica una busqueda por capas de precision mixta (LayerFit) que mide el dano de cada componente a baja precision y asigna los bits donde mas reducen el error, manteniendo el enrutador y la puerta del experto compartido en bf16. La receta exacta se publica en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto conversacional y de base, con modo de razonamiento (thinking) activado por defecto y desactivable mediante `enable_thinking: false` en los argumentos de la plantilla de chat.
- Comprension de imagenes: el pipeline es `image-text-to-text` y la torre de vision se mantiene en bf16; la model card verifica preguntas sobre una imagen con y sin thinking y con dos imagenes.
- Razonamiento matematico: la model card reporta 18/20 en GSM8K-20 con thinking desactivado.
- Codigo, llamadas a herramientas (tool calls) y matematicas aparecen en el conjunto de evaluacion del harness de LayerFit, lo que indica soporte de estas capacidades, aunque no se detallan resultados por tarea.
- Capacidades multilingues: el harness de evaluacion incluye pasajes en ingles y otros idiomas, pero no se especifica la lista de idiomas soportados.
- Compatibilidad con mlx-vlm (multimodal) y mlx-lm (solo texto) sin modificaciones.

## Casos de uso

- Asistente local multimodal en Mac: con 13,7 GB en disco y una ventana de 262K tokens, el modelo cabe en un Mac de 24 GB de memoria unificada y puede gestionar conversaciones largas con imagenes intercaladas sin salir del equipo.
- Atencion al cliente automatizada: la ventana de 262.000 tokens permite mantener historiales multi-turno extensos y adjuntar capturas o documentos escaneados como imagen, con el modo thinking desactivable para reducir latencia en respuestas simples.
- Analisis de documentos e imagenes en local: extraccion de informacion de capturas, diagramas o paginas escaneadas mediante la torre de vision, util en entornos con requisitos de privacidad donde no se puede enviar datos a la nube.
- Generacion de codigo asistida en el editor: el modelo base cubre codigo y tool calling, y la cuantizacion mantiene la fidelidad al bf16 (85,7% de acuerdo top-1 en el harness del autor), lo que permite integrarlo en flujos de autocompletado y refactorizacion sobre Apple Silicon.
- Razonamiento matematico y resolucion de problemas paso a paso: el modo thinking por defecto y el resultado 18/20 en GSM8K-20 lo hacen adecuado para tutoria o verificacion de ejercicios, activando o desactivando el razonamiento segun la tarea.
- Agentes con llamadas a herramientas: el soporte de tool calls y el contexto largo permiten construir agentes locales que encadenan varias llamadas y mantienen el estado de la tarea en un unico prompt.
- Evaluacion e investigacion de cuantizacion: el repo incluye la receta LayerFit y el harness de comparacion, por lo que sirve como referencia reproducible para estudiar precision mixta en MoE sobre MLX.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del harness propio del autor de la cuantizacion, medidos en un MacBook Pro M5 Max el 28 de noviembre de 2026, solo con pesos del modelo de lenguaje (vision excluida), sobre 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, frente a una conversion MLX bf16 de Qwen/Qwen3.6-35B-A3B:

| Build | Pesos del modelo de lenguaje | Acuerdo top-1 con bf16 | Error (KL) |
|---|---|---|---|
| Mezcla 2.5-bit uniforme (expertos 2/3-bit, resto 4-bit) | 12,8 GB | 82,3% | 0,1903 |
| LayerFit 2.5-bit (este build) | 12,8 GB | 85,7% | 0,1242 |

Resultado adicional: GSM8K-20 con thinking desactivado, 18/20.

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) para esta cuantizacion; la model card remite a la del modelo base Qwen/Qwen3.6-35B-A3B para los resultados oficiales de Qwen.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 13,7 GB en disco; la model card recomienda este build para Macs de 24 GB, dejando margen para macOS y prompts largos.
- GPU recomendadas: Apple Silicon exclusivamente, ya que el formato es MLX; el autor midio en un MacBook Pro M5 Max. No hay soporte para GPU NVIDIA en este formato.
- Encaje en GPU de consumo: si, en Macs de 24 GB de memoria unificada. Para 16 GB existe el build de 2 bits (10,3 GB, solo texto); para 32 GB el de 3 bits (16,1 GB); para 48 GB el de 4 bits (21,6 GB). El autor menciona un modo "stretch" para 16 GB y 32 GB ajustando `iogpu.wired_limit_mb` a cerca del 75% de la RAM.
- Opciones de despliegue: mlx-vlm (multimodal) y mlx-lm (texto) mediante `mlx_vlm.generate` y `mlx_lm.generate`; la etiqueta `lm-studio` indica compatibilidad con LM Studio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Solo se indica que el harness se midio en un MacBook Pro M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B LayerFit MLX 2.5-bit (este) | 35B totales, ~3B activos | 262K | MLX safetensors, Apple Silicon | Apache-2.0 | 13,7 GB; 85,7% top-1 frente a bf16 |
| Qwen/Qwen3.6-35B-A3B (bf16) | 35B totales, ~3B activos | 262K | safetensors, multiplataforma | Apache-2.0 | Referencia completa; requiere mucha mas memoria |
| Qwen3.6-35B-A3B LayerFit MLX 3-bit | 35B totales, ~3B activos | 262K | MLX safetensors, Apple Silicon | Apache-2.0 | 16,1 GB; para Macs de 32 GB |
| Qwen3.6-35B-A3B LayerFit MLX 4-bit | 35B totales, ~3B activos | 262K | MLX safetensors, Apple Silicon | Apache-2.0 | 21,6 GB; para Macs de 48 GB |

No se dispone de datos de rendimiento de las variantes 2-bit, 3-bit y 4-bit en la informacion proporcionada, solo de sus tamanos. Tampoco se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser una cuantizacion del modelo base, hereda los sesgos de Qwen/Qwen3.6-35B-A3B.
- Riesgo de alucinacion: no se cuantifica; la cuantizacion a 2,5 bits introduce un error medido de KL 0,1242 y un 14,3% de desacuerdo top-1 frente a bf16 en el harness del autor, lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto o idioma: la ventana es de 262K tokens, pero la lista de idiomas soportados no esta disponible. El harness de evaluacion cubre ingles, otros idiomas, codigo, tool calls y matematicas sin detallar el desglose.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; se permite uso comercial con las obligaciones de la licencia. El nombre LayerFit es una marca registrada de NetProjects y el proyecto no esta afiliado a Alibaba Cloud ni al equipo Qwen.
- Caveats para produccion: el formato MLX solo funciona en Apple Silicon; el build de 2,5 bits esta pensado para 24 GB de memoria unificada y puede requerir cerrar aplicaciones o ajustar `iogpu.wired_limit_mb` en configuraciones ajustadas. El modo thinking esta activado por defecto y consume tokens adicionales; conviene desactivarlo con `enable_thinking: false` cuando no se necesite. La model card no verifica el recuento de parametros ("alcance del recuento de parametros sin verificar"), por lo que los 35B/3B provienen del nombre y de la descripcion del modelo base. El build tiene 58 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-2bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.6-35B-A3B-LayerFit-MLX-4bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
