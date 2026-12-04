# TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v4

## Resumen

Qwen3-VL-8B-Instruct-Cuneiform-v4 es un ajuste fino experimental del modelo vision-language Qwen3-VL-8B-Instruct, desarrollado por el proyecto TRACCERR, especializado en la lectura, transliteración y traducción de escritura cuneiforme sumeria. El modelo parte de los 8.190.735.360 parámetros del Qwen3-VL-8B-Instruct base y se ha adaptado mediante LoRA (con la herramienta Unsloth) sobre un conjunto de datos propio de tablillas cuneiformes, con el objetivo de asistir a asiriólogos, historiadores y lingüistas en la interpretación de documentos de arcilla de hasta 5.000 años de antigüedad.

La versión v4 introduce la traducción de composiciones literarias sumerias como capacidad nueva (no presente en la v3), además de mejoras en la lectura de fotografías de detalle, dibujos lineales e imágenes combinadas. El modelo se distribuye en formatos safetensors y GGUF (este último requiere un proyector de visión `mmproj` adicional en BF16 para procesar imágenes), bajo licencia Apache 2.0. Los idiomas declarados son inglés (`en`) y sumerio (`sux`).

Es relevante ahora porque demuestra un caso de uso especializado de un modelo vision-language de tamaño medio (8B) aplicado a un dominio académico de nicho, con evaluación comparativa frente a la versión anterior y frente al modelo base original, y con la advertencia explícita de que se trata de un prototipo de investigación que no sustituye a un asiriólogo formado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL), ajuste fino con LoRA sobre Qwen/Qwen3-VL-8B-Instruct |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M; el proyector de visión se distribuye en BF16); safetensors en precisión original |
| Idiomas soportados | en, sux (inglés y sumerio) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-VL-8B-Instruct, un transformer multimodal de 8.190 millones de parámetros que procesa pares imagen-texto. El ajuste se realizó mediante LoRA con Unsloth sobre el modelo base, incorporando entrenamiento adicional de visión. El conjunto de datos público de referencia es TRACCERR/Sumtables-Cuneiform-Full-Fable5-Remaster, aunque la v4 añade un nuevo dataset de más de 4.000 conjuntos literarios traducidos que aún no es público. La versión anterior (v3) no había sido entrenada con texto literario.

La innovación principal de la v4 es la incorporación de composiciones literarias sumerias al entrenamiento, lo que eleva la similitud de traducción (chrF) en composiciones literarias reservadas de aproximadamente 24% a aproximadamente 34%. También mejora la lectura de fotografías de detalle, dibujos lineales e imágenes combinadas. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Lectura de fotografías de tablillas de arcilla: identifica signos cuneiformes visibles.
- Interpretación de dibujos arqueológicos lineales empleados por investigadores.
- Transliteración de signos cuneiformes a texto latino académico.
- Reconstrucción de signos cuneiformes a partir de transliteraciones sumerias.
- Traducción de sumerio transliterado a inglés, incluyendo composiciones literarias (novedad en v4) y registros administrativos.
- Traducción directa de imagen a inglés sin transcripción manual intermedia.
- Identificación de periodos históricos y categorías documentales.
- Reconocimiento de material ilegible: indica cuando una imagen no puede interpretarse de forma fiable.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y sumerio según la model card.

## Casos de uso

- Catalogación de colecciones de tablillas: el modelo puede procesar fotografías de tablillas y generar transliteraciones preliminares para que los conservadores prioricen qué piezas requieren revisión experta, gracias a su capacidad de lectura de imágenes y transliteración.
- Traducción preliminar de registros administrativos: útil para obtener versiones inglesas aproximadas de tablillas contables o agrícolas antes de la revisión de un asiriólogo, aprovechando la capacidad de traducción de sumerio a inglés.
- Asistencia a estudiantes de asiriología: permite practicar la lectura de signos cuneiformes comparando la transliteración del modelo con la corrección docente, con la advertencia de que las lecturas deben verificarse.
- Investigación de composiciones literarias: la v4 incorpora traducción de textos literarios sumerios, lo que permite generar borradores de traducción para su posterior cotejo con ediciones académicas.
- Digitalización de archivos arqueológicos: interpretación de dibujos lineales tradicionales para convertirlos en texto legible por máquina, facilitando la búsqueda y el cruce de datos entre colecciones.
- Detección de material no interpretable: el modelo puede señalar imágenes que no permiten una lectura fiable, ayudando a filtrar lotes de fotografías antes de un análisis más costoso.
- Identificación de contexto histórico: clasificación de tablillas por periodo y categoría documental para tareas de inventario y organización de fondos.

## Benchmarks y rendimiento

Los datos de la model card comparan v4 con v3 y con el Qwen3-VL-8B original sobre ejemplos de test excluidos del entrenamiento. La métrica sign-F1 mide la coincidencia de signos (sin comprobar el orden) y chrF mide la similitud de traducción (no el porcentaje de traducciones correctas).

| Capacidad | Qwen3-VL-8B original | v3 | v4 (esta versión) | Cambio vs v3 |
|---|---:|---:|---:|---:|
| Lectura de fotografía de detalle | 0,0% | 46,1% | 52,1% | +6,0 |
| Lectura de tablilla completa | 0,0% | 49,1% | 48,2% | -1,0 |
| Lectura de dibujo lineal | 0,0% | 57,1% | 61,2% | mejora (valor final truncado en la información) |
| Identificación de periodo histórico (traducción directa foto-inglés) | no disponible | 78,3% | 81,7% | +3,4 (dentro del margen de error) |
| Similitud de traducción en composiciones literarias (chrF) | no disponible | ~24% | ~34% | +10 |

La model card advierte que cambios de aproximadamente 2 puntos o menos están dentro del margen de error y no deben interpretarse como mejoras reales. No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 8.190 millones de parámetros, las estimaciones habituales serían aproximadamente 16 GB en FP16/BF16 y alrededor de 5-6 GB en cuantización Q4_K_M, aunque el dato no se confirma en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado en la información; por tamaño (8B) es plausible en GPUs de consumo con cuantización, pero no se especifica.
- Opciones de despliegue: GGUF (se menciona Q4_K_M y el proyector de visión `mmproj-Qwen3-VL-8B-Instruct-Cuneiform-v4-BF16.gguf`), safetensors; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se detallan vLLM, llama.cpp, Ollama o TGI de forma explícita.
- Latencia y throughput estimados: no disponible.

Nota importante de despliegue: para leer imágenes con los archivos GGUF se necesitan dos ficheros juntos, el modelo principal y el proyector de visión `mmproj` en BF16; sin el proyector el modelo no puede ver imágenes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-Cuneiform-v4 | 8.190.735.360 | no disponible | Vision-language especializado en cuneiforme sumerio | apache-2.0 | Hugging Face (safetensors, GGUF) |
| Qwen3-VL-8B-Instruct (base) | 8B (aproximado) | no disponible | Vision-language general | no disponible en la información | Hugging Face |
| Qwen3-VL-8B-Instruct-Cuneiform-v3 | 8B (aproximado) | no disponible | Versión anterior del ajuste cuneiforme | apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de otros modelos especializados en cuneiforme comparables para establecer una comparativa más amplia.

## Limitaciones y advertencias

- Es un prototipo de investigación, no un sustituto de asiriólogos formados; las lecturas y traducciones deben verificarse de forma independiente antes de tratarse como evidencia histórica.
- La lectura de tablilla completa no mejoró respecto a v3 (48,2% frente a 49,1%, dentro del margen de error).
- La similitud de traducción en composiciones literarias es de aproximadamente 34% (chrF), lo que indica traducciones parciales; una buena traducción automática se sitúa en torno a 50-60%.
- El dataset de composiciones literarias usado en v4 no es público todavía, lo que limita la reproducibilidad.
- Idiomas limitados a inglés y sumerio; no se declaran capacidades multilingües adicionales.
- Riesgo de alucinación inherente a modelos generativos; la model card incluye la capacidad de reconocer material ilegible, pero no garantiza que siempre se active.
- No se especifican sesgos conocidos en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un prototipo de investigación y su uso en producción sin validación experta es desaconsejable.
- Para el despliegue GGUF con imágenes es imprescindible incluir el proyector de visión `mmproj` en BF16; sin él, el modelo no procesa imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v4
- Versión anterior v3: https://huggingface.co/TRACCERR/Qwen3-VL-8B-Instruct-Cuneiform-v3
- Dataset público de referencia: https://huggingface.co/datasets/TRACCERR/Sumtables-Cuneiform-Full-Fable5-Remaster
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
