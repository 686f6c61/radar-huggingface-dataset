# Truthseeker87/solarhive-e4b-ollama

## Resumen

SolarHive E4B es un ajuste fino mediante LoRA del modelo multimodal Gemma 4 E4B de Google, especializado en el dominio de la energía solar comunitaria. Lo desarrolla Truthseeker87 como artefacto de referencia para el hackathon Gemma 4 Good (Google DeepMind x Kaggle) y se distribuye como safetensors BF16 fusionados de 8.000 millones de parámetros (arquitectura densa con PLE, 4.500 millones efectivos). Su propósito es servir de companero de borde del modelo mayor SolarHive 26B A4B, permitiendo inferencia local en hardware de consumo.

El modelo resuelve el problema de desplegar un asistente conversacional especializado en energía solar —con capacidad de llamada a funciones contra APIs de Open-Meteo, PVWatts, OpenWeatherMap y EIA— en equipos sin GPU de datacenter. Para ello el repositorio actúa como fuente canónica de conversión a GGUF mediante llama.cpp, de modo que la variante Q4_K_M (5,34 GB) pueda ejecutarse en Ollama sobre un portátil con 16 GB de RAM.

Es relevante ahora porque demuestra un flujo completo de ajuste fino multimodal con Unsloth (420 segundos de entrenamiento, pérdida convergida de 0,9218) sobre un corpus pequeño y curado de 1.727 ejemplos, y porque documenta con transparencia las limitaciones de su propia ruta de despliegue experimental en Ollama. La licencia del artefacto es MIT, mientras que el modelo base queda sujeto a la licencia Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con PLE (Per-Layer Embeddings); multimodal imagen + audio + texto |
| Parametros totales | 7.996.156.490 (8,0 B) |
| Parametros activos | No aplica (modelo denso); 4,5 B efectivos segun model card |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF Q4_K_M (receta Q6_K-PLE) en repo companero |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (archivos SolarHive) / Apache 2.0 (modelo base Gemma 4) |
| Formato de pesos | safetensors (transformers); GGUF en repo companero |
| Parametros entrenables (LoRA) | 41,2 M / 8,0 B (0,51 %) |
| Rango LoRA / alpha | 16 / 16, dropout 0 |
| Longitud maxima de secuencia en entrenamiento | 2048 |
| Tamano del repositorio | 64,0 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer denso de 8.000 millones de parametros con embeddings por capa (PLE) y 4.500 millones efectivos, que incorpora una torre de vision de aproximadamente 150 millones de parametros. El ajuste fino se realizo con LoRA de rango 16 y alpha 16 sobre todas las capas lineales, usando Unsloth `FastVisionModel` en precision BF16 sobre una RTX PRO 6000 Blackwell (96 GB), con optimizador AdamW de 8 bits, tasa de aprendizaje 2e-4, 3 epocas, warmup de 5 pasos y semilla 3407. El entrenamiento completo requirio 324 pasos y 420 segundos en Google Colab Pro.

El corpus de entrenamiento, `solarhive-community-solar-multimodal`, contiene 1.727 filas: 413 ejemplos creados manualmente que cubren mas de 15 ciudades estadounidenses y 9 dominios energeticos, aproximadamente 1.117 ejemplos anclados a APIs reales (Open-Meteo, PVWatts, OpenWeatherMap, EIA), 183 ejemplos de llamada a herramientas (positivos, rechazos negativos, aclaraciones de seguimiento y recuperacion de fallos) y 14 turnos de pregunta-respuesta fundamentados en imagen a partir de 7 fotografias del cielo de Ann Arbor etiquetadas manualmente. Es importante senalar que el ajuste fino fue solo de texto: el codificador de vision del modelo base no se modifico, siguiendo la receta SFT de Vertex AI. La perdida convergida (media de los ultimos 20 pasos) fue de 0,9218.

## Capacidades

- Generacion de texto conversacional en ingles sobre energia solar, energia comunitaria y dominios energeticos relacionados.
- Respuesta visual a preguntas (VQA) sobre imagenes del cielo y condiciones meteorologicas, usando el codificador de vision original de Gemma 4.
- Entrada de audio mediante el proyector multimodal incluido en el GGUF companero (`mmproj-BF16.gguf`).
- Llamada a funciones y enrutamiento de herramientas: el corpus incluye 183 ejemplos de tool calling con casos positivos, rechazos, aclaraciones y recuperacion de fallos.
- Razonamiento multi-paso para encadenar consultas a APIs meteorologicas y energeticas.
- Capacidad multimodal imagen-texto-a-texto declarada en el pipeline (`image-text-to-text`).
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Asistente solar domestico en local: desplegado con Ollama sobre el GGUF Q4_K_M, responde consultas sobre produccion estimada de paneles y condiciones meteorologicas sin enviar los prompts a la nube, manteniendo la privacidad del usuario domestico.
- Enrutamiento de herramientas en pipelines energeticos: el modelo decide que API invocar (PVWatts para simulacion de produccion, Open-Meteo para irradiancia, EIA para precios) y gestiona aclaraciones y fallos de llamada, gracias a los 183 ejemplos de tool calling del corpus.
- Evaluacion de viabilidad de instalaciones comunitarias: a partir de una fotografia del cielo y datos de ubicacion, el modelo combina VQA con consultas a APIs para estimar condiciones de instalacion en proyectos de energia comunitaria.
- Demo educativa en hardware de consumo: con 5,34 GB de GGUF y un proyector de 992 MB, cabe en un portatil de 16 GB de RAM y sirve para talleres y prototipos de sostenibilidad sin GPU dedicada.
- Base para ajuste fino adicional: al distribuirse como safetensors fusionados, permite extender el LoRA con nuevos datos mediante Unsloth `FastVisionModel` para dominios energeticos adicionales o nuevos idiomas.
- Referencia de conversion GGUF: el repositorio documenta el flujo `convert_hf_to_gguf.py` y `convert_hf_to_gguf.py --mmproj`, util para equipos que necesiten reproducir el pipeline de cuantizacion para otros modelos Gemma 4.
- Prototipado de agentes de sostenibilidad: integrable en flujos de agentes que consulten datos en vivo de Open-Meteo y EIA mientras el razonamiento permanece en el dispositivo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Evaluacion final (mayo 2026) | 9/10 | 5/5 Q&A registrados (no calificados) + 4/5 enrutamiento de herramientas |
| When2Call | 2/3 | Ejecucion unica, prompts del proyecto, no retenidos |
| Enrutamiento de herramientas (ejecucion local) | 5/5 | Sobre el GGUF Q4_K_M; la mitad de Q&A no se califico |
| Perdida convergida (ultimos 20 pasos) | 0,9218 | Metrica canonica de convergencia |
| Perdida del paso final | 0,0635 | Estadistico puntual de un solo lote |

El autor advierte explicitamente que la mitad de Q&A de las puntuaciones 8/8, 9/10 y 10/10 no esta calificada: el script registra 5 de 5 en cuanto genera cinco respuestas. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 con transformers: aproximadamente 16,9 GB de VRAM en una RTX PRO 6000; requiere 24 GB o mas de RAM de sistema para cargar.
- Inferencia en GGUF Q4_K_M: 5,34 GB de pesos mas 992 MB del proyector multimodal, apto para portatiles con 16 GB de RAM y CPU.
- La ruta experimental de importacion directa en Ollama (`ollama create` sobre los safetensors BF16) agota la memoria en equipos con 16 GB o menos de RAM; funciona con 24 GB o mas.
- GPU recomendadas: RTX PRO 6000 (entrenamiento y BF16), A100 o H100 para servir en BF16 con transformers; RTX 4090 viable para inferencia BF16 con margen ajustado.
- Cabe en GPU de consumo unicamente mediante el GGUF cuantizado; en BF16 no cabe en tarjetas de 16 GB.
- Opciones de despliegue: Ollama y llama.cpp (ruta recomendada para borde), transformers con `AutoModelForCausalLM` (multimodal completo en Python), vLLM y TGI no documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SolarHive E4B | 8,0 B (4,5 B efectivos) | No disponible | Energia solar multimodal, tool calling | MIT / Apache 2.0 (base) | Hugging Face, GGUF en repo companero |
| SolarHive 26B A4B | 26 B (A4B, MoE) | No disponible | Energia solar multimodal en nube | No disponible en la informacion | Hugging Face |
| google/gemma-4-E4B-it | 8,0 B (4,5 B efectivos) | No disponible | Multimodal generalista | Gemma 4 (Google) | Hugging Face, Kaggle |

La comparacion con otros ajustes finos de dominio energetico o con modelos de 8 B de proposito general no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino es solo de texto: el codificador de vision no se entreno, de modo que la calidad VQA depende enteramente del modelo base.
- Solo soporta ingles; no se documenta capacitacion multilingue.
- El corpus de entrenamiento es pequeno (1.727 filas) y esta centrado en ciudades estadounidenses, lo que puede limitar la generalizacion a otras geografias y mercados energeticos.
- Riesgo de alucinacion en datos energeticos y meteorologicos: las respuestas ancladas a APIs dependen de la calidad de la llamada a herramientas, y el modelo puede inventar cifras si la herramienta falla.
- Las metricas de benchmark son de una unica ejecucion, con prompts del propio proyecto y sin conjunto retenido; la mitad de Q&A no esta calificada, por lo que las puntuaciones no deben interpretarse como rendimiento general.
- La ruta de importacion experimental en Ollama agota la memoria en equipos con 16 GB o menos de RAM; debe usarse el GGUF companero.
- Licencia dual: los archivos SolarHive son MIT, pero el modelo base Gemma 4 se rige por la licencia de Google, que debe revisarse antes de uso comercial.
- No se documenta longitud de contexto ni regimen de cuantizaciones mas alla de BF16 y Q4_K_M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Truthseeker87/solarhive-e4b-ollama
- Repositorio GGUF companero: https://huggingface.co/Truthseeker87/solarhive-e4b-gguf
- Modelo SolarHive 26B A4B: https://huggingface.co/Truthseeker87/solarhive-26b-a4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Truthseeker87/solarhive-community-solar-multimodal
- Modelo base Gemma 4: https://kaggle.com/models/google/gemma-4
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Model card de Gemma 4: https://ai.google.dev/gemma/docs/core/model_card_4
- Blog de receta SFT de Gemma 4: https://huggingface.co/blog/gemma4
- Unsloth: https://unsloth.ai
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Hackathon Gemma 4 Good: https://kaggle.com/competitions/gemma-4-good-hackathon
- Paper referenciado (arXiv 2504.18851): https://arxiv.org/abs/2504.18851
- Paper referenciado (arXiv 2211.17192): https://arxiv.org/abs/2211.17192
