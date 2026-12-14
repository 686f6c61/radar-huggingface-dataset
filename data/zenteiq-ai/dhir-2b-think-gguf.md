# zenteiq-ai/Dhir-2B-think-GGUF

## Resumen

Dhir 2B Think es un modelo de lenguaje de 2.030 millones de parametros desarrollado por ZenteiQ dentro de la familia BrahmAI, disenado especificamente para razonamiento y conversacion en ingles y diez lenguas indias. El modelo emplea un modo de razonamiento explicito: antes de emitir la respuesta final genera un borrador interno delimitado por etiquetas think, lo que permite separar el proceso de razonamiento del contenido que se muestra al usuario. Esta ficha cubre la version GGUF, publicada para su uso con llama.cpp en entornos de borde.

La relevancia actual del modelo radica en su enfoque multilingue para el subcontinente indio (hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi y oriya, ademas de ingles) combinado con un tamano reducido que permite ejecutarlo en portatiles, moviles y chips embebidos. El contexto alcanza los 16.384 tokens y la licencia Apache 2.0 facilita su adopcion comercial.

El repositorio GGUF ofrece tres builds (BF16 de 4,1 GB, Q8_0 de 2,2 GB y Q4_K_M de 1,3 GB), lo que permite ajustar el equilibrio entre calidad y huella de memoria segun el hardware disponible. Requiere una rama especifica de llama.cpp hasta que el soporte se integre en el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 2.030.167.040 (2,03B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles, hindi, bengali, tamil, telugu, kannada, malayalam, marathi, gujarati, punyabi, oriya |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base mas alla de identificarlo como un transformer de 2,03B parametros. El modelo incorpora un modo de razonamiento que genera un borrador interno delimitado por etiquetas think antes de la respuesta final, activado por defecto y controlable mediante el parametro `enable_thinking`. El chat template, aplicado con `--jinja` en llama.cpp, es el encargado de abrir el bloque de razonamiento.

Los archivos GGUF se generaron a partir del modelo original `zenteiq-ai/Dhir-2B-think` mediante `convert_hf_to_gguf.py` de la rama `dhir-support` y se cuantizaron con `llama-quantize`. La cuantizacion Q4_K_M emplea una importance matrix calculada sobre texto de chat multilingue. El archivo BF16 se valido contra el modelo original: coincide en el tokenizador sobre unos 100.000 textos y en las predicciones de siguiente token y la salida greedy. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y diez lenguas indias.
- Razonamiento explicito mediante bloque interno de pensamiento (etiquetas think) separado de la respuesta final.
- Razonamiento matematico basico: la model card incluye ejemplos de problemas de velocidad y distancia resueltos en hindi.
- Generacion y comprension de codigo (evaluado en el conjunto de calibracion de la cuantizacion).
- Modo de respuesta directa sin razonamiento mediante `enable_thinking: false`.
- Servidor compatible con la API de OpenAI a traves de `llama-server`, lo que habilita integracion con LangChain y otras herramientas.
- Soporte multilingue nativo en el subcontinente indio, con cobertura de FLORES-200 en ingles y diez lenguas indias.
- No se menciona soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente en lenguas indias: el modelo puede gestionar conversaciones multi-turno en hindi, tamil o telugu con una ventana de 16.384 tokens, adecuada para historiales de soporte moderadamente largos, y desplegarse en servidores modestos.
- Asistentes en dispositivos de borde: con el build Q4_K_M de 1,3 GB cabe en moviles y chips embebidos, permitiendo asistentes offline en zonas con conectividad limitada.
- Tutoria educativa y resolucion de problemas matematicos: el modo de razonamiento explicito permite mostrar al estudiante un borrador de pasos intermedios (aunque la model card advierte que no es una explicacion fiel del computo) y la respuesta final por separado.
- Traduccion y procesamiento de texto multilingue: la validacion sobre FLORES-200 en once idiomas respalda tareas de traduccion y resumen entre ingles y lenguas indias.
- Generacion de codigo en entornos con pocos recursos: el build Q8_0 de 2,2 GB permite autocompletado y generacion de codigo en portatiles sin GPU dedicada, con una coincidencia del 98% en el siguiente token respecto a BF16.
- Prototipado rapido con API compatible con OpenAI: `llama-server` expone un endpoint `/v1/chat/completions`, lo que permite sustituir un proveedor cloud por inferencia local en pipelines existentes basados en LangChain.
- Chat de proposito general en escritorio: el build BF16 de 4,1 GB ofrece la referencia sin perdida de calidad para equipos con 8 GB o mas de memoria.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Si incluye una evaluacion de calidad de las cuantizaciones frente a BF16:

| Build | Perplejidad WikiText-2 | Coincidencia de siguiente token con BF16 |
|---|---|---|
| 16-bit (BF16) | 19,47 (referencia) | 100% (referencia) |
| 8-bit (Q8_0) | 19,51 (+0,2%) | 98% |
| 4-bit (Q4_K_M) | 19,93 (+2,3%) | 91% |

La coincidencia del 4-bit es mayor en codigo, matematicas y chat (94-96%) y menor en prosa de FLORES-200 (89-90%). La perplejidad se midio con `llama-perplexity` sobre el conjunto de test de WikiText-2 en ventanas de 512 tokens, y la divergencia KL sobre 1,5 millones de tokens de FLORES-200, WikiText-2, codigo, matematicas y chat.

## Requisitos de hardware

- VRAM/memoria estimada: 4,1 GB (BF16), 2,2 GB (Q8_0), 1,3 GB (Q4_K_M), mas 0,11 MB por cada token de contexto.
- Cache de contexto: en dispositivos con poca memoria puede reducirse a la mitad con cache de 8 bits (`-ctk q8_0 -ctv q8_0`), recomendable en conversaciones largas porque el razonamiento consume muchos tokens.
- GPU: no se especifican modelos concretos; la compilacion admite CUDA con `-DGGML_CUDA=ON`. Por tamano, cabe en cualquier GPU consumer con 4 GB o mas de VRAM en Q4_K_M.
- Consumer GPU: si, en Q4_K_M y Q8_0 practicamente cualquier GPU moderna; BF16 requiere al menos 6-8 GB de VRAM.
- Despliegue: llama.cpp (rama `dhir-support` de `zenteiq-research/llama.cpp`), con `llama-server` (API compatible con OpenAI) o `llama-cli`. Integrable con LangChain via `langchain-openai`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Muestreo recomendado (guardado en los GGUF): temperatura 0,6, top-p 0,95, top-k 40, penalizacion de repeticion 1,05. Evitar decodificacion greedy, que puede atrapar al modelo en bucles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo frente a alternativas, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Dhir 2B Think | 2,03B | 16.384 | Ingles + 10 lenguas indias | Apache 2.0 | GGUF, safetensors (modelo base) |
| Dhir 5B-A1.7B Think (misma familia) | 5,1B (MoE, 1,7B activos) | No disponible | Ingles + lenguas indias | Apache 2.0 | GGUF |
| Alternativas de 2B con razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

Dentro de la propia familia BrahmAI, el Dhir 5B-A1.7B-think-GGUF ofrece una variante MoE con 1,7B parametros activos por token, pensada para mayor capacidad manteniendo un coste de inferencia contenido.

## Limitaciones y advertencias

- La cuantizacion de 4 bits pierde algo de precision; la model card recomienda el build de 8 bits cuando la memoria lo permita.
- El texto dentro del bloque de razonamiento es un borrador de trabajo: puede contener errores y no es una explicacion fiel del computo del modelo. No debe mostrarse al usuario final.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede afirmar hechos incorrectos con fluidez; se recomienda verificar la informacion critica y anadir salvaguardas propias en produccion.
- Requiere una rama no upstream de llama.cpp (`dhir-support`) hasta que el soporte se integre, lo que complica el despliegue estandarizado.
- El modo de razonamiento consume muchos tokens; sin un presupuesto generoso de tokens puede truncarse la respuesta, y con poca memoria conviene reducir la cache de contexto.
- La decodificacion greedy puede provocar bucles en modelos de razonamiento; usar siempre los parametros de muestreo recomendados.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/zenteiq-ai/Dhir-2B-think-GGUF
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B-think
- Variante MoE: https://huggingface.co/zenteiq-ai/Dhir-5B-A1.7B-think-GGUF
- Web de ZenteiQ: https://www.zenteiq.ai
- Rama de llama.cpp con soporte Dhir: https://github.com/zenteiq-research/llama.cpp
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
