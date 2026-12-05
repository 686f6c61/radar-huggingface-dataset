# OliviaRossi/Qwopus3.8-27B-SuperAdapter

## Resumen

Qwopus3.8-27B-SuperAdapter es un checkpoint fusionado (merged checkpoint) publicado por el usuario OliviaRossi en Hugging Face. Se construye aplicando el adaptador LoRA `harness-hub/Qwen3.8-27B-super-adapter` con una fuerza de 1.0 sobre el modelo base `Qwen/Qwen3.8-27B`, e incorporando una plantilla de chat propia del mismo autor (`OliviaRossi/Improved-Chat-Template-for-Qwen-3.x`). No es por tanto un modelo entrenado desde cero, sino una recomposición de pesos que combina un modelo base de la familia Qwen 3.8 con un adaptador orientado a tareas de codigo agentico.

El modelo tiene 27.781.427.952 parametros (unos 27,8 mil millones) en formato safetensors, con un repositorio de 55,6 GB en precision completa. La etiqueta de pipeline es `image-text-to-text`, lo que sugiere capacidades multimodales de entrada imagen y texto, aunque la model card no detalla la arquitectura del codificador visual ni los datos de entrenamiento multimodal. La licencia declarada es Apache 2.0.

Su relevancia es limitada y muy especifica: se trata de una publicacion de nicho con 155 descargas y 2 likes en el momento de la consulta, sin resultados de benchmarks publicados ni documentacion tecnica sobre el proceso de entrenamiento del adaptador. Resulta util como ejemplo de flujo de fusion LoRA sobre modelos Qwen y como punto de partida para quien quiera reproducir la receta, pero no como modelo de referencia para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8; detalles internos no disponibles) |
| Parametros totales | 27.781.427.952 (27,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponibles en repos de terceros (mradermacher); cuantizaciones concretas no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repos derivados) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.8-27B`, un transformer denso de aproximadamente 27,8 mil millones de parametros. Sobre el se aplica el adaptador LoRA `harness-hub/Qwen3.8-27B-super-adapter` con rango 96, alpha 192,0 y 256 matrices objetivo fusionadas en float32 con fuerza 1.0. La fusion en float32 busca preservar la precision numerica durante la combinacion de pesos, un detalle relevante cuando el adaptador tiene rango alto y afecta a muchas capas.

No se dispone de informacion sobre el numero de tokens de entrenamiento del adaptador, la composicion del dataset, ni si hubo etapas de RLHF o DPO. La etiqueta `agentic-coding` sugiere que el adaptador se entreno para tareas de codigo con uso de herramientas y razonamiento multi-paso, pero no hay datos cuantitativos que lo respalden. La politica MTP indicada es `keep_base`, es decir, se conservan las cabezas de prediccion multi-token del modelo base. La plantilla de chat se sincroniza tanto en `chat_template.jinja` como en `tokenizer_config.json`.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen 3.8.
- Procesamiento de entrada imagen y texto (pipeline `image-text-to-text`), aunque no se detalla el alcance de la comprension visual.
- Codigo agentico: la etiqueta `agentic-coding` indica orientacion a tareas de programacion con agentes, sin benchmarks que lo confirmen.
- Soporte de tool calling y function calling: no confirmado explicitamente en la model card.
- Razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.
- Plantilla de chat mejorada para la familia Qwen 3.x, que puede afectar al formato de las respuestas y al manejo de roles.

## Casos de uso

- Experimentacion con fusiones LoRA: el checkpoint sirve para estudiar como afecta la fusion en float32 de un adaptador de rango 96 al comportamiento del modelo base, comparando salidas antes y despues de la fusion.
- Evaluacion de plantillas de chat: permite probar la plantilla `Improved-Chat-Template-for-Qwen-3.x` frente a la plantilla original de Qwen 3.8 en tareas conversacionales y de codigo.
- Prototipado de asistentes de codigo: la orientacion `agentic-coding` lo hace candidato para pruebas internas de generacion de codigo y edicion de ficheros, siempre con evaluacion propia.
- Pruebas de pipelines multimodales: al declararse `image-text-to-text`, puede usarse para validar infraestructura de inferencia imagen-texto, aunque la calidad visual no esta documentada.
- Despliegue en local con GGUF: los repos derivados de mradermacher permiten ejecutar versiones cuantizadas en hardware de consumo para pruebas de latencia y calidad.
- Base para fine-tuning posterior: al estar en Apache 2.0 y en safetensors, puede servir como punto de partida para adaptaciones especificas con licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en precision completa (BF16/FP16): aproximadamente 55,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere 64-80 GB.
- VRAM estimada con cuantizacion GGUF de 4 bits: en torno a 15-17 GB, segun la variante concreta del repo de mradermacher.
- GPU recomendadas para precision completa: A100 80 GB, H100 80 GB, o multi-GPU con dos RTX 4090 de 24 GB mediante tensor parallelism.
- GPU de consumo: una RTX 4090 (24 GB) puede ejecutar variantes cuantizadas a 4 bits; una RTX 3090 (24 GB) tambien es viable con cuantizaciones agresivas.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en precision completa o FP8, sujeto a que la arquitectura Qwen 3.8 este soportada por la version correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwopus3.8-27B-SuperAdapter | 27,8 B | no disponible | Apache 2.0 | Hugging Face, 155 descargas | Fusion LoRA sin benchmarks |
| Qwen/Qwen3.8-27B (base) | ~27,8 B | no disponible | Apache 2.0 | Hugging Face oficial | Modelo de referencia sin adaptador |
| harness-hub/Qwen3.8-27B-super-adapter | adaptador LoRA | no disponible | no disponible | Hugging Face | Adaptador original, requiere fusion o carga PEFT |
| Alternativas de ~27-32 B densos | 27-32 B | variable | variable | variable | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- No hay benchmarks publicados: cualquier afirmacion sobre calidad, razonamiento o codigo es una extrapolacion del modelo base y del nombre del adaptador.
- La model card no documenta sesgos, datos de entrenamiento ni procesos de alineacion; el riesgo de alucinacion es el heredado del modelo base y no ha sido medido.
- El pipeline declarado es `image-text-to-text`, pero no se especifica el codificador visual ni el rendimiento en tareas de imagen; conviene verificar la multimodalidad antes de confiar en ella.
- La longitud de contexto no esta indicada; no debe asumirse la del modelo base sin comprobacion.
- Los idiomas soportados no estan declarados; el comportamiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- Es una publicacion de nicho con muy poca traccion (155 descargas, 2 likes) y sin mantenimiento documentado; el riesgo de abandono o de errores en la fusion no es despreciable.
- La plantilla de chat personalizada puede introducir diferencias de formato frente a la oficial de Qwen, lo que afecta a la integracion con frameworks que asumen la plantilla estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OliviaRossi/Qwopus3.8-27B-SuperAdapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador LoRA original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- Plantilla de chat del autor: https://huggingface.co/OliviaRossi/Improved-Chat-Template-for-Qwen-3.x
- GGUF (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-27B-SuperAdapter-GGUF
- GGUF i1 (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-27B-SuperAdapter-i1-GGUF
