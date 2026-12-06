# xeditai/laiaric-open

## Resumen

laiaric-open es un modelo de pesos abiertos de 4.539 millones de parámetros (aproximadamente 4,5B) desarrollado por xeditai, especializado en la extracción estructurada de texto no estructurado a JSON. Se presenta como un modelo de "Sistema 1" para agentes: en lugar de generar cadenas de razonamiento extensas (Sistema 2), convierte de forma inmediata texto libre en JSON validado contra un esquema objetivo, con evidencia literal extraída del propio texto de entrada.

El modelo parte de los pesos de numind/NuExtract3 (4,3B) y se afina mediante QLoRA de 4 bits con 942 pasos sobre dos épocas, orientado a flujos de ingeniería de software y operaciones de agentes autónomos: tickets de bug, trazas de pila, especificaciones de aplicaciones, triaje de fallos y propuestas de optimización. Su entrada es estrictamente texto, sin codificadores visuales, lo que prioriza velocidad y bajo consumo de memoria.

Es relevante ahora porque cubre una necesidad concreta en arquitecturas agénticas: una capa de percepción rápida y barata que normaliza la salida de herramientas y APIs a estructuras deterministas antes de pasarla a un planificador de mayor capacidad. Su licencia Apache-2.0 y la disponibilidad de cuantizaciones GGUF (Q8_0, Q4_K_M) y BF16 facilitan su despliegue tanto en servidores como en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (envoltorio multimodal, modo operativo solo texto) |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (7,9 GB), Q8_0 (4,2 GB), Q4_K_M (2,6 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Qwen3_5ForConditionalGeneration, un envoltorio multimodal que en este caso se opera exclusivamente en modo texto: no emplea tokens de imagen ni codificadores visuales. Los pesos de partida son numind/NuExtract3 (4,3B parámetros), sobre los que se aplica un ajuste fino con QLoRA de 4 bits (r=16, lora_alpha=32, target_modules=all-linear) durante 942 pasos repartidos en dos épocas completas, con una pérdida final de entrenamiento de 0,006272 y una precisión de token en evaluación del 99,97%.

El conjunto de entrenamiento está centrado en ingeniería de software y operaciones de agentes: tickets de bug de SDK (extracción de trazas de pila, códigos de error y pasos de reproducción), especificaciones de aplicaciones (nombres de servicio, requisitos de base de datos, perfiles de contenedor), triaje de fallos (causa raíz, dominio de fallo y remediación a partir de logs de servidor), propuestas de optimización por refuerzo y ensamblados de candidatos. La innovación principal es el enfoque de "Sistema 1": el modelo emite directamente el sobre JSON estructurado sin cadena de pensamiento intermedia, copiando valores literales del texto y devolviendo `null` cuando el dato no aparece, con un span de evidencia verbatim por campo.

## Capacidades

- Extraccion de texto a JSON estricto contra un esquema proporcionado en el prompt, con validacion de esquema.
- Grounding verbatim: cada campo incluye evidencia copiada literalmente del texto de entrada; devuelve `null` si el valor no esta presente.
- Salida calibrada con confianza basada en logprob (el autor reporta 0,999 en los ejemplos de la model card).
- Enfoque System 1: generacion directa del sobre estructurado sin cadena de razonamiento, con latencia inferior a 1 segundo segun el autor.
- Orientacion a codigo y agentes: interpretacion de trazas de pila, diffs de codigo, payloads de API e issues de GitHub.
- Soporte de tool calling y function calling como capa de parseo dentro de pipelines agenticos.
- Integracion en flujos multi-paso como capa de percepcion rapida previa a un planificador (System 2).
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Sin capacidades de vision ni audio (entrada estrictamente texto).

## Casos de uso

- Triaje automatizado de errores en produccion: el modelo recibe logs de servidor y un esquema con campos como causa raiz, dominio de fallo y pasos de remediacion, y devuelve JSON validado con evidencia literal para cada campo, lo que permite enrutar incidencias sin intervencion humana.
- Parseo de tickets de bug de SDK: a partir de un issue en texto libre, extrae trazas de pila, codigos de error y pasos de reproduccion en una estructura consumible por un sistema de gestion de incidencias.
- Normalizacion de payloads de API en agentes: actua como capa intermedia que convierte respuestas heterogeneas de herramientas en JSON con esquema fijo antes de pasarlas al planificador del agente.
- Extraccion de especificaciones de aplicaciones: procesa documentos de diseno y devuelve nombres de servicio, requisitos de base de datos y perfiles de contenedor en formato estructurado para generar manifiestos de despliegue.
- Analisis de diffs de codigo en CI/CD: extrae archivos modificados, funciones afectadas y tipo de cambio de un diff, habilitando revisiones automatizadas y etiquetado de pull requests.
- Procesamiento de propuestas de optimizacion: estructura objetivos de optimizacion, pesos de recompensa y estrategias candidatas a partir de texto libre, util en pipelines de ajuste por refuerzo.
- Enriquecimiento de datos a gran escala: al ser un modelo de 4,5B con cuantizacion Q4_K_M de 2,6 GB, puede ejecutarse en GPU de consumo para extraer campos estructurados de grandes volumenes de documentos con bajo coste por inferencia.

## Benchmarks y rendimiento

El autor evalua sobre el benchmark congelado S2 (300 documentos de test en 6 dominios empresariales) comparando con el modelo base NuExtract3-Q8_0:

| Metrica | NuExtract3-Q8_0 (base) | laiaric-open-Q8_0 | Delta |
|---|---|---|---|
| Field Exact F1 | 0,9459 | 0,9739 | +2,8% |
| Schema Valid Rate | 1,0000 | 1,0000 | sin cambio |
| Null Recall | 0,9036 | 0,9639 | +6,0% |
| Null Precision | 1,0000 | 1,0000 | sin cambio |
| Null F1 | 0,9494 | 0,9816 | +3,2% |
| Evidence Accuracy | 0,9915 | 1,0000 | +0,85% |

El autor reporta ademas un throughput de 45,97 tokens por segundo en una NVIDIA RTX 3060. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB en Q4_K_M, 4,2 GB en Q8_0 y 7,9 GB en BF16 (sin contar overhead del runtime).
- GPU recomendadas: NVIDIA RTX 3060 (referencia del autor, 45,97 tok/s), RTX 4090, A100 y H100 para mayor throughput y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en Q4_K_M y 8 GB o mas en Q8_0.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF publicados, vLLM o TGI con los pesos safetensors, y Hugging Face Transformers para integracion directa.
- Latencia y throughput: el autor reporta menos de 1 segundo por extraccion y 45,97 tok/s en RTX 3060; no hay datos de throughput para otras GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laiaric-open | 4,5B | no disponible | Texto a JSON System 1 con evidencia verbatim | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| numind/NuExtract3 (base) | 4,3B | no disponible | Extraccion estructurada | no disponible en la informacion | Hugging Face |
| Modelos de extraccion genericos (p. ej. LLM generalistas con salida JSON) | variable | variable | System 2 con cadena de razonamiento | variable | variable |

Frente a su modelo base, laiaric-open mejora el Field Exact F1 en 2,8 puntos y el Null Recall en 6 puntos, manteniendo el 100% de validez de esquema. No se dispone de datos comparativos con otros modelos especializados en extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Entrada exclusivamente texto: no procesa imagenes, audio ni documentos escaneados sin OCR previo.
- Orientado a extraccion contra esquema: no es un modelo generalista de conversacion ni de razonamiento abierto.
- Riesgo de alucinacion reducido por diseno (grounding verbatim y `null` para valores ausentes), pero no eliminado; conviene validar la evidencia contra el texto original en produccion.
- La longitud de contexto no esta publicada; textos muy largos pueden truncarse sin aviso.
- El benchmark S2 es interno del autor (300 documentos, 6 dominios); no hay evaluacion independiente publicada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base NuExtract3 tiene condiciones propias que conviene revisar antes de redistribuir.
- El rendimiento reportado (45,97 tok/s, menos de 1 segundo) corresponde a una RTX 3060; en otros hardware puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xeditai/laiaric-open
- GGUF en Hugging Face: https://huggingface.co/xeditai/laiaric-open-GGUF
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/xeditai/laiaric-demo
- Repositorio GitHub: https://github.com/raycollabs/laiaric
- Skill en Agensi: https://agensi.io/skills/grounded-text-to-json-extractor
- Modelo base NuExtract3: https://huggingface.co/numind/NuExtract3
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
