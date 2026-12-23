# rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest

## Resumen

DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B en su variante sin censura (abliterated), publicada por el usuario rororova y empaquetada para ejecutarse en una unica NVIDIA DGX Spark (GB10). El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, y esta build aplica cuantizacion NVFP4 a los expertos enrutados y FastQ de 4 bits a las capas densas.

El objetivo del repositorio es maximizar la velocidad de decodificacion en hardware GB10: segun el autor alcanza 138 tokens/s en codigo y 115 tokens/s en prosa con un solo usuario, frente a ~50 tokens/s de llama.cpp en Q8_0, a cambio de una deriva medible de +1,7 % de perplejidad. Incluye un motor propio (infernix) con decodificacion especulativa MTP, n-gram drafting, cache KV de 8 bits y kernels ajustados a GB10, expuesto mediante una API compatible con OpenAI.

El modelo es multimodal (pipeline image-text-to-text), soporta tool calling y se distribuye bajo licencia Apache 2.0, con idioma declarado unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con atencion lineal y expertos compartidos; decodificacion especulativa MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible (la model card menciona pruebas tras un documento de 8K tokens, pero no declara la ventana maxima) |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados con activaciones de 4 bits (A4=1); FastQ de 4 bits con rotacion Hadamard y grupos de 16 en capas densas; cache KV de 8 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios del motor infernix (repo de 43,1 GB); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de 35B parametros con 3B activos por token, que incluye capas de atencion estandar, atencion lineal, un experto compartido y una cabeza de salida. La variante Uncensored procede de una edicion de abliteration realizada por OpenUncensored sobre Qwen4-35B-A3B, que modifica 78 tensores para eliminar rechazos; la cuantizacion de este repositorio reemplaza esos 78 tensores y recuantiza 26 capas de expertos con el mismo esquema NVFP4 calibrado de RadixArk, con un error declarado de 0,086.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La innovacion tecnica principal de esta build es la cuantizacion agresiva combinada con inferencia acelerada: decodificacion especulativa con la cabeza draft MTP propia de Qwen4, n-gram drafting, cache KV de 8 bits y kernels optimizados para GB10. El autor reporta una deriva de +1,7 % de perplejidad respecto a la referencia de 16 bits (4,712 frente a 4,713 en la build bit-exacta con cache KV de 8 bits, KL medio 0,0112 y 96,1 % de coincidencia en el token top-1).

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento y etiquetas think segun la arquitectura Qwen4.
- Generacion de codigo: 12/12 tareas de programacion superan sus tests unitarios a temperatura 0, segun el autor.
- Tool calling y function calling: 4/4 llamadas a herramientas correctas en las pruebas del autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Razonamiento multi-paso y uso en agentes, apoyado en tool calling y decodificacion especulativa.
- Comportamiento sin censura: 0/8 rechazos en prompts limite que el Qwen original rechaza.
- Soporte multilingue limitado al ingles declarado.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 138 tokens/s en codigo y 12/12 tareas funcionales superadas, es adecuado para autocompletado, generacion de tests y refactorizacion en un flujo de desarrollo individual sin depender de la nube.
- Agente autonomo con tool calling: las 4/4 llamadas correctas y la API compatible con OpenAI permiten integrarlo en frameworks de agentes (LangChain, LlamaIndex) que esperan el esquema /v1/chat/completions.
- Analisis de imagenes y documentos: el pipeline image-text-to-text habilita extraccion de informacion de capturas, diagramas o documentos escaneados en local.
- Procesamiento de documentos largos: la model card reporta 121 tokens/s tras un documento de 8K tokens, util para resumenes y preguntas sobre contratos o informes.
- Servicio multiusuario en un solo equipo: con 4 usuarios concurrentes alcanza 215 tokens/s agregados en codigo, adecuado para un equipo pequeno con un unico DGX Spark.
- Investigacion sobre modelos sin censura: util para estudiar comportamientos de abliteration y evaluar riesgos de seguridad en entornos controlados.
- Prototipado de chatbots de nicho sin filtros editoriales: para dominios donde los rechazos del modelo base resultan problematicos (ficcion, analisis de contenido sensible), con las advertencias legales oportunas.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido por el autor en un DGX Spark, temperatura 0, respuestas de 768 tokens:

| Configuracion | Codigo (tok/s) | Prosa (tok/s) | Tras documento de 8K |
|---|---:|---:|---:|
| Este repo, 1 usuario (A4=1) | 138 | 115 | 121 |
| Este repo, 1 usuario (A4=0) | 126 | 106 | 111 |
| Este repo, 4 usuarios (total) | 215 | 161 | No disponible |
| Build Fast + High Quality, 1 usuario | 112 | 96 | 96 |
| llama.cpp Q8_0, 1 usuario | ~50 | ~50 | No disponible |

Calidad frente a la referencia de 16 bits (corpus de 261K tokens):

| Build | Perplejidad | KL medio | Coincidencia top-1 |
|---|---:|---:|---:|
| Referencia (expertos NVFP4, resto 16 bits, KV 16 bits) | 4,712 | No disponible | No disponible |
| NVFP4 bit-exacto + KV 8 bits (suelo) | 4,713 | 0,0112 | 96,1 % |
| Fast + High Quality | No disponible | No disponible | No disponible |
| Este repo | +1,7 % sobre referencia | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: ~70 GB de memoria libre durante la ejecucion en una maquina GB10; el repo ocupa 43,1 GB en disco y requiere ~48 GB libres.
- GPU: exclusivamente NVIDIA DGX Spark (GB10) u otras maquinas GB10 como ASUS Ascent GX10 o Dell Pro Max GB10, con DGX OS / Ubuntu 24.04 y driver CUDA 13.0 o superior.
- No cabe en GPU de consumo convencional: el motor infernix y los kernels estan compilados para GB10.
- Despliegue: motor infernix en Docker (instalacion en ~20 minutos, sin sudo), servidor compatible con OpenAI en http://127.0.0.1:8000/v1 con el nombre de modelo qwen4-35b-a3b-uncensored; scripts serve.sh para start, stop, restart, status y logs. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 138 tokens/s en codigo y 115 en prosa con un usuario; 215 y 161 tokens/s agregados con cuatro usuarios; el servidor arranca en 1-3 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Spark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B Uncensored Fastest) | 35B totales / 3B activos | No disponible | 138 tok/s (codigo) | Apache 2.0 | Hugging Face, solo GB10 |
| Qwen4-35B-A3B Uncensored Fast + High Quality | 35B / 3B | No disponible | 112 tok/s (codigo) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B en Q8_0 con llama.cpp | 35B / 3B | No disponible | ~50 tok/s | Apache 2.0 | Multiplataforma |
| Qwen4-35B-A3B en BF16 original | 35B / 3B | No disponible | No cabe con contexto amplio en 128 GB | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina salvaguardas: el modelo acepta prompts que el Qwen original rechaza (0/8 rechazos), lo que implica riesgo de contenido danino y responsabilidad legal para el desplegador.
- La cuantizacion de 4 bits introduce una deriva medible de +1,7 % de perplejidad; para calidad maxima existe la build Fast + High Quality con un 19 % menos de velocidad.
- Idioma limitado al ingles: no hay soporte declarado de castellano ni de otros idiomas.
- Longitud de contexto no documentada; las pruebas solo cubren documentos de 8K tokens.
- Dependencia total del hardware GB10 y del motor infernix: no hay formatos GGUF ni safetensors publicados, lo que impide usar vLLM, Ollama o llama.cpp.
- El motor se compila en Docker durante ~20 minutos y el autor no ofrece garantias de soporte ni mantenimiento.
- Riesgo de alucinacion no evaluado en la informacion disponible; los benchmarks funcionales (12/12 codigo, 4/4 tool calls) son pruebas del autor, no evaluaciones independientes.
- La licencia Apache 2.0 del repositorio no exime de las obligaciones legales por el uso de un modelo sin censura en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Build Fast + High Quality: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release relacionada de Qwen3.8 para DGX: https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference
