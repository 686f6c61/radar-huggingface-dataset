# Raynalop/meddroid-v9-alpha85

## Resumen

MedDroid-v9 Alpha85 es un prototipo de investigación para segundas opiniones clínicas en modo offline, publicado por Raynalop (equipo Binhere) como un archivo GGUF cuantizado en Q4_K_M. Deriva de `google/medgemma-4b-it`, un modelo multimodal de Google de aproximadamente 3.880 millones de parámetros orientado al ámbito sanitario, al que se le aplicó un ajuste fino LoRA (`CryptoGod97/meddroid-v9-lora`) sobre un conjunto de datos de razonamiento diagnóstico reconstruido a partir de PMC (Hybrid2100).

El modelo resuelve una tarea muy concreta: dado un caso clínico, generar en dos llamadas secuenciales (1) un diagnóstico diferencial ordenado con evidencia y nivel de incertidumbre y (2) preguntas y pruebas complementarias coherentes con ese diferencial. Su relevancia actual es que demuestra un flujo de trabajo reproducible y auditable —con hashes SHA-256 de entrada y salida, verificaciones de formato y evaluación en GPU de consumo— para modelos médicos ejecutables sin conexión.

Es un prototipo de investigación, no un dispositivo médico ni una herramienta clínica validada. Solo en inglés, con licencia Health AI Developer Foundations y un tamaño de repo de 2,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido multimodal (base `google/medgemma-4b-it`), ajustado mediante LoRA y exportado a GGUF |
| Parametros totales | 3.880.263.168 (metadatos de pesos completos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el entrenamiento SFT usó una secuencia máxima de 3072 tokens) |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado: `alpha85_stock.Q4_K_M.gguf`, 2.489.902.656 bytes) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `health-ai-developer-foundations` (Other); términos en developers.google.com/health-ai-developer-foundations/terms |
| Formato de pesos | GGUF |
| Pipeline | text-generation (conversacional, endpoints_compatible) |
| Modelo base | `google/medgemma-4b-it` y `CryptoGod97/meddroid-v9-lora` |
| Metodo de mezcla | Mezcla de pesos BF16: W0 + 0,15 Δhost + 0,85 Δhybrid en 238 proyecciones, conservando 206 payloads de otros tensores |
| Autores | Raynalop / Binhere |

## Arquitectura y entrenamiento

La arquitectura subyacente es `medgemma-4b-it`, un transformer multimodal de la familia Gemma 3 de Google orientado a tareas médicas, con aproximadamente 4.000 millones de parámetros. Sobre esa base se aplicó un ajuste supervisado con LoRA de rango 8 y alpha 16, una época, batch 1, acumulación de gradiente 8, 262 actualizaciones, learning rate 4,5e-5, secuencia máxima de 3072 y SFT *completion-only* (solo se entrena la parte generada).

Los datos provienen de Hybrid2100: 2.096 filas de entrenamiento derivadas de 1.642 identificadores PMC del split de entrenamiento del organizador (1.642 ejemplos de diferencial y 454 de preguntas/pruebas). De esas filas, 1.980 se reconstruyeron a partir de V5 y 116 proceden de Smoke61 archivado. Cuatro filas internas de validación LoRA usan dos identificadores separados. La procedencia original es MedCaseReasoning (Wu et al., 2025), con licencia MIT en los metadatos del dataset frente a CC BY 4.0 en datos / MIT en código del repositorio de los autores, y términos de reutilización específicos por artículo.

El artefacto Alpha85 es una mezcla de pesos verificada byte a byte entre Linux y Windows, cuantizada después con el cuantizador Q4_K_M estándar. La reconstrucción exacta de las entradas históricas de SFT se demostró a partir de los intermedios archivados V5/Smoke61 y de sus hashes SHA-256, no mediante regeneración independiente desde los artículos en bruto. Sí se ha demostrado la reconstrucción exacta del artefacto final a partir del adaptador entrenado y la plantilla.

## Capacidades

- Generación de texto en inglés con foco en terminología y razonamiento clínico.
- Generación de un diagnóstico diferencial ordenado con evidencia, incertidumbre y valores de probabilidad estimados por el modelo.
- Generación condicionada de preguntas y pruebas diagnósticas a partir del diferencial propuesto (contrato de dos llamadas secuenciales).
- Salida estructurada en JSON estricto: en Kaggle T4, 39 de 40 objetos JSON válidos y 20/20 contratos de dos llamadas correctos.
- Ejecución completamente offline sobre hardware de consumo.
- Capacidad multimodal heredada de MedGemma 4B (no documentada ni evaluada en esta variante de texto).
- Soporte de tool calling y de agentes: no documentado en la información disponible.
- Idiomas distintos del inglés: no soportado explícitamente (etiqueta `language: en`).

## Casos de uso

- Segunda opinión clínica offline en entornos sin conectividad: el modelo se ejecuta en local sobre un portátil con GTX 1650 o una T4, generando diferencial y pruebas en dos llamadas, lo que resulta Adecuado para investigación de campo o despliegue en zonas sin acceso a servicios en la nube.
- Evaluación comparativa de pipelines de razonamiento médico: su contrato de dos llamadas y los conjuntos de evaluación documentados (public20 y holdout80) permiten medir de forma reproducible cambios en el pipeline y detectar regresiones.
- Investigación en matching y evaluación de diagnósticos: el modelo se usa como generador de hipótesis que luego se puntúa por solapamiento léxico o coincidencia normalizada de nombres, útil en estudios metodológicos sobre métricas de evaluación clínica.
- Conjunto de pruebas para sistemas de revisión clínica: los pares de preguntas/pruebas generados sirven de material de referencia para validar sistemas que comprueban coherencia entre diagnósticos y estudios propuestos.
- Reproducción de experimentos: el diseño de mezcla y cuantización con hashes verificables (SHA-256 del GGUF: `9a92a56e55397ab2cc6ca120d0f42d5ceba3216e5e6ba7b4747305f663dc41a8`) permite reproducir exactamente el modelo en entornos de investigación con presupuesto limitado.
- Material educativo sanitario: el desglose de razonamiento en diferencial, evidencia e incertidumbre sirve para formar clínicos en estructuración de diagnósticos diferenciales, siempre bajo supervisión experta.

## Benchmarks y rendimiento

Los datos son del propio autor y corresponden al contrato de dos llamadas (diferencial + pruebas) evaluado con coincidencia léxica y con coincidencia exacta normalizada de nombres.

| Evaluacion (denominador completo) | Backend | Top-1/3/5 lexico | Top-1/3/5 exacto normalizado | Formato / forma | Pruebas vacias | Latencia |
|---|---|---:|---:|---:|---:|---:|
| Organizer public20 | Kaggle T4 CUDA | 7/8/8 | no medido | 20/20 formato oficial valido | no contabilizado | 16,3 s media |
| Holdout80 interno - MedDroid-v9 original | GTX1650 Vulkan | 21/32/34 | 5/10/11 | 50/80 forma estricta | 1/80 | 51,06 s mediana |
| Holdout80 interno - Alpha85 | GTX1650 Vulkan | 22/34/36 | 4/10/11 | 73/80 forma estricta | 4/80 | 36,52 s mediana |
| Local frozen30 (public20 + 10 independientes) | GTX1650 Vulkan | 9/11/12 | 3/3/3 | 30/30 forma estricta | 0/30 | 37,725 s mediana |

En la tabla resumen de la model card se publican además los porcentajes Top-1/Top-3/Top-5: 35 %/40 %/40 % en public20 (T4), 27,5 %/42,5 %/45 % en Alpha85 sobre holdout80 (GTX 1650) frente a 26,25 %/40 %/42,5 % del modelo original en el mismo cohorte. En Kaggle T4 se registraron 0 errores y 0 problemas de formato; las 35 capas del modelo quedaron descargadas en GPU.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF en Q4_K_M ocupa 2,49 GB, por lo que la inferencia requiere en torno a 3 GB de VRAM como mínimo; se ha ejecutado completamente en una GTX 1650 (4 GB) y en una T4 de Kaggle.
- GPU recomendadas: NVIDIA GTX 1650 (4 GB) verificada empíricamente; T4 verificada; con margen holgado funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, sin datos de throughput publicados para estas.
- En GPU de consumo: sí; la GTX 1650 con backend Vulkan es la configuración de referencia del autor.
- Opciones de despliegue: el formato GGUF es compatible con llama.cpp y Ollama; la librería declarada es `gguf` y el modelo está marcado como endpoints_compatible. No se documentan despliegues con vLLM ni TGI por convivir el GGUF con la mezcla BF16 subyacente.
- Latencia medida: 16,3 s de media en T4 CUDA (public20); 36,52 s de mediana en GTX 1650 Vulkan (holdout80); 37,725 s de mediana en GTX 1650 sobre frozen30. Se estima que ambas llamadas por caso van incluidas en esos tiempos, aunque no se desglosan por llamada.
- Throughput (tokens/s): no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en holdout80 / public20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Alpha85 (este) | ~3,88 B | no disponible | 22/34/36 Top-1/3/5 (holdout80); 7/8/8 en public20 | health-ai-developer-foundations | GGUF Q4_K_M en HF |
| MedDroid-v9 original | ~3,88 B | no disponible | 21/32/34 Top-1/3/5 (holdout80) | adaptador LoRA derivado | `CryptoGod97/meddroid-v9-lora` |
| `google/medgemma-4b-it` (base) | ~4 B | no disponible | no evaluado en este benchmark | Health AI Developer Foundations | HF |
| Otras alternativas médicas de ~4 B o configuraciones MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a otros modelos médicos de la misma categoría (p. ej. MedGemma sin ajuste o modelos MoE médicos) dentro de la información proporcionada.

## Limitaciones y advertencias

- Prototipo de investigación: explícitamente no es un dispositivo médico ni una herramienta clínica validada. No se garantizan resultados ni calibración clínicas.
- Riesgo de alucinación clínica: el autor indica que los valores de probabilidad son estimaciones sin calibrar y que códigos ICD, contraindicaciones, pruebas y diagnósticos requieren revisión clínica independiente.
- Evaluación con métricas proxy: el solapamiento de palabras clave puede contar coincidencias clínicamente imprecisas; la coincidencia exacta normalizada de nombres también es una aproximación.
- Errores observados en el conjunto interno de 80 casos: 18 diagnósticos duplicados, 4 listas de pruebas vacías, un flag de esquema y 3 reintentos. La tasa de pruebas vacías empeora de 1/80 (original) a 4/80 (Alpha85).
- Sesgados por diseño: en la pantalla de solapamiento literal se activaron 5 de 523 cadenas de hechos, lo que puede marcar paráfrasis legítimas; no se establece seguridad clínica a partir de cero flags.
- Idioma: solo inglés. Modelo evaluado únicamente en esa lengua.
- Trazabilidad parcial: la reconstrucción exacta de las entradas históricas de SFT requiere los intermedios V5/Smoke61; no se ha demostrado regeneración independiente desde artículos en bruto, ni se registró el orden de commits/envío del snapshot histórico.
- Datos: el repositorio público no incluye texto clínico en bruto ni datos de evaluación no públicos; la limpieza posterior del corpus puso en cuarentena 3 filas de 2 IDs del organizador, pero este artefacto conserva el ajuste histórico Hybrid.
- Licencia: `health-ai-developer-foundations` con términos propios; la reutilización comercial debe revisarse contra esos términos y contra los términos por artículo del dataset original (MIT vs CC BY 4.0).
- Métricas publicadas del autor: los números de public20 son del harness público del organizador, no una posición en el leaderboard oculto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raynalop/meddroid-v9-alpha85
- Descarga directa del GGUF Q4_K_M: https://huggingface.co/Raynalop/meddroid-v9-alpha85/resolve/main/alpha85_stock.Q4_K_M.gguf
- Cuaderno de Kaggle (entrenamiento y evaluación): https://www.kaggle.com/code/bnhere/meddroid-v9-alpha85-training-and-evaluation
- Demostración en vídeo: https://youtu.be/Dc9emAmDoAM
- Escrito de la competición: https://www.kaggle.com/competitions/meddroid-v9-hackathon/writeups/new-writeup-1797928687272
- Términos de la licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Adaptador LoRA: https://huggingface.co/CryptoGod97/meddroid-v9-lora
