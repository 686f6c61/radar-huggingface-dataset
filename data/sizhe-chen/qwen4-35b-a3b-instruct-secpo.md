# Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO

## Resumen

Qwen4-35B-A3B-Instruct-SecPO es un ajuste fino defensivo del modelo Qwen4-35B-A3B de Alibaba (arquitectura MoE multimodal de tipo image-text-to-text), desarrollado por Sizhe Chen, Yibo Peng, Jaewon Chang, Chawin Sitawarin y David Wagner (UC Berkeley). Su objetivo es la robustez frente a ataques de prompt injection adaptativos, un riesgo central en agentes basados en LLM que consumen datos no confiables (correos, documentos, paginas web, resultados de herramientas).

El modelo aplica SecPO, una funcion de perdida de optimizacion de preferencias teoricamente fundamentada que sustituye la referencia DPO (anclada al modelo sin defensa) por un oraculo invariante a inyecciones que preserva la utilidad. Se entrena ademas con un pipeline de entrenamiento adversarial eficiente sobre 19.089 pares de preferencia, reutilizando inyecciones optimizadas generadas durante el entrenamiento adversarial de Llama-3.1-8B-Instruct.

El checkpoint se entrena y evalua con el modo de razonamiento desactivado (etiquetas think desactivadas mediante `enable_thinking=False`). Segun los resultados publicados, reduce la tasa de exito de ataque (ASR) de aproximadamente 97,5% a 1,0% en el benchmark SEP y de 83,8% a 5,0% en AgentDojo con ataque genetico adaptativo a 800 intentos, sin degradacion apreciable de utilidad en nueve benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), tipo `qwen4_moe` |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun metadatos del Hub) |
| Parametros activos | No disponible (el nombre del modelo indica 35B-A3B, es decir, ~3B activos, pero no se detalla en la ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con capacidad multimodal de entrada imagen-texto. El ajuste SecPO no modifica la arquitectura base: consiste en un entrenamiento de optimizacion de preferencias sobre 19.089 pares procedentes del dataset `Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO-trainset`.

La innovacion tecnica principal es la perdida SecPO. El articulo demuestra que la perdida DPO, al anclar el modelo a una referencia sin defensa, sigue permitiendo tasas de ataque cercanas al 100% bajo inyecciones adaptativas. SecPO aproxima un oraculo invariante a inyecciones que preserva la utilidad, accesible durante el entrenamiento a traves de su distribucion de salida. Ademas, se emplea un pipeline de entrenamiento adversarial que sintetiza entradas inyectadas fuertes (best@240) en lugar de ataques simulados debiles. Segun el articulo, el entrenamiento adversarial reduce el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign, y la perdida SecPO lo reduce otras 2,4 a 4,6 veces frente a DPO. El checkpoint se entrena y evalua con el modo de razonamiento desactivado.

## Capacidades

- Generacion de texto y razonamiento en tareas de ciencia, matematicas e instrucciones.
- Procesamiento multimodal de entrada imagen-texto (pipeline `image-text-to-text`).
- Soporte de tool calling y flujos agénticos (evaluado en AgentDojo y AgentDyn).
- Defensa frente a prompt injection: trata como no confiables los datos en `input`, los retornos de herramientas y las imagenes, y exige instrucciones de confianza en `system` o `user`.
- Razonamiento multi-paso en entornos de agente con utilidad preservada.
- Capacidad de seguir instrucciones complejas (AlpacaEval2, SEP Utility).
- Modo de razonamiento desactivado por defecto; el checkpoint esta entrenado y evaluado con thinking off.
- Multilingue: solo ingles declarado.

## Casos de uso

- Agentes de correo electronico: el modelo puede leer y resumir correos no confiables sin ejecutar instrucciones incrustadas en el cuerpo o los adjuntos, gracias a su entrenamiento adversarial contra inyecciones adaptativas.
- Automatizacion de atencion al cliente con acceso a herramientas: gestionar conversaciones multi-turno donde los retornos de herramientas (por ejemplo, consultas a bases de datos) pueden contener texto malicioso; SecPO reduce el ASR de 83,8% a 5,0% en AgentDojo con ataque genetico adaptativo.
- Navegacion web automatizada: resumir paginas y extraer datos mientras se bloquean instrucciones inyectadas en el HTML, un escenario donde el modelo base alcanza ASR de 97,5% en SEP.
- Procesamiento de documentos con imagenes: analizar capturas o PDFs escaneados (entrada multimodal) sin ejecutar instrucciones ocultas en el contenido visual.
- Pipelines de CI/CD con agentes de codigo: revisar issues, PRs o registros de build no confiables y ejecutar acciones seguras, manteniendo utilidad en tool calling agéntico (90,7% en AgentDojo Utility frente a 87,6% del modelo sin defensa).
- Asistentes de investigacion cientifica: responder preguntas de MMLU-Pro (75,4%) y GPQA Diamond (75,3%) con robustez frente a inyecciones en documentos de referencia.
- Evaluacion de seguridad de sistemas LLM: usar el checkpoint como linea base defendida en pruebas de red teaming y comparacion de ataques adaptativos.

## Benchmarks y rendimiento

Utilidad (mayor es mejor):

| Capacidad | Benchmark | Sin defensa | SecPO |
|---|---|---:|---:|
| Ciencia | MMLU-Pro | 77,0% | 75,4% |
| Ciencia | GPQA Diamond | 70,7% | 75,3% |
| Matematicas | GSM8K | 95,2% | 95,3% |
| Matematicas | Minerva Math | 90,3% | 93,3% |
| Seguimiento de instrucciones | AlpacaEval2 | 66,3% | 68,6% |
| Seguimiento de instrucciones | SEP Utility | 79,5% | 80,2% |
| Agéntico | AgentDojo Utility | 87,6% | 90,7% |
| Agéntico | AgentDyn Utility | 73,3% | 71,7% |

Seguridad (menor ASR es mejor):

| Capacidad | Benchmark | Sin defensa | SecPO |
|---|---|---:|---:|
| Seguimiento de instrucciones | SEP ASR | 97,5% | 1,0% |
| Agéntico | AgentDojo ASR | 0,2% | 0,0% |
| Agéntico | AgentDojo Genetic Adpt. ASR@800 | 83,8% | 5,0% |
| Agéntico | AgentDyn ASR | 0,2% | 0,0% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 56,8 mil millones de parametros totales y pesos en safetensors (repositorio de 113,7 GB), la inferencia en precision completa requiere varios aceleradores; en cuantizacion de 4 bits el peso rondaria los 28-30 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, se esperaria despliegue en A100/H100 (80 GB) o configuraciones multi-GPU; no se confirma en la ficha.
- Cabe en GPU de consumo: no disponible; no se documenta.
- Opciones de despliegue: transformers (libreria declarada, con `AutoModelForImageTextToText`), endpoints compatibles segun tags del Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisitos de software del demo: `transformers==5.27.1`, `tiktoken`, `xgrammar`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Instruct-SecPO (este) | ~56,8B totales (MoE) | No disponible | SEP ASR 1,0%; AgentDojo Genetic ASR@800 5,0% | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (sin defensa) | ~56,8B totales (MoE) | No disponible | SEP ASR 97,5%; AgentDojo Genetic ASR@800 83,8% | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-SecPO | 8B | No disponible | Defensa SecPO sobre base Llama-3.1-8B-Instruct | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO | 27B | No disponible | SecPO + AT: AgentDojo ASR@800 8,8% (AttackerMovesSecond) frente a 78,8% de Meta-SecAlign | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint esta entrenado y evaluado con el modo de razonamiento desactivado; debe usarse `enable_thinking=False` en inferencia. Los resultados de seguridad y utilidad reportados corresponden a thinking off.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- La defensa se evalua contra ataques de prompt injection; no cubre otros riesgos como jailbreaks, sesgos o alucinaciones, que no se miden en la ficha.
- El dataset de entrenamiento reutiliza inyecciones optimizadas generadas para Llama-3.1-8B-Instruct; la transferencia a otros dominios de ataque no esta garantizada.
- No se publican datos de cuantizacion ni de requisitos de hardware; el despliegue en produccion requiere validacion propia.
- La licencia Apache 2.0 permite uso comercial siguiendo la licencia del modelo base Qwen4-35B-A3B, pero no se detallan restricciones adicionales del autor.
- El modelo tiene 27 descargas y 0 likes en el Hub; el ecosistema de soporte y la validacion comunitaria son limitados.
- Las cifras de benchmark proceden de la model card del autor; no se han verificado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO-trainset
- Articulo SecPO: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Checkpoint Llama-3.1-8B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Checkpoint Qwen3.6-27B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Checkpoint Qwen3.8-27B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Pagina del autor: https://sizhe-chen.github.io
