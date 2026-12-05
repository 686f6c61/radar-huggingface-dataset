# Remek/basal-3.0-max-FP8

## Resumen

basal-3.0-max-FP8 es la versión cuantizada en FP8 del modelo basal-3.0-max, un modelo de decisión tipada de 11.167.748.096 parámetros desarrollado por Remek y derivado del modelo base speakleash/Bielik-PL-11B-v3.0-Instruct. No es un modelo conversacional al uso: está especializado en tomar decisiones estructuradas y calibradas a partir de un estado y una pregunta, con etiquetas tipadas como salida. La cuantización se ha realizado con NVIDIA ModelOpt en formato de post-entrenamiento para GPUs Hopper y Blackwell, manteniendo en bf16 los embeddings de tokens, la cabeza de salida y las dos primeras y dos últimas capas del decodificador.

La característica técnica más distintiva es la lectura bidireccional del prompt: cada token ve el estado y la pregunta completos hasta 4.096 tokens de prompt, y los prompts más largos se leen de forma causal. Esta lectura bidireccional solo la implementa el servidor propietario basal-serve con el flag `--llama-graph on`; sin ese flag el servidor se niega a arrancar. llama.cpp y Ollama leen el modelo de forma causal, por lo que los ficheros GGUF pierden esta capacidad y asumen un coste medido en precisión.

El modelo está pensado para entornos de producción donde se necesita una probabilidad calibrada por decisión, no texto libre. Su licencia Apache 2.0 y su soporte de despliegue vía text-generation-inference y endpoints compatibles lo hacen relevante para pipelines de clasificación y enrutamiento que requieran latencias de milisegundos y calibración fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Bielik-PL-11B-v3.0-Instruct, con lectura bidireccional del prompt hasta 4.096 tokens (causal por encima) |
| Parametros totales | 11.167.748.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de prompt en lectura bidireccional; por encima se lee de forma causal (longitud máxima total no disponible) |
| Tipos de cuantizacion | FP8 (NVIDIA ModelOpt post-training quantisation); embeddings, cabeza de salida y dos primeras y dos últimas capas en bf16; existen ficheros GGUF con lectura causal |
| Idiomas soportados | pl, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en la tarjeta GGUF del autor |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de 11.167.748.096 parámetros construido sobre speakleash/Bielik-PL-11B-v3.0-Instruct. La innovación principal no está en la topología sino en el régimen de atención: el modelo lee el prompt en dos direcciones, de modo que cada token asiste al estado y a la pregunta completos hasta 4.096 tokens. Por encima de ese límite la lectura pasa a ser causal. Esta bidireccionalidad exige el servidor basal-serve con `--llama-graph on`; llama.cpp y Ollama no la soportan y leen el modelo de forma causal, con la consiguiente pérdida de precisión documentada en la tarjeta GGUF.

La cuantización FP8 se ha aplicado con NVIDIA ModelOpt en post-entrenamiento, preservando en bf16 los componentes más sensibles (embeddings de tokens, cabeza de salida y las dos primeras y dos últimas capas del decodificador). El autor declara que la versión 3.0.3 del motor devuelve probabilidades idénticas bit a bit a la build 3.0.2 (commit 1bd1bba2) sobre las 8.560 decisiones de test, leídas de una en una. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones tipada: produce etiquetas estructuradas y probabilidades calibradas a partir de un estado y una pregunta.
- Clasificación con calibración: el autor reporta un error de calibración de +0.0003 frente al modelo bf16.
- Lectura bidireccional del prompt hasta 4.096 tokens, lo que permite condicionar la decisión sobre todo el contexto de entrada.
- Soporte de múltiples preguntas por petición (hasta 16 preguntas por request en las pruebas de carga).
- Multilingüe limitado a polaco (pl) e inglés (en).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el estado del ticket y una pregunta de clasificación (categoría, prioridad, equipo destino) y devuelve la etiqueta con probabilidad calibrada, lo que permite umbrales de escalado automático fiables.
- Moderación de contenido con umbral calibrado: al disponer de probabilidades calibradas, se pueden fijar umbrales de decisión con tasas de falsos positivos controladas, algo que un modelo generativo sin calibración no ofrece.
- Decisión de crédito o scoring binario: la salida tipada y la calibración hacen viable integrar el modelo en un pipeline de decisión con revisión humana solo en la franja de incertidumbre.
- Clasificación de documentos largos en polaco e inglés: la lectura bidireccional hasta 4.096 tokens permite decidir sobre contratos, correos o informes completos sin truncar el contexto.
- Enrutamiento de consultas en un sistema RAG: dado el estado de la conversación y una pregunta de selección de fuente, el modelo elige la base de conocimiento o herramienta adecuada con latencia de milisegundos.
- Procesamiento por lotes de decisiones de alta concurrencia: con 16 clientes el servidor alcanza 96,1 decisiones/s en una H100, adecuado para pipelines de backoffice que evalúan miles de casos por hora.
- Evaluación de riesgo en tiempo real: con latencias p50 de 16 ms en estados cortos, encaja en flujos interactivos donde se requiere una decisión antes de responder al usuario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Acuerdo top-1 con el modelo bf16 (8.560 decisiones de test) | 98,6 % |
| Acuerdo top-1 con margen bf16 >= 0,2 | 99,8 % |
| Accuracy FP8 | 0,8933 |
| Accuracy bf16 | 0,8936 |
| Delta de accuracy | -0,02 pt |
| Error de calibración (delta) | +0,0003 |

Rendimiento en una H100 80GB con `--mode fp8 --llama-graph on`:

| Carga | Decisiones/s | Latencia p50 |
|---|---|---|
| 1 cliente, estados cortos | 56,8 | 16,0 ms |
| 1 cliente, estados largos | 6,0 | 174,0 ms |
| 16 clientes | 96,1 | 164,3 ms |
| 64 clientes | 99,2 | 609,4 ms |
| 8 clientes, 16 preguntas por request | 100,8 | 1254,3 ms |
| 32 clientes x 1.000 requests (prueba de carga) | 113,9 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 12,3 GB en FP8; en inferencia se necesita margen adicional para el contexto y el estado del servidor, por lo que se recomienda al menos 16-24 GB de VRAM.
- GPUs recomendadas: NVIDIA Hopper (H100) y Blackwell, que son el objetivo declarado de la cuantización ModelOpt FP8. El autor reporta mediciones en una H100 80GB.
- GPU de consumo: no se confirma compatibilidad FP8 en GPUs consumer; para estas existe la vía GGUF (llama.cpp/Ollama), que lee el modelo de forma causal y pierde la lectura bidireccional.
- Despliegue: basal-serve con `--mode fp8 --llama-graph on` (obligatorio para la lectura bidireccional); también text-generation-inference y endpoints compatibles; llama.cpp y Ollama solo con GGUF y lectura causal.
- Latencia y throughput: ver tabla de la sección de benchmarks; p50 de 16 ms en estados cortos con un cliente y hasta 113,9 decisiones/s en prueba de carga con 32 clientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| basal-3.0-max-FP8 | 11,17 B | 4.096 tokens bidireccional | Decisiones tipadas calibradas, pl/en | Apache 2.0 | Hugging Face, FP8 y GGUF |
| speakleash/Bielik-PL-11B-v3.0-Instruct | 11 B (aproximado, no confirmado) | no disponible | Instrucciones generales, pl | no disponible | Hugging Face |
| Modelos de clasificación dedicados (tipo BERT/RoBERTa) | 0,1-0,5 B | 512 tokens típicos | Clasificación supervisada | variable | Hugging Face |

La comparación con Bielik-PL-11B-v3.0-Instruct es directa por derivación, pero no se dispone de sus especificaciones completas en la información proporcionada. Frente a clasificadores BERT, basal-3.0-max-FP8 ofrece contexto mucho mayor y salida tipada flexible a costa de un tamaño y unos requisitos de hardware muy superiores.

## Limitaciones y advertencias

- La lectura bidireccional solo funciona con basal-serve y el flag `--llama-graph on`; sin él el servidor no arranca. En llama.cpp y Ollama el modelo se lee de forma causal y pierde precisión.
- Idiomas limitados a polaco e inglés; no se garantiza comportamiento en castellano.
- Es un modelo de decisión, no un generador de texto libre; no debe usarse para conversación abierta.
- Riesgo de alucinación en la etiqueta de salida si la pregunta o el estado quedan fuera de la distribución de entrenamiento; la calibración reportada es sobre el conjunto de test del autor, no universal.
- No se documentan sesgos conocidos en la información disponible.
- La cuantización FP8 está orientada a Hopper y Blackwell; el rendimiento en otras arquitecturas no está validado.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del servidor basal-serve (instalado desde un tag de GitHub) debe evaluarse para producción.
- El número de descargas (11) y likes (0) indica adopción muy temprana; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-3.0-max-FP8
- Modelo base bf16: https://huggingface.co/Remek/basal-3.0-max
- Modelo de origen: https://huggingface.co/speakleash/Bielik-PL-11B-v3.0-Instruct
- Repositorio del motor basal: https://github.com/rkinas/basal
- Tag del motor v3.0.3: https://github.com/rkinas/basal/archive/refs/tags/v3.0.3.tar.gz
