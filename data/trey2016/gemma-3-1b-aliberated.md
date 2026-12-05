# Trey2016/gemma-3-1b-aliberated

## Resumen

gemma-3-1b-aliberated es un modelo conversacional ligero publicado por el usuario Trey2016 en Hugging Face. Se trata de una versión derivada de Gemma 3 1B de Google a la que, según la model card del autor, se le han eliminado las salvaguardas de seguridad ("no safety guardrails"), lo que el propio autor advierte que debe usarse bajo riesgo propio. El modelo conserva el tamaño original de Gemma 3 1B: aproximadamente 999,9 millones de parámetros.

El modelo se distribuye en formato GGUF (compatible con endpoints tipo llama.cpp), lo que lo hace atractivo para ejecución local en hardware modesto, incluidas GPUs de consumo e incluso CPUs. Su relevancia radica en la demanda de variantes "sin filtros" de modelos pequeños para casos de uso como escritura creativa sin restricciones o investigación sobre alineamiento, aunque con riesgos evidentes de generación de contenido peligroso o inapropiado.

No se dispone de información sobre los datos de entrenamiento adicionales, el método de modificación aplicado ni resultados de benchmarks específicos de esta variante. La licencia es Gemma, la misma que la del modelo base, lo que impone condiciones concretas al uso comercial y a los derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Gemma 3), no disponible detalle adicional |
| Parametros totales | 999.885.952 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (Gemma 3 1B base soporta 32.000 tokens, dato del modelo original) |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas) |
| Idiomas soportados | No disponibles |
| Licencia | Gemma |
| Formato de pesos | GGUF (endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 3 1B, un transformer decoder de Google de aproximadamente mil millones de parámetros. La model card no describe la arquitectura con detalle ni las modificaciones técnicas concretas realizadas; únicamente indica que se trata de "Gemma 3 1B with no safety guardrails", es decir, una versión sin las salvaguardas de seguridad del modelo original. No se especifica si esto se logró mediante fine-tuning, abliteration, ajuste del system prompt o eliminación de filtros a nivel de servidor.

Tampoco se dispone de información sobre el pipeline de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, ni ninguna innovación técnica destacable propia de esta variante. Los datos de entrenamiento originales de Gemma 3 (preentrenamiento y post-entrenamiento multimodal de Google) no se describen en la model card de este derivado.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta conversational en el repositorio).
- Hereda las capacidades base de Gemma 3 1B: comprensión y generación de lenguaje natural, razonamiento básico y generación de codigo a nivel de modelo pequeño.
- Sin salvaguardas de seguridad: no aplica los filtros de seguridad de Gemma 3, lo que permite salidas sin censura (con los riesgos asociados).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (Gemma 3 base soporta mas de 140 idiomas, dato del modelo original).

## Casos de uso

- Escritura creativa sin restricciones: puede generar ficcion, dialogos o narrativas sin los rechazos tipicos de los modelos alineados, util para autores que necesitan contenido maduro o temas sensibles bajo su propia supervision.
- Investigacion en alineamiento y seguridad: al carecer de salvaguardas, sirve como sujeto de estudio para evaluar mecanismos de refusal, red-teaming y tecnicas de abliteration en modelos pequenos.
- Ejecucion local en hardware modesto: con ~1.000 millones de parametros y formato GGUF (0,8 GB de repositorio), puede desplegarse en portatiles, mini PCs o GPUs de consumo sin acceso a la nube.
- Prototipado rapido de chatbots: su tamano reducido permite iterar rapidamente en pipelines conversacionales antes de escalar a modelos mayores.
- Procesamiento por lotes de texto en local: tareas de resumen o reescritura masiva donde la privacidad exige ejecucion offline y el coste por token debe ser minimo.
- Fine-tuning posterior: como modelo base pequeno, es adecuado para experimentos de LoRA o QLoRA en GPUs de gama media, incluyendo ajustes de comportamiento o dominio especifico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al ser un derivado sin modificaciones documentadas de Gemma 3 1B, los resultados del modelo base de Google podrian servir como referencia aproximada, pero no hay datos verificados para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~1.000 millones de parametros en FP16 requiere unos 2 GB; en cuantizaciones GGUF (Q4/Q5/Q8) entre 0,8 y 1,5 GB, mas el espacio para el contexto.
- Cabe comodamente en GPUs de consumo: cualquier GPU con 4 GB de VRAM (GTX 1660, RTX 3050, RTX 3060) o superior lo ejecuta sin problemas; tambien es viable en CPU con RAM suficiente.
- GPU recomendadas: no requiere GPU dedicada; para mayor throughput, RTX 3060/4060 o superiores son mas que suficientes. No necesita A100 ni H100.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF. La etiqueta endpoints_compatible indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dada la talla del modelo, se espera latencia baja y throughput alto en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parametros | Longitud de contexto | Formato | Licencia | Guardrails |
|---|---|---|---|---|---|
| Trey2016/gemma-3-1b-aliberated | ~1.000 M | No disponible (base: 32.000 tokens) | GGUF | Gemma | Sin salvaguardas |
| google/gemma-3-1b-it | ~1.000 M | 32.000 tokens | Safetensors | Gemma | Con salvaguardas |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens (128.000 con YaRN) | Safetensors/GGUF | Apache 2.0 | Con alineamiento |
| Llama 3.2 1B Instruct | ~1.240 M | 128.000 tokens | Safetensors/GGUF | Llama 3.2 | Con alineamiento |

Frente al Gemma 3 1B oficial, esta variante ofrece salidas sin censura a costa de seguridad y fiabilidad. Frente a Qwen2.5 1.5B o Llama 3.2 1B, es mas pequeno y sin filtros, pero con licencia Gemma mas restrictiva que Apache 2.0 y sin contexto largo documentado.

## Limitaciones y advertencias

- Ausencia deliberada de salvaguardas: el modelo puede generar contenido ofensivo, peligroso, ilegal o inapropiado sin rechazarlo. La propia model card advierte "use at your own risk".
- Riesgo elevado de alucinacion: al ser un modelo de ~1B sin alineamiento reforzado, su fiabilidad factual es limitada; no debe usarse para informacion critica sin verificacion.
- Tamano reducido: capacidades de razonamiento, matematicas y codigo notablemente inferiores a modelos de 7B o superiores.
- Sin documentacion del metodo de modificacion: no se sabe como se eliminaron las guardrails, lo que impide evaluar efectos colaterales sobre la calidad del texto.
- Restricciones de licencia: la licencia Gemma impone condiciones al uso comercial, prohibiciones de uso determinado y obligaciones de no redistribuir fuera de sus terminos; revisar los terminos de la Gemma license antes de desplegar en produccion.
- Adopcion minima: 226 descargas y 1 like; sin auditoria comunitaria ni evidencia de pruebas en produccion.
- Datos de idiomas, contexto y benchmarks no documentados para esta variante concreta.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Trey2016/gemma-3-1b-aliberated
- Modelo base (referencia): https://huggingface.co/google/gemma-3-1b-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
