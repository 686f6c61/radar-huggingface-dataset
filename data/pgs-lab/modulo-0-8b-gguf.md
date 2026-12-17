# pgs-lab/Modulo-0.8B-GGUF

## Resumen

Modulo-0.8B-GGUF es la version cuantizada en formato GGUF del modelo base pgs-lab/Modulo-0.8B, un modelo de lenguaje de aproximadamente 772,8 millones de parametros desarrollado por pgs-lab. Esta orientado a tareas de agente, razonamiento y tool calling, segun las etiquetas declaradas en su ficha de Hugging Face, y se distribuye bajo licencia Apache 2.0.

El modelo se publica en formato GGUF, lo que facilita su ejecucion en entornos con llama.cpp, Ollama y otros motores compatibles con este formato, incluyendo hardware de consumo. Su ventana de contexto, arquitectura interna y datos de entrenamiento no estan documentados en la informacion disponible.

Su relevancia actual radica en que ocupa el segmento de modelos sub-1000M especializados en agentes y llamadas a herramientas, un nicho donde la eficiencia en inferencia y el despliegue local son prioritarios. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de la descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 772.845.888 (aproximadamente 0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | ingles (en), italiano (it) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base en formato original no disponible) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones de embeddings) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO, o innovaciones tecnicas especificas.

Las unicas senales disponibles son las etiquetas del repositorio, que indican que el modelo esta orientado a agentes, razonamiento y tool calling, y que deriva del modelo base pgs-lab/Modulo-0.8B mediante cuantizacion a GGUF. El nombre "palingenesis" aparece como tag, pero no se acompana de documentacion que explique su significado tecnico.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Razonamiento y soporte declarado para tool calling / function calling, segun las etiquetas "reasoning" y "tool-calling".
- Uso en flujos de agente, segun la etiqueta "agent".
- Capacidades multilingues limitadas a ingles e italiano.
- No se documentan capacidades de vision, audio, modo de pensamiento explicito ni decodificacion especulativa.

## Casos de uso

- Agentes locales con tool calling: el modelo puede integrarse en pipelines de agentes que invocan funciones externas (APIs, busquedas, calculadoras) en entornos de escritorio o edge, aprovechando su tamano reducido y el formato GGUF para ejecucion con llama.cpp u Ollama.
- Asistentes conversacionales en ingles e italiano: adecuado para chatbots de proposito general en esos dos idiomas, con despliegue en hardware modesto.
- Prototipado rapido de aplicaciones de razonamiento: su tamano de 0,8B permite iterar rapidamente en entornos de desarrollo con GPU de consumo.
- Automatizacion de tareas de texto en entornos con recursos limitados: clasificacion, extraccion y generacion de respuestas cortas donde no se requiere un modelo de gran escala.
- Evaluacion comparativa de modelos pequenos para agentes: util como baseline en experimentos de investigacion sobre tool calling en modelos sub-1B.
- Despliegue en dispositivos edge o portatiles: la cuantizacion GGUF facilita la ejecucion en CPU o GPU integrada, con requisitos de memoria reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de 0,8B en GGUF, la huella tipica se situa en el rango de menos de 1 GB en cuantizaciones de 4 bits y alrededor de 1,5-2 GB en cuantizaciones de 8 bits, aunque no se confirman las variantes publicadas.
- GPU recomendadas: no disponibles; por tamano, el modelo es compatible con GPUs de consumo como RTX 3060, RTX 4060 o superiores, y con GPUs integradas en cuantizaciones bajas.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs con al menos 2-4 GB de VRAM, segun la cuantizacion.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Modulo-0.8B-GGUF | 772,8M | no disponible | Apache 2.0 | GGUF | Acceso gated; orientado a agentes y tool calling |
| Qwen2.5-0.5B | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | Modelo generalista ampliamente documentado |
| Llama 3.2 1B | 1,2B | 128K | Llama 3.2 Community License | safetensors, GGUF | Mayor contexto y ecosistema, licencia con restricciones |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | safetensors, GGUF | Alternativa aun mas pequena para edge |

Los datos de los modelos comparables corresponden a informacion publica general; los datos de Modulo-0.8B-GGUF provienen unicamente de la ficha del repositorio.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Documentacion muy escasa: no hay informacion sobre arquitectura, contexto, entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Cobertura linguistica limitada a ingles e italiano; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion propio de modelos de 0,8B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Sesgos desconocidos: no se documenta el dataset de entrenamiento ni procesos de mitigacion.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de documentacion tecnica limita la confianza para produccion sin evaluacion propia.
- Tamano reducido: adecuado para tareas acotadas, pero no para razonamiento profundo ni contextos largos sin verificar la ventana real.

## Enlaces

- Hugging Face: https://huggingface.co/pgs-lab/Modulo-0.8B-GGUF
- Modelo base: https://huggingface.co/pgs-lab/Modulo-0.8B
