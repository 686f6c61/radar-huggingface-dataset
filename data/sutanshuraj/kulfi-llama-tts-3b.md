# SutanshuRaj/Kulfi-Llama-TTS-3B

## Resumen

Kulfi-Llama-TTS-3B es un checkpoint de investigación de texto a voz (TTS) desarrollado por SutanshuRaj, obtenido mediante fine-tuning de Orpheus 3B (canopylabs/orpheus-3b-0.1-pretrained) sobre pasajes largos de audiolibros en inglés. Se trata de un modelo Llama 3.2 3B que opera sobre tokens de audio SNAC (7 tokens por frame, aproximadamente 82 por segundo) y que conserva la atención completa sin modificar, actuando como referencia "O-Full" en un estudio sobre el efecto de ventanas de atención en síntesis de voz de formato largo.

El modelo resuelve, en el contexto de la investigación, la necesidad de disponer de una línea base con atención completa frente a la que comparar variantes con atención ventaneada. Es relevante ahora porque acompaña a un preprint en preparación sobre el deterioro de la síntesis de voz en pasajes largos, y permite verificar los números de referencia del estudio. El autor advierte explícitamente de que no es un buen lector de formato largo.

Con 3.300.864.000 parámetros, un tamaño de repositorio de 6,6 GB, licencia Llama 3.2 Community License y soporte únicamente de inglés, está orientado a investigación y no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama 3.2 3B sobre tokens de audio SNAC (7 tokens por frame, ~82 tokens/s), atención completa |
| Parametros totales | 3.300.864.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el fine-tuning usa secuencias de 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (bf16), tokenizer de Orpheus incluido |

## Arquitectura y entrenamiento

El modelo es un decoder Llama 3.2 3B que genera tokens de audio SNAC en lugar de texto; el decoder SNAC a 24 kHz convierte esos códigos en audio. La atención se mantiene sin cambios respecto al modelo base, lo que lo convierte en la referencia de atención completa ("O-Full") del estudio. El fine-tuning se realizó sobre 1.000 millones de tokens durante 1.907 pasos con secuencias de 32.768 tokens, learning rate de 1e-4 y 100 pasos de warmup.

Los datos provienen de cortes de LibriHeavy sobre audio de Libri-Light (grabaciones LibriVox de dominio público). Cada documento empareja un clip de referencia de 6,5 a 12 segundos con un pasaje de 3 a 6 minutos o un corte de 2 a 30 segundos del mismo hablante procedente de otra grabación; los cortes cortos representan el 20 % de los tokens de entrenamiento. Ningún hablante de test aparece en entrenamiento. No se menciona RLHF ni DPO. Como innovación destacable, el estudio compara esta referencia con dos variantes de atención ventaneada; el muestreo recomendado es repetition penalty 1.3, temperature 0.6, top-k 50 y top-p 0.8.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con el tokenizer de Orpheus y el decoder SNAC a 24 kHz.
- Clonación de voz mediante clip de referencia (prompting con un clip de 6,5 a 12 segundos), aunque el autor desaconseja imitar voces reales.
- Buen rendimiento en enunciados cortos (4-10 segundos): 1,37 % de word error en LibriSpeech test-clean.
- Generación de pasajes de hasta un minuto con calidad degradada (18,6 % de word error).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo TTS, no un modelo de chat.
- No dispone de modo de pensamiento (etiquetas think), visión, audio de entrada ni capacidades multilingües más allá del inglés.

## Casos de uso

- Verificación de resultados de investigación: reproducir las métricas de referencia del preprint ("O-Full") sobre LibriSpeech test-clean y pasajes de un minuto para contrastar con las variantes ventaneadas.
- Estudio de degradación en formato largo: medir word error a 1, 3 y 10 minutos para caracterizar el fallo del modelo y compararlo con alternativas.
- Generación de enunciados cortos de prueba: producir clips de 4-10 segundos con 1,37 % de word error para construir datasets sintéticos de evaluación de ASR.
- Experimentos de prompting con clip de referencia: evaluar la sensibilidad del modelo a la duración y calidad del clip de referencia en un entorno controlado.
- Línea base en ablaciones de atención: servir como control de atención completa al comparar ventanas de atención de 10 segundos u otras variantes.
- Reproducción determinista de audio: fijando la semilla del decoder SNAC se pueden generar muestras idénticas para tests de regresión de pipelines de audio.
- No es adecuado para audiolibros, narración de formato largo ni atención al cliente en producción, según las propias advertencias del autor.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LibriSpeech test-clean (4-10 s), word error | 1,37 % |
| Pasajes de un minuto, word error | 18,6 % (con 13 short-form runaways) |
| Pasajes de 3 minutos, word error medio (tres órdenes de datos) | 64 % |
| Pasajes de 10 minutos, word error medio (tres órdenes de datos) | 90 % |
| Teacher-forced loss en grabaciones reales (minuto 1 a 8) | ~3,7 nats, plano |
| Word error a un minuto por orden de datos | 18,59 % (este), 19,98 %, 23,85 % |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,6 GB de pesos más overhead de activaciones y del decoder SNAC; el tamaño del repositorio es de 6,6 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en bf16; también cabe en GPUs consumer de 12-16 GB (RTX 4090, RTX 4080) en bf16.
- Cabe en GPU consumer: sí, en RTX 4090 y similares con 12 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` en bf16, más el decoder SNAC 24 kHz; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kulfi-Llama-TTS-3B | 3,3 B | No disponible | 1,37 % WER en 4-10 s; falla en formato largo | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes) |
| Orpheus 3B (base) | 3 B | No disponible | No disponible en la información | No disponible en la información | Hugging Face (canopylabs/orpheus-3b-0.1-pretrained) |
| Variantes ventaneadas del estudio | 3 B (mismo base) | Ventana de atención de 10 s | 19,98 % y 23,85 % WER a un minuto | Llama 3.2 Community License (presumible) | No disponibles en la información |

No se dispone de datos de benchmarks de modelos TTS alternativos (por ejemplo, otros sistemas de síntesis neuronal) en la información proporcionada, por lo que la comparativa se limita al modelo base y a las variantes del propio estudio.

## Limitaciones y advertencias

- El autor indica explícitamente que no es un buen lector de formato largo: a partir de un minuto la salida es mayoritariamente ininteligible (64 % de word error a 3 minutos y 90 % a 10 minutos), casi todo por paradas tempranas o pérdida de posición.
- Solo se publica uno de los tres órdenes de datos entrenados; es el mejor de los tres a un minuto (18,59 % frente a 19,98 % y 23,85 %).
- El error a un minuto se sitúa en el límite del 20 % que el estudio fijó para una comparación informativa.
- Está fine-tuned con voces de hablantes reales y admite prompting con clip de referencia: no debe usarse para imitar, clonar ni identificar a personas reales.
- El decoder SNAC añade ruido aleatorio al convertir códigos en audio; hay que fijar la semilla para reproducir audio exactamente.
- Licencia Llama 3.2 Community License: incluye restricciones de uso comercial y obligaciones de atribución (el archivo NOTICE incluye la línea de copyright de Meta Platforms).
- Solo soporta inglés; no hay soporte multilingüe ni de otros idiomas.
- Es un checkpoint de investigación con 0 descargas y 0 likes en el Hub, sin garantías de mantenimiento.
- No dispone de cuantizaciones publicadas ni de integración documentada con servidores de inferencia (vLLM, TGI, llama.cpp).

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Kulfi-Llama-TTS-3B
- Modelo base: https://huggingface.co/canopylabs/orpheus-3b-0.1-pretrained
- Preprint citado (en preparación): Raj, Sutanshu Saksena (2026), "Flat Loss, Failing Speech: What a 10-Second Attention Window Does to Long-Form Text-to-Speech" (sin URL disponible)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
