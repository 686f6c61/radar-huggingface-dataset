# nihat4141/Arya-9B

## Resumen

Arya-9B es un ajuste fino derivado de BILGEM-AI/Bilge-9B-base, desarrollado por el usuario nihat4141 y publicado en Hugging Face. Se trata de un modelo de 9.000 millones de parametros orientado al turco, entrenado mediante LoRA sobre el checkpoint-600 del modelo base y distribuido en formato GGUF con cuantizacion Q4_K_M para su uso con llama.cpp. El modelo hereda la arquitectura de la familia Qwen3, segun las etiquetas del repositorio.

El modelo incorpora un system prompt de identidad especifico ("Sen Arya'sin...") que define su personalidad como un asistente "inteligente, curioso, original e independiente", con instrucciones para cuestionar afirmaciones y mantener una postura critica. Su relevancia es limitada: se trata de un derivado comunitario no oficial, con cero descargas y cero likes en el momento de la consulta, no aprobado ni respaldado por TUBITAK ni por TUBITAK BILGEM.

La licencia bilge-community-1.0 impone obligaciones de atribucion ("Bilge ile gelistirilmistir" con enlace a bilge.gov.tr/license), reglas de nomenclatura para derivados y prohibiciones de uso para fines ilegales, contenido de odio, malware o violacion de derechos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3 (segun etiquetas del repositorio) |
| Parametros totales | 9B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un modelo de 9.000 millones de parametros de la familia Qwen3 segun las etiquetas declaradas. Sobre esa base se aplico un ajuste fino con LoRA hasta el checkpoint-600, y el resultado se convirtio a GGUF con cuantizacion Q4_K_M para inferencia con llama.cpp. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal del ajuste reside en el system prompt de identidad, que instruye al modelo a adoptar una personalidad critica e independiente, cuestionar afirmaciones sin aceptarlas de forma automatica y mantener una postura argumentada. La model card advierte que si se utiliza un system prompt distinto, el modelo puede perder su identidad entrenada. Se recomienda la plantilla ChatML con los tokens `<|im_start|>` y `<|im_end|>`, temperatura 0.5, top_p 0.9 y repeat_penalty 1.0.

## Capacidades

- Generacion de texto en turco como idioma principal declarado.
- Conversacion multi-turno mediante plantilla ChatML.
- Razonamiento y respuesta con personalidad definida (critica, independiente, argumentativa) cuando se usa el system prompt de entrenamiento.
- No se documentan capacidades de tool calling, function calling ni agentes.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue no documentada; el unico idioma declarado es el turco.

## Casos de uso

- Asistente conversacional en turco con personalidad critica: el modelo puede usarse en aplicaciones de chat donde se requiera un asistente que cuestione premisas y presente argumentos propios, siempre que se mantenga el system prompt de identidad entrenado.
- Prototipado local en llama.cpp: al estar distribuido en GGUF Q4_K_M, permite ejecutar inferencia en equipos de consumo sin infraestructura de GPU dedicada, util para pruebas de concepto.
- Experimentacion academica sobre ajuste fino con LoRA: el repositorio sirve como referencia de un flujo completo de fine-tuning sobre Bilge-9B-base y conversion a GGUF.
- Evaluacion de modelos derivados en turco: util para investigadores que comparan derivados comunitarios frente al modelo base en tareas de generacion de texto en turco.
- Generacion de texto en entornos con requisitos de atribucion: organizaciones dispuestas a cumplir la licencia bilge-community-1.0 pueden desplegarlo en productos que incluyan la declaracion "Bilge ile gelistirilmistir".
- Base para nuevos ajustes comunitarios: al ser un derivado abierto en GGUF, puede servir como punto de partida para otros fine-tunes, respetando las reglas de nomenclatura de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion Q4_K_M de un modelo de 9B, el peso ocupa aproximadamente 5-6 GB; se recomienda al menos 8 GB de VRAM para inferencia comoda con contexto moderado.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM con Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo del repositorio); otras opciones como vLLM, Ollama o TGI no estan documentadas para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Arya-9B | 9B | no disponible | bilge-community-1.0 | GGUF en Hugging Face |
| BILGEM-AI/Bilge-9B-base | 9B | no disponible | bilge-community-1.0 | Modelo base en Hugging Face |
| Qwen3 (familia base) | variable (incluye 8B/14B) | no disponible en esta ficha | Apache 2.0 en versiones abiertas de Qwen | Hugging Face |

No se dispone de datos de rendimiento comparativo entre Arya-9B, Bilge-9B-base y la familia Qwen3 en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta aprobado, respaldado ni certificado por TUBITAK ni por TUBITAK BILGEM.
- Riesgo de alucinacion: la model card advierte que la informacion factual del entrenamiento (por ejemplo, legal o normativa) puede estar desactualizada y debe verificarse.
- Dependencia del system prompt: si se usa un system prompt distinto al de entrenamiento, el modelo puede perder su identidad definida.
- Idioma: solo se declara soporte para turco; el rendimiento en otros idiomas no esta documentado.
- Licencia: bilge-community-1.0 exige atribucion ("Bilge ile gelistirilmistir" y enlace a bilge.gov.tr/license) en la distribucion y en productos publicos, reglas de nomenclatura para derivados y prohibe usos ilegales, de odio, malware o violacion de derechos de terceros. En caso de conflicto entre versiones turca e inglesa, prevalece la inglesa.
- Sin metricas publicadas: no hay benchmarks, descargas ni likes que permitan evaluar su calidad frente al modelo base.
- Cuantizacion unica: solo se ofrece Q4_K_M, lo que limita el control sobre el equilibrio precision/rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nihat4141/Arya-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
