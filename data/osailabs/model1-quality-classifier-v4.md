# OSAILABS/model1-quality-classifier-v4

## Resumen

OSAILABS/model1-quality-classifier-v4 (denominado CompressNet-v4 por su autor) es un clasificador de calidad de corpus a nivel de byte y sin tokenizador BPE, desarrollado por OSAI Labs como componente de curación de datos para su Model 1 de preentrenamiento. Con 21,32 millones de parámetros, resuelve el cuello de botella del filtrado de datasets masivos: sustituye el tokenizador BPE en CPU del clasificador anterior por un stem de bytes con stride fijo y un backbone híbrido de ConvNeXt-1D y atención bidireccional con RoPE, procesando directamente UTF-8 sin preprocesado.

El modelo se entrenó mediante destilación multi-profesor a partir de tres sistemas: el clasificador v1 previo (`CompressNet-v3`), el modelo `Qwen/Qwen3-4B-Base` y el MoE de 26,4B `thinkingmachines/Inkling-2-Mini-Base`, sobre 234.806 documentos estratificados de fuentes como OpenCoder, FineWeb-Edu, Cosmopedia-v2, peS2o o Nemotron-STEM-SFT. Además de la puntuación de calidad y aprendibilidad, incorpora una cabeza específica anti-slop (`p_slop`) para rechazar texto generado relleno, spam SEO, bucles degenerativos y volcados sintéticos.

Su relevancia actual reside en el rendimiento medido: alcanza 49,9M tokens-equivalentes/s con batch 2048 en una RTX PRO 6000 Blackwell, sin sobrecarga de BPE en CPU, y mejora de forma notable los coeficientes de correlación frente a la versión anterior (R² medio de 0,7966 frente a 0,3361 sobre `Inkling-2-Mini-Base`). Se distribuye bajo licencia Apache-2.0 en un repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: stem de bytes stride-4 L1 + hash solapado 4B/8B, seguida de ConvNeXt-1D multi-escala 4:2 y atención bidireccional V-Res RoPE |
| Parametros totales | 21.317.810 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa 128 parches locales según la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés y multilingüe (etiquetas `en`, `multilingual`); al operar a nivel de byte, cubre cualquier script UTF-8 |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (85,28 MB) y PyTorch (`library_name: pytorch`) |

## Arquitectura y entrenamiento

La arquitectura elimina por completo el tokenizador BPE: un stem de bytes con stride 4 sobre representaciones L1 de bytes y hashes solapados de 4 y 8 bytes alimenta un tronco híbrido con bloques ConvNeXt-1D en proporción 4:2 (cuatro bloques convolucionales por cada bloque de atención) y atención bidireccional con Rotary Position Embeddings en la variante V-Res. El resultado es un modelo de 21,32M de parámetros totalmente compilable con `fullgraph` y con una tasa de empaquetado UTF-8 de más de 140M tokens-equivalentes/s en un único núcleo de CPU, lo que evita el cuello de botella GIL del tokenizador BPE de 248K de la versión v1.

El entrenamiento se realizó conjuntamente en 3,9 minutos sobre una RTX PRO 6000 Blackwell con 234.806 documentos estratificados de las olas Wave-1 y Wave-2, procedentes de OpenCoder, StackExchange, Nemotron-STEM-SFT, Nemotron-RQA, peS2o, Cosmopedia-v2, FineWeb-Edu, openai/math-primer, TinyStories y un conjunto explícito anti-slop. La supervisión combina tres profesores: el clasificador v1 (`CompressNet-v3`) con sus curvas densas de 128 parches, `Qwen/Qwen3-4B-Base` con métricas reales de compresibilidad de tokens (nll, ic_drop, ent_mean, ent_std, dec_frac, exe_frac, mass16) sobre 23.995 documentos, y `thinkingmachines/Inkling-2-Mini-Base` (26,4B totales / 5,4B activos, 48 capas efectivas) con logits de compresibilidad exactos sobre 9.377 documentos. Una cabeza dedicada `p_slop` se entrenó para rechazar relleno conversacional de LLM, spam SEO, muros de licencias, bucles degenerativos y datos sintéticos.

## Capacidades

- Clasificación de calidad de texto a nivel de byte para curación de corpus de preentrenamiento, con puntuaciones continuas por documento y curvas locales de 128 parches.
- Predicción de aprendibilidad/compresibilidad (NLL, IC-drop, entropía media y desviación, fracciones de código y ejecución) destilada de profesores reales.
- Detección anti-slop mediante la cabeza `p_slop`: rechazo de texto generado relleno, spam SEO/navegación, bucles degenerativos y volcados sintéticos.
- Procesamiento multilingüe sin tokenizador, al operar sobre bytes UTF-8 crudos, aunque las etiquetas declaran solo inglés y multilingüe genérico.
- Inferencia rápida y compilable (`fullgraph`), apta para pipelines de filtrado de miles de millones de documentos.
- Salida por parches locales que permite localizar tramos de baja calidad dentro de documentos largos.
- No declaradas: generación de texto, tool calling, capacidades de agente, visión ni audio (el modelo es exclusivamente un clasificador).

## Casos de uso

- Filtrado de datasets web antes del preentrenamiento: el modelo puntúa cada documento en UTF-8 crudo a más de 140M tokens-equivalentes/s en CPU y 49,9M/s en Blackwell, eliminando documentos de baja calidad sin etapa de tokenización previa.
- Detección de contenido sintético (anti-slop): integrado como puerta de calidad para descartar texto generado por LLM en scraping masivo, usando la cabeza `p_slop` con F1 de 0,9541 en el conjunto de validación de 14.348 ejemplos.
- Selección de datos de código: al estar entrenado con OpenCoder y métricas de fracción ejecutable (`exe_frac`) y fracción de comentarios (`dec_frac`), permite priorizar ficheros de código de mayor valor instructivo frente a boilerplate.
- Construcción de mezclas ajustadas por dominio: las puntuaciones continuas y los objetivos destilados permiten ponderar fuentes (STEM, matemáticas, diálogo) en lugar de aplicar filtros binarios.
- Monitorización de calidad en pipelines de adquisición de datos: el modelo puede ejecutarse en CPU over pipelines de descarga para marcar documentos con curvas de 128 parches anómalas (tramos degenerativos, muros de licencias).
- Evaluación comparativa de corpus nuevos: dado el R² medio de 0,8137 contra un ensemble de profesores de frontera (Inkling-2 de 26,4B + Qwen3-4B), sirve como proxy barato de la calidad percibida por modelos grandes.
- Ajuste de umbrales en curación iterativa: la paridad con v3 (Spearman ρ de 0,9039 en `data_value` y 0,8432 en `edu`) permite sustituir la versión anterior conservando la calibración del pipeline.

## Benchmarks y rendimiento

| Benchmark | Classifier v4 (Zero-BPE) | Classifier v3 (v1 HF) |
|---|---|---|
| Inkling-2-Mini-Base (26,4B) R² medio (7 objetivos) | 0,7966 | 0,3361 |
| Inkling-2-Mini-Base NLL R² / Pearson r | 0,8622 / 0,9416 | 0,6261 / 0,8110 |
| Ensemble de frontera (Inkling-2 26,4B + Qwen3-4B) R² medio | 0,8137 | 0,3483 |
| Qwen3-4B-Base Wave-2 R² medio (7 objetivos) | 0,7891 | 0,3618 |
| Qwen3-4B-Base NLL R² / Pearson r | 0,8518 / 0,9374 | 0,6185 / 0,8084 |
| Qwen3-4B-Base IC-Drop R² / Pearson r | 0,4163 / 0,6615 | -0,2060 / 0,4182 |
| Anti-Slop F1 en validación (n=14.348) | 0,9541 (P=0,978, R=0,931) | 0,7056 (`p_trivia`) |
| Paridad con v3 en `edu` R² / Spearman ρ | 0,8432 / 0,8370 | 1,0000 (profesor) |
| Paridad con v3 en `data_value` Spearman ρ | 0,9039 | 1,0000 (profesor) |
| Velocidad en Blackwell (B=2048 / B=4096 bruto) | 49,9M / 38,7M tok-eq/s | 10,7-13,8M en modo eager (~9M extremo a extremo) |

## Requisitos de hardware

- VRAM estimada: con 21,32M de parámetros y pesos en `model.safetensors` de 85,28 MB, la inferencia cabe holgadamente en cualquier GPU de consumo; el tamaño efectivo en memoria depende del batch, no del modelo, que ocupa del orden de cientos de MB con estados intermedios.
- GPU recomendadas: la model card reporta mediciones en RTX PRO 6000 Blackwell (49,9M tok-eq/s con batch 2048). Para cargas de clasificación offline cualquier GPU moderna (RTX 4090, RTX 3090, L4, A10) resulta sobrada; para máxima tasa de filtrado conviene GPU con buena capacidad de cómputo y ancho de banda para batches grandes.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño de 85 MB de pesos.
- Opciones de despliegue: nativo en PyTorch (`library_name: pytorch`), con compilación `fullgraph` recomendada para máximo rendimiento. La model card no menciona integraciones con vLLM, llama.cpp, Ollama ni TGI (no disponibles para esta arquitectura de clasificación); el cuello de botella en pipelines es el empaquetado UTF-8 en CPU, resuelto a más de 140M tok-eq/s por núcleo.
- Latencia y throughput: 49,9M tokens-equivalentes/s con batch 2048 y 38,7M/s con batch 4096 en RTX PRO 6000 Blackwell (medición bruta); la versión v3 alcanzaba 10,7-13,8M/s en modo eager. Latencia por documento individual no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Contexto / ventana | Rendimiento reportado |
|---|---|---|---|---|---|
| OSAILABS/model1-quality-classifier-v4 | 21,32M | Byte-level, sin BPE, ConvNeXt-1D + atención | Apache-2.0 | No disponible (parches de 128) | R² medio 0,7966 frente a Inkling-2; anti-slop F1 0,9541 |
| OSAILABS/model1-quality-classifier-v1 (v3) | No disponible (~6 capas Transformer + BPE 248K) | BPE en CPU + Transformer | Apache-2.0 | No disponible | R² medio 0,3361; anti-slop F1 0,7056; ~9M tok-eq/s extremo a extremo |
| Clasificadores de calidad tipo FastText / n-gramas | No disponible | Bolsas de n-gramas | Variable | No aplica | No disponible en la información proporcionada |
| `thinkingmachines/Inkling-2-Mini-Base` (profesor) | 26,4B totales / 5,4B activos | MoE looped, 48 capas efectivas | No disponible en esta ficha | No disponible | Usado como profesor de frontera, no como clasificador |

Los clasificadores genéricos de calidad (FastText, filtros heurísticos) no aparecen en la información disponible con cifras comparables; la única alternativa con datos verificables es la versión anterior del propio autor.

## Limitaciones y advertencias

- Sesgo de dominio: el entrenamiento destila profesores concretos (Qwen3-4B-Base e Inkling-2-Mini-Base) y datasets principalmente en inglés; su percepción de "calidad" hereda los sesgos y preferencias de esos modelos y conjuntos.
- Sesgo lingüístico: aunque opera a nivel de byte y se etiqueta como multilingüe, las etiquetas de idioma declaradas son `en` y `multilingual` sin listado explícito; el rendimiento sobre idiomas distintos del inglés no está cuantificado en la información disponible.
- Riesgo de falsos positivos/negativos en anti-slop: el F1 de 0,9541 (precisión 0,978, recuperación 0,931) implica aproximadamente un 7% de documentos slop no detectados y un 2% de falsos positivos, aceptable en filtrado masivo pero no en umbrales estrictos sin revisión manual.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí de puntuaciones fuera de distribución con datos muy alejados de las distribuciones de entrenamiento (Wave-1 y Wave-2 citadas en la model card).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; las dependencias de los profesores destilados deben verificarse por separado si se redistribuyen sus derivados.
- Caveats de producción: el modelo sustituye umbrales calibrados de la v1 (`edu` R² de paridad 0,8432, Spearman ρ de 0,8370; `data_value` ρ de 0,9039), por lo que pipelines existentes deben recalibrar cortes antes de desplegar la v4.
- Velocidad bruta frente a extremo a extremo: las cifras de 49,9M tok-eq/s son de cómputo bruto en GPU; la tasa real en producción dependerá del coste de lectura, empaquetado UTF-8 y escritura de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSAILABS/model1-quality-classifier-v4
- Repositorio de código: https://github.com/osailabs/model1-recipe
- Modelo preentrenado asociado (referenciado en la model card): `OSAILABS/model1-pretrain-*`
- Profesor citado: https://huggingface.co/Qwen/Qwen3-4B-Base
- Profesor citado: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- No se han encontrado papers, blogs ni demos adicionales en la búsqueda web proporcionada.
