# ytu-ce-cosmos/CulTURLU-Gemma3-1B

## Resumen

CulTURLU-Gemma3-1B es un ajuste fino del modelo google/gemma-3-1b-it desarrollado por el grupo ytu-ce-cosmos (Universidad Tecnica de Yildiz), orientado a reforzar el conocimiento de cultura turca sin degradar las capacidades generales del modelo base. Forma parte del trabajo "CulTURLU: Learning Turkish Culture, Keeping General Skills" (arXiv:2612.25428) y esta disenado para ejecutarse en hardware local modesto.

El modelo parte de la arquitectura Gemma 3 de 1B parametros (999.885.952 parametros segun metadatos del Hub) y aplica un proceso de continued pre-training mas supervised fine-tuning con datos ponderados hacia cultura turca, seguido de una fusion lineal con el modelo base (lambda = 0,4). El resultado es un modelo conversacional bilingue (turco e ingles) que mejora de forma medible en pruebas de cultura turca manteniendo, e incluso mejorando ligeramente, el rendimiento en benchmarks generales como ARC, HellaSwag o GSM8K.

Su relevancia actual radica en que demuestra que un modelo de 1B parametros puede especializarse en un dominio cultural concreto mediante tecnicas de merging controladas, sin sacrificar habilidades generales, y todo ello con una huella de memoria apta para GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gemma3_text, base google/gemma-3-1b-it) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion estandar via transformers/llama.cpp) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Gemma Terms of Use (ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text del checkpoint google/gemma-3-1b-it, un transformer decoder-only de aproximadamente 1.000 millones de parametros con atencion multi-cabeza estandar y plantilla de chat conversacional. No se trata de un modelo MoE ni hibrido; es un transformer denso.

El entrenamiento sigue una receta en dos fases: primero continued pre-training (CPT) y despues supervised fine-tuning (SFT) con ponderacion hacia datos de cultura turca, utilizando el corpus CulTURLU-Corpus (datos de cultura turca verificados y anclados a fuentes) mezclado con datos generales en ingles y turco. Posteriormente se realiza una fusion lineal de los pesos con el modelo base original aplicando un coeficiente lambda = 0,4, tecnica de model merging que permite recuperar parte de las capacidades generales del checkpoint base mientras se conserva la especializacion cultural adquirida. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en turco e ingles con plantilla de chat (apply_chat_template).
- Conocimiento reforzado de cultura turca: historia, personajes publicos, tradiciones, geografia y referencias culturales (por ejemplo, preguntas del tipo "Kemal Sunal kimdir?").
- Razonamiento general y respuesta a preguntas de opcion multiple (evaluado en MMLU-TR, TurkishMMLU, ARC, HellaSwag).
- Aritmetica basica y resolucion de problemas matematicos elementales (evaluado en GSM8K y GSM8K-TR).
- Seguimiento de instrucciones conversacionales (evaluado con un conjunto de 60 items).
- Capacidad multilingue limitada a turco e ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en turco para atencion al publico: el modelo mantiene conversaciones multi-turno con plantilla de chat y responde en turco de forma natural, adecuado para chatbots de bajo coste en comercios o servicios locales.
- Tutor o asistente educativo de cultura turca: puede responder preguntas sobre historia, literatura, cine y tradiciones de Turquia, aprovechando la mejora de +8 puntos en CulTURLU-Bench respecto al base (0,445 frente a 0,365).
- Generacion de contenido editorial en turco: redaccion de fichas, resumenes o textos divulgativos sobre temas culturales turcos en local, sin depender de APIs externas.
- Prototipado rapido en portatil o estacion de trabajo con GPU de consumo: al tener ~1.000 millones de parametros, permite iterar sobre prompts y plantillas de chat en hardware modesto antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de merging: util como caso de estudio reproducible para investigadores que quieran medir el efecto de lambda = 0,4 en fusiones lineales sobre modelos pequenos.
- Traduccion asistida turco-ingles en contextos informales: aunque no es un modelo de traduccion dedicado, puede usarse para borradores y reformulaciones bilingues en dominios culturales.
- Clasificacion o respuesta a preguntas de opcion multiple en turco: su buen rendimiento relativo en TurkishMMLU (0,259) y ARC-TR (0,328) lo hace viable para tareas de evaluacion automatica ligeras.

## Benchmarks y rendimiento

Resultados publicados en la model card (mejor valor en negrita segun el autor):

| Benchmark | gemma-3-1b-it | CulTURLU-Gemma3-1B |
|---|---:|---:|
| CulTURLU-Bench (cultura turca, 1.000 preguntas, 5-shot) | 0,365 | **0,445** |
| TurkishMMLU (5-shot) | 0,247 | **0,259** |
| MMLU-TR (4-shot) | **0,336** | 0,331 |
| Seguimiento de instrucciones (items superados / 60) | 45 | **47** |
| GSM8K (5-shot) | 0,255 | **0,265** |
| GSM8K-TR (5-shot) | **0,098** | 0,090 |
| ARC-Challenge (25-shot) | 0,401 | **0,420** |
| ARC-TR (25-shot) | 0,311 | **0,328** |
| HellaSwag (10-shot) | 0,560 | **0,578** |
| HellaSwag-TR (10-shot) | 0,361 | **0,378** |

Notas metodologicas de la model card: CulTURLU-Bench se evalua con plantilla de chat y log-probabilidades de la letra de respuesta, con cinco ejemplos de un conjunto de desarrollo separado como turnos previos de conversacion; el resto usa lm-evaluation-harness con token de inicio de secuencia anadido y precision normalizada por longitud en ARC y HellaSwag.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2 GB en bfloat16 (pesos de ~1.000 millones de parametros, repo de 2,0 GB), aproximadamente 1 GB en cuantizacion de 8 bits y en torno a 0,6-0,8 GB en cuantizacion de 4 bits, mas el overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; funciona comodamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. En A100/H100 el modelo queda muy infrautilizado, pero es valido para servir en lote.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.) y tambien en CPU con cuantizacion.
- Opciones de despliegue: transformers (referencia en la model card con torch_dtype="bfloat16" y device_map="auto"), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente llama.cpp, Ollama y vLLM tras conversion a GGUF o formatos compatibles, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CulTURLU-Gemma3-1B | ~1.000 M | no disponible | Cultura turca (merge de gemma-3-1b-it) | Gemma Terms of Use | Hugging Face (ytu-ce-cosmos) |
| google/gemma-3-1b-it | ~1.000 M | no disponible | Modelo generalista base | Gemma Terms of Use | Hugging Face (google) |
| Otros ajustes de gemma-3-1b-it para turco | no disponible | no disponible | Especializacion linguistica | Gemma Terms of Use | no disponible en la informacion proporcionada |

Frente al modelo base, CulTURLU-Gemma3-1B mejora en 8 puntos CulTURLU-Bench, 1,2 puntos TurkishMMLU, 1,9 puntos ARC-Challenge, 1,8 puntos HellaSwag y 2 items de seguimiento de instrucciones, con ligeras perdidas en MMLU-TR (-0,5) y GSM8K-TR (-0,8). El compromiso es favorable para aplicaciones centradas en turco. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: la model card advierte explicitamente de que el modelo puede producir hechos incorrectos y recomienda verificar la informacion importante.
- Datos de entrenamiento generados automaticamente a partir de textos web y salidas de modelos Gemini: esto introduce posibles errores, informacion incorrecta y sesgos heredados de esas fuentes.
- Evaluacion limitada: el modelo se ha evaluado principalmente con pruebas de opcion multiple, por lo que su rendimiento en generacion abierta y tareas complejas de razonamiento no esta caracterizado en profundidad.
- Cobertura linguistica restringida a turco e ingles; no se garantiza comportamiento en otros idiomas.
- Longitud de contexto no documentada en la informacion proporcionada; conviene consultar la ficha del modelo base google/gemma-3-1b-it para conocer el limite real.
- Restricciones de licencia: se rige por Gemma Terms of Use, que imponen obligaciones adicionales (uso prohibido, requisitos de atribucion y politica de uso aceptable) frente a licencias permisivas tipo Apache 2.0 o MIT. Revisar antes de uso comercial.
- Modelo de ~1.000 millones de parametros: su techo de razonamiento y conocimiento general es bajo comparado con modelos de 7B o superiores; no es adecuado para tareas que exijan conocimiento factual extenso fuera del dominio cultural turco.
- No se documenta soporte de tool calling, agentes, vision ni modo thinking; no asumir estas capacidades en produccion.
- El modelo se apoya en la plantilla de chat de Gemma; usar apply_chat_template es recomendable para evitar degradacion en las respuestas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-1B
- Dataset CulTURLU-Corpus: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Corpus
- Dataset CulTURLU-Bench: https://huggingface.co/datasets/ytu-ce-cosmos/CulTURLU-Bench
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Paper (arXiv): https://arxiv.org/abs/2612.25428
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Imagen de portada: https://huggingface.co/ytu-ce-cosmos/CulTURLU-Gemma3-1B/resolve/main/culturlu-cover-v1-1024.jpg
