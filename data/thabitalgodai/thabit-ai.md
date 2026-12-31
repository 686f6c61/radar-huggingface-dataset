# thabitalgodai/thabit-ai

## Resumen
Thabit AI es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por el autor thabitalgodai y orientado a dos dominios concretos: el idioma arabe y la programacion (especialmente Android, Java, XML, Python y Sketchware). El modelo se publica unicamente en formato GGUF cuantizado en Q4_K_M (aproximadamente 941 MB), pensado para ejecutarse de forma local y sin conexion en dispositivos moviles mediante aplicaciones como PocketPal AI o una app propia del creador.

El problema que aborda es el de disponer de un asistente conversacional pequeno que responda en arabe con competencia practica sobre programacion movil, manteniendo ademas capacidad para preguntas generales, dialecto coloquial arabe y reconocimiento de emociones. Su relevancia actual radica en su enfoque de despliegue en el borde (edge): un unico archivo GGUF con plantilla ChatML ya embebida y la identidad de Thabit AI integrada, sin requerir configuracion adicional.

Los metadatos del Hub indican 1.543.714.304 parametros totales, un tamano de repositorio de 1.0 GB y una ventana de contexto heredada de la generacion Qwen2.5, aunque este ultimo dato no se detalla en la informacion proporcionada. La version publicada es la v16 y el autor indica que el entrenamiento continua en versiones sucesivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Qwen2.5-1.5B-Instruct (detalles internos no disponibles) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5, sin confirmar por el autor) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica distribucion publicada, ~941 MB) |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5 mil millones de parametros, y aplica sobre el un ajuste fino adicional mediante LoRA, segun declara el autor en la model card. El entrenamiento se ha intensificado en dos ejes: corpus en arabe y contenido de programacion, con enfasis explicito en Android, Java, XML, Python y Sketchware.

No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion posteriores como RLHF o DPO sobre este ajuste. Tampoco se detallan hiperparametros del LoRA (rango, alpha, capas objetivo) ni la duracion del entrenamiento. La innovacion practica destacable no es arquitectonica sino de empaquetado: la plantilla de conversacion ChatML esta embebida directamente en el archivo GGUF junto con la identidad del asistente, lo que elimina la necesidad de configuraren una plantilla externa al desplegarlo.

## Capacidades
- Generacion de texto conversacional en arabe e ingles con plantilla ChatML.
- Asistencia en programacion orientada a desarrollo movil: Android, Java, XML, Python y Sketchware.
- Respuesta a preguntas de caracter general fuera del dominio de programacion.
- Comprension y respuesta en arabe coloquial (dialecto).
- Reconocimiento y respuesta a contenido emocional o de sentimiento expresado por el usuario.
- Ejecucion local sin conexion en dispositivos moviles mediante el archivo GGUF Q4_K_M.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible` del Hub) y con PocketPal AI.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Modo razonamiento explicito (etiquetas think): no documentado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Tutor de programacion Android en arabe: un estudiante puede plantear dudas sobre actividades, manifiesto o layout XML y recibir explicaciones y fragmentos de codigo en arabe, gracias al ajuste especifico recibido en Java, XML y Android.
- Asistente offline en zonas de baja conectividad: al empaquetarse como archivo GGUF de ~941 MB ejecutable en movil, el modelo permite consultas de codigo y preguntas generales sin conexion a internet, lo que resulta util en entornos rurales o de viaje.
- Generacion de esqueletos de proyecto en Sketchware: el ajuste en Sketchware permite solicitar plantillas de bloques, logica de componentes y estructuras de eventos en un entorno de desarrollo visual movil.
- Soporte conversacional en arabe coloquial: el modelo puede gestionar dialogos multi-turno con usuarios que escriben en dialecto, eliminando la rigidez del arabe estandar (MSA) en aplicaciones de atencion al publico arabohablante.
- Modulo de compania conversacional con deteccion emocional: su capacidad declarada de responder a emociones permite embarcarlo en una app de bienestar o acompanamiento que reconozca el tono del usuario y responda en consecuencia.
- Pruebas de concepto de asistentes locales para desarrolladores: por su tamano reducido y su licencia Apache-2.0, sirve como banco de pruebas rapido para integrar un LLM en pipelines de generacion y revision de codigo en entornos sin GPU dedicada.
- Educacion en programacion con corpus bilingue: puede utilizarse para ejercicios de traduccion tecnica arabe-ingles en contextos de programacion, apoyandose en sus dos idiomas declarados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con la cuantizacion Q4_K_M publicada (~941 MB), el modelo cabe en menos de 1.5 GB de memoria; una estimacion habitual para un 1.5B en Q4 ronda 1.0-1.5 GB de RAM/VRAM segun cargador y longitud de contexto (no confirmado por el autor).
- GPU recomendadas: no se especifica en la model card; por tamano, es apto para cualquier GPU consumer moderna, e incluso para inferencia en CPU o en movil.
- Cabe en GPU consumer: si, en GPUs integradas o dedicadas de gama de entrada con 4 GB o menos, y en dispositivos Android mediante PocketPal AI.
- Opciones de despliegue: PocketPal AI y la aplicacion propia Thabit AI son las documentadas; por ser GGUF, tecnicamente es compatible con cargadores de formatos GGUF en general, aunque no se listan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thabit AI (este) | 1.543.714.304 | no disponible | ar, en | Apache-2.0 | Hugging Face, GGUF Q4_K_M |
| Qwen/Qwen2.5-1.5B-Instruct (base) | ~1.5B | no disponible | multilingue | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Otros modelos ajustados en arabe de ~1.5B | no disponible | no disponible | ar, en | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria y enfoque (ajustes en arabe de ~1.5B con distribucion GGUF) no esta documentada en la informacion disponible; el unico punto de referencia solido es el modelo base Qwen2.5-1.5B-Instruct, del que Thabit AI hereda arquitectura, tamano y licencia, y al que anade especializacion en arabe y programacion movil.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar del base Qwen2.5, es razonable esperar los sesgos propios de su corpus de entrenamiento, pero no hay analisis publicado.
- Riesgo de alucinacion: al tratarse de un modelo de 1.5B con ajuste LoRA, la generacion de codigo y APIs puede incluir referencias inexistentes; no se aportan metricas de fidelidad.
- Limitaciones de contexto e idioma: solo se declaran arabe e ingles; no hay informacion publicada sobre longitud de contexto efectiva, cobertura dialectal completa ni rendimiento en arabe estandar formal.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificacion con atribucion; no obstante, el modelo deriva de Qwen2.5-1.5B-Instruct y conviene verificar las condiciones del base (tambien Apache-2.0 segun los metadatos).
- Madurez del proyecto: version v16 con entrenamiento en curso, 0 descargas y 0 likes en el momento de la consulta; no hay evaluacion independiente ni benchmarks publicados.
- Distribucion: solo existe un archivo cuantizado Q4_K_M; no se ofrecen pesos en safetensors ni cuantizaciones superiores para comparar perdida de calidad.
- Caveat de produccion: la identidad de Thabit AI y la plantilla ChatML estan embebidas en el GGUF, lo que limita la personalizacion del system prompt sin reentrenamiento o manipulacion del archivo.

## Enlaces
- Hugging Face: https://huggingface.co/thabitalgodai/thabit-ai
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- PocketPal AI (aplicacion de ejecucion mencionada por el autor): no disponible enlace directo en la informacion proporcionada
- Aplicacion Thabit AI (mencionada por el autor): no disponible enlace directo en la informacion proporcionada
- Repositorios, papers o demos adicionales: no disponibles en la informacion proporcionada
