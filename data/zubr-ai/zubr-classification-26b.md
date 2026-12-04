# Zubr-AI/zubr-classification-26b

## Resumen

zubr-classification-26b es un modelo de clasificación y decisión de 26 mil millones de parámetros desarrollado por Zubr-AI, adaptado por ajuste fino del modelo instruct de Google gemma-4-26B-A4B. Su rasgo diferenciador es una tecnología propietaria denominada Vocabulary-Constrained Token Generation (VCTG), que restringe la generación a un diccionario cerrado de tokens permitidos (letras de clase, dígitos de puntuación) de forma que la salida es siempre una etiqueta válida y parseable por máquina, eliminando la posibilidad de respuestas fuera de lista.

El modelo se distribuye en formato GGUF cuantizado a Q3_K_M (~13,3 GB) y conserva las capacidades generativas de su base Gemma 4, por lo que puede operar en dos modos: modo decisión (clasificación mediante VCTG) y modo chat convencional. Incluye tres conjuntos de etiquetas predefinidos: `choice` (A–Z, hasta 26 clases), `score` (0–9) y `noul` (A/B para decisiones binarias).

Es relevante porque propone un enfoque determinista para tareas de clasificación con modelos de gran tamaño, con un coste de cuantización nulo en precisión según sus datos de calibración, y porque admite 48 idiomas, lo que lo sitúa como una alternativa orientada a producción para etiquetado y análisis de textos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4 26B A4B) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B por token (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (imatrix) en el repositorio; otras no disponibles |
| Idiomas soportados | 48 (ru, be, en, es, fr, de, nl, ja, it, pl, da, ro, el, uk, br, ar, fa, tr, bn, id, hi, ne, pa, ta, te, zh, pt, ga, uz, tg, tk, lt, sr, bg, sv, fi, ca, gl, is, mr, kn, kk, bs, he, ur, cy, rm, mn) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (model.gguf, ~13,33 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B, un transformer de mezcla de expertos con aproximadamente 26B de parámetros totales y unos 4B activos por token, en su variante instruct cuantizada a Q3_K_M con imatrix. Sobre esa base, Zubr-AI aplica un ajuste fino de una cabeza de decisión (Trainaya PyTorch Decision Head) con regularización KL + RPS + L2-SP, entrenada sobre 3.050 muestras. La innovación principal no está en la arquitectura del transformer sino en el mecanismo de generación VCTG: el texto de entrada se segmenta en unidades a nivel de frase, cada párrafo mantiene su propio contexto compacto y la generación se restringe a un vocabulario cerrado de etiquetas predefinidas, de modo que cada paso de decodificación solo puede producir tokens del diccionario permitido.

La temperatura de muestreo está calibrada por tamaño de conjunto de etiquetas, desde 4,891 para 11 o más opciones hasta 10,3 para puntuaciones. Según los datos de calibración del autor, la cuantización a Q3_K_M no degrada la precisión: los resultados tras cuantizar coinciden exactamente con los out-of-fold.

## Capacidades

- Clasificación con vocabulario restringido: etiquetas A–Z (hasta 26 clases), puntuaciones 0–9 y decisiones binarias A/B.
- Salida determinista y parseable: al restringirse a tokens del diccionario, no puede emitir respuestas fuera de lista.
- Análisis y resumen de textos largos mediante segmentación por frases y contexto por párrafo.
- Generación de texto convencional en modo chat, heredada del modelo base Gemma 4.
- Capacidades multilingües amplias (48 idiomas declarados).
- Conocimiento general extenso procedente del entrenamiento del modelo base.
- Dos modos en un mismo GGUF: modo decisión (VCTG) y modo conversacional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Clasificación de sentimiento y temas en soporte al cliente: con el conjunto `choice` (A–Z) se pueden etiquetar hasta 26 categorías de tickets o intenciones, con salida siempre válida para el pipeline posterior.
- Moderación de contenido binaria: usando `noul` (A/B) para decidir seguro/no seguro o relevante/irrelevante, con una precisión reportada del 86,04 % out-of-fold.
- Puntuación de relevancia en motores de búsqueda o RAG: el conjunto `score` (0–9) permite graduar la relevancia de documentos o pasajes de forma numérica y parseable.
- Enrutamiento de consultas en sistemas multiagente: clasificar la consulta en una de hasta 26 rutas o intenciones para dirigirla al agente o herramienta adecuada.
- Análisis de documentos largos: la segmentación por frases y el contexto por párrafo permiten resumir o describir textos extensos de forma estable sin perder el hilo.
- Etiquetado multilingüe a escala: al cubrir 48 idiomas, sirve para clasificar corpus en varios idiomas con un único modelo y un mismo esquema de etiquetas.
- Análisis de encuestas y formularios abiertos: convertir respuestas de texto libre en categorías o escalas numéricas para su explotación estadística.

## Benchmarks y rendimiento

Datos de precisión de la cabeza de decisión según `calibration.json` del autor:

| Metrica | Baseline | OOF (out-of-fold) | Tras cuantizacion |
|---|---|---|---|
| Precision total | 77,28 % | 78,36 % | 78,36 % |
| choice (A–Z) | 76,83 % | 77,44 % | 77,44 % |
| score (0–9) | 58,52 % | 59,26 % | 59,26 % |
| noul (A/B) | 84,26 % | 86,04 % | 86,04 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q3_K_M ocupa ~13,3 GB; se requiere al menos esa cantidad de memoria, más overhead del runtime.
- CPU: se exige CPU con soporte AVX2 como mínimo; el autor recomienda encarecidamente usar GPU (NVIDIA o AMD).
- GPU recomendadas: no disponible en detalle; por tamaño del archivo, una GPU con 16 GB o más de VRAM (por ejemplo RTX 4090, A100, H100) es el escenario natural. Una GPU consumer de 16 GB podría alojarlo con margen ajustado.
- Despliegue: llama.cpp / Ollama (se incluye `Modelfile` para Ollama y `ollaya_config.json` con motor llama y layout llm-logits-v1). Otros motores (vLLM, TGI) no se mencionan.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zubr-classification-26b | ~26B (MoE, ~4B activos) | no disponible | Clasificación con vocabulario restringido (VCTG) | apache-2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B | ~26B (MoE, ~4B activos) | no disponible | Modelo generativo instruct general | Gemma (términos de Google) | Pesos en Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | ~27B | no disponible | Modelo generativo cuantizado ternario | no disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La precisión en el conjunto `score` (0–9) es notablemente inferior (59,26 %) que en `choice` (77,44 %) y `noul` (86,04 %); conviene calibrar el umbral de uso según la tarea.
- La calibración se basa en 3.050 muestras, un volumen limitado que puede no representar dominios muy distintos al de entrenamiento.
- El mecanismo VCTG restringe la salida a etiquetas predefinidas: no es adecuado para tareas que requieran texto libre en modo decisión (para eso debe usarse el modo chat).
- Sesgos conocidos: no disponible en la información proporcionada; al heredar el modelo base Gemma 4, puede arrastrar los sesgos de este.
- Riesgo de alucinación: reducido en modo decisión por la restricción de vocabulario, pero presente en modo chat convencional.
- Licencia apache-2.0 para este repositorio, aunque el modelo base Gemma 4 está sujeto a los términos de licencia de Google; conviene verificar la compatibilidad para uso comercial en producción.
- Requiere CPU con AVX2 o GPU; el rendimiento en CPU pura puede ser muy limitado por el tamaño del modelo.
- Idiomas: se declaran 48, pero no se aportan métricas de calidad por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/zubr-classification-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Modelo base cuantizado alternativo: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
