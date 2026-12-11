# SynhalaAI/Tharushi-Gemma4-E2B

## Resumen

Tharushi-Gemma4-E2B es un ajuste fino (fine-tune) del modelo multimodal Gemma 4 E2B en su variante instructiva cuantizada en 4 bits, publicado por el colectivo SynhalaAI. El modelo parte de `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una distribucion optimizada para entrenamiento eficiente con Unsloth, y se especializa en conversacion image-text-to-text con soporte declarado de ingles (en) y cingales (si). Su proposito es ofrecer un asistente multimodal conversacional capaz de procesar imagenes y texto en un pipeline unico, con enfasis en la comunidad de habla cingalesa.

La relevancia de este lanzamiento radica en dos factores. Primero, adapta un modelo de la familia Gemma 4 (arquitectura transformer multimodal de Google DeepMind) a un idioma de bajos recursos como el cingales, un caso de uso poco cubierto en el ecosistema open source. Segundo, se distribuye con pesos en safetensors y es compatible con text-generation-inference y endpoints, lo que facilita su despliegue en infraestructura estandar. El acceso es restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.

Con 132 descargas y 1 like en el momento de la consulta, se trata de un modelo de nicho, con documentacion limitada y sin resultados de benchmarks publicados en la informacion disponible. Su valor principal es la especializacion linguistica y multimodal, no el rendimiento bruto frente a modelos frontier.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Gemma 4 |
| Parametros totales | no disponible (la variante E2B de Gemma 4 corresponde a la gama eficiente; cifra exacta no confirmada en la informacion proporcionada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit; el fine-tune se publica en safetensors (cuantizaciones adicionales no disponibles) |
| Idiomas soportados | Ingles (en), cingales (si) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 en su variante E2B, un transformer multimodal disenado para entrada conjunta de imagen y texto. La base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` indica que el punto de partida es la version instructiva cuantizada en 4 bits con bitsandbytes, optimizada por Unsloth para reducir el coste de memoria durante el ajuste fino. El fine-tune de SynhalaAI se ha realizado sobre esta base, lo que sugiere el uso de tecnicas de entrenamiento eficiente en parametros (LoRA/QLoRA), aunque la model card no detalla la configuracion exacta.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas especificas del fine-tune (decodificacion especulativa, atencion lineal, etc.). La unica especializacion declarada es el soporte conversacional en ingles y cingales, lo que sugiere un dataset de ajuste orientado a dialogos y posiblemente a contenido visual con texto en cingales.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y cingales.
- Comprension de imagenes combinada con texto (image-text-to-text): descripcion, respuesta a preguntas sobre imagenes y dialogos guiados por contenido visual.
- Razonamiento basico y respuesta a instrucciones heredado de la variante instructiva de Gemma 4.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas a los idiomas declarados (en, si); no se documenta cobertura adicional.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Atencion al cliente en cingales: el modelo puede gestionar conversaciones multi-turno en cingales con contexto visual, por ejemplo para interpretar capturas de pantalla o fotografias de productos enviadas por el usuario y responder con instrucciones en su idioma.
- Digitalizacion de documentos con OCR asistido: dado un documento escaneado con texto en cingales, el modelo puede extraer y resumir el contenido en formato conversacional, util para administraciones y ONG que operan en Sri Lanka.
- Asistencia educativa bilingue: tutoria de estudiantes cingaleses que estudian en ingles, con capacidad de explicar conceptos a partir de diagramas o figuras enviadas como imagen.
- Accesibilidad para personas con discapacidad visual: descripcion de imagenes en cingales para usuarios que necesitan apoyo en su lengua materna, integrado en aplicaciones moviles.
- Moderacion y etiquetado de contenido multimodal: clasificacion y descripcion de imagenes con texto en cingales en pipelines de anotacion, aprovechando la entrada image-text-to-text.
- Prototipado de asistentes de salud o agricultura: respuestas guiadas por imagenes (por ejemplo, fotos de cultivos o sintomas) en cingales, con la advertencia de que requiere validacion humana por el riesgo de alucinacion.
- Investigacion en NLP de bajos recursos: base para experimentos de adaptacion linguistica y evaluacion de modelos multimodales en cingales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un modelo de la gama E2B (eficiente) y con base en 4 bits, es probable que quepa en GPUs consumer de 8-12 GB, pero la cifra exacta no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponible. Para la variante bnb-4bit se requieren GPUs con soporte de bitsandbytes (serie RTX 30xx/40xx, A100, H100).
- Cabida en consumer GPU: probable en GPUs de gama media-alta, sin confirmacion oficial.
- Opciones de despliegue: transformers, text-generation-inference (tag declarado), endpoints compatibles. Compatibilidad con llama.cpp, Ollama o vLLM no confirmada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Tharushi-Gemma4-E2B | no disponible (gama E2B) | no disponible | en, si | no disponible | Gated |
| Gemma 4 E2B it (base) | gama E2B | no disponible | multilingue (amplio) | Gemma Terms | Publico |
| Modelos multimodales de bajos recursos para cingales | no disponible | no disponible | si, en | variable | Variable |

No se dispone de datos de rendimiento comparativo ni de modelos alternativos equivalentes documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; la licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido.
- Sesgos conocidos: no documentados; al derivar de Gemma 4, puede heredar sesgos del corpus original, agravados por el ajuste fino en un dominio linguistico concreto.
- Riesgo de alucinacion: alto en tareas de extraccion de texto o interpretacion de imagenes, especialmente en cingales, donde los datos de entrenamiento son escasos.
- Limitaciones de contexto e idioma: cobertura limitada a ingles y cingales; no se garantiza calidad en otros idiomas.
- Sin benchmarks publicados: no es posible evaluar su rendimiento frente a alternativas con datos objetivos.
- Documentacion escasa: la model card no detalla el dataset de entrenamiento, la configuracion de fine-tune ni las condiciones de uso, lo que dificulta la auditoria para produccion.
- Cuantizacion de base en 4 bits: puede degradar la calidad respecto al modelo original en tareas de precision (matematicas, codigo, OCR fino).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SynhalaAI/Tharushi-Gemma4-E2B
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentacion de Gemma: https://ai.google.dev/gemma
- Documentacion de text-generation-inference: https://github.com/huggingface/text-generation-inference
