# spentfor/spentfor-intelligence

## Resumen

Spentfor Intelligence es un modelo conversacional de tipo asistente para dispositivos moviles, publicado por el usuario spentfor en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un ajuste fino (fine-tuning) del modelo Qwen2.5-0.5B-Instruct orientado a ejecutarse integramente en el telefono del usuario, sin llamadas a la nube, dentro de la aplicacion Spentfor.

El artefacto distribuido es un unico fichero GGUF cuantizado en 4 bits con el esquema Q4_K_M, de aproximadamente 97,8 MB, lo que lo hace viable para inferencia local en hardware movil de gama media. Los metadatos del Hub indican 494.032.768 parametros de pesos completos, coherentes con la arquitectura de 0,5 mil millones de parametros de Qwen2.5-0.5B-Instruct.

Su relevancia actual radica en el patron de despliegue: un asistente conversacional pequeno, privado por diseno y distribuido como un unico fichero GGUF descargable bajo demanda. No obstante, la informacion publicada es muy escasa: la model card no documenta datos de entrenamiento, benchmarks ni idiomas soportados, y el repositorio acumula 873 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tuning de Qwen2.5-0.5B-Instruct; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 494.032.768 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 4 bits); no se publican otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen2.5-0.5b-instruct-q4_k_m.gguf`, 97.813.216 bytes) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un ajuste fino de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. No se documenta en la model card el proceso de entrenamiento: no hay datos sobre numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni hiperparametros del fine-tuning.

El unico detalle tecnico explicito de la model card es que la lectura de texto de capturas de pantalla y de textos fijados (pin text) se realiza mediante OCR 100 % offline en el dispositivo, no mediante capacidades multimodales del modelo. El modelo se distribuye exclusivamente en formato GGUF cuantizado a 4 bits (Q4_K_M), lo que sugiere que el fine-tuning se realizo sobre el modelo base y posteriormente se convirtio y cuantizo para despliegue en movil. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en espanol e ingles (idiomas no confirmados en la informacion proporcionada).
- Asistente integrado en la aplicacion Spentfor, orientado a conversaciones de uso cotidiano en el telefono.
- Ejecucion 100 % local en el dispositivo, sin llamadas a la nube ni envio de datos personales al repositorio.
- Lectura de texto de capturas de pantalla y textos fijados mediante OCR offline en el dispositivo (funcionalidad de la aplicacion, no del modelo).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta capacidad de vision, audio ni multimodalidad en el modelo.

## Casos de uso

- Asistente conversacional en aplicaciones moviles: el modelo se descarga una sola vez cuando el usuario activa la funcion y responde en local, lo que permite conversaciones privadas sin enviar datos a servidores externos.
- Gestion de gastos personales dentro de la app Spentfor: al ser un fine-tuning especifico para la aplicacion, puede interpretar consultas del usuario sobre sus finanzas y responder en el contexto de la interfaz.
- Extraccion de informacion de capturas de pantalla: combinado con el OCR offline de la aplicacion, el modelo puede resumir o responder preguntas sobre el texto extraido de recibos o capturas.
- Despliegue en dispositivos sin conectividad: al caber en un fichero de 97,8 MB, es adecuado para escenarios con conectividad intermitente o sin red, donde no es posible usar APIs en la nube.
- Prototipado de asistentes privados: sirve como base para desarrolladores que quieran integrar un asistente local en aplicaciones Android o iOS mediante llama.cpp u otros runtimes GGUF.
- Clasificacion y resumen de texto corto en el dispositivo: tareas de procesamiento de lenguaje natural de baja latencia que no requieren modelos de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 100-200 MB para el fichero Q4_K_M de 97,8 MB, mas el overhead del runtime (estimacion basada en el tamano del fichero; no confirmada por el autor).
- GPU recomendadas: no disponible. El modelo esta disenado para CPU/GPU integrada de telefonos moviles.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna; tambien en CPU de movil y de escritorio.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la model card no especifica runtime concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spentfor Intelligence | 494 M | No disponible | Apache 2.0 | GGUF Q4_K_M | Fine-tuning de Qwen2.5-0.5B-Instruct para uso on-device |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (segun documentacion publica del modelo base) | Apache 2.0 | Safetensors, GGUF | Modelo base generalista; contexto segun documentacion oficial de Qwen |
| Llama 3.2 1B Instruct | 1,2 B | 128 000 tokens (segun documentacion publica) | Llama 3.2 Community License | Safetensors, GGUF | Mayor tamano y contexto; licencia con restricciones comerciales |
| Gemma 2 2B | 2,6 B | 8 192 tokens (segun documentacion publica) | Gemma Terms of Use | Safetensors, GGUF | Mayor capacidad pero requiere mas memoria; licencia con terminos especificos |

Nota: los datos de los modelos comparables provienen de documentacion publica de sus respectivos autores y no de la informacion proporcionada para este modelo; se incluyen solo como referencia orientativa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.
- Riesgo de alucinacion: al tratarse de un modelo de 0,5 mil millones de parametros, la probabilidad de respuestas incorrectas o inventadas es alta, especialmente en tareas de razonamiento o conocimiento factual.
- Contexto e idiomas: no se publica la longitud de contexto efectiva tras el fine-tuning ni los idiomas soportados; no debe asumirse que conserve las capacidades multilingues del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tiene su propia licencia Apache 2.0, por lo que no hay conflicto conocido.
- Caveat para produccion: el modelo esta especializado en la aplicacion Spentfor; su comportamiento fuera de ese dominio no esta documentado ni evaluado.
- No se documenta el proceso de entrenamiento ni el dataset, lo que dificulta auditar su comportamiento.
- El repositorio tiene 0 likes y 873 descargas, con una model card muy escueta; la madurez del proyecto no esta contrastada.

## Enlaces

- Hugging Face: https://huggingface.co/spentfor/spentfor-intelligence
- Modelo base de referencia (Qwen2.5-0.5B-Instruct): no se incluye enlace en la informacion proporcionada
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada
