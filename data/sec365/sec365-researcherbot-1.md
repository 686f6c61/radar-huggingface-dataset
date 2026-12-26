# Sec365/sec365-researcherbot-1

## Resumen

Sec365 ResearcherBot-1 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Sec365 y entrenado 100 % desde cero en PyTorch puro. Con 19,9 millones de parámetros totales y unos 10 millones activos por token (top-2 de 8 expertos), integra un tokenizador BPE propio, un encoder de visión basado en parches de 64×64 píxeles, un encoder de audio sobre espectrogramas mel y un decoder transformer de 6 bloques con RoPE, RMSNorm y SwiGLU.

Resuelve el problema de demostrar experimentalmente una arquitectura multimodal dispersa de tamaño reducido entrenada sin modelos pre-entrenados ni frameworks de LLM, completamente desde cero. Resulta relevante sobre todo como material docente y de investigación sobre arquitecturas MoE multimodales de bajo coste, ya que se entrenó en una única NVIDIA RTX 3060 de 12 GB.

Se trata de un Small Language Model (SLM) con contexto máximo de 256 tokens, vocabulario de 1.024 tokens y entrenado en un corpus sintético en portugués brasileño sobre investigación en IA, metodología científica y ciberseguridad. El propio autor lo describe como una demo de arquitectura, no como un asistente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 6 bloques con MoE (camadas 0, 2 y 4 con 8 expertos top-2 y SwiGLU; camadas 1, 3 y 5 densas con SwiGLU); encoders separados de visión y audio; RoPE, RMSNorm y weight tying |
| Parametros totales | 19,9 M |
| Parametros activos | ~10 M por token (top-2 de 8 expertos) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués brasileño (corpus de entrenamiento) y etiquetado como en; vocabulario sin acentos |
| Licencia | cc-by-nc-4.0 según la model card y los metadatos de HF (la descripción en inglés de la model card menciona Apache-2.0: existe contradicción) |
| Formato de pesos | PyTorch (pytorch, checkpoint desde cero); tamaño del repo 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura combina tres torres de entrada con un decoder compartido. La modalidad texto usa un embedding de tokens más un embedding de modalidad; la visión emplea un patch embedding con Conv2d 8×8, un token CLS, embedding posicional y una capa de self-attention (64 parches por imagen de 64×64 RGB); el audio convierte espectrogramas mel de 64 bandas en parches de 16 cuadros con CLS, embedding posicional y una capa de self-attention. Las tres representaciones se concatenan y pasan a un decoder de 6 bloques con d_model de 304, 8 cabezas de atención causal (d_head 38), RoPE, RMSNorm y FFN SwiGLU, alternando capas MoE (con roteador top-2 sobre 8 expertos y pérdida de load balancing) y capas densas. El LM head comparte pesos con el embedding.

El entrenamiento se realizó íntegramente desde cero, con tokenizador BPE de 1.024 tokens entrenado sobre el corpus del dominio, en un dataset sintético sobre metodología científica, investigación en IA y ciberseguridad, sobre una NVIDIA RTX 3060 de 12 GB. No se indica número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF o DPO (no disponible). Los datos de visión y audio son formas geométricas generadas por código y espectrogramas sintéticos.

## Capacidades

- Generación de texto en portugués brasileño dentro del dominio de investigación, metodología científica y ciberseguridad.
- Razonamiento básico de pregunta-respuesta dentro del dominio, con cobertura de casos límite y preguntas reformuladas.
- Capacidad multimodal de visión: reconocimiento de forma y color en imágenes sintéticas de 64×64.
- Capacidad multimodal de audio: clasificación de tipo de sonido en espectrogramas mel sintéticos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta thinking mode ni otras modalidades adicionales.
- Capacidad multilingüe limitada a portugués brasileño (y etiquetado como en), sin acentos en el vocabulario.

## Casos de uso

- Docencia y demostración de arquitecturas MoE: el checkpoint permite inspeccionar un flujo completo (tokenizador, encoders, decoder, roteador top-2) de 19,9 M de parámetros entrenable en hardware de consumo.
- Prototipado de fusión multimodal: sirve como base para experimentar con embeddings de modalidad y concatenación de representaciones texto-imagen-audio.
- Validación de pipelines de entrenamiento from-scratch: útil para comprobar scripts de entrenamiento, checkpoints y evaluación en una RTX 3060 de 12 GB.
- Clasificación de formas y colores en imágenes sintéticas: el benchmark reporta 76,8 % de acierto conjunto y 86,8 % en color.
- Investigación sobre datasets sintéticos: referencia de cómo se comporta un modelo que memoriza el corpus (100 % en preguntas vistas frente a 70,3 % en reformuladas).
- Experimentos de cuantización o compresión para SLM: al ser un modelo pequeño (repo de 0,2 GB), permite pruebas rápidas de técnicas de reducción de tamaño, aunque no publica soporte de cuantización.

## Benchmarks y rendimiento

Resultados publicados por el autor en su benchmark propio de 811 pruebas (método de verificación: presencia de al menos una palabra clave esperada):

| Modalidaco / categoria | Ejemplos | Acierto |
|---|---|---|
| Texto (preguntas y respuestas) | 401 | 87,5 % |
| Texto - originales (vistas en entrenamiento) | 50 | 100,0 % |
| Texto - reformuladas | 101 | 70,3 % |
| Texto - nuevas (fuera de entrenamiento) | 100 | 89,0 % |
| Texto - casos límite | 50 | 88,0 % |
| Texto - metodología científica | 50 | 94,0 % |
| Texto - ciberseguridad | 50 | 100,0 % |
| Imagen (forma y color juntas) | 250 | 76,8 % |
| Imagen - solo forma | 250 | 80,0 % |
| Imagen - solo color | 250 | 86,8 % |
| Audio (tipo de sonido) | 160 | 87,5 % |
| Score compuesto (50 % texto, 25 % imagen, 25 % audio) | 811 | 84,8 % |

No hay resultados publicados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible. El criterio de evaluación del autor es generoso (exige solo al menos una palabra clave esperada) y el dominio es sintético.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 19,9 M de parámetros, el checkpoint ocupa una parte significativa de un repositorio de 0,2 GB y cabe holgadamente en cualquier GPU consumer actual.
- GPU de entrenamiento empleada: NVIDIA RTX 3060 de 12 GB.
- Cabe en GPU consumer: sí, por tamaño; la RTX 3060 es el hardware documentado de entrenamiento.
- Opciones de despliegue: PyTorch puro con scripts propios; no se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos MoE multimodales de tamaño similar; las alternativas dentro de la familia de SLM multimodales de 10-100 M de parámetros no aparecen referenciadas en la model card.

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 ResearcherBot-1 | 19,9 M (≈10 M activos) | 256 | Texto, imagen, audio | cc-by-nc-4.0 (contradicción con Apache-2.0 en la model card) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de demostración: el propio autor lo describe como demo de arquitectura y no como asistente de producción.
- Memorización del corpus: 100 % en preguntas vistas en entrenamiento frente a 70,3 % en reformuladas, lo que indica sobreajuste severo.
- Evaluación permisiva: el criterio de acierto solo exige contener una palabra clave, por lo que las métricas sobreestiman la calidad real.
- Dominio y datos sintéticos: imágenes de formas geométricas generadas por código y espectrogramas sintéticos; no mide rendimiento en fotos o audio reales.
- Contexto muy limitado: ventana de 256 tokens, insuficiente para conversaciones largas o documentos.
- Vocabulario reducido: 1.024 tokens BPE y ausencia de acentos, con impacto en la calidad del portugués generado (se observan guiones espaciados y textos truncados en la demo).
- Riesgo de alucinación: alto fuera del dominio de entrenamiento; el modelo carece de datos generales.
- Licencia ambigua: los metadatos y la model card declaran cc-by-nc-4.0 (no comercial), mientras la descripción en inglés cita Apache-2.0; hay que aclarar la licencia antes de cualquier uso comercial.
- Uso en producción: no recomendado sin evaluaciones externas y datos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-researcherbot-1
- DOI de la model card: 10.57967/hf/12694
