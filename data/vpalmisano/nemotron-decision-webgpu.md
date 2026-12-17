# vpalmisano/nemotron-decision-webgpu

## Resumen

`vpalmisano/nemotron-decision-webgpu` es una conversión no oficial del modelo NVIDIA Nemotron 3.5 Decision 8B (checkpoint BF16 original) a formatos cuantizados int4 e int8 diseñados específicamente para ejecutarse en el navegador mediante WebGPU. Lo publica el desarrollador independiente vpalmisano y su propósito es permitir inferencia local en el cliente: las peticiones nunca salen del navegador, lo que resulta relevante para aplicaciones con requisitos estrictos de privacidad o que necesitan funcionar sin backend.

El modelo no es un generador de texto al uso, sino un "decision model": responde preguntas estructuradas sobre un contexto (el *state*) devolviendo probabilidades en lugar de texto generado. Soporta tres tipos de pregunta: `noul` (sí/no), `choice` (elegir entre opciones nombradas) y `score` (elegir un punto en una escala ordenada). Cada pregunta se resuelve en un único forward pass leyendo los logits en un token máscara, restringidos a los tokens de etiqueta de esa pregunta.

La relevancia actual radica en que demuestra que un modelo de 8B parámetros con backbone bidirectional Ministral3 y RoPE con YaRN puede ejecutarse en un navegador con WebGPU (Chrome, Edge, Safari recientes o Deno) consumiendo entre 4,5 y 8 GiB de memoria GPU, con latencias de 1,2 a 3,2 segundos por forward pass en un Apple M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (backbone Ministral3) con RoPE y YaRN, lectura por token máscara |
| Parametros totales | 8B (modelo base NVIDIA Nemotron 3.5 Decision 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base usa YaRN RoPE; la longitud exacta no se indica en la información proporcionada) |
| Tipos de cuantizacion | int4 (grupo 32, escalas f16) e int8 (grupo 32, escalas f16); embeddings también cuantizados a int4 o int8 |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | Formato propietario WebGPU (`manifest.json`, `embed-NN.bin`, `layer-NN.bin`, `head.bin`, `tokenizer.json`); no cargable con `transformers` |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. La arquitectura subyacente es un transformer bidireccional basado en Ministral3 con RoPE y YaRN, compuesto por 34 capas de decodificador. La innovación clave del modelo base es el mecanismo de decisión: en lugar de generar texto autoregresivamente, realiza un único forward pass y lee los logits en un token máscara, restringidos al conjunto de tokens de etiqueta de la pregunta formulada. Esto permite obtener distribuciones de probabilidad calibradas sobre opciones discretas.

La conversión WebGPU aplica varias optimizaciones de exportación: cuantización simétrica por grupo de 32 canales de entrada con escalas f16 y códigos en complemento a dos empaquetados en `u32` (8 por palabra en int4, 4 en int8); concatenación de las proyecciones Q/K/V en una sola matriz; intercalado por filas de las proyecciones gate y up para fusionar SwiGLU en la matmul; y recorte de la capa de salida `lm_head` conservando únicamente las filas de los tokens de etiqueta de decisión (en f32) junto con el RMSNorm final, evitando así la capa completa de 131k tokens. En int4, las escalas se eligen mediante una pequeña búsqueda que minimiza el error de reconstrucción.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación y decisión estructurada sobre un contexto: preguntas de tipo `noul` (sí/no), `choice` (selección entre opciones nombradas) y `score` (puntuación en escala ordenada).
- Respuesta con probabilidades calibradas en lugar de texto generado, en un único forward pass por pregunta.
- Procesamiento por lotes de varias preguntas en un mismo pase: el layout `state_sees_own_question` asigna una copia del estado a cada pregunta con máscara de atención en bloque diagonal; `state_sees_no_questions` comparte una única copia del estado para mayor throughput.
- Capacidades multilingües (etiquetas `en` y `multilingual`).
- Ejecución local en navegador con WebGPU, sin envío de datos a servidores externos.
- Almacenamiento en caché de pesos en Cache Storage del navegador.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso en el sentido convencional.

## Casos de uso

- **Triaje de tickets de soporte en el navegador**: el modelo recibe el texto del ticket como `state` y responde preguntas `choice` (qué equipo debe gestionarlo) y `noul` (si requiere atención urgente). Al ejecutarse localmente con WebGPU, los datos del cliente nunca abandonan el navegador, lo que encaja con requisitos de privacidad en atención al cliente.
- **Moderación de contenido en el cliente**: clasificación de publicaciones o mensajes mediante preguntas `score` sobre una escala de gravedad, sin enviar el contenido a un backend, útil en plataformas con normativa de protección de datos.
- **Enrutamiento de consultas en asistentes**: dado un mensaje del usuario como estado, decidir con `choice` a qué módulo o agente derivarlo (facturación, operaciones, producto), aprovechando la naturaleza de clasificación del modelo frente a un LLM generativo.
- **Evaluación de riesgo en formularios**: puntuación automática de solicitudes (crédito, seguros, permisos) mediante preguntas `score` sobre escalas ordenadas, con la ventaja de que las probabilidades devueltas permiten fijar umbrales explícitos.
- **Anotación asistida de datasets**: clasificación de pares contexto-etiqueta en pipelines de etiquetado, con la variante q8 para casos límite donde la fidelidad frente a BF16 importa (diferencias de hasta 0,013 en probabilidad).
- **Aplicaciones offline o de borde**: demos y herramientas que deben funcionar sin conectividad una vez cargados los pesos (4,2 GiB en q4 o 7,9 GiB en q8), con caché persistente en el navegador.
- **Prototipado rápido de clasificadores**: sustituir modelos de clasificación entrenados a medida por preguntas en lenguaje natural sobre el estado, sin reentrenamiento, usando el formato `choice` con criterios descritos textualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente comprobaciones de fidelidad de la cuantización frente al checkpoint BF16 y medidas de latencia:

| Variante | Tamaño | Fidelidad vs BF16 |
|---|---|---|
| `nemotron-8b-q4` | 4,2 GiB | Respuestas con confianza dentro de 0,003; respuestas límite pueden moverse hasta ~0,3 |
| `nemotron-8b-q8` | 7,9 GiB | Todas las probabilidades dentro de 0,013 |

| Prompt tokens | Tiempo (Apple M4 Pro, Deno WebGPU, q4) |
|---|---|
| 133 | 1,2 s |
| 417 | 3,2 s |

La variante q8 es aproximadamente un 8% más lenta. Los kernels WebGPU coinciden con la referencia PyTorch sobre los mismos pesos desquantizados con un error relativo de ~4e-6; en el modelo de 8B, q4 coincide con la referencia PyTorch desquantizada dentro de 0,025 de probabilidad y q8 dentro de 0,013 frente a BF16. El autor advierte que son comprobaciones puntuales sobre un puñado de peticiones, no una evaluación a escala de benchmark.

## Requisitos de hardware

- **Memoria GPU**: aproximadamente 4,5 GiB en uso para la variante q4 y 8 GiB para q8 (los archivos en disco son 4,2 GiB y 7,9 GiB respectivamente).
- **GPU**: cualquier GPU capaz de asignar buffers de varios cientos de MiB en WebGPU. El rendimiento reportado se midió en un Apple M4 Pro con Deno WebGPU.
- **Navegador**: Chrome, Edge o Safari recientes con soporte de WebGPU; también funciona en Deno.
- **Consumer GPU**: no se enumeran modelos concretos de GPU de consumo compatibles; el requisito indicado es soporte WebGPU y capacidad de asignar los buffers mencionados.
- **Opciones de despliegue**: exclusivamente mediante la librería TypeScript `@vpalmisano/nemotron-decision-webgpu` (repositorio GitHub `vpalmisano/nemotron-decision-webgpu`, instalación con `npm install && npm run build`). No es cargable con `transformers`; para PyTorch, vLLM o SGLang debe usarse el checkpoint original de NVIDIA.
- **Latencia**: 1,2 s para 133 tokens de prompt y 3,2 s para 417 tokens en q4 sobre Apple M4 Pro; q8 aproximadamente un 8% más lento. El throughput mejora al agrupar varias preguntas en un mismo pase.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vpalmisano/nemotron-decision-webgpu` (q4/q8) | 8B | No disponible | Formato WebGPU propietario, navegador | OpenMDW 1.1 | Hugging Face (conversión no oficial) |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` | 8B | No disponible | BF16, PyTorch/vLLM/SGLang | OpenMDW 1.1 | Hugging Face (oficial NVIDIA) |
| Modelos de clasificación tipo encoder (p. ej. BERT/RoBERTa) | 0,1B–0,4B | 512 tokens típicamente | safetensors, ONNX, etc. | Variable | Amplia |

La comparación más directa es con el checkpoint oficial BF16 de NVIDIA: misma arquitectura y licencia, pero el original requiere un backend con GPU y no está optimizado para navegador, mientras que esta conversión sacrifica fidelidad en casos límite (hasta ~0,3 en q4) a cambio de ejecución local en el cliente. Frente a clasificadores encoder tradicionales, el modelo de decisión permite formular preguntas en lenguaje natural sin reentrenamiento, a costa de un tamaño y unos requisitos de memoria mucho mayores. No se dispone de datos de benchmarks comparativos entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- **Conversión no oficial**: no está afiliada ni respaldada por NVIDIA; los pesos son un derivado cuantizado del modelo original.
- **Fidelidad de la cuantización**: en q4, las respuestas límite pueden cambiar su respuesta principal respecto a BF16 (hasta ~0,3 de probabilidad); en las pruebas realizadas, 2 preguntas límite cambiaron de respuesta. El autor recomienda validar con datos propios antes de confiar en las variantes cuantizadas para decisiones importantes.
- **Evaluación limitada**: las comprobaciones de fidelidad son spot checks sobre un puñado de peticiones, no una evaluación a escala de benchmark.
- **Formato no estándar**: los archivos no son cargables con `transformers`; requieren la librería TypeScript específica y un navegador con WebGPU.
- **Requisitos de memoria elevados para navegador**: 4,5–8 GiB de memoria GPU, lo que excluye muchos dispositivos de consumo y móviles.
- **Sesgos, alucinación y seguridad**: la model card remite a la del modelo original de NVIDIA para información sobre usos previstos, limitaciones, sesgos, seguridad y privacidad, que aplica igualmente a estos pesos; no se detallan en la información disponible.
- **Licencia**: OpenMDW License 1.1; deben revisarse los términos del archivo LICENSE y NOTICE para uso comercial.
- **Idiomas**: etiquetado como inglés y multilingüe, pero sin detalle de cobertura por idioma ni evaluación multilingüe publicada.

## Enlaces

- Hugging Face: https://huggingface.co/vpalmisano/nemotron-decision-webgpu
- Modelo base oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio GitHub de la librería y demo: https://github.com/vpalmisano/nemotron-decision-webgpu
- Documentación del formato: https://github.com/vpalmisano/nemotron-decision-webgpu/blob/main/docs/FORMAT.md
