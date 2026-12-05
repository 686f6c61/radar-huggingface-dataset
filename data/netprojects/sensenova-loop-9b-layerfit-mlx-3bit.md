# netprojects/SenseNova-Loop-9B-LayerFit-MLX-3bit

## Resumen

SenseNova-Loop-9B-LayerFit-MLX-3bit es una cuantizacion de 3 bits del modelo SenseNova-Loop-9B de SenseNova, empaquetada en formato MLX para su ejecucion en Apple Silicon. La publica el usuario netprojects (NetProjects, Paris Michalas) como build derivado del modelo base, no como modelo original. El modelo base es un transformer con bucles (looped transformer) de aproximadamente 8.960 millones de parametros, orientado a generacion de texto y razonamiento, con soporte de modo thinking, entrada de imagen y una cabeza de decodificacion especulativa MTP.

La innovacion de esta build es LayerFit, una busqueda de precision mixta por capa que reparte el presupuesto de bits donde mas impacta (attention, bloques de linear-attention, MLP de cada capa, embeddings y cabeza de salida), en lugar de aplicar 3 bits uniformes. Segun el autor, con el mismo tamano en disco mejora la fidelidad respecto a una cuantizacion estandar de 3 bits: 80,3 % de acuerdo top-1 con bf16 frente a 72,5 %, y una divergencia KL de 0,2791 frente a 0,5978.

Es relevante porque permite ejecutar un modelo de razonamiento de ~9B con capacidades multimodales en un Mac con 8-16 GB de memoria unificada, ocupando 5,3 GB en disco. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (sensenova_loop) con atencion y bloques de linear-attention; base Qwen3.5 segun tags; incluye torre de vision y cabeza MTP |
| Parametros totales | 8.956.949.376 (~8,96B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con precision mixta por capa (LayerFit); builds alternativas del mismo autor en 4, 6, 8 bits y bf16 |
| Idiomas soportados | no disponible (la model card menciona pasajes multilingues en el harness de evaluacion, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 5,4 GB; vision.safetensors en bfloat16; normas y routers de bucle en float32 |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: un conjunto de capas se reutiliza en varias pasadas, lo que aumenta la profundidad efectiva de computo sin multiplicar los parametros. Combina atencion estandar con bloques de linear-attention, e incorpora una torre de vision para entrada de imagenes y una cabeza MTP (multi-token prediction) que actua como borrador para decodificacion especulativa. Los tags indican linaje Qwen3.5 y el identificador interno sensenova_loop.

Esta build concreta no entrena pesos nuevos: convierte el modelo base a MLX aplicando LayerFit. El autor mide la sensibilidad de cada componente (attention, linear-attention, MLP por capa, embeddings y cabeza de salida) a baja precision y asigna bits de forma no uniforme bajo un presupuesto de tamano fijo. Normas, routers de bucle, torre de vision y cabeza MTP se mantienen sin cuantizar (float32 o bfloat16). La receta exacta esta en `layerfit-recipe.json`. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking activable (`enable_thinking=True`) o desactivable.
- Entrada de imagen (vision): descripcion y analisis de imagenes, con multiples imagenes por peticion mediante `--image` repetido; limite por defecto de ~1 megapixel por imagen (hasta 16,7 MP con `--max-pixels 0`, a costa de mucha mas memoria).
- Decodificacion especulativa mediante cabeza MTP (requiere el runtime sensenova-loop-mlx).
- Conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Capacidades multilingues: no disponibles de forma detallada; el autor menciona evaluacion con pasajes en varios idiomas.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking sugiere razonamiento extendido, sin confirmacion de integracion con frameworks de agentes.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de razonamiento de ~9B en un portatil con 16 GB de memoria unificada usando `mlx_lm.server`, sin GPU dedicada ni conexion a la nube.
- Analisis de imagenes en local: descripcion o extraccion de informacion de fotografias y capturas mediante la torre de vision, util para prototipos de vision-lenguaje con privacidad de datos.
- Razonamiento con modo thinking para tareas de matematicas y logica: activar `enable_thinking=True` en problemas que requieren cadena de razonamiento, con la opcion de desactivarlo para respuestas rapidas.
- Generacion de texto conversacional en prototipos: usar la plantilla de chat para construir chatbots de demostracion con contexto multi-turno.
- Evaluacion e investigacion de cuantizacion: comparar esta build LayerFit de 3 bits con las de 4, 6 y 8 bits del mismo autor para estudiar el compromiso entre tamano y calidad en Apple Silicon.
- Desarrollo offline en entornos con recursos limitados: desplegar el modelo con llama.cpp/Ollama no aplica (formato MLX), pero `mlx_lm.server` permite montar un endpoint local compatible con clientes HTTP para pruebas de integracion.
- Experimentacion con decodificacion especulativa: usar la cabeza MTP a traves del runtime sensenova-loop-mlx para medir aceleracion de generacion en hardware Apple.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio: pesos del modelo de lenguaje frente a su build bf16, pasajes reservados en varios idiomas, GSM8K con thinking desactivado, medido en un MacBook Pro M5 Max el 27 de noviembre de 2026):

| Metrica | 3 bits estandar | LayerFit 3 bits |
|---|---|---|
| Acuerdo top-1 con bf16 | 72,5 % | 80,3 % |
| Divergencia KL | 0,5978 | 0,2791 (53 % menor) |
| GSM8K (30 problemas) | 27/30 | 29/30 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base ni de esta build.

## Requisitos de hardware

- Memoria: 5,3 GB en disco; el autor sugiere 8 GB de memoria unificada (ajustado) o 16 GB en Mac.
- Hardware: exclusivamente Apple Silicon (MLX). Probado en un MacBook Pro M5 Max.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX no esta pensado para CUDA.
- Cabe en Mac consumer con 8 GB (ajustado) y con holgura en 16 GB.
- Despliegue: `mlx-lm >= 0.32` con Python 3.11 o superior; `mlx_lm.load` y `mlx_lm.server` para el modelo de texto; runtime sensenova-loop-mlx v0.3.0 para vision y decodificacion MTP. No compatible con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-LayerFit-MLX-3bit (esta build) | ~8,96B | no disponible | MLX, Apple Silicon | Apache-2.0 | 5,3 GB, vision + MTP |
| SenseNova-Loop-9B-LayerFit-MLX-4bit | ~8,96B | no disponible | MLX, Apple Silicon | Apache-2.0 | 6,4 GB, 16 GB de memoria sugerida |
| SenseNova-Loop-9B-MLX-8bit | ~8,96B | no disponible | MLX, Apple Silicon | Apache-2.0 | Mayor tamano, mayor fidelidad |
| sensenova/SenseNova-Loop-9B (base) | ~8,96B | no disponible | safetensors (bf16) | Apache-2.0 | Modelo original sin cuantizar |

No se dispone de datos de rendimiento de modelos de otros fabricantes para una comparativa cruzada fiable; no disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva de 3 bits: aunque LayerFit reduce la perdida, sigue habiendo divergencia respecto a bf16 (80,3 % de acuerdo top-1), con riesgo de degradacion en tareas sensibles.
- La build la publica un tercero (NetProjects), no SenseNova; no hay afiliacion ni garantia del autor original.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a stacks habituales de produccion (vLLM, TGI).
- Vision y decodificacion MTP requieren un runtime externo (sensenova-loop-mlx v0.3.0), lo que anade dependencia y complejidad.
- El limite por defecto de ~1 megapixel por imagen puede ser insuficiente para documentos densos; subirlo dispara el consumo de memoria.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados y longitud de contexto no documentados; verificar antes de usar en produccion multilingue o con contexto largo.
- Uso comercial permitido por Apache-2.0, pero conviene revisar el NOTICE de conversion y las condiciones del modelo base.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build 4 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Build 6 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Runtime sensenova-loop-mlx v0.3.0: https://github.com/internet-projects/sensenova-loop-mlx/releases/tag/v0.3.0
- NetProjects: https://netprojects.com
