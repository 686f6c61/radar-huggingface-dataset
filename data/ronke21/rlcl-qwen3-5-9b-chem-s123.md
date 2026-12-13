# ronke21/rlcl-Qwen3.5-9B-chem-s123

## Resumen

rlcl-Qwen3.5-9B-chem-s123 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario ronke21 en Hugging Face. El identificador y las etiquetas del repositorio (rlcl, forgetting, lora-merged) apuntan a un experimento de investigacion centrado en el olvido catastrofico (catastrophic forgetting) durante el ajuste fino, probablemente mediante tecnicas de regularizacion o consolidacion de pesos tipo RLCL (regularized layer-wise continual learning) combinadas con LoRA ya fusionada en los pesos finales. El sufijo "chem" sugiere un ajuste orientado a dominio quimico, y "s123" un identificador de semilla o configuracion experimental.

El modelo hereda la arquitectura y capacidades del Qwen3.5-9B, un transformer multimodal de unos 9.650 millones de parametros con capacidad de procesamiento imagen-texto (pipeline image-text-to-text). Al estar construido sobre una base instructiva moderna, conserva el soporte de conversacion, tool calling y razonamiento multilingue del modelo original, aunque el ajuste especifico puede haber alterado su comportamiento en dominios ajenos al entrenamiento.

Es relevante ahora como artefacto de investigacion reproducible: el autor publica variantes experimentales (semillas numeradas) que permiten estudiar el equilibrio entre especializacion en dominio y retencion de capacidades generales. No obstante, el acceso esta restringido (gated), no hay descargas ni likes, y no se ha publicado informacion sobre licencia, composicion del dataset ni resultados de evaluacion, lo que limita su uso en produccion sin una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B |
| Parametros totales | 9.653.104.368 (~9,65 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, sin confirmar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (acceso restringido/gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,65 mil millones de parametros con torre de vision para entrada image-text-to-text. Sobre esta base se aplico un ajuste fino cuyos detalles exactos no se han publicado: las etiquetas indican el uso de LoRA posteriormente fusionada en los pesos (lora-merged) y una metodologia etiquetada como rlcl orientada a mitigar el olvido catastrofico. No se especifican el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la indicacion "chem" de dominio quimico), ni si se emplearon tecnicas de RLHF o DPO adicionales.

La innovacion tecnica declarada es precisamente el enfoque de retencion de conocimiento: el autor parece comparar variantes (semillas s123, etc.) para medir cuanto conocimiento general se preserva tras especializar el modelo en un dominio concreto. Sin datos publicados de ablacion, curvas de perdida o evaluaciones, no es posible verificar la eficacia del metodo. El repositorio ocupa 19,3 GB, coherente con pesos en precision bf16/fp16 para un modelo de este tamano.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de la base Qwen3.5-9B.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Razonamiento y conocimiento especializado en dominio quimico, presumiblemente reforzado por el ajuste "chem".
- Soporte de tool calling / function calling heredado de la base (sujeto a verificacion tras el ajuste).
- Capacidades multilingues de la base Qwen (no confirmadas explicitamente para este fine-tune).
- Capacidad de agentes y razonamiento multi-paso, en la medida en que la base las conserve tras el ajuste.
- No se documentan modos especiales (thinking mode, audio) ni se confirma su presencia tras el fine-tune.

## Casos de uso

- Extraccion de informacion quimica de literatura: procesar articulos o fichas tecnicas (texto e imagenes de estructuras) para extraer compuestos, propiedades y reacciones, aprovechando el ajuste de dominio y la entrada multimodal.
- Asistencia en laboratorio documental: responder preguntas sobre nomenclatura, estequiometria o seguridad de reactivos en un chatbot interno, con la advertencia de validacion humana obligatoria.
- Investigacion sobre olvido catastrofico: usar las distintas semillas (s123 y otras) como material de estudio comparativo para medir retencion de capacidades generales frente a especializacion.
- Prototipado de asistentes cientificos multimodales: interpretar figuras, espectros o diagramas junto a texto explicativo en flujos de revision bibliografica.
- Generacion de resumenes tecnicos de dominio: condensar documentacion quimica extensa en resumenes estructurados, apoyandose en la ventana de contexto de la base (a confirmar).
- Evaluacion comparativa de tecnicas de fine-tune: servir como checkpoint de referencia en experimentos que comparen LoRA fusionada frente a otros metodos de adaptacion.
- Base para posteriores ajustes especificos: punto de partida para tareas quimicas mas estrechas, dado que ya incorpora especializacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 19-20 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: ~10-11 GB de pesos; a 4 bits: ~5-6 GB, aunque la calidad en dominio quimico no esta verificada.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) viable en bf16 con contexto moderado o en cuantizacion.
- Consumer GPU: cabe en RTX 4090 en bf16 con margen ajustado; en RTX 3090/4080 (16-24 GB) requiere cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI previsiblemente compatibles con la arquitectura Qwen3.5 (no confirmado para este checkpoint); llama.cpp/Ollama solo si se generan GGUF, no publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlcl-Qwen3.5-9B-chem-s123 | ~9,65 B | no disponible | imagen-texto | no disponible | gated, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9,65 B | no disponible en esta ficha | imagen-texto | segun Qwen (consultar) | publico |
| Fine-tunes de dominio sobre Qwen de ~9 B | variable | variable | texto o multimodal | variable | publicos en Hub |

La comparacion con la base es la mas directa: este checkpoint anade especializacion quimica y un metodo de retencion, a costa de trazabilidad (sin evaluaciones publicadas) y de acceso restringido. Frente a otros fine-tunes de dominio sobre Qwen, la diferencia principal es la documentacion del experimento de olvido catastrofico, no un rendimiento demostrado.

## Limitaciones y advertencias

- No hay licencia publicada: el uso comercial es juridicamente incierto y requiere contacto con el autor.
- Acceso gated: es necesario aceptar condiciones en Hugging Face; no es un modelo de uso inmediato.
- Ausencia total de evaluaciones: no se puede afirmar que el ajuste quimico mejore la precision ni que preserve las capacidades generales; el propio tag "forgetting" sugiere riesgo de degradacion.
- Riesgo de alucinacion en dominio cientifico: cualquier salida quimica (dosis, reactivos, procedimientos) debe validarse por un experto; no usar en entornos de seguridad critica sin supervision.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento en castellano ni en conversaciones largas.
- Sesgos: heredados de los datos de la base y del dataset de ajuste no publicado; imposibles de auditar.
- Reproducibilidad limitada: sin dataset, hiperparametros ni semillas documentadas, los resultados no son verificables.
- Fecha de creacion futura en los metadatos (2026-12-13), lo que apunta a un artefacto experimental o a metadatos inconsistentes; tratar con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen3.5-9B-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/ronke21
