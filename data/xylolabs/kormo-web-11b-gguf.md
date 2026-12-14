# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal KORMo-Web-11B, desarrollado originalmente por KORMo-VL y convertido a GGUF por Xylolabs. Se trata de un modelo de vision-lenguaje (image-text-to-text) orientado especificamente a tareas de agente web y agente de interfaz grafica (GUI agent), es decir, a interpretar capturas de pantalla de paginas web y aplicaciones para razonar sobre ellas y ejecutar acciones. Con aproximadamente 10.756 millones de parametros, se posiciona en la franja de modelos densos de ~11B que pueden desplegarse en hardware de consumo.

La relevancia de esta publicacion radica en que hace accesible el modelo base en llama.cpp sobre CUDA, Metal o CPU mediante cuantizaciones que van desde Q8_0 (11,44 GB) hasta IQ1_S (2,58 GB), con una matriz de calibracion imatrix incluida. El modelo base esta entrenado para "pensar" por defecto (modo thinking), lo que resulta util en tareas de razonamiento multi-paso sobre interfaces, aunque puede desactivarse. Su licencia Apache 2.0 facilita el uso comercial.

El modelo esta orientado a los idiomas coreano e ingles, lo que limita su aplicabilidad directa en entornos en castellano sin evaluacion previa. Esta ficha describe la version GGUF; los detalles de arquitectura y entrenamiento del modelo original no se detallan en la informacion disponible y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de vision compatible con llava-onevision; detalles internos no disponibles |
| Parametros totales | 10.756.624.384 (~10,76B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128K segun hardware (32K en 24 GB, 64K en 32 GB, 128K en 48 GB o mas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero mmproj separado para vision e imatrix de calibracion |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base KORMo-Web-11B mas alla de que es un modelo multimodal de tipo image-text-to-text con un proyector de vision que requiere el parche `llava-onevision.patch` para funcionar en llama.cpp. Esto indica que el componente visual sigue el esquema de proyector de LLaVA-OneVision, lo que permite procesar imagenes (capturas de pantalla) y combinarlas con instrucciones de texto. El modelo base parece estar construido sobre un transformer de ~11B parametros densos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del GGUF unicamente documenta el proceso de conversion y cuantizacion: los pesos se convirtieron desde BF16 a GGUF y se cuantizaron con calibracion imatrix, con graficos de divergencia KL y precision top-1 frente al modelo BF16 sobre WikiText-2. El modelo "piensa" por defecto (etiquetas think), comportamiento que puede desactivarse con `enable_thinking: false`.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes y capturas de pantalla.
- Interpretacion de paginas web e interfaces graficas (GUI agent / web agent): descripcion de elementos, comprension de layouts y contexto visual.
- Razonamiento multi-paso con modo thinking activado por defecto, orientado a planificacion de acciones en entornos web.
- Conversacion multi-turno con plantilla de chat integrada en cada fichero GGUF.
- Soporte de imagenes mediante proyector de vision separado (mmproj) en F16 o Q8_0.
- Capacidades multilingues limitadas a coreano e ingles.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de audio.

## Casos de uso

- Automatizacion de navegacion web: el modelo puede recibir capturas de pantalla de paginas y razonar sobre los elementos visibles para decidir el siguiente clic o campo a rellenar, adecuado para pipelines de RPA con agentes web.
- Testing de interfaces de usuario: analisis automatico de capturas de pantalla para detectar elementos rotos, mal alineados o textos incorrectos en fases de QA, aprovechando su capacidad image-text-to-text.
- Asistentes de accesibilidad: descripcion de paginas web y aplicaciones a partir de imagenes para usuarios con discapacidad visual, con contexto de hasta 128K tokens para paginas largas.
- Extraccion de datos de interfaces: lectura de tablas, formularios y listados renderizados en pantalla para convertirlos en datos estructurados, util cuando no hay acceso al DOM.
- Agentes autonomos de escritorio: integracion en bucles de agente que observan la pantalla y ejecutan acciones, con el modo thinking para planificacion multi-paso.
- Despliegue en local para privacidad: al ejecutarse en llama.cpp sobre GPU de consumo (por ejemplo, Q4_K_M en 8 GB de VRAM), permite procesar capturas sensibles sin enviar datos a la nube.
- Prototipado de agentes web en coreano e ingles: adecuado para mercados donde estos idiomas sean prioritarios; para castellano requeriria evaluacion adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente proporciona metricas de fidelidad de cuantizacion frente al modelo BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,001357 | 98,30% | 0,004699 | 98,40% | 0,000973 | 98,52% |
| Q6_K | 8,83 GB | 0,002771 | 97,58% | 0,006418 | 97,77% | 0,002077 | 97,82% |
| Q5_K_M | 7,66 GB | 0,006964 | 95,99% | 0,010319 | 96,52% | 0,004865 | 96,88% |
| Q4_K_M | 6,56 GB | 0,016915 | 94,06% | 0,028158 | 94,45% | 0,013323 | 94,48% |
| Q4_K_S | 6,23 GB | 0,022264 | 93,11% | 0,034518 | 93,80% | 0,017122 | 93,84% |
| IQ4_XS | 5,90 GB | 0,027927 | 92,33% | 0,042670 | 92,99% | 0,021583 | 92,86% |
| Q3_K_M | 5,31 GB | 0,051346 | 89,69% | 0,070909 | 90,91% | 0,038036 | 90,66% |
| IQ3_M | 4,98 GB | 0,085897 | 87,25% | 0,127902 | 87,67% | 0,067227 | 88,11% |

## Requisitos de hardware

- VRAM estimada: desde ~2,6 GB (IQ1_S) hasta ~11,4 GB (Q8_0) para el modelo de texto, mas 0,59 GB (mmproj Q8_0) o 0,87 GB (mmproj F16) para el proyector de vision.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para Q8_0 con contexto de 32K; RTX 5090 (32 GB) para 64K; H100 (80 GB), RTX 6000 Ada, B200 o B300 para 128K de contexto.
- Cabe en GPU de consumo: si, desde tarjetas de 8 GB con cuantizaciones Q4 o inferiores; Q8_0 requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server, llama-mtmd-cli) con el parche `llava-onevision.patch` aplicado sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`; soporta CUDA, Metal y CPU. No se documenta compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. A nivel de categoria, se trata de un modelo multimodal de ~11B orientado a agentes web, con licencia Apache 2.0 y distribucion GGUF para llama.cpp. Cualquier comparacion con otros modelos de la misma franja requeriria benchmarks que no se han publicado.

## Limitaciones y advertencias

- Idiomas limitados a coreano e ingles; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de lenguaje, especialmente al interpretar capturas de pantalla ambiguas o elementos fuera de pantalla.
- Requiere aplicar un parche especifico a llama.cpp en un commit concreto; versiones posteriores pueden romper la compatibilidad.
- El proyector de vision se distribuye como fichero separado (mmproj); es necesario cargarlo junto al modelo de texto.
- El modo thinking activado por defecto aumenta la latencia y el consumo de tokens; debe desactivarse explicitamente si no se necesita.
- Las cuantizaciones por debajo de 4,5 bits por peso (marcadas como "pending" en la model card) estan pensadas para entornos con memoria limitada y degradan notablemente la precision (top-1 del 87,25% en IQ3_M frente al 98,30% de Q8_0).
- No se documentan sesgos especificos, pero al estar entrenado principalmente en coreano e ingles puede reflejar sesgos culturales de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del parche (MIT) por separado.

## Enlaces

- Repositorio Hugging Face del GGUF: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Parche llava-onevision para llama.cpp: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/resolve/main/llava-onevision.patch
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
