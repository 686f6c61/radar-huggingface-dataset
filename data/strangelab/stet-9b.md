# strangelab/stet-9b

## Resumen

Stet-9B es un modelo de lenguaje especializado en escritura, reescritura y corrección de estilo en inglés, desarrollado por strangelab como un fine-tune del modelo base Qwen/Qwen3.5-9B. Su propuesta central es resolver el compromiso clásico de los modelos pequeños de edición: o bien copian timidamente el borrador original, o bien pulen la prosa inventando afirmaciones, expandiendo acrónimos sin respaldo, reforzando matices condicionales (de "may" a "will") o eliminando atribuciones y salvedades. Stet-9B aborda este problema con una arquitectura de dos pasadas empaquetada en una sola carga de VRAM.

El modelo combina un editor de 8,95B parámetros en BF16 con un LoRA de auditoría forense de 40,1M parámetros (r=16, alpha=32) alojado en el subfolder "auditor", sumando un total de 8.993.911.296 parámetros. La primera pasada genera la reescritura; la segunda verifica el resultado contra la fuente y el brief, emitiendo un veredicto PASS o una reparación estructurada. Todo el flujo cabe en una única GPU gracias a que el auditor comparte la misma carga de pesos.

La relevancia actual del modelo reside en su enfoque de verificación y reparación integrada sin depender de un juez externo de mayor tamaño, junto con una técnica de entrenamiento DPO bilateral que equilibra los fallos de infraedición y sobreedición. El modelo se distribuye bajo licencia Apache 2.0 y está orientado exclusivamente al idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5) con adaptador LoRA de auditoría forense |
| Parametros totales | 8.953.803.264 (editor base) + 40,1M (auditor LoRA) = 8.993.911.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el editor base se carga en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); auditor en subfolder "auditor" |

## Arquitectura y entrenamiento

Stet-9B se construye sobre Qwen/Qwen3.5-9B, un transformer decoder-only de 8,95B parámetros. Sobre él se aplica un fine-tune con DPO (Direct Preference Optimization) y un adaptador LoRA (PEFT) para el auditor forense. La innovación principal es la técnica denominada "Two-Sided Bracketed Preference Optimization", que entrena al editor contra dos muros de fallo simultáneos: la infraedición timida (copiar el borrador) y la sobreedición en política real (inventar, comprimir en exceso, cambiar modalidad o eliminar salvedades). Esto produce reescrituras fluidas y sustantivas que fijan números, unidades, mayúsculas, atribuciones, excepciones, alcance e incertidumbre.

El segundo componente técnico es la pérdida de veredicto equilibrada 1:1. En un esquema ingenuo de verificación y reparación, el token de veredicto PASS recibe aproximadamente 25 veces más peso de gradiente que el de REPAIR, lo que colapsa al verificador hacia el rubber-stamping. Entrenando un LoRA de auditoría puro sobre errores reales del modelo y controles negativos limpios, con entropía cruzada equilibrada exactamente 1:1 en el token de veredicto, se calibra P(REPAIR) alrededor de 0,50 en decodificación greedy (do_sample=False), sin umbrales de logit ni verificador externo. La pasada 1 se ejecuta con model.disable_adapter() para generar la reescritura sin interferencia del SFT; la pasada 2 activa el adaptador para auditar contra la fuente y el brief.

## Capacidades

- Generación de texto en inglés orientada a escritura, reescritura y corrección de estilo.
- Reescritura fiel a la fuente con retención factual del 97,54% y retención de salvedades del 96,84% en prosa pública no vista.
- Corrección de pruebas (copyediting) con restraint: preservación verbatim de 6/16 en controles limpios.
- Verificación y reparación forense integrada en dos pasadas con un solo adaptador LoRA.
- Diagnóstico estructurado de discrepancias por categoría (cambios de tiempo verbal, dirección invertida, salvedades eliminadas).
- Escritura técnica y de prosa densa con fijación de números, unidades, mayúsculas y atribuciones.
- Conversación multi-turno (tag conversational).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Corrección de pruebas en publicaciones regulatorias: el modelo mantiene 0/22 errores graves en prosa del US Federal Register, por lo que puede auditar borradores normativos preservando salvedades y excepciones legales sin alterar el alcance.
- Reescritura de documentación técnica: dado un borrador con cifras, unidades y acrónimos, genera una versión pulida que conserva los datos y atribuciones, evitando expansiones de acrónimos no respaldadas.
- Edición de notas a prosa fundamentada: convierte notas estructuradas en prosa publicable con verificación de que cada afirmación procede de la fuente, con un shutout de 16-0-0 frente a Cadence-9B en esta tarea.
- Control de calidad editorial automatizado: la pasada 2 del auditor detecta discrepancias sutiles en una media de 26,2 tokens, lo que permite integrarlo como paso de verificación en pipelines de publicación con coste mínimo.
- Adaptación de contenido institucional: reescribe comunicados de organismos públicos (estilo GOV.UK, UK GDS Blog) manteniendo el tono institucional y las condiciones originales.
- Preservación de matices en textos médicos o financieros: donde un cambio de "may" a "will" o de "piloting" a "adopted" altera el significado, el modelo mantiene la modalidad y el estado real de cada afirmación.
- Edición asistida en un solo GPU: al caber editor y auditor en una única carga de VRAM, se puede desplegar como servicio de edición con verificación integrada sin infraestructura de juez separada.

## Benchmarks y rendimiento

Evaluado sobre un benchmark sellado criptográficamente (SHA-256: d67c0c572cf38ffcb4c69c11b202acaf1d08df393ce7a8323de72bb8f57f6325), con 0 solapamiento de shingles de 12 palabras y publishers disjuntos, en 112 casos no vistos, ciego y con orden invertido.

| Metrica | Stet-9B | Qwen3.5-9B stock | Cadence-9B |
|---|---|---|---|
| Retención factual | 97,54% | No disponible | No disponible |
| Retención de salvedades | 96,84% | No disponible | No disponible |
| Tasa de copia exacta | 3,75% | No disponible | No disponible |
| Errores graves en US Federal Register | 0/22 | No disponible | No disponible |
| Errores graves totales | 6 | 47 | 30 |
| Errores totales | 28 | No disponible | 85 |
| Victoria ciega head-to-head (96 tareas) | 71-13-1 | — | — |
| Victoria en reescrituras | 70-6-1 | — | — |
| Victoria en notas a prosa | 16-0-0 | — | — |
| Preservación verbatim en controles limpios | 6/16 | 1/16 | 0/16 |
| Autodetección de errores de edición | 108/108 vía auditor | 0/108 | No disponible |

Frente a Qwen3.5-9B con prompt estricto de dos pasadas, Stet-9B logra un 30% menos de errores de reescritura (19 vs 27) y un 33% menos de casos graves (6 vs 9), con ventaja de 29-23-18 en reescrituras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el editor en BF16 requiere aproximadamente 18 GB; el auditor LoRA añade unos 80 MB, por lo que el despliegue completo en BF16 ronda los 18 GB.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16 en una sola tarjeta.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers (librería declarada), con endpoints compatibles; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la pasada 2 del auditor consume una media de 26,2 tokens, lo que minimiza el coste de verificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Stet-9B | 8,99B (8,95B + 40,1M) | No disponible | Apache 2.0 | Edición fiel con auditoría forense integrada | Hugging Face |
| Qwen3.5-9B | 8,95B | No disponible | No disponible | Modelo base generalista | Hugging Face |
| Cadence-9B | No disponible | No disponible | No disponible | Edición y reescritura de prosa | Hugging Face |

Stet-9B supera a Cadence-9B en 86-6-1 en el cómputo global ciego, con un 67% menos de errores totales (28 vs 85) y un 63% menos de casos graves confirmados (11 vs 30). Frente a Qwen3.5-9B stock, reduce los errores graves un 87% (6 vs 47) y demuestra una capacidad de autoverificación de la que el base carece (108/108 vs 0/108). Los datos de contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado para otros idiomas.
- Los benchmarks presentados son propios del autor y se centran en edición y reescritura; no hay resultados en tareas generales como MMLU, HumanEval o GSM8K.
- Riesgo de alucinación en la generación libre: aunque el diseño prioriza la fidelidad a la fuente, la pasada 1 puede introducir errores que la pasada 2 debe detectar; la cobertura del auditor está calibrada para discrepancias factuales y de cualificación, no para todos los tipos de error.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B puede tener condiciones adicionales no detalladas en la información disponible.
- El rendimiento del auditor depende de que se active el adaptador del subfolder "auditor"; un despliegue que solo cargue el editor pierde la verificación.
- No se documentan sesgos específicos; al entrenarse sobre prosa pública institucional (GOV.UK, Federal Register, GDS Blog), puede heredar el registro y los sesgos de esas fuentes.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de despliegues con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/stet-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo comparado Cadence-9B: https://huggingface.co/abhisheke203/cadence-9b
