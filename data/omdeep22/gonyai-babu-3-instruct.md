# omdeep22/Gonyai-Babu-3-Instruct

## Resumen

Gonyai-Babu-3-Instruct es un modelo de lenguaje causal de 162,4 millones de parámetros desarrollado por omdeep22, entrenado desde cero con un objetivo centrado en el konkani de Goa escrito en devanagari. Se trata de un transformer de 16 capas con tokenizador BPE propio de 64.000 tokens diseñado para evitar la fragmentación de palabras en escritura devanagari, y ha sido afinado mediante SFT v3 (época 2) sobre 12.853 ejemplos curados que incluyen preguntas y respuestas en konkani, traducciones, aritmética y anclas de rechazo.

El modelo entiende konkani, hindi, maratí e inglés, y responde por defecto en konkani de Goa en devanagari. Su rasgo diferencial es el soporte explícito de grounding mediante etiquetas de contexto (RAG), lo que permite condicionar las respuestas a un pasaje proporcionado y reducir las alucinaciones en preguntas factuales. Es relevante porque cubre un idioma de bajos recursos con muy poca oferta de modelos abiertos, y lo hace con un tamaño que cabe en GPU de consumo.

Con 162 millones de parámetros y 1.024 tokens de ventana de contexto, el modelo está pensado para despliegue ligero y tareas acotadas, no para razonamiento complejo ni conversaciones multi-turno largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 16 capas (d_model=768, 12 cabezas de atención, SwiGLU d_ff=2048, RMSNorm, RoPE theta=10000, embeddings atados) |
| Parametros totales | 162.423.552 (~162,4 M); ~113,2 M sin embeddings |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (seq_len) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors en precisión de entrenamiento; no se documentan recetas de cuantización) |
| Idiomas soportados | gom (konkani de Goa), hi (hindi), mr (maratí), en (inglés) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 16 capas con dimensión 768, 12 cabezas de atención, FFN SwiGLU de dimensión 2.048, normalización RMSNorm y embeddings rotatorios (RoPE) con theta 10.000. Los embeddings de entrada y salida están atados y alcanzan los 64.000 tokens, lo que explica que la mayor parte de los parámetros (unos 49 M) residan en la matriz de embeddings. El tokenizador es un ByteLevel BPE de 64.000 tokens con normalización NFKC, conversión de dígitos devanagari a ASCII y un patrón de división que preserva marcas combinantes y ZWJ/ZWNJ, evitando la fragmentación a mitad de palabra típica en devanagari.

El preentrenamiento se realizó sobre aproximadamente 2.950 millones de tokens en una configuración de 2×T4 en Kaggle, usando un calendario Warmup-Stable-Decay (WSD) y empaquetado con etiquetas de idioma (`<|kok|>`, `<|kok_mt|>`, `<|hin|>`, `<|mar|>`, `<|eng|>`). Se aplicó deduplicación a nivel de párrafo sobre konkani nativo y descontaminación por 13-gramas y a nivel de frase frente a IN22-Gen, IN22-Conv y GomParam-v1. El ajuste SFT v3 (época 2) utilizó 12.853 ejemplos curados (2.417 de RAG con etiquetas de contexto, 2.411 de Q&A general en konkani, 1.916 de Q&A goano, 803 de LIMA, 3.297 de traducción BPCC eng/hin/mar ↔ kok, 1.164 de aritmética, 775 de explicaciones NV_SPEC y 70 anclas de mundo/rechazo), con un 20 % de replay de preentrenamiento (4 filas nativas de konkani y 4 generales por paso de optimizador) y una tasa de aprendizaje de 5e-5 a 5e-6.

## Capacidades

- Generación de texto en konkani de Goa en devanagari, con respuestas en ese idioma incluso cuando la pregunta se formula en inglés, hindi o maratí (100 % de respuestas en konkani para preguntas en idiomas extranjeros).
- Comprensión de hindi, maratí e inglés, con alineación cross-lingual medida mediante sonda de capa sobre IN22-Gen (97,8 % kok↔mar, 97,2 % kok↔eng, 97,0 % kok↔hin).
- Grounding mediante contexto RAG con etiquetas de contexto (bloque `<संदर्भ> ... </संदर्भ>`), que permite responder preguntas factuales a partir de un pasaje proporcionado.
- Traducción bidireccional aproximada entre inglés, hindi y maratí hacia konkani (chrF de 38,71 en eng→kok, 32,83 en hin→kok y 38,85 en mar→kok en IN22-Gen).
- Aritmética básica en modo chat, con un 12,00 % de coincidencia exacta en el conjunto evaluado.
- Rechazo de premisas imposibles y de peticiones inseguras (anclas de rechazo incluidas en el SFT).
- Plantilla de chat con roles system/user/assistant y etiquetas de idioma.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (no documentados).

## Casos de uso

- Atención al ciudadano en Goa: el modelo puede responder preguntas frecuentes en konkani de Goa a partir de un contexto documental inyectado con las etiquetas de contexto, lo que reduce las alucinaciones en información administrativa o local.
- Traducción asistida al konkani: integrado en un pipeline que reciba texto en inglés, hindi o maratí y devuelva una versión en konkani devanagari, útil para señalética, avisos públicos o contenido educativo.
- Q&A sobre documentos locales: con la ventana de 1.024 tokens, se pueden pasar fragmentos cortos (por ejemplo, extractos de normativa municipal o fichas de producto) y obtener respuestas extractivas en konkani.
- Generación de contenido educativo en konkani: redacción de explicaciones breves, definiciones y ejercicios escolares en devanagari, aprovechando el tokenizador que preserva las marcas combinantes.
- Asistente de primera línea con rechazo controlado: para consultas fuera de dominio o peticiones inseguras, el modelo devuelve rechazos en konkani, lo que permite usarlo como filtro o primera capa en un chatbot.
- Experimentación lingüística y evaluación de idiomas de bajos recursos: por su tamaño reducido y su tokenizador específico, sirve como base para estudiar alineación cross-lingual y para fine-tuning posterior en variedades del konkani.
- Despliegue en entornos con recursos limitados: al ocupar menos de 1 GB en pesos de 32 bits, puede ejecutarse en una sola GPU de consumo o incluso en CPU para tareas de baja concurrencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa entre la base y las distintas versiones de SFT):

| Metrica | Base (162M) | SFT v1 (epoch_1) | SFT v2 (epoch_3) | SFT v3 (epoch_2, este repo) |
|---|---:|---:|---:|---:|
| bpc en konkani nativo (held-out, menor es mejor) | 1,2841 | 1,3450 | 1,3651 | 1,3158 |
| Proporción de respuestas en konkani a preguntas en otros idiomas | — | 97,5 % | 100,0 % | 100,0 % |
| IN22-Gen eng → kok chrF | 37,23 (bridge) | 31,58 (bridge) | 38,72 (chat) | 38,71 (chat) |
| IN22-Gen hin → kok chrF | 13,97 (bridge) | 12,65 (bridge) | 32,54 (chat) | 32,83 (chat) |
| IN22-Gen mar → kok chrF | 17,14 (bridge) | 16,25 (bridge) | 37,41 (chat) | 38,85 (chat) |
| Marcadores de maratí por 1.000 palabras (eng/hin/mar → kok) | 0,0 / 4,95 / 70,27 | 0,0 / 3,47 / 75,46 | 0,0 / 0,0 / 0,0 | 0,0 / 0,0 / 0,0 |
| Coincidencia exacta en aritmética en chat (all) | 0,33 % (plain) | 6,00 % | 31,33 % | 12,00 % |

Sonda de alineación cross-lingual sobre IN22-Gen (500 frases, azar = 0,2 %):

| Par | Precisión de recuperación por coseno (pico) |
|---|---:|
| kok ↔ mar | 97,8 % |
| kok ↔ eng | 97,2 % |
| kok ↔ hin | 97,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar equivalentes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 650 MB de pesos más overhead de activaciones y caché KV para 1.024 tokens; en la práctica, menos de 2 GB en una GPU moderna.
- En fp16/bf16 los pesos ocupan aproximadamente 325 MB; no se documentan conversiones oficiales a GGUF ni a otros formatos cuantizados.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB de VRAM.
- También es viable en CPU para inferencia de baja concurrencia, dado el tamaño reducido.
- Opciones de despliegue: el repositorio incluye `inference.py` y el módulo `gonyai_babu3.py` con carga directa mediante `safetensors` y `tokenizers`; no se documentan integraciones con vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El autor reporta entrenamiento en 2×T4 de Kaggle, pero no cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Los modelos multilingües abiertos de tamaño similar (por ejemplo, familias de 100-200 M de parámetros) no cubren konkani de Goa en devanagari con tokenizador específico, y no se han encontrado resultados de benchmarks cruzados en la documentación disponible.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gonyai-Babu-3-Instruct | 162,4 M | 1.024 | gom, hi, mr, en | No disponible | Hugging Face (omdeep22) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta konkani en escritura devanagari: el konkani en alfabeto romano (Romi) fue filtrado durante el preentrenamiento y no está soportado.
- La capacidad de 162 M de parámetros limita la aritmética multi-paso (12 % de coincidencia exacta en el conjunto evaluado) y el conocimiento factual fuera de hechos comunes; para Q&A factual se recomienda usar el grounding con etiquetas de contexto.
- Entrenado para conversaciones de un solo turno (system, user, assistant); el comportamiento en diálogos multi-turno largos no está garantizado.
- Ventana de contexto de solo 1.024 tokens, insuficiente para documentos largos o conversaciones extensas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Riesgo de alucinación en preguntas factuales sin contexto, dado el tamaño del modelo y el volumen de preentrenamiento (~2,95 B tokens).
- Sesgos potenciales derivados de los datos de preentrenamiento y del SFT (corpus BPCC, LIMA, Q&A goano), no evaluados en la documentación.
- No se documentan mecanismos de tool calling ni de razonamiento multi-paso; no es adecuado como agente autónomo.
- El tokenizador y el módulo de inferencia son código propio del autor (`gonyai_babu3.py`); la integración con frameworks estándar requiere trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omdeep22/Gonyai-Babu-3-Instruct
- Repositorio del autor en Hugging Face: https://huggingface.co/omdeep22
- No se han encontrado otros enlaces (paper, blog, demo o repositorio adicional) en la información disponible.
