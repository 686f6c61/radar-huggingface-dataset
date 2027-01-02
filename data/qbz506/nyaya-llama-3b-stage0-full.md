# qbz506/nyaya-llama-3b-stage0-full

## Resumen

Nyaya-llama-3b-stage0-full es un ajuste fino de Llama 3.2 3B Instruct desarrollado por qbz506 (TechNektar), orientado a razonamiento estructurado siguiendo la tradicion epistemologica Navya-Nyaya. El modelo se entrena para producir respuestas siguiendo un esquema fijo de seis fases (Samshaya, Pramana, Pancha Avayava, Tarka, Hetvabhasa y Nirnaya), en lugar de texto libre. Se distribuye como pesos completos ya fusionados, sin necesidad de adaptador LoRA en inferencia, junto con una cuantizacion GGUF Q4 pensada para Ollama.

El modelo parte de `unsloth/llama-3.2-3b-instruct` y hereda su licencia (llama3.2) y su ventana de contexto. Su relevancia actual es experimental: se presenta como una prueba de concepto para estudiar si un modelo pequeno puede aprender a adherirse a un formato de razonamiento en pasos verificables. El repositorio es pequeno (102 descargas, 0 likes), lo que indica un uso de investigacion mas que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | No disponible (no verificado; el autor no declara cifra concreta) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (hereda la del modelo base Llama 3.2) |
| Tipos de cuantizacion | GGUF Q4 (incluida en el repo); safetensors en precision original del modelo base |
| Idiomas soportados | Ingles (`en`) |
| Licencia | llama3.2 |
| Formato de pesos | Safetensors (2 ficheros + indice) y GGUF Q4 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only con atencion causal y tokenizador propio de Llama 3. El ajuste se ha realizado sobre el checkpoint `unsloth/llama-3.2-3b-instruct` y se distribuye como pesos fusionados completos, de modo que no es necesario cargar un adaptador LoRA en inferencia. El proceso de entrenamiento concreto (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas) no se detalla en la model card; solo se indica que se trata de la "Stage 0" de un modelo estructurado Nyaya.

La innovacion principal del experimento es el formato de salida: el modelo esta afinado para rellenar seis secciones fijas de razonamiento epistemologico. El prompt de sistema debe incluir los encabezados exactos (`## Samshaya`, `## Pramana`, `## Pancha Avayava`, `## Tarka`, `## Hetvabhasa`, `## Nirnaya`) para obtener una adherencia correcta. El articulo asociado, "Pramana: Fine-Tuning Large Language Models for Epistemic Reasoning through Navya-Nyaya" (arXiv:2604.04937), describe el planteamiento general.

## Capacidades

- Generacion de texto en ingles con foco en razonamiento logico estructurado.
- Razonamiento en seis fases segun el esquema Nyaya (duda, fuentes de conocimiento, silogismo de cinco miembros, contraargumentacion, deteccion de falacias y conclusion).
- Cumplimiento estricto de formato cuando se le proporcionan los encabezados exactos y un prompt de sistema.
- Conversacion multi-turno basica heredada del modelo base instruct.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni capacidades multimodales (vision, audio).
- No se documenta un modo "thinking" independiente ni etiquetas think.

## Casos de uso

- Investigacion en razonamiento epistemologico: usar el modelo para generar trazas de razonamiento estructurado en seis fases sobre problemas logicos, facilitando el analisis cualitativo y la comparacion con modelos no afinados.
- Generacion de datasets sinteticos: producir ejemplos con formato Nyaya para entrenar o evaluar otros modelos en tareas de deteccion de falacias y contraargumentacion.
- Educacion en logica y argumentacion: generar explicaciones paso a paso que separan premisas, fuentes y conclusiones, utiles como material docente en asignaturas de filosofia o logica formal.
- Evaluacion de adherencia a formato: banco de pruebas para medir hasta que punto un modelo de 3B puede seguir un esquema de salida rigido con prompts de sistema y temperaturas bajas.
- Prototipado de asistentes de analisis de argumentos: revisar textos argumentativos y etiquetar falacias (Hetvabhasa) o contraargumentos (Tarka) con un formato consistente para postprocesado.
- Despliegue local en entornos con recursos limitados: gracias a la cuantizacion GGUF Q4 incluida, se puede ejecutar en portatil o estacion de trabajo con Ollama para experimentos sin GPU dedicada.
- Estudio de tecnicas de fusion de LoRA: los pesos ya fusionados sirven como referencia para comparar calidad e inferencia frente a la variante con adaptador separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se dispone de cifra verificada del autor. Como referencia no oficial, un modelo de la familia 3B en safetensors en fp16 ronda los 6-7 GB de VRAM; en GGUF Q4 la huella se reduce a unos 2-3 GB, pero estos valores son estimaciones genericas y no estan confirmados para este repo.
- GPU recomendadas: no documentadas por el autor. El repo incluye una cuantizacion Q4 para Ollama, lo que sugiere despliegue en CPU o GPU de consumo.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 6-8 GB o mas en Q4 (estimacion, no confirmada en la model card).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`), Ollama con el fichero GGUF Q4 y, segun las etiquetas del repo, text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qbz506/nyaya-llama-3b-stage0-full | No disponible | No disponible | Razonamiento estructurado Nyaya en 6 fases | llama3.2 | Hugging Face (safetensors + GGUF Q4) |
| unsloth/llama-3.2-3b-instruct | ~3B (base de la familia Llama 3.2) | Heredado de Llama 3.2 | Instructivo generalista | llama3.2 | Hugging Face |
| Meta Llama 3.2 3B Instruct | ~3B | Heredado (familia Llama 3.2) | Instructivo generalista | llama3.2 | Hugging Face |

La comparativa directa con alternativas especializadas en razonamiento estructurado no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia clave es el ajuste al esquema de seis secciones y la presencia de una version GGUF Q4 lista para Ollama; no hay datos para afirmar mejor o peor rendimiento en benchmarks.

## Limitaciones y advertencias

- La model card advierte de que las respuestas pueden ser verbosas debido al formato estricto impuesto.
- El rendimiento optimo exige usar los encabezados exactos y un prompt de sistema; sin ellos, la adherencia al formato puede degradarse.
- Modelo de investigacion: no ha sido evaluado en dominios de seguridad critica, por lo que no conviene usarlo en aplicaciones sensibles sin validacion adicional.
- Solo idioma ingles declarado; el comportamiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion similar al de un modelo de 3B sin verificar; el formato estructurado no implica correccion factual.
- Licencia llama3.2: uso comercial permitido con restricciones; revisar los terminos de la licencia de Llama 3.2 antes de desplegar en produccion.
- Estado "stage 0": se trata de una fase inicial del desarrollo, sin garantia de estabilidad ni de rendimiento final.
- Los parametros totales y el contexto no estan explicitamente declarados en el repo; no deben asumirse valores sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/qbz506/nyaya-llama-3b-stage0-full
- Articulo arXiv: https://arxiv.org/abs/2604.04937
- Resumen en TechNektar: https://www.technektar.com/research/pramana/
- Sitio TechNektar: https://www.technektar.com/
