# tokenaii/Horus-Cyber-Nano-1.2

## Resumen

Horus Cyber Nano 1.2 es un modelo multimodal de TokenAI especializado en seguridad defensiva: revision de codigo seguro, analisis de vulnerabilidades, razonamiento de red team autorizado, flujos de trabajo en terminal y comprension tecnica de imagenes (capturas de pantalla, imagenes de codigo). Acepta texto e imagenes como entrada y produce texto, y se presenta como un modelo especializado para ingenieria con carga de seguridad, no como un asistente de proposito general.

Segun los metadatos de Hugging Face, el checkpoint contiene 16.407.656.048 parametros en safetensors (aproximadamente 16,4 mil millones) y el repositorio ocupa 32,8 GB, lo que es coherente con pesos en bf16. El pipeline declarado es image-text-to-text y la libreria transformers, con arquitectura etiquetada como kimi_vl y mixtura de expertos (MoE) en las tags de la model card. Deriva por fine-tuning del modelo tokenaii/Horus-Cyber-Nano-1.0.

El modelo es relevante ahora porque combina tres capacidades poco habituales en un mismo checkpoint: vision para interpretar capturas y codigo en imagen, razonamiento multi-paso con tool calling para flujos de terminal, y un ajuste especifico en ciberseguridad. No obstante, la propia model card advierte de que el repositorio esta en desarrollo activo y que pesos, especificaciones tecnicas, benchmarks y guias de despliegue se publicaran con el lanzamiento oficial de la version 1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mixtura de expertos (MoE), etiqueta de arquitectura kimi_vl |
| Parametros totales | 16.407.656.048 (segun safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; existe repositorio GGUF oficial (tokenaii/Horus-Cyber-Nano-1.2-GGUF) |
| Idiomas soportados | Ingles (declarado en metadatos y model card); las tags incluyen arabe y bilingue, pero el campo language solo lista en |
| Licencia | tokenai-custom-license (TokenAI Custom License, enlazada en https://tokenai.llc/) |
| Formato de pesos | safetensors (bf16, PyTorch); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

La model card describe el modelo como multimodal con entrada de texto e imagen y salida de texto, construido sobre una arquitectura etiquetada como kimi_vl y con mixtura de expertos segun las tags del repositorio. El numero total de parametros (16,4 mil millones) es el unico dato cuantitativo de arquitectura disponible; no se publican el numero de parametros activos, el numero de expertos, la longitud de contexto ni el diseno exacto del codificador visual.

En cuanto al entrenamiento, el pipeline uso el dataset publico The Forge Reasoning (tokenaii/the-forge-reasoning) para la etapa amplia de supervised fine-tuning de razonamiento, normalizado al formato de razonamiento nativo del modelo y deduplicado por pregunta normalizada antes del entrenamiento. Otras etapas emplearon datasets internos de TokenAI de ciberseguridad, codigo, matematicas, tool calling e identidad. Las tags indican uso de Unsloth y LoRA junto con SFT sobre el modelo base Horus-Cyber-Nano-1.0. No se especifican el volumen de tokens, la composicion detallada del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Revision de codigo seguro: analisis de codigo fuente en busca de debilidades de seguridad, explicacion de causas raiz y propuesta de remediaciones.
- Analisis de vulnerabilidades y triaje con orientacion a la remediacion.
- Razonamiento de red team autorizado: descomposicion de tareas de pruebas de seguridad en pasos estructurados, hipotesis y analisis orientado a evidencias.
- Flujos de terminal y herramientas: comprension de tareas de linea de comandos, propuesta de comandos, interpretacion de salidas y soporte de flujos multi-paso con estado del sistema.
- Tool calling y function calling (declarado en las tags del modelo).
- Razonamiento multi-paso con chain-of-thought y etiquetas think en el formato nativo de razonamiento.
- Vision para ciberseguridad: lectura de capturas de pantalla, imagenes de codigo y capturas de terminal para extraer detalles tecnicos y convertirlos en analisis textual.
- Generacion de texto conversacional e instruction-tuned.
- Capacidades multilingues: ingles declarado; las tags mencionan arabe y bilinguismo, sin confirmacion en el campo de idiomas.

## Casos de uso

- Revision de codigo en pipelines de CI/CD: el modelo puede analizar diffs o ficheros completos y generar informes de debilidades con causa raiz y parche sugerido, integrándose como paso de revision automatizada antes del merge.
- Triaje de vulnerabilidades: dado un aviso o un fragmento de codigo afectado, el modelo estructura el analisis en impacto, condiciones de explotacion y ruta de remediacion, apoyandose en su ajuste especifico en seguridad.
- Analisis de capturas de terminal en soporte tecnico: un analista sube una captura de pantalla de una sesion y el modelo extrae comandos, errores y estado del sistema para proponer siguientes pasos, gracias a su entrada multimodal.
- Asistencia en pruebas de penetracion autorizadas: descomposicion de un alcance de pruebas en hipotesis y pasos verificables dentro de entornos controlados, con razonamiento multi-paso y uso de herramientas.
- Automatizacion de tareas de terminal: el modelo propone comandos, interpreta su salida y encadena pasos en flujos de investigacion, aprovechando tool calling para interactuar con el entorno.
- Revision de imagenes de codigo en documentacion o tickets: conversion de capturas de codigo embebidas en informes en analisis textual accionable, util en equipos que reciben evidencia en imagen.
- Formacion y concienciacion en seguridad: generacion de explicaciones de patrones de codigo inseguro y de sus remediaciones a partir de ejemplos de codigo o capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks se publicaran con el lanzamiento oficial de la version 1.2.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 33 GB solo para pesos (16,4 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV; se necesita al menos una GPU de 40-48 GB para inferencia comoda sin cuantizar.
- Cuantizacion: el repositorio GGUF oficial permite reducir requisitos; en Q8 se estiman aproximadamente 17-18 GB y en Q4 aproximadamente 9-10 GB, aunque no se publican tamanos exactos de los ficheros.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para bf16; en consumer, RTX 4090 (24 GB) solo con cuantizacion agresiva y posible offload, y GPUs de 32 GB o mas para cuantizaciones intermedias.
- Despliegue: transformers para el checkpoint nativo; llama.cpp u Ollama para los GGUF; vLLM o TGI si se confirma soporte de la arquitectura kimi_vl con MoE (no documentado en la informacion disponible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Horus Cyber Nano 1.2 | 16,4 mil millones | no disponible | Multimodal, ciberseguridad, MoE | TokenAI Custom License | Hugging Face (safetensors y GGUF) |
| Modelos generalistas de ~14-20 mil millones (p. ej. Qwen o Llama de ese rango) | 14-20 mil millones | 32k-128k en sus variantes recientes | Proposito general, texto (algunos con vision) | Apache 2.0 o licencias comunitarias | Amplia, con ecosistema de cuantizaciones |
| Modelos especializados en seguridad de menor tamano | 7-8 mil millones tipicamente | variable | Revision de codigo y seguridad | variable | variable |

No se dispone de datos de rendimiento del modelo ni de comparaciones publicadas por el autor, por lo que la comparativa se limita a parametros, licencia y disponibilidad. Los datos de contexto y benchmarks de los modelos alternativos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Repositorio en desarrollo activo: la model card advierte de que pesos, especificaciones y guias de despliegue definitivas se publicaran con el lanzamiento oficial de la 1.2; el estado actual puede cambiar.
- Ausencia total de benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas con datos verificables.
- Licencia personalizada (TokenAI Custom License): es necesario revisar los terminos en https://tokenai.llc/ antes de cualquier uso comercial; no es una licencia open source estandar.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente critico en analisis de vulnerabilidades donde una conclusion erronea puede llevar a falsos negativos de seguridad.
- Idiomas: solo el ingles esta declarado oficialmente; el soporte de arabe aparece en tags pero no en el campo de idiomas, por lo que su calidad no esta garantizada.
- Uso previsto restringido a analisis de seguridad autorizado y defensivo; el modelo no debe emplearse para actividades ofensivas no autorizadas.
- Longitud de contexto y parametros activos no publicados, lo que impide planificar cargas de trabajo de contexto largo con precision.
- Al ser un fine-tuning de un modelo base propio (Horus-Cyber-Nano 1.0), hereda los sesgos y limitaciones de dicho modelo, no documentados en la informacion disponible.
- El ajuste en dominios internos de TokenAI (ciberseguridad, identidad) puede introducir sesgos de estilo o de terminologia no evaluados externamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tokenaii/Horus-Cyber-Nano-1.2
- Repositorio GGUF: https://huggingface.co/tokenaii/Horus-Cyber-Nano-1.2-GGUF
- Pagina tecnica oficial: https://tokenai.llc/models/horus-cyber-nano1.2
- Sitio web de TokenAI: https://tokenai.llc/
- Perfil de TokenAI en Hugging Face: https://huggingface.co/tokenaii
- Dataset The Forge Reasoning: https://huggingface.co/datasets/tokenaii/the-forge-reasoning
- Modelo base: https://huggingface.co/tokenaii/Horus-Cyber-Nano-1.0
- Contacto: info@tokenai.llc
