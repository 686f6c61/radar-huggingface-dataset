# zenteiq-ai/Dhir-5B-A1.7B-think-GGUF

## Resumen

Dhir 5B-A1.7B-think es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por ZenteiQ dentro de la familia BrahmAI, disenado especificamente para razonamiento y conversacion en ingles y once idiomas indios. El modelo emplea un modo de pensamiento que genera un borrador de razonamiento antes de emitir la respuesta final, lo que mejora su desempeno en tareas que requieren varios pasos logicos. Con 5.094 millones de parametros totales y solo 1.700 millones activos por token (12 expertos, 2 activos), ofrece un equilibrio entre capacidad y eficiencia computacional.

Esta ficha corresponde a la version cuantizada en formato GGUF para llama.cpp, que incluye builds de 16 bits (BF16), 8 bits (Q8_0) y 4 bits (Q4_K_M). La cuantizacion Q4_K_M reduce el peso a 3,4 GB, lo que permite desplegar el modelo en dispositivos de borde, moviles y chips embebidos con memoria limitada, manteniendo las capacidades de razonamiento del modelo original.

El modelo es relevante por su enfoque en el multilingueismo indic (hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi y oriya) combinado con una arquitectura MoE eficiente y una licencia Apache 2.0 permisiva para uso comercial. Su ventana de contexto de 16.384 tokens y su soporte de tool calling lo hacen adecuado para aplicaciones de atencion al cliente, generacion de codigo y agentes automatizados en entornos con recursos restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, con modo de razonamiento |
| Parametros totales | 5.094.471.168 (5,1B) |
| Parametros activos | 1,7B por token (12 expertos, 2 activos por token) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16 (16 bits), Q8_0 (8 bits), Q4_K_M (4 bits) |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi, oriya |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas de Mixture of Experts: de los 12 expertos disponibles, se activan 2 por token, lo que resulta en 1,7B parametros activos sobre un total de 5,1B. Esta configuracion permite un coste de inferencia cercano al de un modelo denso de 1,7B mientras se aprovecha la capacidad representacional de un modelo de 5,1B. El modelo incorpora un modo de pensamiento que genera un bloque de razonamiento interno antes de la respuesta final, activado por defecto y desactivable mediante el parametro `enable_thinking: false` en la peticion o en el arranque del servidor.

Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. La model card indica que los archivos GGUF se generaron a partir del modelo original `zenteiq-ai/Dhir-5B-A1.7B-think` mediante `convert_hf_to_gguf.py` de la rama `dhir-support` y se cuantizaron con `llama-quantize`; en el caso de Q4_K_M, los pesos de atencion se mantienen en 8 bits (Q8_0). Cada archivo fue verificado con llama.cpp para confirmar que carga, respeta la plantilla de chat, razona y responde correctamente en ingles y hindi, con el modo de pensamiento activado y desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 16.384 tokens.
- Razonamiento explicito mediante un bloque de pensamiento interno, activado por defecto y configurable.
- Capacidades matematicas y de resolucion de problemas multi-paso (la model card incluye ejemplos de calculo de distancia).
- Soporte multilingue en ingles y diez idiomas indios: hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi y oriya.
- Compatibilidad con tool calling y function calling a traves de la API compatible con OpenAI de llama-server.
- Integracion con LangChain mediante `langchain-openai` apuntando al endpoint local.
- Capacidad de desactivar el razonamiento para obtener respuestas directas con menor latencia.
- Ajustes de muestreo recomendados almacenados en los archivos GGUF (temperatura 0,6, top-p 0,95, top-k 40, penalizacion de repeticion 1,05).

## Casos de uso

- Atencion al cliente automatizada en idiomas indios: el modelo puede gestionar conversaciones multi-turno con contexto de 16.384 tokens en hindi, bengali, tamil y otros idiomas regionales, lo que permite atender a usuarios que no hablan ingles en su lengua materna.
- Asistencia educativa y resolucion de problemas matematicos: el modo de pensamiento permite descomponer problemas de aritmetica y logica en pasos intermedios, util para tutores automaticos y plataformas de aprendizaje en entornos con recursos limitados.
- Despliegue en dispositivos de borde y moviles: la version Q4_K_M de 3,4 GB cabe en dispositivos con poca memoria, lo que habilita asistentes conversacionales offline en telefonos y chips embebidos.
- Generacion de codigo y soporte tecnico: con soporte de tool calling y una API compatible con OpenAI, el modelo puede integrarse en pipelines de CI/CD y herramientas de desarrollo para autocompletar codigo o responder consultas tecnicas.
- Agentes automatizados multi-paso: la capacidad de razonamiento interno y el soporte de function calling permiten construir agentes que planifican y ejecutan tareas encadenadas, como consultas a bases de datos o gestion de tickets.
- Traduccion y localizacion entre ingles e idiomas indios: el modelo puede emplearse para traducir documentacion, correos o contenido web a hindi, tamil, telugu y otros idiomas soportados, con la ventaja de ejecutarse localmente sin depender de servicios en la nube.
- Procesamiento de documentos largos en entornos con memoria restringida: gracias al contexto de 16.384 tokens y a la opcion de cache de contexto en 8 bits (`-ctk q8_0 -ctv q8_0`), se pueden resumir o analizar documentos extensos en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,2 GB para BF16, 5,4 GB para Q8_0 y 3,4 GB para Q4_K_M, mas 0,07 MB por cada token de contexto.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; la model card menciona la opcion de compilar con `-DGGML_CUDA=ON` para GPU NVIDIA. Por el tamano de los pesos, una RTX 4090 (24 GB) puede ejecutar las tres variantes, y una RTX 3060 (12 GB) puede ejecutar Q8_0 y Q4_K_M con comodidad.
- Cabe en GPU de consumo: si, las versiones Q8_0 y Q4_K_M caben en GPU de consumo con 8 GB o mas de VRAM; la version BF16 requiere al menos 12 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con la rama `dhir-support` de `zenteiq-research/llama.cpp` hasta que el soporte se integre en upstream; API compatible con OpenAI en el puerto 8080; integracion con LangChain mediante `langchain-openai`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. La model card advierte que el razonamiento consume muchos tokens, por lo que se recomienda un presupuesto generoso de tokens y evitar la decodificacion greedy, que puede atrapar al modelo en bucles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Dhir 5B-A1.7B-think (este) | 5,1B (MoE) | 1,7B | 16.384 | Apache 2.0 | GGUF, safetensors |
| Dhir-2B-think | 2B (denso) | 2B | no disponible | Apache 2.0 | GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona como alternativa dentro de la misma familia a `zenteiq-ai/Dhir-2B-think-GGUF`, un modelo denso de 2B parametros. No se dispone de informacion sobre otros modelos comparables de la misma categoria (MoE multilingue indic de ~5B) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits (Q4_K_M) sacrifica algo de precision a cambio de tamano; se recomienda usar la version de 8 bits cuando la memoria lo permita.
- El texto dentro del bloque de pensamiento (etiquetas think) es un borrador de trabajo que puede contener errores y no constituye una explicacion fiel del computo del modelo; no debe mostrarse al usuario final.
- Como cualquier modelo de lenguaje, puede afirmar hechos incorrectos con fluidez; es necesario verificar la informacion critica y anadir salvaguardas propias en produccion.
- El modelo puede entrar en bucles con decodificacion greedy; se recomienda usar los ajustes de muestreo incluidos en los archivos GGUF (temperatura 0,6, top-p 0,95, top-k 40, penalizacion de repeticion 1,05).
- El razonamiento consume muchos tokens, lo que puede agotar el presupuesto de contexto en conversaciones largas; se sugiere usar cache de contexto en 8 bits en dispositivos con poca memoria.
- El soporte en llama.cpp requiere compilar desde la rama `dhir-support` de `zenteiq-research/llama.cpp` hasta que se integre en upstream, lo que anade complejidad al despliegue.
- La licencia Apache 2.0 permite uso comercial, pero se deben incluir los archivos LICENSE y NOTICE del modelo original.
- No se dispone de informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos de los once declarados.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think-GGUF
- Modelo original: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think
- Modelo Dhir-2B-think-GGUF: https://huggingface.co/zenteiq-ai/Dhir-2B-think-GGUF
- Sitio web de ZenteiQ: https://www.zenteiq.ai
- Rama de llama.cpp con soporte Dhir: https://github.com/zenteiq-research/llama.cpp
- Repositorio upstream de llama.cpp: https://github.com/ggml-org/llama.cpp
