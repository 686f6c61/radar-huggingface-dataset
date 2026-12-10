# tiantiaf/childvox-speechocean762-accuracy-whisper-large

## Resumen

ChildVox SpeechOcean762 Accuracy Whisper Large es un modelo de clasificación de audio derivado de openai/whisper-large-v3, ajustado por Tiantian Feng y colaboradores (University of Southern California, entre otras instituciones) para evaluar la precisión de la pronunciación en habla infantil y adulta. El modelo se presenta como parte del benchmark ChildVox, aceptado en EMNLP 2026 Main, que evalúa la comprensión y caracterización del sonido a lo largo de la infancia en modelos de audio y modelos de audio-lenguaje.

El modelo resuelve una tarea concreta: clasificar la calidad de la pronunciación en tres categorías derivadas de las puntuaciones originales de SpeechOcean762 (Poor or Understandable, Good y Excellent). Para ello reutiliza el encoder de Whisper Large v3, congelado o parcialmente ajustado, y añade una cabeza de clasificación que emite logits sobre las tres clases, además de exponer embeddings de la representación interna.

Es relevante porque el habla infantil es un dominio históricamente infrarrepresentado en los corpus de ASR y evaluación de pronunciación, y porque ofrece un punto de partida reproducible (cinco particiones o folds) para investigar evaluación automática de pronunciación en población infantil. El repositorio es pequeño (0,3 GB) y la licencia es openrail con restricciones explícitas de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3) con cabeza de clasificación de audio sobre el encoder |
| Parametros totales | no disponible (el repo pesa 0,3 GB; Whisper Large v3 completo ronda 1,55 mil millones, pero el checkpoint publicado no detalla qué componentes incluye) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrada de audio limitada a 10 segundos (16 kHz, mono); Whisper Large v3 admite hasta 30 segundos, pero el autor recorta a 10 |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | multilingüe (etiqueta del modelo); el corpus de evaluación es inglés no nativo |
| Licencia | openrail, con restricción explícita de uso comercial indicada en la model card |
| Formato de pesos | safetensors (librería transformers, con PyTorch Model Hub Mixin) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder entrenado originalmente para reconocimiento y traducción de voz. En este ajuste se emplea únicamente la rama de encoder para extraer representaciones acústicas, sobre las que se aplica una cabeza de clasificación lineal que produce tres logits correspondientes a los niveles de precisión de pronunciación. El wrapper de carga (`WhisperWrapper`) permite solicitar tanto los logits como el vector de embeddings (`return_feature=True`), lo que facilita reutilizar la representación para tareas auxiliares.

El ajuste se realiza sobre SpeechOcean762, corpus de inglés no nativo con anotaciones de calidad a nivel de frase, palabra y fonema, con una composición aproximada de mitad niños y mitad adultos. Las puntuaciones originales se agrupan en tres clases: Poor or Understandable (≤6), Good (7-8) y Excellent (>8). El autor publica cinco folds (índices 1 a 5) para permitir validación cruzada. No se documentan en la información disponible el número de tokens de audio, la composición exacta del split, ni si hubo RLHF, DPO o aumentación de datos. La innovación principal no es arquitectónica sino de dominio: adaptar un modelo de voz de gran escala a la evaluación de pronunciación infantil con un esquema de clasificación gruesa y reproducible.

## Capacidades

- Clasificación de precisión de pronunciación en tres clases (Poor or Understandable, Good, Excellent) a partir de audio de hasta 10 segundos.
- Extracción de embeddings acústicos del encoder de Whisper Large v3 para tareas descendentes (regresión de scores, clustering, análisis de prosodia).
- Procesamiento de habla infantil y adulta, con entrenamiento mixto sobre SpeechOcean762.
- Entrada de audio mono a 16 kHz; no procesa vídeo ni texto como entrada principal.
- Soporte multilingüe heredado del modelo base, aunque el ajuste se ha realizado sobre inglés no nativo.
- No documenta tool calling, function calling, modo thinking, agentes multi-paso ni capacidades de audio-lenguaje generativas: es un clasificador, no un modelo generativo de instrucciones.

## Casos de uso

- Investigación en evaluación automática de pronunciación infantil: el modelo permite obtener una etiqueta gruesa de calidad por segmento de 10 segundos y comparar entre folds para medir la robustez del ajuste en distintos subconjuntos de SpeechOcean762.
- Herramientas de práctica de idiomas para niños: integrado en una aplicación de lectura guiada, el clasificador puede marcar segmentos como Poor, Good o Excellent y activar retroalimentación no diagnóstica, siempre con revisión humana y consentimiento parental.
- Filtrado y curación de corpus de habla infantil: usar los embeddings o las probabilidades para descartar grabaciones de baja calidad antes de entrenar modelos ASR específicos para niños.
- Análisis de prosodia y fluidez en estudios lingüísticos: los embeddings del encoder permiten estudiar la separación entre grupos de edad o de nivel de competencia sin reentrenar desde cero.
- Baseline en benchmarks de audio: sirve como referencia reproducible (cinco folds, métricas F1 y accuracy) para comparar nuevos modelos de evaluación de pronunciación en el benchmark ChildVox.
- Detección de degradación acústica en pipelines de grabación educativa: umbrales sobre la probabilidad de la clase Poor pueden señalar micrófonos mal configurados o entornos ruidosos en aulas.
- Prototipado de sistemas de tutoría de lectura: combinado con un ASR, el clasificador aporta una señal de calidad que puede priorizar qué segmentos revisar manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona las métricas F1 y accuracy como métricas de evaluación, pero no incluye valores numéricos ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo ocupa 0,3 GB, lo que sugiere que el checkpoint publicado no incluye todos los pesos de Whisper Large v3. Si se carga el encoder completo en fp16, se necesitan del orden de 1,5-3 GB de VRAM para inferencia en lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para inferencia en fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas para un clasificador de este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 6 GB o más, aunque el dato exacto no está documentado.
- Opciones de despliegue: el autor proporciona un wrapper propio (`src.model.childvox.whisper_audio.WhisperWrapper`) instalable vía pip desde el repositorio de GitHub; también es posible cargarlo con transformers si se reconstruye la cabeza de clasificación. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es desplegable directamente en llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildVox SpeechOcean762 Accuracy Whisper Large (este) | no disponible (repo 0,3 GB) | 10 s (16 kHz, mono) | Clasificación de precisión en 3 clases | openrail con restricción comercial | Hugging Face + GitHub |
| openai/whisper-large-v3 | ~1,55 mil millones | 30 s | ASR y traducción | MIT (según el modelo base) | Hugging Face, ampliamente soportado |
| Wav2Vec2 / HuBERT ajustados a evaluación de pronunciación | variable (95M-1B) | variable | Regresión o clasificación de scores | variable según checkpoint | Hugging Face |
| Modelos de evaluación de pronunciación específicos de SpeechOcean762 | no disponible | variable | Regresión de scores a nivel de frase/palabra/fonema | variable | Repositorios académicos |

La comparación cuantitativa de rendimiento no está disponible: no se han publicado métricas numéricas para este checkpoint ni una tabla comparativa frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- Uso fuera de alcance explícitamente prohibido por el autor: aplicaciones clínicas o diagnósticas (cribado de trastornos del desarrollo o del lenguaje), evaluación individual del desarrollo sin revisión de un experto, vigilancia y aplicaciones invasivas de la privacidad.
- Restricción de uso comercial: la model card indica "No commercial use", lo que entra en tensión con la etiqueta openrail y debe verificarse antes de cualquier despliegue en producción.
- Datos de habla infantil altamente sensibles: requieren consentimiento de las familias, aprobación de un comité de ética o IRB y cumplimiento de la normativa aplicable (por ejemplo, RGPD en la Unión Europea).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea: la salida es una etiqueta gruesa de tres clases y no sustituye una evaluación fonética detallada.
- Limitación de contexto de audio: los segmentos se recortan a 10 segundos, de modo que grabaciones más largas deben dividirse, lo que puede perder información prosódica de la frase completa.
- Sesgo de dominio: el ajuste se realiza sobre inglés no nativo de SpeechOcean762; el rendimiento en otros idiomas, acentos o edades fuera de la distribución no está documentado.
- El modelo base es Whisper Large v3, con los sesgos conocidos de sus datos de entrenamiento en cuanto a acentos, géneros y condiciones de grabación.
- No se documentan tasas de error por subgrupo (edad, género, L1), por lo que no es posible evaluar la equidad del clasificador con la información disponible.
- El repositorio tiene muy poca tracción (13 descargas, 1 like) y no se han publicado métricas; trátese como un artefacto de investigación, no como un componente listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-speechocean762-accuracy-whisper-large
- Repositorio GitHub del proyecto ChildVox: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset SpeechOcean762 (paper Interspeech 2021): https://doi.org/10.21437/Interspeech.2021-1259
- Contacto del autor: tiantiaf@usc.edu
