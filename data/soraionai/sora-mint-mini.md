# SoraionAI/Sora-Mint-Mini

## Resumen

Sora-Mint-Mini es un modelo de lenguaje conversacional especializado en finanzas personales, desarrollado por SoraionAI. Se distribuye como fine-tuning de la familia Qwen3 (licencia Apache 2.0) y esta orientado a responder preguntas cotidianas sobre ahorro, SIP (Systematic Investment Plan), fondos de inversion mutuos, inflacion y presupuestacion en ingles e hinglish (mezcla de hindi e ingles).

El modelo cuenta con 4.022.468.096 parametros totales, lo que lo situa en la categoria de modelos de aproximadamente 4.000 millones de parametros. Se publica unicamente en formato GGUF, pensado para ejecucion local con llama.cpp, Ollama o LM Studio sin limites de API. El repositorio ocupa 2,5 GB.

Su relevancia radica en cubrir un nicho concreto: asistencia financiera sencilla y conversacional para usuarios de habla inglesa e hindi, con un enfoque de lenguaje claro y sin jerga tecnica, orientado al mercado indio. El ajuste se realizo con 850 ejemplos de identidad y 2000 ejemplos financieros, segun indica la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, derivada de Qwen3 (no se especifica variante concreta) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; niveles concretos no indicados) |
| Idiomas soportados | ingles (en), hindi (hi), con soporte de hinglish segun la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Sora-Mint-Mini es un fine-tuning de Qwen3 (Apache 2.0), segun declara el autor. La arquitectura subyacente corresponde por tanto a la de la familia Qwen3, aunque la model card no detalla la variante exacta ni si se trata de un modelo denso o MoE. Con 4.022.468.096 parametros de pesos completos, el tamano encaja con un modelo denso de aproximadamente 4.000 millones de parametros.

El entrenamiento consistio en un ajuste fino con 850 ejemplos de identidad y 2000 ejemplos financieros, segun la informacion proporcionada. No se indica el numero total de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de RLHF o DPO. Las etiquetas del repositorio incluyen `unsloth`, lo que sugiere que el ajuste pudo realizarse con esa libreria, si bien la model card no lo confirma de forma explicita. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles e hindi, con soporte declarado de hinglish.
- Asistencia en temas de finanzas personales: ahorro, SIP, fondos de inversion mutuos, inflacion y presupuestacion.
- Explicaciones en lenguaje sencillo y sin jerga tecnica, segun el objetivo declarado del autor.
- Respuesta a preguntas cotidianas de dinero en un registro coloquial.
- Compatibilidad con endpoints y con el ecosistema llama.cpp (etiqueta `endpoints_compatible`).
- No se documenta soporte de vision, audio, tool calling, function calling ni modo de razonamiento (thinking mode).

## Casos de uso

- Asistente financiero personal en ingles e hinglish: respuestas conversacionales sobre ahorro, SIP y presupuestacion con lenguaje sencillo, adecuado para usuarios sin formacion financiera.
- Educacion financiera basica: explicacion de conceptos como inflacion y fondos mutuos a traves de un chat local sin costes de API.
- Integracion en aplicaciones de finanzas personales: el formato GGUF permite desplegarlo en servidores modestos o dispositivos locales usando llama.cpp u Ollama.
- Atencion al cliente de productos financieros sencillos: respuesta a preguntas frecuentes en ingles y hindi, con un modelo ligero que no requiere infraestructura de GPU de gama alta.
- Chatbot educativo para mercados emergentes: el soporte de hinglish amplia la cobertura a usuarios de la India que mezclan idiomas.
- Prototipado rapido en investigacion: modelo pequeno para experimentar con fine-tuning financiero y evaluar el comportamiento de Qwen3 ajustado con datasets reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.022.468.096 parametros en GGUF es previsible que las cuantizaciones de 4 bits ocupen en torno a 2,5 GB de memoria, reduciendo aun mas con cuantizaciones menores, segun la practica habitual para modelos de este tamano.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabida en GPU de consumo: por tamano (4.000 millones de parametros) es compatible con GPU de consumo de gama media y alta, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio, segun la model card. Ejemplo indicado: `llama-cli -hf SoraionAI/Sora-Mint-Mini --jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Sora-Mint-Mini (SoraionAI) | 4.022.468.096 | no disponible | Apache 2.0 | GGUF | Fine-tuning de Qwen3 orientado a finanzas en en/hi |
| Qwen3 (familia) | no disponible | no disponible | Apache 2.0 | Safetensors, GGUF | Modelo base sobre el que se construye Sora-Mint-Mini |
| Alternativas financieras especializadas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de forma cuantitativa con las alternativas.

## Limitaciones y advertencias

- El modelo es un fine-tuning con dataset de entrenamiento reducido (850 ejemplos de identidad y 2000 finance), lo que limita la cobertura de casos y aumenta el riesgo de alucinacion en temas financieros especializados.
- Riesgo elevado de alucinacion: en el ambito financiero, respuestas incorrectas pueden tener consecuencias economicas; no debe usarse como asesoramiento financiero garantizado.
- Cobertura linguistica limitada a ingles e hindi (con hinglish); no hay soporte documentado de otros idiomas.
- No se documentan datos de sesgos, evaluaciones de seguridad ni filtros de contenido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen3 (Apache 2.0).
- La model card no documenta la longitud de contexto, las cuantizaciones disponibles ni resultados de evaluacion, por lo que el despliegue en produccion requiere validacion previa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Mint-Mini
- Web del autor: https://www.soraionai.in
