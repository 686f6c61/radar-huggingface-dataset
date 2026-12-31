# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16-L

## Resumen

Muse Glimmer 1.5 30B DoomQuant INT4-W4A16-L es una cuantizacion de 4 bits del modelo multimodal Muse Glimmer 1.5 30B, desarrollado originalmente por meta-models y cuantizado por nexus-syntegra mediante su metodo DoomQuant. El modelo resuelve el problema del despliegue de un modelo de 29.776.626.688 parametros (59,55 GB en precision original) en hardware de consumo, reduciendo el peso a 21,44 GB con una tasa de coincidencia del 95,2 % en la prediccion del siguiente token respecto al modelo original.

La variante W4A16-L emplea pesos INT4 con activaciones en 16 bits (5,05 bits por parametro de media) y esta empaquetada con `compressed-tensors` para su carga directa en vLLM. Mantiene el contexto completo de 1.048.576 tokens, la capacidad multimodal de lectura de imagenes, el soporte de tool calling y el modo de razonamiento previo a la respuesta (etiquetas think). Su relevancia radica en que las cuatro cuantizaciones 4-bit habituales probadas por el autor divergen mas del original a igualdad de tamano, segun sus mediciones en 266.799 tokens de evaluacion no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia `muse_glimmer`, multimodal image-text-to-text) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | INT4 W4A16 (4-bit pesos, 16-bit activaciones); 5,05 bits por parametro de media; repo hermano NVFP4 disponible |
| Idiomas soportados | ingles (probado en ingles; el autor original no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (carga nativa en vLLM) |

Datos adicionales: tamano del repositorio 35,0 GB; descarga efectiva del checkpoint 21,44 GB; modelo base `meta-models/Muse-Glimmer-1.5-30B`; version de vLLM probada: 0.36.0rc1.dev475+g83481a0be.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (transformer denso, MoE o hibrido), ni el volumen o composicion de los datos de entrenamiento, ni si se aplicaron etapas de RLHF o DPO. Lo que si se documenta es la modalidad: un modelo multimodal de tipo image-text-to-text con capacidad de razonamiento, llamada a herramientas (tool calling y function calling) y etiquetas think para generar un razonamiento interno antes de la respuesta final.

La innovacion destacable es el proceso de cuantizacion DoomQuant: cada variante se calibra especificamente para el modelo y para el motor de inferencia que lo ejecuta, priorizando la fidelidad al modelo original frente a la reduccion de tamano. La variante W4A16-L fue validada en 266.799 tokens de texto no visto durante la cuantizacion, midiendo la coincidencia del siguiente token (95,2 %) y una metrica propia de divergencia ("drift") de 24,7 frente a 0 del original. El modulo de vision se incluye sin modificar respecto al modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Modo de razonamiento previo a la respuesta mediante etiquetas think.
- Tool calling y function calling para integracion con APIs y agentes.
- Razonamiento multi-paso orientado a flujos de agente.
- Comprension de imagenes (pipeline image-text-to-text): el modulo de vision se conserva sin cambios.
- Contexto de 1.048.576 tokens, apto para documentos de muy larga extension.
- Capacidades multilingues: no disponibles; solo se ha probado en ingles.
- Generacion de codigo y matematicas: no documentadas de forma especifica en la informacion disponible.

## Casos de uso

- Atencion al cliente multi-turno: el modelo sostiene conversaciones largas con hasta 1.048.576 tokens de contexto, lo que permite mantener el historial completo de una sesion o de un cliente sin truncar informacion.
- Analisis de documentos extensos: contratos, informes o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada, evitando estrategias de chunking y recuperacion.
- Asistente con acceso a herramientas: gracias a tool calling y function calling, puede orquestar consultas a bases de datos, APIs internas o servicios de busqueda dentro de un bucle de agente.
- Agentes de razonamiento multi-paso: el modo think permite generar cadenas de razonamiento antes de actuar, adecuado para tareas de planificacion o resolucion de incidencias en varias fases.
- Procesamiento de imagenes con texto asociado: extraccion de informacion de capturas, formularios o diagramas combinada con preguntas en lenguaje natural, al conservar el modulo de vision intacto.
- Despliegue en servidor propio con vLLM: el formato `compressed-tensors` carga sin conversion y el autoring documenta 88 tokens/s en una sola conversacion y 3.041 tokens/s agregados con 128 conversaciones concurrentes en una RTX 5090, cifras utiles para dimensionar capacidad de servicio.
- Evaluacion y prototipado en estacion de trabajo: con 21,44 GB de checkpoint cabe en GPUs de consumo de gama alta, lo que permite iterar sobre prompts y flujos de agente sin recurrir a infraestructura de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor proporciona metricas propias de fidelidad y velocidad, todas medidas en una NVIDIA GeForce RTX 5090:

| Metrica | W4A16-L | W4A16 | NVFP4 | Original |
|---|---:|---:|---:|---:|
| Descarga | 21,44 GB | 20,20 GB | 21,44 GB | 59,55 GB |
| Coincidencia siguiente token (de 100) | 95,2 | 93,9 | 93,1 | 100 |
| Drift (menor es mejor) | 24,7 | 39,7 | 51,0 | 0 |
| Escritura, 1 chat (tokens/s) | 88 | 94 | 64 | no medido |
| Escritura, 128 chats (tokens/s totales) | 3.041 | no disponible | no disponible | no medido |
| Lectura (tokens/s) | 4.471 | 4.481 | 9.510 | no medido |
| Bits por parametro (media) | 5,05 | no disponible | no disponible | 16 |

El autor indica que la velocidad de escritura es el 99,4 % de la de otros ficheros de igual tamano (mediana de 2 pares en la misma RTX 5090). Estas cifras no son comparables con benchmarks academicos de calidad.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 21,44 GB; con overhead de vLLM (cache KV para contexto largo, buffers de activacion) se necesita margen adicional. No se proporciona una cifra de VRAM total recomendada.
- GPU recomendadas: el autor indica compatibilidad con NVIDIA RTX serie 30 y posteriores. Las mediciones se realizaron en una RTX 5090.
- GPU de consumo: si cabe en GPUs de consumo de gama alta con al menos ~24 GB de VRAM (serie RTX 3090/4090/5090), segun el tamano del checkpoint y la recomendacion del autor.
- Opciones de despliegue: vLLM es el motor soportado y probado. La model card no menciona llama.cpp, Ollama ni TGI.
- Requisito de version: vLLM 0.36.0 no soporta completamente el modelo; se requiere una version posterior (probada con 0.36.0rc1.dev475+g83481a0be) y el flag `--kernel-config '{"linear_backend_per_quant": {"mixed_precision": "humming"}}'`.
- Rendimiento estimado (RTX 5090): 88 tokens/s en una conversacion, 3.041 tokens/s agregados con 128 concurrentes, 4.471 tokens/s de lectura.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano descarga | Licencia | Fidelidad / notas |
|---|---:|---:|---:|---|---|
| Muse Glimmer 1.5 30B DoomQuant INT4-W4A16-L | 29,78 B | 1.048.576 | 21,44 GB | Apache 2.0 | 95,2 % coincidencia, drift 24,7 |
| Muse Glimmer 1.5 30B DoomQuant INT4-W4A16 | 29,78 B | 1.048.576 | 20,20 GB | Apache 2.0 | 93,9 % coincidencia, drift 39,7 |
| Muse Glimmer 1.5 30B DoomQuant NVFP4 | 29,78 B | 1.048.576 | 21,44 GB | Apache 2.0 | 93,1 % coincidencia, drift 51,0; lectura 9.510 tokens/s |
| Muse Glimmer 1.5 30B (original) | 29,78 B | 1.048.576 | 59,55 GB | Apache 2.0 | Referencia, drift 0 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada. El autor menciona haber comparado con cuatro cuantizaciones 4-bit estandar, pero no identifica cuales ni aporta sus cifras.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; el modelo solo se ha probado en ingles, por lo que su comportamiento en otros idiomas es desconocido.
- Alucinacion: el modelo original y la cuantizacion pueden generar contenido incorrecto; la cuantizacion introduce ademas una divergencia medible del 4,8 % en la eleccion del siguiente token respecto al original.
- Contexto e idioma: aunque la ventana es de 1.048.576 tokens, no hay datos sobre degradacion de calidad en contextos muy largos ni sobre rendimiento fuera del ingles.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de desplegar en produccion.
- Compatibilidad de software: requiere una version de vLLM posterior a 0.36.0 instalada desde un indice de wheels concreto y un flag de configuracion de kernel; versiones antiguas pueden no cargar el modelo.
- Adopcion: el repositorio registra 0 descargas y 2 likes en el momento de la consulta, sin historial de uso en produccion.
- Recuento de parametros: la ficha de Hugging Face advierte de que el recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.
- El modulo de vision se conserva sin modificar, pero el autor no detalla pruebas especificas de calidad en tareas visuales tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16-L
- Variante W4A16: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-INT4-W4A16
- Variante NVFP4: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Indice de wheels de vLLM usado en las instrucciones: https://wheels.vllm.ai/83481a0be75d53661dd3400079590c0e904c41dc
