# Zubr-AI/zubr-text-classification-26b

## Resumen

Zubr Text Classification 26B es un modelo de clasificación y decisión desarrollado por Zubr-AI, adaptado a partir de Gemma 4 26B A4B Instruct de Google. Se distribuye en formato GGUF (~13,3 GB) y gira en torno a una tecnología propietaria denominada Vocabulary-Constrained Token Generation (VCTG), que restringe la generación a un diccionario cerrado de tokens permitidos (letras de clase, dígitos de puntuación). El resultado es una salida determinista y parseable: el modelo no redacta respuestas libres, sino que elige entre un conjunto predefinido de etiquetas.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 25.971.339.550 parámetros totales y aproximadamente 4B parámetros activos por token, heredados del modelo base Gemma 4 26B A4B. Sobre esa base, Zubr-AI entrena una cabeza de decisión (Trainaya PyTorch Decision Head con regularización KL + RPS + L2-SP) sobre 3.050 muestras, manteniendo además las capacidades generativas del modelo original en un segundo modo de uso.

Su relevancia actual radica en dos factores: la cuantización a Q3_K_M no degrada la precisión respecto a los resultados out-of-fold (78,36 % en ambos casos), y el modelo incorpora tres conjuntos de etiquetas listos para usar (choice A-Z, score 0-9 y noul A/B) que cubren clasificación multiclase, puntuación numérica y decisiones binarias. Está publicado bajo licencia Apache 2.0 y declara soporte para más de 45 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Gemma 4 26B A4B) con cabeza de decisión VCTG |
| Parametros totales | 25.971.339.550 |
| Parametros activos | ~4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (imatrix), distribuido en GGUF |
| Idiomas soportados | ru, be, en, es, fr, de, nl, ja, it, pl, da, ro, el, uk, br, ar, fa, tr, bn, id, hi, ne, pa, ta, te, zh, pt, ga, uz, tg, tk, lt, sr, bg, sv, fi, ca, gl, is, mr, kn, kk, bs, he, ur, cy, rm, mn (46 idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (~13,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos instruct de Gemma 4 26B A4B, un transformer de mezcla de expertos con 26B parámetros totales y ~4B activos por token, cuantizado a Q3_K_M con imatrix. Sobre esa base, Zubr-AI entrena una cabeza de decisión específica mediante un procedimiento denominado Trainaya PyTorch Decision Head, que combina regularización KL, RPS (Ranked Probability Score) y L2-SP, sobre un conjunto de 3.050 muestras. El modelo base secundario declarado es prism-ml/Ternary-Bonsai-2.5-27B-GGUF.

La innovación central es VCTG (Vocabulary-Constrained Token Generation): en lugar de generar libremente sobre todo el vocabulario, el modelo lo hace sobre un diccionario restringido de etiquetas permitidas, con segmentación a nivel de frase y generación párrafo a párrafo. Cada párrafo mantiene su propio contexto compacto, lo que permite analizar y resumir documentos largos de forma estable sin perder el hilo. Al ser inalcanzables los tokens fuera de lista, el modelo no puede alucinar una respuesta fuera del conjunto permitido. La temperatura de muestreo está calibrada por tamaño del conjunto de etiquetas (desde 4,891 para 11 o más opciones hasta 10,3 para puntuaciones).

## Capacidades

- Clasificación multiclase cerrada mediante el conjunto choice (A-Z, hasta 26 clases): sentimiento, temática, intención, categoría.
- Puntuación numérica mediante el conjunto score (0-9): ratings, grados de relevancia, escalas de calidad.
- Decisión binaria mediante el conjunto noul (A/B): sí/no, seguro/inseguro, relevante/irrelevante.
- Salida determinista y parseable: al restringirse a tokens de diccionario, no produce respuestas fuera de lista.
- Generación de texto conversacional en modo chat normal, conservando las capacidades del modelo base Gemma 4.
- Análisis y resumen de textos largos mediante segmentación por frases y contexto por párrafo.
- Cobertura multilingüe declarada de 46 idiomas, incluidos español, inglés, ruso, chino, árabe o hindi.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Moderación de contenido: usar el conjunto noul (A/B) para clasificar textos como seguro/inseguro en pipelines de revisión, con salida binaria limpia y sin necesidad de postprocesar texto libre.
- Análisis de sentimiento en atención al cliente: clasificar reseñas o tickets en hasta 26 categorías (choice A-Z) para enrutarlos automáticamente al equipo adecuado.
- Puntuación de relevancia en motores de búsqueda: emplear el conjunto score (0-9) para asignar grados de relevancia a documentos recuperados antes del reordenamiento final.
- Clasificación de intención en asistentes conversacionales: mapear cada mensaje del usuario a una de las 26 intenciones predefinidas, con salida determinista que simplifica la lógica de enrutamiento.
- Etiquetado de grandes volúmenes de documentos: el análisis párrafo a párrafo con contexto propio permite procesar corpus largos de forma estable y resumirlos segmento a segmento.
- Clasificación multilingüe: aplicar los mismos conjuntos de etiquetas sobre textos en cualquiera de los 46 idiomas declarados, sin modelos separados por lengua.
- Asistente conversacional general: en modo chat normal, usar el modelo como instruct estándar cuando se requiera generación libre además de clasificación.

## Benchmarks y rendimiento

Datos de calibración publicados en `calibration.json`:

| Metrica | Baseline | OOF (out-of-fold) | Tras cuantizacion |
|---|---|---|---|
| Precision total | 77,28 % | 78,36 % | 78,36 % |
| choice (A-Z) | 76,83 % | 77,44 % | 77,44 % |
| score (0-9) | 58,52 % | 59,26 % | 59,26 % |
| noul (A/B) | 84,26 % | 86,04 % | 86,04 % |

La cuantización a Q3_K_M no supone pérdida de precisión: los resultados tras cuantizar coinciden exactamente con los out-of-fold. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- CPU con AVX2 o GPU (NVIDIA/AMD); la model card recomienda encarecidamente usar GPU.
- VRAM estimada para inferencia: el archivo GGUF ocupa ~13,3 GB en Q3_K_M; se necesita algo más de esa cifra para el contexto y los buffers de ejecución.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, encaja en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090, RTX A6000) y en A100/H100 con holgura.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 16 GB o más de VRAM dada la cuantización Q3_K_M; no confirmado explícitamente por el autor.
- Opciones de despliegue: Ollama (incluye `Modelfile` listo para usar), llama.cpp (formato GGUF, motor llama con layout llm-logits-v1). vLLM y TGI: no disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prestacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zubr Text Classification 26B | 26B (MoE, ~4B activos) | no disponible | 78,36 % precision total (calibracion propia) | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-26B-A4B | 26B (MoE, ~4B activos) | no disponible | no disponible | no disponible | modelo base en Hugging Face |
| prism-ml/Ternary-Bonsai-2.5-27B-GGUF | 27B | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Precisión limitada en puntuación numérica: el conjunto score (0-9) alcanza solo el 59,26 %, notablemente por debajo de choice (77,44 %) y noul (86,04 %).
- La calibración se basa en 3.050 muestras; el rendimiento en dominios distintos al de entrenamiento puede degradarse.
- El modo de decisión está restringido a los conjuntos de etiquetas definidos en `decision.json`; no puede emitir respuestas fuera de lista.
- Riesgo de alucinación reducido en modo VCTG, pero presente en modo chat normal, donde conserva el comportamiento generativo del modelo base.
- Longitud de contexto no documentada en la información disponible.
- El soporte de 46 idiomas es una declaración del autor; no se aportan métricas por idioma que lo respalden.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Gemma 4 de Google, que pueden imponer restricciones adicionales.
- El modelo depende de una tecnología propietaria (VCTG) y de un runtime específico (librería VCTG, motor llama con layout llm-logits-v1); la portabilidad a otros stacks no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/zubr-text-classification-26b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Modelo base secundario: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
