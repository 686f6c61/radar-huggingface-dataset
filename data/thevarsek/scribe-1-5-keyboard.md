# TheVarsek/scribe-1.5-keyboard

## Resumen

Scribe 1.5 Keyboard es una familia de modelos de lenguaje causal de 17,41 millones de parametros desarrollada por TheVarsek (bajo la marca NanthAi Scribe) y disenada especificamente para la prediccion de siguiente palabra, la desambiguacion de escritura por deslizamiento (swipe) y la recuperacion de errores tipograficos en teclados moviles. El modelo se distribuye en formato PyTorch y como paquete Core ML cuantizado a INT8 de menos de 20 MB, con un pico de RAM de aproximadamente 18,6 MB dentro de la extension de teclado de iOS.

La relevancia de este lanzamiento radica en que demuestra que un transformer compacto (10 capas, ancho 384, GQA 6Q/2KV, contexto de 64 tokens) puede superar en tareas de desambiguacion contextual de swipe a modelos abiertos mucho mayores como GPT-2 (124,4M), SmolLM2-135M o Qwen2.5-0.5B, manteniendo un presupuesto de despliegue compatible con un teclado de movil. Incorpora tecnicas como destilacion online con doble profesor, QAT simetrico INT8 por fila y una variante de transformer con bucle (looped transformer) para investigacion.

El modelo soporta ingles e italiano, se publica bajo licencia CC-BY-SA-4.0 y esta pensado exclusivamente para inferencia en dispositivo, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernDecoder (transformer causal denso con GQA, SwiGLU, RMSNorm, QK-Norm, RoPE) |
| Parametros totales | 17,41M (variante 10L); 15,99M (variante looped 14L efectivas) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 64 tokens (cache KV de 70 slots con mascara exacta de posicion) |
| Tipos de cuantizacion | INT8 simetrico por fila/canal (QAT con STE), exportado a Core ML INT8; checkpoint PyTorch en FP32/FP16 |
| Idiomas soportados | Ingles (en) e italiano (it) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | PyTorch (.pt), Core ML (.mlpackage), tokenizador SentencePiece (.model) |

## Arquitectura y entrenamiento

La arquitectura `ModernDecoder` consta de 10 capas con ancho 384, 6 cabezas de consulta y 2 cabezas KV (GQA 3:1, `head_dim=64`, cache KV 3x menor), MLP SwiGLU con `ff=896`, RMSNorm, QK-Norm y RoPE. Los embeddings estan atados (tied) con un vocabulario SentencePiece de 8.192 piezas. La variante de investigacion `frontier-loop2` aplica un nucleo compartido en dos pasadas para lograr 14 capas efectivas con 15,99M de parametros.

El entrenamiento combina destilacion online de logits desde un profesor interno de 103,8M (16L x 768d) durante 500M de tokens con KL de vocabulario completo (T=1,5, alpha=0,55), mas una cabeza auxiliar de prediccion a 2 tokens (`MTP-2`) que se descarta en la exportacion. Posteriormente se aplica un pulido con un profesor de 55,4M. El QAT INT8 simetrico por fila se aplica durante la fase de cooldown con paridad exacta (`max_err = 0.00e+00`) respecto a la cuantizacion lineal INT8 por canal de Core ML. La version italiana incluye un "soup" de pesos 50/50 y un asentamiento QAT de 6M de tokens sobre Tatoeba, Common Voice, MASSIVE, OpenAssistant y FineWeb-2 conversacional.

## Capacidades

- Prediccion de siguiente palabra en contexto corto (hasta 64 tokens).
- Desambiguacion contextual de swipe typing sobre candidatos de 12 palabras.
- Recuperacion de errores tipograficos y palabras ruidosas.
- Generacion de texto causal de vocabulario reducido (8.192 piezas).
- Soporte bilingue: ingles e italiano.
- Inferencia en dispositivo via Core ML INT8 en iOS.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Teclado predictivo en iOS: el modelo se integra como extension de teclado y sugiere la siguiente palabra con una latencia p50 de 33,2 ms en ingles y 48,5 ms en italiano, dentro de un presupuesto de 18,75 MB de RAM.
- Desambiguacion de swipe typing: dado un trazo y una lista de 12 candidatos, el modelo puntua cada palabra condicionada por la oracion previa, alcanzando un Top-1 del 77,9% en ingles y 74,45% en italiano.
- Correccion de erratas en escritura rapida: la recuperacion de palabras con ruido tipografico mejora un 39,6% en ingles y un 21,5% en italiano frente a la version anterior.
- Autocompletado en conversaciones de chat: en pruebas ciegas de chat y texto tecnico obtiene 227/488 aciertos en ingles y 76/217 en chat italiano, adecuado para sugerencias en mensajeria.
- Asistente de escritura offline: al ejecutarse completamente en dispositivo, permite sugerencias sin conexion ni envio de datos a la nube, util en entornos con requisitos de privacidad.
- Investigacion sobre modelos ultracompactos: la variante looped y los scripts de exportacion permiten estudiar tecnicas de destilacion, QAT y transformers con bucle en un regimen de recursos muy limitado.

## Benchmarks y rendimiento

Desambiguacion contextual de swipe (2.000 sondas no vistas por idioma, Top-1 / Top-3):

| Idioma | Modelo | Parametros | Swipe Top-1 | Swipe Top-3 |
|---|---|---:|---:|---:|
| EN | EleutherAI/pythia-14m | 14,1M | 64,05% | 86,45% |
| EN | EleutherAI/pythia-31m | 30,5M | 67,15% | 88,70% |
| EN | HuggingFaceTB/SmolLM2-135M | 134,5M | 72,15% | 91,95% |
| EN | openai-community/gpt2 | 124,4M | 72,80% | 92,20% |
| EN | Scribe 1.5 frontier-loop2-qat (INT8) | 15,99M | 77,70% | 94,75% |
| EN | Scribe 1.5 scribe15-10L-t60-qat (INT8) | 17,41M | 77,90% | 95,00% |
| IT | Qwen/Qwen2.5-0.5B | 494,0M | 50,40% | 74,35% |
| IT | GroNLP/gpt2-small-italian | 108,9M | 58,65% | 83,55% |
| IT | Scribe 1.5 frontier-loop2-qat (INT8) | 15,99M | 74,15% | 92,60% |
| IT | Scribe 1.5 scribe15-10L-t60-qat (INT8) | 17,41M | 74,45% | 93,05% |

Estudiante frente a profesores FP16 internos (110.461 posiciones de palabra completa en held-out):

| Idioma | Scribe 1.5 anterior (15,56M) | Profesor FP16 55,4M | Scribe 1.5 10L INT8 (17,41M) | Ganancia en recuperacion de erratas |
|---|---:|---:|---:|---:|
| EN (55.983 pos) | 20.779 | 22.054 | 22.050 | +39,6% |
| IT (54.478 pos) | 15.264 | 17.266 | 17.315 | +21,5% |

Presupuesto de despliegue Core ML en iOS (iPhone Duo, iOS 27.2, solo CPU):

| Modelo | Core ML compilado + tablas | RAM pico | Latencia p50 | Chat+tecnico ciego |
|---|---:|---:|---:|---:|
| EN Shipped 1.4 (6L, 7,3M) | 10,84 MB | 17,50 MB | no disponible | 201/488 |
| EN Scribe 1.5 10L (17,41M) | 19,67 MB | 18,75 MB | 33,2 ms | 227/488 |
| EN Looped 14L (15,99M) | 18,34 MB | 67,70 MB | 102,6 ms | 218/488 |
| IT Shipped 1.4 (6L, 7,3M) | 10,31 MB | 17,47 MB | no disponible | 145/437 (Chat 75/217) |
| IT Scribe 1.5 10L-conv-soup (17,41M) | 19,14 MB | 18,57 MB | 48,5 ms | 145/437 (Chat 76/217) |

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en FP32 para el checkpoint de 17,41M de parametros; aproximadamente 20 MB en INT8 para el paquete Core ML.
- GPU recomendadas: no requiere GPU; el despliegue objetivo es CPU de movil (Apple Neural Engine o CPU en iOS). Para entrenamiento o evaluacion en escritorio basta con cualquier GPU consumer.
- Cabe en cualquier GPU consumer y en moviles iOS modernos; el pico de RAM en dispositivo es de aproximadamente 18,6 MB.
- Opciones de despliegue: Core ML (.mlpackage) en iOS; PyTorch para evaluacion y exportacion; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 33,2 ms en ingles y 48,5 ms en italiano en iPhone Duo con CPU unicamente; la variante looped sube a 102,6 ms y 67,7 MB de RAM pico, por lo que se marca como solo investigacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Swipe Top-1 EN | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Scribe 1.5 10L | 17,41M | 64 | 77,90% | CC-BY-SA-4.0 | Hugging Face (Core ML + PyTorch) |
| EleutherAI/pythia-14m | 14,1M | 2.048 | 64,05% | Apache-2.0 | Hugging Face |
| HuggingFaceTB/SmolLM2-135M | 134,5M | 8.192 | 72,15% | Apache-2.0 | Hugging Face |
| openai-community/gpt2 | 124,4M | 1.024 | 72,80% | MIT | Hugging Face |

Frente a Qwen2.5-0.5B en italiano (50,40% Top-1) y gpt2-small-italian (58,65%), Scribe 1.5 italiano alcanza el 74,45% con un orden de magnitud menos de parametros. La contrapartida es un contexto mucho mas corto (64 tokens) y un vocabulario reducido que lo limita a tareas de teclado.

## Limitaciones y advertencias

- Contexto muy limitado (64 tokens): no apto para generacion larga ni razonamiento complejo.
- Vocabulario reducido (8.192 piezas): puede fallar con terminos tecnicos, nombres propios o palabras fuera de dominio.
- Solo ingles e italiano; no hay soporte multilingue general.
- Riesgo de alucinacion en generacion libre; el modelo esta optimizado para puntuacion de candidatos, no para texto abierto.
- Licencia CC-BY-SA-4.0: permite uso comercial pero exige atribucion y compartir derivados bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- La variante looped consume 67,7 MB de RAM y triplica la latencia, por lo que no se recomienda en produccion.
- Los benchmarks proceden del propio autor; no hay evaluaciones independientes publicadas.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; la madurez del ecosistema es minima.

## Enlaces

- Hugging Face: https://huggingface.co/TheVarsek/scribe-1.5-keyboard
- Producto NanthAi Scribe: https://scribe.nanthai.tech
