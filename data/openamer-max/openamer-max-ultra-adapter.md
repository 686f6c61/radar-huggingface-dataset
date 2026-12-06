# openamer-max/openamer-max-ultra-adapter

## Resumen

OpenAmer-ultra es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen2.5-32B-Instruct, desarrollado por el proyecto OpenAmer. No se distribuye como un modelo autónomo: requiere fusionarse con la base Qwen2.5-32B-Instruct mediante `merge_and_unload()` y, para su despliegue en producción, convertirse a GGUF. Su propósito es servir como el nivel "ultra" (32B) de la familia OpenAmer, un asistente local-first orientado a la ejecución en escritorio sin dependencia de la nube ni de claves API.

El adaptador está afinado específicamente para el asistente OpenAmer Agent, que integra 126 herramientas, interfaz de escritorio, entrada por voz y control del navegador. Los idiomas declarados en la model card son alemán (de) y bosnio (bs), aunque el proyecto matriz afirma soportar 185 idiomas en su conjunto de seis modelos. La relevancia actual reside en su enfoque de privacidad: todo el procesamiento ocurre en local sobre el modelo base de 32B parámetros.

El adaptador ocupa 1,1 GB en el repositorio (solo los pesos LoRA), y la versión ya fusionada y cuantizada a Q4_K_M se publica por separado como openamer-max-ultra con un tamaño de 19,9 GB. La licencia es Apache-2.0, heredada de la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre transformer decoder-only (Qwen2.5-32B-Instruct) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; la base Qwen2.5-32B-Instruct tiene 32,5B aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Qwen2.5-32B-Instruct soporta hasta 131.072 tokens, pero el adaptador no lo especifica) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (f16); la version fusionada se publica en GGUF Q4_K_M (19,9 GB). Otras cuantizaciones no documentadas |
| Idiomas soportados | Aleman (de), bosnio (bs) declarados; el proyecto matriz afirma 185 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para la version fusionada |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 aplicado sobre los módulos `up_proj`, `o_proj`, `gate_proj`, `down_proj`, `q_proj`, `v_proj` y `k_proj` del transformer Qwen2.5-32B-Instruct. Esto cubre tanto las proyecciones de atención como las del bloque MLP, lo que permite un ajuste relativamente amplio de la representación interna sin modificar los pesos originales. El modelo base Qwen2.5-32B-Instruct es un transformer decoder-only denso de aproximadamente 32,5B parámetros, con atención de múltiples cabezas y ventana de contexto nativa de hasta 131.072 tokens (aunque el adaptador no documenta si preserva esa longitud).

No se proporcionan detalles sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO en el ajuste del adaptador. La model card únicamente reporta una evaluación sobre un conjunto congelado de 45 casos de preguntas de producto, con un resultado de 41/45 (91,1 %). El conjunto de evaluación está publicado como openamer-max-benchmark y los scripts de medición en el repositorio openamer-max/models de GitHub. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en alemán y bosnio, orientada a preguntas de producto y atención al usuario.
- Integración con el asistente OpenAmer Agent: 126 herramientas, control de escritorio, entrada por voz y control del navegador (según la model card).
- Ejecución local-first: el modelo está diseñado para funcionar con Ollama sin conexión a la nube ni claves API.
- Soporte multilingüe amplio a nivel de proyecto (185 idiomas declarados para la familia completa), aunque el adaptador concreto solo declara de y bs.
- Capacidad de fusionarse con la base Qwen2.5-32B-Instruct y convertirse a GGUF para despliegue en llama.cpp/Ollama.
- No se documentan capacidades de tool calling estructurado, agentes multi-paso, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente de escritorio local para usuarios de habla alemana y bosnia: el adaptador, fusionado con Qwen2.5-32B-Instruct y cuantizado a Q4_K_M, se ejecuta con Ollama en un equipo de escritorio sin enviar datos a la nube, lo que encaja con el enfoque de privacidad del proyecto.
- Respuesta a preguntas de producto en entornos comerciales: el conjunto de evaluación de 45 casos de preguntas de producto sugiere un ajuste específico para soporte de producto; puede desplegarse en un chatbot interno que consulte catálogos y fichas técnicas.
- Automatización de tareas de escritorio: mediante la integración con OpenAmer Agent, el modelo puede invocar las 126 herramientas del asistente para controlar aplicaciones, gestionar archivos o navegar por la web.
- Asistencia por voz en local: combinado con la entrada por voz del agente, sirve para dictado y comandos hablados en alemán o bosnio sin depender de servicios de transcripción en la nube.
- Prototipado de asistentes regionales: para desarrolladores que necesiten un modelo afinado en alemán y bosnio con licencia Apache-2.0, el adaptador permite partir de una base sólida de 32B y ajustar el comportamiento conversacional.
- Investigación sobre adaptadores LoRA: el adaptador sirve como caso de estudio de un LoRA de rango 32 sobre siete módulos de proyección, con conjunto de evaluación y scripts públicos para reproducir la medición.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Preguntas de producto (45 casos congelados) | 41/45 (91,1 %) | Conjunto openamer-max-benchmark; scripts en openamer-max/models |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA por sí solo ocupa 1,1 GB, pero no es ejecutable sin fusionarse con la base Qwen2.5-32B-Instruct.
- La versión fusionada y cuantizada a Q4_K_M pesa 19,9 GB, por lo que requiere al menos 20 GB de VRAM o de memoria unificada para cargarse en GPU.
- GPU recomendadas: A100 40GB/80GB, H100, RTX 4090 (24 GB, justo para Q4_K_M), RTX 3090 (24 GB). En GPUs de 16 GB no cabe la versión Q4_K_M completa.
- En consumer GPU: cabe en RTX 4090 y RTX 3090 a Q4_K_M; en equipos con 32 GB de RAM puede ejecutarse en CPU con llama.cpp, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama (integrado en el asistente OpenAmer), y potencialmente vLLM o TGI tras convertir la versión fusionada a los formatos correspondientes.
- No se proporcionan datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenAmer-ultra (adaptador) | LoRA sobre 32B | No disponible | Apache-2.0 | safetensors / GGUF Q4_K_M | Afinado en de y bs; 91,1 % en 45 casos de producto |
| Qwen2.5-32B-Instruct (base) | ~32,5B | 131.072 tokens | Apache-2.0 | safetensors, GGUF | Modelo base sin el ajuste de OpenAmer |
| Modelos de 32B comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de benchmarks comparables en la información proporcionada |

## Limitaciones y advertencias

- El adaptador no es ejecutable de forma autónoma: debe fusionarse con Qwen2.5-32B-Instruct y convertirse a GGUF para su despliegue.
- Solo se declaran los idiomas alemán y bosnio; el rendimiento en otros idiomas no está verificado para este adaptador concreto.
- La evaluación se limita a 45 casos de preguntas de producto; no hay evidencia publicada sobre MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Riesgo de alucinación inherente al modelo base Qwen2.5-32B-Instruct, no cuantificado en la model card.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de la base Qwen2.5-32B-Instruct (también Apache-2.0 según la model card).
- El repositorio incluye enlaces a un instalador de Windows y a una campaña de donaciones; son contenidos del autor y no forman parte del modelo en sí.
- El tamaño de la versión fusionada (19,9 GB en Q4_K_M) limita su despliegue a equipos con suficiente VRAM o memoria unificada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/openamer-max/openamer-max-ultra-adapter
- Versión fusionada en GGUF: https://huggingface.co/openamer-max/openamer-max-ultra
- Conjunto de evaluación: https://huggingface.co/datasets/openamer-max/openamer-max-benchmark
- Repositorio de scripts de medición: https://github.com/openamer-max/models
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Instalador de OpenAmer Agent (Windows): https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Grupo de Facebook del proyecto: https://www.facebook.com/groups/1862788325147358/
