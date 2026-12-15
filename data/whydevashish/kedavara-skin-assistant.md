# whydevashish/kedavara-skin-assistant

## Resumen

Kedavara skin assistant es un modelo de lenguaje de 0,8 mil millones de parametros obtenido mediante un ajuste fino con LoRA (fusionado posteriormente) sobre Qwen/Qwen3.5-0.8B, orientado a la llamada de herramientas (tool calling) dentro de la aplicacion de cuidado de la piel Kedavara. Lo desarrolla el usuario whydevashish y se distribuye en Hugging Face bajo licencia Apache 2.0, con un unico archivo de pesos en formato LiteRT-LM (`skin-assistant-qwen-1k.litertlm`) de 0,80 GB con pesos de 8 bits y una longitud de cache de 4.096 tokens.

El objetivo del modelo es ejecutarse en el propio dispositivo movil (on-device) y decidir que herramientas de la app invocar a partir de una conversacion del usuario. Segun la model card, sobre un conjunto de evaluacion reservado de 310 conversaciones con 10 herramientas disponibles, acerto 171 de las 192 llamadas a herramienta deseadas (aproximadamente un 89 %). Es un modelo solo de texto, pensado para funcionar con el modo de razonamiento (thinking) desactivado, ya que asi fue entrenado.

Su relevancia actual radica en el nicho: asistentes de dominio muy acotado, desplegados sin conexion en telefonos, con un tamano inferior a 1 GB y una tasa de acierto en tool calling medida de forma explicita. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la documentacion publicada es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B, ajustado con LoRA y fusionado); detalles internos no disponibles |
| Parametros totales | 0,8 mil millones (segun el modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud de cache declarada para el archivo LiteRT-LM) |
| Tipos de cuantizacion | 8 bits (pesos de 8 bits en el archivo LiteRT-LM); no se documentan otras |
| Idiomas soportados | No disponible (la model card no los declara; hereda presumiblemente los del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8 mil millones de parametros, y se ajusta mediante LoRA, cuyos adaptadores se fusionan en los pesos base. El resultado se convierte despues a un archivo LiteRT-LM con pesos cuantizados a 8 bits y una longitud de cache fijada en 4.096 tokens, pensado para inferencia en dispositivo movil.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF o DPO. La unica innovacion tecnica destacable es el propio pipeline de despliegue: conversion a LiteRT-LM con cuantizacion de 8 bits para reducir el peso a 0,80 GB y ejecucion local en telefono. El modelo fue entrenado con el modo de razonamiento desactivado, por lo que la model card recomienda ejecutarlo asi; si la implementacion usa etiquetas think, estas no forman parte del regimen de entrenamiento.

## Capacidades

- Generacion de texto en espanol e ingles presumiblemente, aunque los idiomas no estan declarados de forma explicita.
- Llamada a herramientas (tool calling): es la capacidad principal para la que fue ajustado, con 10 herramientas definidas en el escenario de evaluacion.
- Seleccion de herramienta y argumentos en conversaciones de dominio de cuidado de la piel.
- Razonamiento multi-turno limitado a la ventana de 4.096 tokens.
- Modo de razonamiento (thinking) desactivado por diseno; no se recomienda activarlo.
- Sin capacidades de vision, audio ni generacion de imagenes: es un modelo solo de texto.
- No se documenta soporte de agentes autonomos de multiples pasos ni de function calling generico fuera del conjunto de herramientas de la app.

## Casos de uso

- Asistente de cuidado de la piel en aplicacion movil: el modelo recibe la consulta del usuario y decide que herramienta de la app invocar (por ejemplo, registrar una rutina, consultar un producto o pedir una recomendacion), ejecutandose en el propio telefono sin conexion gracias al archivo LiteRT-LM de 0,80 GB.
- Clasificacion de intencion y enrutado de herramientas: dado un mensaje del usuario, el modelo selecciona la herramienta adecuada entre un conjunto acotado de 10, con una tasa de acierto del 89 % medida en 310 conversaciones reservadas.
- Extraccion de parametros para formularios: el modelo puede rellenar los argumentos de la herramienta (tipo de piel, producto, frecuencia de uso) a partir del texto libre del usuario en conversaciones de varias vueltas.
- Asistente sin conexion en entornos con conectividad limitada: al ejecutarse en dispositivo con LiteRT-LM, es adecuado para usuarios que no quieren enviar datos de salud cutanea a la nube.
- Prototipado de asistentes de dominio acotado: sirve como plantilla para ajustar un modelo de 0,8B a un conjunto pequeno de herramientas y desplegarlo en movil con un presupuesto de memoria inferior a 1 GB.
- Filtro previo a consulta humana: el modelo puede resolver consultas rutinarias de la app y derivar al usuario a un profesional cuando la peticion queda fuera de las herramientas disponibles, siempre con el aviso de que no es un diagnostico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el reportado en la model card:

| Metrica | Resultado | Conjunto |
|---|---|---|
| Acierto en llamadas a herramienta | 171 de 192 llamadas deseadas (89,1 %) | 310 conversaciones reservadas, 10 herramientas |

No se detallan la metrica exacta (exact match de herramienta y argumentos, o solo de herramienta), ni la comparacion con el modelo base sin ajustar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo LiteRT-LM pesa 0,80 GB con pesos de 8 bits; se necesita ademas memoria para la cache de 4.096 tokens y el runtime, por lo que el consumo total en dispositivo deberia situarse en torno a 1-1,5 GB, aunque no se publica una cifra oficial.
- GPU recomendadas: no disponible; el formato LiteRT-LM esta orientado a aceleradores moviles (CPU, GPU o NPU del telefono) y no a GPU de servidor.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 2 GB de VRAM si se convierte a un formato de escritorio, aunque no se documenta ese camino.
- Opciones de despliegue: LiteRT-LM (formato nativo del archivo); no se publican pesos en safetensors ni GGUF, por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables sin una conversion previa no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kedavara skin assistant | 0,8B | 4.096 tokens | Tool calling de dominio, on-device (LiteRT-LM) | Apache 2.0 | Hugging Face, formato `.litertlm` |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | No disponible | Modelo generalista de texto | No disponible | Hugging Face |
| Alternativas de 0,8B-1B para tool calling en movil | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. Frente a su modelo base, la diferencia es el ajuste especifico a las herramientas de Kedavara y la conversion a LiteRT-LM con cuantizacion de 8 bits; no hay datos publicados que cuantifiquen la mejora respecto al base en tool calling.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste de dominio muy acotado, puede fallar ante consultas fuera de las 10 herramientas previstas.
- Riesgo de alucinacion: la model card advierte explicitamente de que las respuestas son una guia y no un diagnostico, y que no han sido revisadas por un dermatologo. En un dominio de salud esto exige avisos claros en la interfaz.
- Limitaciones de contexto e idioma: ventana de 4.096 tokens, insuficiente para historiales largos; los idiomas soportados no estan declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B, no incluida en la informacion disponible.
- Modo de razonamiento: fue entrenado con thinking desactivado; activarlo puede degradar el comportamiento.
- Caveats de produccion: el modelo tiene 0 descargas y 0 likes, la documentacion es minima, no se publican pesos en formatos estandar (safetensors, GGUF) y la evaluacion se limita a 310 conversaciones. No se recomienda su uso en produccion sin una validacion propia y sin revision clinica del contenido.
- Formato propietario de despliegue: LiteRT-LM limita la portabilidad a ecosistemas Android/on-device.

## Enlaces

- Hugging Face: https://huggingface.co/whydevashish/kedavara-skin-assistant
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se encontraron papers, blogs, repositorios ni demos adicionales en la informacion disponible.
