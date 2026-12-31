# Teratyann/Zuikaku-0.4B

## Resumen

Zuikaku-0.4B (瑞鶴 0.4B) es un modelo de lenguaje en japonés de aproximadamente 0,4 mil millones de parámetros (380.830.464 pesos según los metadatos del Hub) desarrollado íntegramente por una sola persona, Teratyann. Incluye desde el tokenizador (32.000 tokens) hasta el modelo final, entrenado desde cero, con ajuste supervisado (SFT) y aprendizaje por refuerzo (GRPO) posteriores para habilitar la conversación.

El modelo sigue la arquitectura de Qwen3 (30 capas, dimensión oculta de 1.024, 16 cabezas de atención y 8 cabezas KV) y admite una longitud de contexto de 16.384 tokens. El preentrenamiento se realizó en una RTX 3070 con 8 GB de VRAM, mientras que el SFT y el RL se ejecutaron en una A100 de Google Colab, lo que lo convierte en un caso relevante de entrenamiento de un LM japonés completo con recursos muy limitados.

Su relevancia actual radica en que compite con modelos japoneses del mismo orden de magnitud (llm-jp-3-440m, sarashina2.2-0.5b, rinna japanese-gpt2-medium) superándolos en varias métricas de comprensión y perplejidad (BPC) pese a su menor tamaño, y se distribuye con licencia Apache-2.0, lo que facilita su uso en dispositivos con poca capacidad de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (30 capas, dimension oculta 1.024, 16 cabezas de atencion, 8 cabezas KV) |
| Parametros totales | 380.830.464 (~0,4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Japones (ja); ingles solo de forma marginal en los datos de entrenamiento |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

Zuikaku-0.4B es un transformer denso, no MoE, con la misma estructura que Qwen3: 30 capas, dimensión oculta de 1.024, 16 cabezas de atención y 8 cabezas KV, lo que permite cargarlo directamente con `transformers`. El tokenizador fue entrenado también desde cero con un vocabulario de 32.000 tokens y aplica normalización NFKC a la entrada.

El entrenamiento consta de tres fases: preentrenamiento desde cero en una RTX 3070 (8 GB de VRAM), ajuste supervisado (SFT) y aprendizaje por refuerzo con GRPO en una A100 de Google Colab. El autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. El formato de conversación aprendido es `ユーザー: {pregunta}\nAI: {respuesta}` con turnos separados por saltos de línea, y no se entrenó ningún system prompt. Tampoco se aplicaron técnicas de rechazo ni barreras de seguridad.

## Capacidades

- Generación de texto en japonés con estilo conversacional y multi-turno.
- Razonamiento básico y resolución de problemas aritméticos y de ordenación: el autor reporta una precisión del 70,0 % en 300 problemas de enunciado tras el RL (frente al 53,3 % solo con SFT).
- Seguimiento de instrucciones con restricciones de formato: respeto de número de frases, recuento de caracteres, listas con viñetas y estilo cortés (tasa del 79,3 % en 50 preguntas).
- Capacidad de conversación mediante plantilla de chat (`apply_chat_template`), sin system prompt entrenado.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta capacidad multimodal (visión o audio).
- Capacidad multilingüe limitada al japonés; el inglés es escaso en los datos de entrenamiento.
- No dispone de modo de razonamiento explícito documentado ni de etiquetas think.

## Casos de uso

- Chatbot japonés en dispositivos de gama baja: con solo 380M de parámetros y pesos en bfloat16 (menos de 1 GB), puede ejecutarse en portátiles sin GPU dedicada o en mini-PC para atención al cliente sencilla en japonés con ventana de 16.384 tokens.
- Generación de texto creativo en japonés: redacción de descripciones, cuentos cortos o contenido promocional donde la corrección factual no es crítica, aprovechando su fluidez y su bajo coste de inferencia.
- Prototipado educativo y de investigación: permite estudiar de extremo a extremo el pipeline de entrenamiento (tokenizador propio, SFT y GRPO) en un solo modelo reproducible.
- Ejercicios de aritmética y lógica básica en japonés: los problemas de enunciado con precisión del 70 % tras RL lo hacen apto para tutores elementales con supervisión humana.
- Integración en pipelines de CI/CD para tareas de preprocesado lingüístico japonés (etiquetado, generación de variantes de texto, normalización), gracias a su compatibilidad directa con `transformers` y text-generation-inference.
- Filtrado y clasificación ligera de textos en japonés: su bajo coste permite desplegarlo en servidores modestos para clasificar reseñas o mensajes antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

| Modelo | JCQA | XWinograd | MARC-ja | BPC Wikipedia ↓ | BPC Aozora Bunko ↓ |
|---|---|---|---|---|---|
| Zuikaku-0.4B | 61.1 | 61.6 | 50.7 | 2.244 | 3.451 |
| llm-jp-3-150m | 45.6 | 55.1 | 52.7 | 2.727 | 4.099 |
| llm-jp-3-440m | 55.0 | 58.7 | 50.0 | 2.382 | 3.684 |
| rinna japanese-gpt2-small (110M) | 48.0 | 54.6 | 52.8 | 2.706 | 4.139 |
| rinna japanese-gpt2-medium (336M) | 51.8 | 57.8 | 49.9 | 2.503 | 3.898 |
| rinna japanese-gpt-neox-small (153M) | 51.5 | 56.9 | 61.3 | 2.477 | 3.479 |
| Qwen2.5-0.5B | 42.2 | 58.5 | 50.0 | 3.163 | 4.441 |
| Qwen3-0.6B-Base | 41.7 | 57.1 | 50.1 | 3.070 | 4.322 |
| sarashina2.2-0.5b | 64.0 | 67.0 | 49.5 | 2.489 | 3.596 |

Evaluación propia del autor (precisión en generación codiciosa):

| Evaluacion | Solo SFT | Tras RL (version publicada) |
|---|---|---|
| Problemas aritmeticos y de ordenacion (300, exactitud) | 0.533 | 0.700 |
| Cumplimiento de restricciones de respuesta (50, tasa) | 0.800 | 0.793 |

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en bfloat16 (380M de parámetros), aproximadamente 0,8 GB en fp16; en cuantización de 4 bits podría rondar los 0,3-0,4 GB, aunque el autor no publica GGUF ni cuantizaciones oficiales.
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas tarjetas de gama de entrada (GTX 1050 Ti, RTX 3050, RTX 3060). También es viable en CPU.
- Cabe en GPU de consumo: sí, con margen amplio, incluso en una RTX 3070 con 8 GB (la usada para el preentrenamiento).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soportado oficialmente), text-generation-inference (etiqueta del Hub) y compatible con endpoints; no se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JCQA | XWinograd | MARC-ja | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Zuikaku-0.4B | 380M | 16.384 | 61.1 | 61.6 | 50.7 | Apache-2.0 | Hugging Face |
| llm-jp-3-440m | 440M | no disponible | 55.0 | 58.7 | 50.0 | no disponible | Hugging Face |
| rinna japanese-gpt2-medium | 336M | no disponible | 51.8 | 57.8 | 49.9 | no disponible | Hugging Face |
| sarashina2.2-0.5b | ~0,5B | no disponible | 64.0 | 67.0 | 49.5 | no disponible | Hugging Face |

Zuikaku-0.4B supera a llm-jp-3-440m y a rinna japanese-gpt2-medium en JCQA, XWinograd y BPC, y se queda a unos pocos puntos de sarashina2.2-0.5b en JCQA y XWinograd, manteniéndose casi a la par en MARC-ja. Destaca especialmente en BPC, donde obtiene el mejor valor de toda la comparativa.

## Limitaciones y advertencias

- No dispone de mecanismos de rechazo, guardarraíles ni medidas de seguridad: puede responder a solicitudes inapropiadas sin filtro.
- Conocimiento factual muy limitado: el autor advierte de que produce con fluidez afirmaciones plausibles pero erróneas (alucinaciones).
- Puede identificarse a sí mismo como «GPT-3» u otros modelos ajenos, un artefacto de los datos de entrenamiento sin relación con OpenAI.
- Capacidad en inglés muy reducida; el modelo está orientado exclusivamente al japonés.
- No se entrenó ningún system prompt, por lo que no respeta mensajes de sistema.
- La calidad de respuesta tras el RL mejora la aritmética (0,533 → 0,700) pero degrada ligeramente el cumplimiento de restricciones (0,800 → 0,793).
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el origen de los datos de entrenamiento ni sobre la seguridad de las salidas en producción.
- Modelo recién publicado (creado el 31 de diciembre de 2026) con 0 descargas y 0 likes: sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Teratyann/Zuikaku-0.4B
