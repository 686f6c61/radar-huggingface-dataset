# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit

## Resumen

Nemotron Labs Cascade 3 30B A3B (LayerFit TCQ MLX 1.75-bit) es una cuantizacion de 1,75 bits por peso del modelo mixto de expertos (MoE) Cascade 3 de NVIDIA, empaquetada en formato MLX para Apple Silicon. El trabajo lo publica netprojects (Paris Michalas), no NVIDIA, y redistribuye los pesos cuantizados bajo la misma licencia OpenMDW 1.1. El objetivo es ejecutar un modelo de 30.000 millones de parametros con unos 3.000 millones activos por token en Macs con 16 GB de memoria unificada y prompts cortos.

La innovacion central es LayerFit TCQ: cuantizacion con codigo de trellis (trellis-coded quantization) aplicada por experto, junto con un decodificador propio (`cascade_trellis.py`) que desempaqueta los expertos que necesita cada prompt en la GPU, dentro de la propia multiplicacion matricial. Capas de atencion, Mamba y expertos compartidos, asi como embeddings y capa de salida, van a 8 bits; los routers y las normalizaciones permanecen en BF16.

El resultado pesa 9.1 GB en disco (frente a los 11.5 GB de la build de 2 bits) y conserva el 91.8 % de coincidencia en el siguiente token sobre respuestas del propio modelo respecto a los pesos BF16 de NVIDIA, con una perdida KL de 0.073. Su interes practico ahora es que permite correr 1M de contexto con tool calling en hardware de consumo Apple sin depender de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H: MoE hibrido con 23 capas de expertos (128 expertos cada una), capas de atencion, Mamba y expertos compartidos |
| Parametros totales | 30B (etiqueta del modelo; recuento no verificado) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 1.75-bit LayerFit TCQ para expertos; 8-bit para atencion, Mamba, expertos compartidos, embeddings y capa de salida; BF16 para routers y normas |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | safetensors en formato MLX, con codigo personalizado (`cascade_trellis.py`) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, un MoE de 30.000 millones de parametros con 3.000 millones activos por token, disenado para codificacion agente, uso de herramientas y razonamiento. La arquitectura Nemotron H combina capas de atencion clasica con capas Mamba selectivas y 23 capas de expertos con 128 expertos por capa; esto da un perfil de memoria KV reducido y un contexto de 1M tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos figuran como no disponibles.

La cuantizacion de netprojects parte de la revision `69f8b672` de NVIDIA. LayerFit TCQ codifica los pesos de cada experto conjuntamente a lo largo de una trellis, a 1.75 bits por peso, calibrando sobre el texto que efectivamente se enruta a ese experto. El decodificador implementado en MLX detecta y desempaqueta los expertos utilizados por el prompt justo antes de la multiplicacion, usando las unidades matriciales de la GPU en Macs con chip M5 y una ruta alternativa en generaciones anteriores. El formato trellis y la herramienta de redondeo provienen de Sushi (licencia MIT); el decodificador MLX y el texto de calibracion son de netprojects (con el conjunto de calibracion de oMLX, Apache-2.0). El detalle de la receta esta en `layerfit-recipe.json` dentro del repositorio.

## Capacidades

- Generacion de texto conversacional con pipeline `text-generation`.
- Modo de razonamiento (thinking) activado por defecto: la respuesta emite un bloque de razonamiento delimitado por etiquetas think antes de la respuesta final; se puede desactivar con `enable_thinking=False` en `apply_chat_template`.
- Tool calling y function calling, con servidor compatible con OpenAI (`mlx_lm.server`).
- Razonamiento en varios pasos y flujos agenticos, segun la orientacion declarada por NVIDIA para el modelo base.
- Codificacion y matematicas: la build acierta 47/50 en GSM8K y 186/200 en el conjunto ampliado de 200 preguntas segun los datos del autor.
- Contexto extenso: hasta 1M tokens, util para documentos tecnicos y lecturas largas.
- Cuantizacion adaptada a Apple Silicon: ejecutable en `mlx-lm` y en oMLX (activando Trust Remote Code).
- Capacidades multilingues: no detalladas en la informacion disponible.

## Casos de uso

- Asistente de codigo local en MacBook: con `mlx_lm.chat` o el servidor OpenAI, el modelo completa codigo y resuelve tareas agenticas en local sin GPU dedicada; su velocidad medida (~140 tok/s de escritura en M5 Max) permite usar el asistente de forma interactiva.
- Agente de herramientas en pipelines internos: el soporte de function calling y el servidor compatible con OpenAI permiten integrarlo detras de frameworks tipo LangChain o Claude Code en un entorno local para ejecutar acciones acotadas.
- Analisis de documentacion tecnica extensa: con 1M de contexto, se pueden pasar manuales o repositorios completos; la build mantiene 82.4 % de coincidencia de siguiente token sobre documentos frente a los pesos BF16, suficiente para tareas de resumen y Q&A.
- Automatizacion de atencion al cliente multirronda: 30B con 3B activos mantienen latencia baja y el contexto largo soporta historicos extensos sin truncar en la mayoria de escenarios.
- Prototipado de investigacion con Apple Silicon: la calibracion por experto permite experimentar con cuantizacion de MoE y comparar builds (1.75, 2, 2.5 bits) en el mismo equipo sin infraestructura adicional.
- Generacion de informes con razonamiento trazable: el modo thinking por defecto emite la cadena de razonamiento, util para auditoria cuando se desactiva explicitamente en respuestas finales.
- Despliegue en portatil con 16 GB de RAM unificada: promotores con memoria justa pueden ejecutar el modelo con prompts cortos (peak memory 9.5 GB), lo que habilita escenarios de demo y formacion.

## Benchmarks y rendimiento

Resultados publicados por netprojects para la familia de builds LayerFit MLX, comparados con los pesos BF16 de NVIDIA en MLX. Las metricas "mismo siguiente token" y "KL" se calculan sobre texto no visto durante la cuantizacion; las cifras de GSM8K son aciertos sobre 50 preguntas, salvo la mencion ampliada a 200.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K |
|---|---|---|---|---|---|---|
| 2.5-bit LayerFit | 13.4 GB | 93.7 % | 85.8 % | 0.046 | 0.142 | 47/50 |
| 2.5-bit LayerFit TCQ | 11.4 GB | 94.1 % | 86.8 % | 0.036 | 0.114 | 47/50 |
| 2-bit LayerFit | 11.5 GB | 91.2 % | 81.9 % | 0.090 | 0.221 | 47/50 |
| 1.75-bit LayerFit TCQ (esta build) | 9.1 GB | 91.8 % | 82.4 % | 0.073 | 0.208 | 47/50; 186/200 en el conjunto ampliado |

En GSM8K a 200 preguntas, el autor informa de 186 aciertos para esta build. No se han publicado comparaciones en MMLU, HumanEval u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima recomendada: 16 GB para Macs Apple Silicon con prompts cortos y la build 1.75-bit.
- Memoria pico medida (M5 Max): 9.5 GB con prompt corto, 11.1 GB con 512 tokens y 12.6 GB con 4.096 tokens; en chips anteriores a M5 sube hasta ~14 GB con prompts largos.
- GPU recomendadas: chip de Apple Silicon con al menos 16 GB de memoria unificada. En M5 Max las unidades matriciales aceleran el desempeno; en M1-M4 se usa una ruta alternativa.
- No cabe en GPUs dedicadas de consumo via CUDA por el momento: el formato es MLX y el decodificador es codigo personalizado MLX; para NVIDIA o AMD habria que usar los pesos base o cuantizaciones GGUF equivalentes, no disponibles en esta ficha.
- Opciones de despliegue: `mlx-lm` (chat, Python y servidor OpenAI-compatible) y oMLX. Todas requieren `--trust-remote-code`.
- Rendimiento medido en MacBook Pro M5 Max (128 GB): ~140 tokens/s de generacion y ~3.500 tokens/s de lectura de un prompt de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Comentario |
|---|---|---|---|---|---|
| netprojects Cascade 3 LayerFit TCQ 1.75-bit (esta build) | 30B / ~3B | 1M | OpenMDW 1.1 | MLX safetensors | La mas pequena de la familia; 91.8 % de coincidencia con BF16 |
| netprojects Cascade 3 LayerFit TCQ 2.5-bit | 30B / ~3B | 1M | OpenMDW 1.1 | MLX safetensors | 11.4 GB, 94.1 % de coincidencia; recomendada si hay 18 GB o mas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B | 30B / ~3B | 1M | OpenMDW 1.1 | safetensors BF16 | Modelo base; mayor fidelidad y mucho mayor peso en disco |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se informa de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion agresiva (1.75 bits por peso en expertos): la coincidencia con BF16 baja al 91.8 % en respuestas propias y 82.4 % en documentos, con KL 0.208 en documentos; puede degradar tareas muy sensibles a exactitud, como codigo complejo o razonamiento largo.
- Requiere `--trust-remote-code` para cargar un decodificador personalizado (`cascade_trellis.py`); si el auditor de seguridad de la organizacion no permite codigo remoto, esta ruta no es viable.
- Pensamiento activado por defecto: las respuestas empiezan con un bloque de razonamiento; si no se desactiva `enable_thinking`, puede consumir presupuesto de tokens y latencia innecesariamente.
- Recomendaciones de muestreo obligatorias para resultados tipicos: temperature 1.0 y top_p 0.95.
- Contexto nominal de 1M, pero los datos de memoria indican que en GPUs pequeñas solo es viable con prompts cortos en la practica: la propia build 1.75-bit se recomienda para 16 GB con prompts cortos.
- Modelo no afiliado a NVIDIA ni a Sushi: el soporte y la trazabilidad corren a cargo de netprojects.
- Idiomas soportados no documentados; el tokenizer se actualizo el 24 de diciembre de 2026 para alinearse con la correccion de NVIDIA (los prompts ya no reciben `~~` automatico al inicio), lo que cambia el comportamiento si se tiene un historial reciente.
- Riesgo de sesgo y alucinacion queda cubierto por las notas de bias, privacidad y seguridad de NVIDIA incluidas en el repositorio; la licencia OpenMDW 1.1 impone terminos adicionales que conviene revisar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Revision del modelo base usada: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commit/69f8b672
- Correccion de tokenizer de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B/commit/39e6b2a13da5389420ba7d3f1c2eb7200c2f1a1f
- Build 2.5-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Sushi (formato trellis): https://github.com/beamivalice/sushi
- oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Web de NetProjects: https://netprojects.com
