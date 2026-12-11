# yunusemrejr/Franok

## Resumen

Franok es un modelo de lenguaje experimental bilingüe inglés-turco desarrollado por Yunus Emre Vurgun. Se trata de un modelo entrenado desde cero (from-scratch), sin modelo base externo ni pesos destilados, con una arquitectura propia denominada Echo, de 12 capas, complementada por dos componentes diferenciados: Helm, un flujo de decisión que lee la pregunta dentro del propio forward pass y orienta la respuesta, y Sense, que procesa el mensaje antes del paso por la red. La versión 2.0.0 distribuye dos modelos de 49.179.685 parámetros cada uno: Franok 2, orientado a conversación cotidiana, y Franok 2 Logic, especializado en lógica, álgebra, cálculo, problemas de informática y respuestas factuales breves.

El modelo está diseñado para ejecutarse en el dispositivo del usuario, tanto en navegador (vía WebAssembly) como en forma de aplicación de escritorio para Ubuntu. Esta orientación a inferencia local y ligera es su rasgo más diferencial: los pesos se publican en cuantizaciones Q4, Q8 y F16 con tamaños de entre 37,7 MB y 98,4 MB por modelo, lo que permite desplegarlo sin GPU dedicada. La versión 2.2 añade Thread, una red separada de 3,57 millones de parámetros que lee el contexto de la conversación y guía las respuestas, compatible con Franok 0.8, Franok 2 y Franok 2 Logic.

El proyecto se publica bajo licencia MIT y cubre inglés y turco con un tokenizador BPE a nivel de byte de 16.384 entradas ajustado conjuntamente en ambos idiomas. Su relevancia radica en ser un ejercicio de entrenamiento completo desde cero con arquitectura personalizada y despliegue en el cliente, más que en competir en capacidad bruta con modelos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Echo, decoder-only autorregresiva de 12 capas, con componentes Helm (flujo de decisión en el forward pass) y Sense (lectura previa del mensaje) |
| Parametros totales | 49.179.685 por modelo (Franok 2 y Franok 2 Logic); el dato de safetensors del repo indica 314.061.312 en total |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizador de 16.384 entradas; longitud de contexto no especificada) |
| Tipos de cuantizacion | Q4 (37,7 MB), Q8 (57,7 MB) y F16 (98,4 MB); Q8 y Q4 cuantizan las matrices del backbone en grupos de 32 valores, Helm y Sense permanecen en float32 |
| Idiomas soportados | inglés (en) y turco (tr) |
| Licencia | MIT |
| Formato de pesos | formato de exportación propio franok-echo-v4 (model.q4, model.q8, model.f16 con manifiestos JSON); safetensors como etiqueta del repo |

## Arquitectura y entrenamiento

Franok es un transformer decoder-only autorregresivo de 12 capas que predice un token cada vez y lo realimenta para generar el siguiente. Su vocabulario es un BPE a nivel de byte de 16.384 entradas ajustado conjuntamente sobre inglés y turco. Sobre el backbone se añaden dos mecanismos propios: Helm, un flujo de decisión que interpreta la pregunta dentro del propio forward pass y dirige la respuesta, y Sense, que lee el mensaje antes de la pasada. El modelo parte de inicialización aleatoria (desde la versión 0.6) y no utiliza modelo base externo ni pesos destilados; los diálogos escritos por profesores forman parte de los datos de entrenamiento.

El entrenamiento combina un corpus amplio y heterogéneo: datos web educativos (fineweb-edu, FineWeb2-HQ, smollm-corpus), Wikipedia, matemáticas (finemath, MetaMathQA, orca-math-word-problems-200k, NuminaMath-CoT, gsm8k), código (self-oss-instruct-sc2-exec-filter-50k, Magicoder-Evol-Instruct-110K), cuentos (TinyStories y su versión turca), conversación (smol-smoltalk, everyday-conversations-llama3.1-2k, everyday-conversations-tur, Marul-SFT-TR, turkish-chat-sft-v3, turkish-chat-max-25k, OpenOrca-tr), comprensión lectora y QA (squad, squad_v2, trivia_qa), cosmopedia y pares de traducción paralela. No se detallan en la información disponible el número de tokens ni si hubo fases de RLHF o DPO. La versión 2.2 incorpora Thread, una red de 3,57 millones de parámetros entrenada en Colab para leer la conversación y orientar las respuestas, con archivos thread.json y thread.bin de unos 3,9 MB.

## Capacidades

- Generación de texto autorregresiva en inglés y turco.
- Conversación cotidiana multi-turno (Franok 2) y manejo de seguimientos, cambios de tema y peticiones de reelaboración mediante la capa de aplicación y Thread.
- Razonamiento lógico, álgebra, cálculo y resolución de problemas de informática (Franok 2 Logic).
- Respuestas factuales breves y explicaciones con el nivel de detalle solicitado (Franok 2 Logic).
- Generación de código, apoyada en los datasets de instrucciones de código incluidos en el entrenamiento.
- Razonamiento matemático y resolución de problemas verbales y de tipo GSM8K.
- Comprensión lectora y respuesta a preguntas sobre contexto (SQuAD, SQuAD v2, TriviaQA).
- Traducción inglés-turco, apoyada en pares de sentencias paralelas del corpus.
- Escritura creativa y reescritura (limitada según las propias notas del autor).
- Ejecución en navegador vía WebAssembly y como aplicación de escritorio Ubuntu, con selección de cuantización Q4, Q8 o F16.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en navegador: el modelo puede gestionar diálogos cotidianos en inglés y turco ejecutándose íntegramente en el cliente mediante WebAssembly, con el archivo Q4 de 37,7 MB como carga por defecto, lo que evita enviar datos a un servidor.
- Aplicación de escritorio sin conexión: empaquetado como .deb para Ubuntu, permite cambiar entre Q4, Q8 y F16 y cargar cualquiera de los dos modelos, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Tutor de lógica y matemáticas: Franok 2 Logic, entrenado sobre MetaMathQA, NuminaMath-CoT y orca-math, puede resolver ejercicios de álgebra y cálculo y explicar el razonamiento al nivel de detalle que pida el usuario.
- Apoyo a estudiantes turcoparlantes: al compartir tokenizador bilingüe y contar con datasets turcos de conversación y cuentos, sirve para practicar lectura, responder preguntas de comprensión y mantener conversaciones de apoyo en turco.
- Prototipado de chatbots embebidos: su tamaño reducido (menos de 100 MB en F16) permite integrarlo en aplicaciones web o de escritorio como componente de generación de texto sin infraestructura de GPU.
- Generación de código asistida en local: los datasets de instrucciones de código del entrenamiento permiten usarlo para sugerencias y explicaciones de fragmentos en un editor, siempre con validación humana dado su tamaño.
- Demostración educativa de entrenamiento desde cero: útil para investigadores y docentes que quieran estudiar una arquitectura personalizada (Echo, Helm, Sense) con pesos, manifiestos y hashes SHA-256 publicados y verificables.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son evaluaciones internas del proyecto, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Evaluación | Franok 2 | Franok 2 Logic | Franok 0.8 |
|---|---|---|---|
| Turnos superados con capa de app 2.1 (152 turnos calificados, 64 conversaciones retenidas) | 92 | 90 | 95 |
| Turnos superados con capa 2.2 sola | 93 | 88 | 94 |
| Turnos superados con Thread | 92 | 96 | 97 |
| eval/app de un solo turno | 123/180 | 126/180 | no disponible |

Thread lee correctamente el acto de conversación en el 79,4% de 2.704 ventanas de entrenamiento retenidas y etiqueta los tokens arrastrados con F1 de 0,49. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU dedicada; los pesos ocupan entre 37,7 MB (Q4) y 98,4 MB (F16) por modelo, por lo que la inferencia cabe en memoria de sistema o en memoria del navegador.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU en navegador (WebAssembly) o en escritorio Ubuntu.
- Cabe en cualquier GPU consumer y en equipos sin GPU; no se especifican requisitos mínimos de CPU o RAM más allá del tamaño de los pesos.
- Opciones de despliegue: aplicación web en franok.yunusemrevurgun.com, instalador .deb para Ubuntu (franok_2.0.0_amd64.deb) y código fuente en GitHub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato de pesos propio (franok-echo-v4).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| Franok 2.0.0 (Franok 2 / Logic) | 49,2 M por modelo | no disponible | en, tr | MIT | Navegador (WASM), app Ubuntu |
| SmolLM2-135M (HuggingFaceTB) | 135 M | 8.192 tokens (referencia pública) | en (principalmente) | Apache 2.0 | llama.cpp, transformers, etc. |
| Qwen2.5-0.5B | 494 M | 32.768 tokens (referencia pública) | multilingüe | Apache 2.0 | vLLM, llama.cpp, Ollama |

La comparación se ofrece como referencia de categoría (modelos pequeños de generación de texto); los datos de SmolLM2 y Qwen2.5 corresponden a especificaciones públicas habituales y no a una evaluación conjunta con Franok. Franok se distingue por su tamaño mucho menor, su enfoque bilingüe inglés-turco y su despliegue en el cliente, mientras que los alternativos ofrecen mayor capacidad, contexto documentado y ecosistema de herramientas estándar.

## Limitaciones y advertencias

- Modelo experimental y de muy pequeño tamaño (49,2 M de parámetros): su conocimiento factual y su capacidad de razonamiento son limitados en comparación con modelos de mayor escala.
- Las propias notas del autor indican que las reescrituras creativas siguen siendo débiles y que el conocimiento subyacente de los modelos no ha cambiado entre versiones.
- Riesgo elevado de alucinación en respuestas factuales, especialmente fuera de los dominios cubiertos por el entrenamiento.
- Cobertura lingüística restringida a inglés y turco; no se garantiza un comportamiento correcto en otros idiomas.
- Longitud de contexto no documentada; el uso en conversaciones largas depende de la capa de aplicación y de Thread, no de una ventana de contexto amplia verificada.
- Sesgos conocidos: no documentados en la información disponible; al entrenar sobre corpus web y conversacionales, es previsible que herede sesgos de esas fuentes.
- Formato de pesos propietario (franok-echo-v4) sin soporte documentado en herramientas estándar de inferencia, lo que limita su integración en pipelines convencionales.
- Licencia MIT para los pesos, permisiva para uso comercial, pero sin garantías del autor sobre idoneidad en producción.
- No se declaran capacidades de tool calling, agentes, visión ni audio; no deben asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunusemrejr/Franok
- Chat en navegador: https://franok.yunusemrevurgun.com/
- Instalador para Ubuntu: https://franok.yunusemrevurgun.com/downloads/ubuntu
- Código fuente en GitHub: https://github.com/yunusemrejr/Franok
- Release v2.0.0 (binario .deb): https://github.com/yunusemrejr/Franok/releases/tag/v2.0.0
- Notas de la versión 2.0.0: https://github.com/yunusemrejr/Franok/blob/v2.0.0/docs/releases/2.0.0.md
- Notas de la versión 2.2.0: https://github.com/yunusemrejr/Franok/blob/main/docs/releases/2.2.0.md
- Guía de Thread: https://github.com/yunusemrejr/Franok/blob/main/docs/thread.md
- Carpeta de pesos v2.0.0: https://huggingface.co/yunusemrejr/Franok/tree/main/releases/v2.0.0
- Revisiones anteriores: https://huggingface.co/yunusemrejr/Franok/tree/v0.8.0 (y v0.3.0, v0.4.0, v0.6.0, v0.7.0)
