# omdeep22/Gonyai-Babu-3-Instruct

## Resumen

Gonyai-Babu-3-Instruct es un modelo de lenguaje causal de 162,4 millones de parámetros desarrollado por el usuario omdeep22 y entrenado desde cero con un enfoque prioritario en el konkani de Goa. Se distribuye como un transformer de 16 capas con normalización RMSNorm, activación SwiGLU y embeddings ligados, acompañado de un tokenizador BPE propio de 64.000 tokens diseñado específicamente para preservar las marcas diacríticas del devanagari y evitar la fragmentación de palabras.

El modelo resuelve un problema concreto: la escasez de modelos generativos funcionales para una lengua de bajos recursos como el konkani, hablada principalmente en Goa y con representación limitada en corpus de entrenamiento. Para ello combina un preentrenamiento de aproximadamente 2.950 millones de tokens con etiquetado de idioma y un ajuste supervisado sobre 12.938 ejemplos curados, que incluye problemas matemáticos con etiquetas think, aritmética con scratchpad y traducción desde inglés, hindi y maratí.

Es relevante ahora porque demuestra que un modelo de escala reducida, entrenado íntegramente desde cero con un tokenizador adaptado y datos nativos, puede alcanzar un alineamiento interlingüístico notable (hasta un 97,8 % de recuperación coseno en sondas de capa entre konkani y maratí) y mejorar sustancialmente la calidad de traducción hacia konkani respecto a su versión base. Su licencia no está disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (16 capas, d_model=768, 12 cabezas de atención, SwiGLU d_ff=2048, RMSNorm, RoPE theta=10000, embeddings ligados de 64k) |
| Parametros totales | 162.423.552 (aproximadamente 113,2 M no-embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (seq_len de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | gom (konkani de Goa), hi (hindi), mr (maratí), en (inglés); respuesta en konkani devanagari |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors), tokenizer.json, código Python propio (gonyai_babu3.py) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de 16 capas con dimensión de modelo 768, 12 cabezas de atención, feed-forward SwiGLU de dimensión 2048, RMSNorm y embeddings rotatorios con theta 10000. Los embeddings de entrada y salida están ligados y comparten un vocabulario de 64.000 tokens. El tokenizador es un BPE ByteLevel con normalización NFKC, conversión de dígitos devanagari a ASCII y un patrón de separación que preserva marcas combinantes y ZWJ/ZWNJ, lo que evita la fragmentación de palabras devanagari como र्हावप.

El preentrenamiento consumió aproximadamente 2.950 millones de tokens sobre 2 GPU T4 de Kaggle, con un scheduler Warmup-Stable-Decay y empaquetado con etiquetas de idioma (kok, kok_mt, hin, mar, eng). Se aplicó deduplicación a nivel de párrafo sobre konkani nativo y descontaminación de 13-gramas y a nivel de frase contra IN22-Gen, IN22-Conv y GomParam-v1. El ajuste SFT v2 (época 3) se realizó sobre 12.938 ejemplos curados (lima_v1, lima_v3, babu_sft_v2, babu_sft_v4, problemas matemáticos con etiquetas think, aritmética con scratchpad, traducciones BPCC de inglés/hindi/maratí a konkani y explicaciones de párrafo NV_SPEC), con 4 filas nativas de konkani del preentrenamiento replicadas por paso de optimizador. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en konkani devanagari, con respuestas en esta lengua incluso ante preguntas formuladas en inglés, hindi o maratí.
- Comprensión de konkani, hindi, maratí e inglés.
- Traducción de inglés, hindi y maratí hacia konkani (evaluada con chrF en IN22-Gen).
- Razonamiento aritmético con scratchpad y problemas matemáticos de enunciado con etiquetas think (31,33 % de coincidencia exacta en chat aritmético).
- Explicación de párrafos y redacción de textos formales (por ejemplo, solicitudes a la panchayat).
- Conocimiento factual sobre historia y estatus constitucional de Goa y del konkani.
- Conversación de un solo turno con plantilla system/user/assistant.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Atención al ciudadano en Goa: el modelo puede responder consultas administrativas y redactar solicitudes formales en konkani devanagari, con una ventana de 1024 tokens suficiente para consultas breves y respuestas estructuradas.
- Traducción asistida inglés/hindi/maratí a konkani: adecuado para localizar contenidos institucionales o educativos hacia konkani, con chrF de 38,72 en inglés→konkani y 32,54 en hindi→konkani según el autor.
- Educación bilingüe: generación de explicaciones de párrafo y respuestas divulgativas en konkani para materiales escolares, aprovechando su alineamiento interlingüístico.
- Preservación lingüística: generación de texto nativo en konkani devanagari para corpus, subtítulos o contenidos digitales, dado su entrenamiento desde cero con datos nativos y deduplicación específica.
- Asistente cultural e histórico: respuestas sobre historia de Goa (por ejemplo, la independencia de Portugal en 1961) y estatus constitucional del konkani, con ejemplos documentados por el autor.
- Prototipado de investigación en lenguas de bajos recursos: modelo pequeño (162 M) que cabe en una sola GPU consumer y sirve como base para experimentos de alineamiento interlingüístico y tokenización devanagari.
- Aritmética básica con trazas: resolución de operaciones y problemas sencillos con razonamiento explícito mediante etiquetas think y scratchpad, útil en entornos educativos de cálculo elemental.

## Benchmarks y rendimiento

| Metrica | Base (162M) | SFT v1 (epoch_1) | SFT v2 (epoch_3, este repo) |
|---|---:|---:|---:|
| bpc en konkani nativo reservado (menor es mejor) | 1,2841 | 1,3450 | 1,3651 |
| Coincidencia exacta en aritmética de chat (kok/hin/eng) | 0,33 % (plain) | 6,00 % | 31,33 % (24 % / 30 % / 40 %) |
| Proporción de respuesta en konkani ante preguntas en lenguas extranjeras | — | 97,5 % | 100,0 % |
| chrF IN22-Gen eng→kok | 37,23 (bridge) | 31,58 (bridge) | 38,72 (chat) |
| chrF IN22-Gen hin→kok | 13,97 (bridge) | 12,65 (bridge) | 32,54 (chat, 100 % tipo konkani) |
| chrF IN22-Gen mar→kok | 17,14 (bridge) | 16,25 (bridge) | 37,41 (chat, 100 % tipo konkani) |
| Marcadores de maratí por 1.000 palabras (eng/hin/mar→kok) | 0,0 / 4,95 / 70,27 | 0,0 / 3,47 / 75,46 | 0,0 / 0,0 / 0,0 |

Sonda de capa de alineamiento interlingüístico en IN22-Gen (500 frases, azar = 0,2 %): recuperación coseno máxima kok↔mar del 97,8 %, kok↔eng del 97,2 % y kok↔hin del 97,0 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 los 162,4 M de parámetros ocupan aproximadamente 0,65 GB; en fp16 unos 0,32 GB; en int8 unos 0,16 GB. El repositorio completo pesa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó en 2× T4 de Kaggle, por lo que una T4, una RTX 3060 o superiores son suficientes.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, con margen amplio.
- Opciones de despliegue: el autor proporciona inference.py y gonyai_babu3.py con PyTorch, safetensors y tokenizers. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, la integración en esos motores requeriría conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gonyai-Babu-3-Instruct | 162,4 M | 1024 | gom, hi, mr, en | No disponible | Hugging Face (0 descargas, 0 likes) |
| Modelos comparables de konkani | No disponible | No disponible | No disponible | No disponible | No disponible |
| Modelos multilingües pequeños tipo Gemma/Qwen en rango 100-500 M | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoría (konkani-first o multilingües de escala similar) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo admite konkani en escritura devanagari; el konkani en escritura romi (latina) fue filtrado durante el preentrenamiento y no está soportado.
- La capacidad de 162 M limita la aritmética multi-paso, el recuerdo factual especializado y la generación de código; puede alucinar detalles.
- Puede emitir etiquetas think en indicaciones que no son matemáticas.
- Está ajustado para conversaciones de un solo turno (system, user, assistant); no se documenta manejo multi-turno.
- No tiene alineamiento específico de rechazo: no rechaza de forma fiable premisas imposibles o peticiones inseguras.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- El modelo tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- El bpc en konkani nativo empeora ligeramente tras el SFT (de 1,2841 a 1,3651), lo que sugiere una posible pérdida de modelado de lenguaje base a cambio de alineamiento conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/omdeep22/Gonyai-Babu-3-Instruct
- Código de inferencia y arquitectura incluido en el repositorio: inference.py y gonyai_babu3.py
- Tokenizador: tokenizer.json (incluido en el repositorio)
- Pesos: model.safetensors (incluido en el repositorio)
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos distintos de la model card del repositorio de Hugging Face.
