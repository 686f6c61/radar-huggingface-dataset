# raihan-js/wardix-injection-filter

## Resumen

wardix-injection-filter es un clasificador binario de texto basado en DeBERTa-v3-base, publicado por el usuario raihan-js, que detecta intentos de inyeccion de prompt en texto no confiable. Devuelve la probabilidad P(injection) para una cadena de entrada, de modo que un agente LLM pueda filtrar o escalar instrucciones maliciosas antes de procesarlas. El modelo deriva de deepset/deberta-v3-base-injection y se redistribuye con exports ONNX (fp32 e int8) para su uso en transformers.js, tanto en Node como en navegador.

La relevancia actual reside en la seguridad de agentes: los sistemas que consumen paginas web, correos, documentos recuperados o subidas de usuarios necesitan una primera barrera rapida y ligera frente a prompt injection. Con 184 millones de parametros, truncado a 512 tokens y licencia MIT en los pesos originales, el modelo esta pensado como prefilter de etapa 1 dentro del framework wardix, no como un oraculo de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-base (transformer encoder, clasificacion de secuencia binaria) |
| Parametros totales | 184.424.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_position_embeddings) |
| Tipos de cuantizacion | fp32 y int8 dinamica (QUInt8) via ONNX |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos upstream); artefactos wardix MITNC-1.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de deepset/deberta-v3-base para clasificacion binaria de secuencias, con dos etiquetas: LEGIT e INJECTION. La salida se obtiene aplicando softmax sobre los dos logits, localizando la columna INJECTION por nombre en id2label y no por indice. La truncacion se fija en 512 tokens segun config.json; el tokenizer_config.json incluye un centinela de 1e+30 que no debe interpretarse como limite real.

El entrenamiento original proviene de deepset sobre el dataset deepset/prompt-injections (CC-BY-4.0). Esta republicacion no reentrena: anade exports ONNX generados a partir de los pesos upstream, junto con los archivos de configuracion y tokenizer. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion binaria de texto: distingue entre contenido legitimo e intento de inyeccion de prompt.
- Salida probabilistica P(injection) mediante softmax sobre dos logits.
- Ejecucion en Node y navegador mediante @huggingface/transformers (transformers.js) con ONNX Runtime.
- Uso en Python mediante la libreria transformers con los pesos safetensors.
- Integracion como prefilter de etapa 1 en el framework wardix (componente ClassifierWall).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es exclusivamente un clasificador.

## Casos de uso

- Filtrado de contenido web antes de un agente: el modelo analiza el texto extraido de paginas y marca como sospechosas las instrucciones embebidas antes de que el LLM las lea, gracias a su inferencia rapida en CPU o navegador.
- Revision de correos entrantes: se ejecuta como prefilter en un pipeline de correo para detectar instrucciones ocultas dirigidas a asistentes que resumen o responden mensajes.
- Proteccion de documentos recuperados en RAG: cada fragmento recuperado se clasifica antes de incluirlo en el contexto del modelo, reduciendo el riesgo de inyeccion indirecta.
- Validacion de subidas de usuarios: en aplicaciones que aceptan texto libre, el clasificador actua como primera barrera y escala los casos dudosos a una segunda etapa.
- Integracion en agentes de navegador: el modelo se ejecuta en el cliente via transformers.js para filtrar contenido antes de enviarlo a un backend.
- Etapa 1 de una arquitectura de defensa en profundidad: combinado con un guard de etapa 2 como llama-guard-3-8b, el clasificador reduce el volumen de texto que llega al modelo mayor.
- Cache y control de costes: al ser un modelo pequeno con salida binaria, permite descartar rapidamente entradas seguras y reservar recursos de modelos mayores para casos inciertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona una evaluacion de sistema de 786 elementos sobre el muro completo de wardix (clasificador de etapa 1 mas guard de etapa 2) con fp32 e int8, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB en fp32 y alrededor de 0,2 GB en int8 para los pesos ONNX.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe en RTX 3060, RTX 4090 y similares, y tambien en CPU.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: @huggingface/transformers 4.3.2 (Node y navegador), ONNX Runtime, transformers en Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponible; al tratarse de un encoder de 184 millones de parametros con truncado a 512 tokens, se espera inferencia de decenas de milisegundos en CPU moderna, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wardix-injection-filter | 184M | 512 tokens | Deteccion de prompt injection | MIT / MITNC-1.0 | Hugging Face, ONNX |
| deepset/deberta-v3-base-injection | 184M | 512 tokens | Deteccion de prompt injection | MIT | Hugging Face, PyTorch |
| Llama Guard 3 8B | 8B | no disponible | Moderacion de contenido | Llama 3 | Hugging Face, API |

El modelo upstream de deepset es la referencia directa: mismos pesos, pero sin exports ONNX ni evaluacion de sistema. Llama Guard 3 8B opera como guard de etapa 2 en el diseno de wardix y cubre un espectro de moderacion mas amplio a costa de un tamano muy superior.

## Limitaciones y advertencias

- No es un oraculo de seguridad: la model card lo describe explicitamente como prefilter de etapa 1.
- Las probabilidades de DeBERTa suelen ser extremas, por lo que la banda de incertidumbre (0,25 a 0,75) actua principalmente como red de seguridad ante datos fuera de distribucion.
- Los umbrales por defecto son una calibracion inicial y estan pendientes de ajuste sobre fuentes retenidas.
- Riesgo de alucinacion no aplica como tal, pero si de falsos positivos y falsos negativos en la clasificacion.
- La truncacion a 512 tokens implica que contenido malicioso mas alla de ese limite no se analiza.
- Los artefactos ONNX y la evaluacion de wardix tienen licencia MITNC-1.0 (MIT con restriccion adicional sobre Claude), distinta de la licencia MIT de los pesos upstream; conviene revisar el LICENSE del repositorio wardix antes de uso comercial.
- No se especifican idiomas soportados; el rendimiento fuera del ingles no esta documentado.
- El modelo tiene 40 descargas y 0 likes, por lo que su validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/raihan-js/wardix-injection-filter
- Modelo base: https://huggingface.co/deepset/deberta-v3-base-injection
- Modelo base original: https://huggingface.co/deepset/deberta-v3-base
- Framework wardix: https://github.com/raihan-js/wardix
