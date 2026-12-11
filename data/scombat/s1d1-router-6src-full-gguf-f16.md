# scombat/s1d1-router-6src-full-gguf-f16

## Resumen

s1d1-router-6src-full-gguf-f16 es la conversión a formato GGUF (fp16) del modelo s1d1-router-6src-full, un clasificador de prompts desarrollado por el usuario scombat. Se trata de un fine-tuning de mmBERT-base (arquitectura ModernBERT de 22 capas, dimensión oculta 768 y vocabulario de 256k tokens) con 307.546.389 parámetros totales, pensado para enrutar peticiones hacia distintos modelos o flujos de trabajo. El modelo no genera texto: produce 21 salidas numéricas por prompt que codifican una puntuación de complejidad, 19 logits de tarea y un logit de necesidad de herramientas.

La relevancia de esta ficha concreta está en que permite ejecutar el router dentro de llama.cpp (llama-server) sin depender de PyTorch, manteniendo los mismos pesos que la variante original (no se cuantiza más allá de fp16). Según la model card, la concordancia con la variante PyTorch es total en los 36 prompts de prueba: misma tarea y misma decisión de needs_tools en 36/36, y complejidad con diferencia máxima de 0,00058 en las salidas en crudo.

El modelo está publicado bajo licencia Apache-2.0 (el modelo base mmBERT es MIT) y su repo ocupa 0,6 GB. Está etiquetado como multilingüe, aunque la model card no detalla la lista concreta de idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (mmBERT-base fine-tuned), 22 capas x 768 |
| Parametros totales | 307.546.389 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrenado y validado a esa longitud; sin truncación automática) |
| Tipos de cuantizacion | Solo fp16 en este repo (no se publica q8_0) |
| Idiomas soportados | multilingüe (lista concreta no disponible) |
| Licencia | Apache-2.0 (modelo base mmBERT: MIT) |
| Formato de pesos | GGUF (fichero `s1d1-router-full-f16.gguf`, 630 MB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de mmBERT-base, un encoder tipo ModernBERT con 22 capas, dimensión 768 y vocabulario de 256k tokens. La cabeza de salida produce 21 valores: la salida 0 es la complejidad (score = 0,5 + 0,25 x output, recortado a 0,01..1,00), las salidas 1 a 19 son logits de tarea y la salida 20 es el logit de needs_tools. No es un modelo generativo ni un MoE: es un clasificador de prompts.

El entrenamiento, los datos y las limitaciones se documentan en la model card del repositorio principal (scombat/s1d1-router) y no se repiten en esta ficha. La conversión a GGUF se probó con llama.cpp build 11960 (commit 8642541b2, Homebrew, Metal) y requirió un parche de una línea en el script de conversión para el tokenizador (`prepend_scheme`); con ese parche, los ids de token coinciden con `tokenizer.json` en 40 prompts de prueba y 53 cadenas límite (espacios, tabuladores, saltos de línea, emoji, escrituras mixtas y cadenas de tokens especiales).

## Capacidades

- Clasificación de prompts en 19 categorías de tarea mediante logits (salidas 1 a 19).
- Estimación de complejidad del prompt en una escala continua (salida 0, transformada a score 0,01..1,00).
- Detección de necesidad de herramientas (needs_tools) mediante un logit binario (salida 20).
- Enrutamiento de peticiones entre modelos o flujos (llm-routing), orientado a pipelines de inferencia.
- Soporte multilingüe declarado en las etiquetas del modelo.
- No soporta generación de texto, tool calling en sentido estricto ni razonamiento multi-paso: solo clasifica.
- No soporta visión ni audio.

## Casos de uso

- Enrutamiento de peticiones en una pasarela LLM: el router clasifica cada prompt en una de las 19 tareas y decide si necesita herramientas, de modo que la pasarela puede enviar la petición al modelo o flujo adecuado. Con 1.024 tokens de contexto es suficiente para prompts de usuario típicos.
- Selección dinámica de modelo por complejidad: la puntuación de complejidad (0,01..1,00) permite enviar consultas simples a modelos pequeños y consultas complejas a modelos grandes, reduciendo coste por token.
- Detección de intención de uso de herramientas: el logit de needs_tools permite activar o desactivar el modo agente antes de llamar al modelo generativo, evitando tool calling innecesario.
- Clasificación de tickets o consultas de soporte: las 19 tareas permiten etiquetar automáticamente la naturaleza de cada mensaje entrante en un sistema de atención al cliente.
- Filtrado previo en pipelines de CI/CD o de agentes: el router puede descartar o redirigir prompts antes de invocar modelos costosos, con latencias de 6,3 ms p50 en prompts cortos (M4 Max, Metal).
- Despliegue en entornos sin PyTorch: al estar en GGUF, se ejecuta con llama-server en infraestructura ligera o en Apple Silicon, sin necesidad de stack de PyTorch.
- Servicio de alta concurrencia: con `-np 8` y lotes de 8 peticiones, la latencia p50 es de 16,2 ms para prompts cortos y 451 ms para lotes de 8 prompts de ~1.000 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí incluye medidas de concordancia y latencia, que se recogen aquí como datos de validación, no como benchmarks de calidad:

| Metrica | Valor |
|---|---|
| Concordancia de tarea y needs_tools con PyTorch fp16 | 36/36 prompts |
| Concordancia de complejidad (dentro de 0,01) | 36/36 prompts |
| Diferencia maxima absoluta en complejidad | 0,00058 |
| Diferencia maxima absoluta en logits de tarea | 0,00795 |
| Diferencia maxima absoluta en needs_tools | 0,00522 |
| Latencia p50 / p95, prompts cortos, 1 peticion | 6,3 / 12,8 ms |
| Latencia p50 / p95, prompts cortos, 8 simultaneas | 16,2 / 22,2 ms |
| Latencia p50 / p95, prompts de ~1.000 tokens, 1 peticion | 45,9 / 48,5 ms |
| Latencia p50 / p95, prompts de ~1.000 tokens, 8 simultaneas | 451 / 476 ms |

Medidas en Apple M4 Max con Metal, servidor en caliente y una sola ejecución por configuración.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF pesa 630 MB en fp16; en GPU la huella de inferencia ronda 1 GB incluyendo buffers y contexto.
- Cabe en cualquier GPU consumer con al menos 2 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en Apple Silicon.
- GPU recomendadas para alta concurrencia: A100, H100 o L40S si se necesita servir muchos lotes simultáneos; para uso moderado, RTX 4090 o RTX 3090 son suficientes.
- Despliegue: llama.cpp mediante `llama-server` con `--embeddings --pooling rank -np 8 -c 8192 -ub 8192 -b 8192`. Es obligatorio `--pooling rank`; sin él las 21 salidas son incorrectas y no se reporta error.
- No se publica versión q8_0: según el autor, falla la comprobación de concordancia en la variante pequeña y no es más rápida en Metal.
- Throughput y latencia: ver tabla de la sección anterior (p50 de 6,3 ms en prompts cortos y 451 ms para 8 prompts de ~1.000 tokens en M4 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| s1d1-router-6src-full-gguf-f16 | 307,5 M | 1.024 tokens | GGUF fp16 | Apache-2.0 | Router de 21 salidas, sin generacion |
| s1d1-router-6src-full (PyTorch) | 307,5 M | 1.024 tokens | safetensors | Apache-2.0 | Variante de referencia; mismas salidas |
| mmBERT-base (base) | no disponible | no disponible | safetensors | MIT | Encoder multilingue sin cabeza de routing |
| Routers tipo clasificador de prompts (genericos) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos verificados |

No se dispone de datos de benchmarks publicados que permitan comparar el rendimiento de este router con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es obligatorio usar `--pooling rank`; sin esta opción las 21 salidas son erróneas y el servidor no emite ningún aviso.
- No hay truncación automática: un prompt más largo que el slot (`-c` dividido por `-np`, 1.024 tokens en la configuración de ejemplo) devuelve HTTP 400; si supera `-ub`, HTTP 500. El cliente debe recortar a 1.024 tokens, tokens especiales incluidos, tal como se entrenó.
- Las 21 salidas son valores en crudo: no aplicar un softmax ni un sigmoid global sobre las 21; hay que decodificarlas con el decodificador de 10 líneas descrito en `tutorials/07-other-runtimes.md` del repositorio principal.
- Solo se devuelven los 21 primeros valores del vector de embedding; el resto no es salida del modelo.
- Los nombres de tiers, los límites, la caché y los formatos System One / LiteLLM no forman parte de este fichero; están en el repositorio s1d1-tantive.
- Solo se ha probado con llama.cpp build 11960 (commit 8642541b2); otras builds no están verificadas y pueden requerir el parche del tokenizador.
- No se publica versión q8_0 por problemas de concordancia y falta de ventaja de velocidad en Metal.
- Riesgo de alucinación no aplicable en el sentido generativo (no produce texto libre), pero sí puede clasificar erróneamente prompts ambiguos o fuera de las 19 tareas previstas.
- Sesgos concretos no documentados en la información disponible.
- Licencia Apache-2.0 permite uso comercial; el modelo base mmBERT es MIT y su aviso se conserva en `NOTICE`.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/scombat/s1d1-router-6src-full-gguf-f16
- Modelo base en PyTorch: https://huggingface.co/scombat/s1d1-router-6src-full
- Repositorio principal del router: https://huggingface.co/scombat/s1d1-router
- Repositorio s1d1-tantive (tiers, límites, caché, formatos): https://github.com/scombat/s1d1-tantive
- llama.cpp: https://github.com/ggml-org/llama.cpp
- mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
