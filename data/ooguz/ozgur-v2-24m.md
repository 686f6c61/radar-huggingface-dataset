# ooguz/ozgur-v2-24m

## Resumen

Özgür Yapay Zeka v2 24M es el modelo "vekíl" (proxy) de la segunda versión del proyecto Özgür Yapay Zeka, un esfuerzo de IA open source liderado por el desarrollador ooguz cuyo código, datos y proceso de entrenamiento son completamente públicos y reproducibles. Se trata de un transformer GPT decoder-only de 24.135.168 parámetros (10 capas, dimensión de modelo 384, 6 cabezas de atención), entrenado desde cero sobre un vocabulario BPE de 16.384 tokens, con una longitud de contexto de 256 tokens.

El modelo se concibe como referencia cruzada de la semilla 1001 sobre CPU, complementando al modelo principal de 98M parámetros (12 capas, d_model 768) entrenado en una NVIDIA DGX Spark. Su relevancia radica en la reproducibilidad bit a bit: el autor publica el hash SHA-256 de los pesos, el manifiesto de datos y los scripts de entrenamiento, de modo que cualquiera puede regenerar el modelo y verificar que los logits coinciden exactamente con el checkpoint original.

Es un modelo de investigación y validación de pipelines de entrenamiento, no un asistente de propósito general. Con 24M de parámetros y un contexto de solo 256 tokens, sus capacidades generativas son muy limitadas y está pensado para auditar la cadena código-datos-pesos del proyecto, no para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer GPT decoder-only (clase `GPT` en `egit.py` / `egit_gpu_v3.py`, no formato `transformers`) |
| Parámetros totales | 24.135.168 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | CC BY-SA 4.0 (pesos); código GPL-3.0-or-later; datos con sus licencias propias |
| Formato de pesos | safetensors (float32); checkpoint original `.pt` en el release `model-v2` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estilo GPT con 10 capas, d_model 384 y 6 cabezas de atención, sobre un tokenizador BPE a nivel de byte (`bpe16k_v2`, vocabulario de 16.384). El peso `bas.weight` está atado (tied) a `tok.weight` y por eso no aparece duplicado en el fichero safetensors. La arquitectura se define en el `config.json` (sección `model`) y en las clases `GPT` de los scripts de entrenamiento del repositorio `ooguz/ozgur-yz`, no en el formato estándar de Hugging Face `transformers`.

El entrenamiento se realizó durante 244.141 pasos con la configuración `config_v2_es_24m.json`, sobre el dataset `ooguz/ozgur-yz-veri` (veri-v2: v1 más repositorios documentales, LibreTexts, ParlaMint-TR y datos en turco multiplicados por 5). No se menciona RLHF ni DPO; es un modelo de preentrenamiento puro con objetivo de modelado de lenguaje autorregresivo. La innovación principal no es arquitectónica sino metodológica: el autor documenta la reproducibilidad bit a bit (hash de pesos, hash del checkpoint, manifiesto de datos y comparación de logits con el checkpoint original), lo que permite auditar el entrenamiento de extremo a extremo.

## Capacidades

- Generación de texto autorregresiva básica en turco e inglés, limitada por el tamaño del modelo y su contexto de 256 tokens.
- Decodificación greedy determinista: `kullan.py` produce siempre la misma salida para el mismo prompt en la misma plataforma.
- Muestreo y servidor compatible con OpenAI disponibles en el repositorio (`uret.py` y `araclar/sunucu.py`).
- No dispone de tool calling ni function calling documentados.
- No dispone de modo de razonamiento, visión, audio ni capacidades de agente multi-paso.
- Multilingüismo limitado a turco e inglés según la model card.
- Capacidad de servir como referencia de verificación cruzada de arquitectura y datos frente al modelo de 98M.

## Casos de uso

- Verificación de reproducibilidad de pipelines: cargar los pesos, ejecutar `kullan.py` y comparar el hash de pesos (`ca57bdd6...`) y los logits con el checkpoint original para auditar que la conversión a safetensors es bit a bit idéntica.
- Pruebas de humo de infraestructura de entrenamiento: usar el modelo de 24M como proxy barato en CPU para validar scripts, tokenizador y flujo de datos antes de lanzar el modelo de 98M en DGX Spark.
- Investigación sobre tokenizadores BPE en turco: analizar el comportamiento del vocabulario `bpe16k_v2` y la calidad de la segmentación en textos turcos con un modelo pequeño y rápido.
- Docencia y divulgación: ejemplo didáctico de un GPT entrenado desde cero con código, datos y pesos abiertos, útil para explicar el ciclo completo de entrenamiento.
- Comparación de plataformas de cómputo: el autor entrena una réplica de 24M en Spark y otra en Z240 para comprobar equivalencia de resultados entre hardware.
- Generación de texto de relleno o demostraciones: completar frases cortas en turco e inglés en contextos de prueba donde no se requiera calidad de producción.
- Auditoría de licencias y trazabilidad de datos: estudiar cómo se documenta la procedencia del dataset y las licencias de cada componente del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta pérdidas de validación sobre ventanas fijas:

| Modelo | egitim_ici | son_tr | son_en | son_ortalama |
|---|---|---|---|---|
| 98M, paso final (732.422), Spark | 3,075772 | 3,091913 | 3,120009 | 3,105961 |
| 98M, paso 80.000, Spark | 3,694070 | 3,810403 | 3,718446 | 3,764424 |
| 24M vekíl, Z240, semilla 1001 | 3,4012 | 3,4469 | 3,4357 | 3,4413 |

La pérdida de validación final del modelo de 24M es 3,44964.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en float32 (24,1M parámetros × 4 bytes ≈ 96 MB de pesos más activaciones y tokenizador); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; también funciona en CPU, que es precisamente el escenario de referencia del modelo vekíl.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU sin problemas.
- Opciones de despliegue: el modelo no usa `transformers`, por lo que no es compatible directamente con vLLM, TGI u Ollama; se carga con el script `kullan.py` del repositorio `ooguz/ozgur-yz` (PyTorch + safetensors). Para servidor compatible con OpenAI, el repositorio incluye `araclar/sunucu.py`.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo de 24M en CPU, la latencia por token es del orden de milisegundos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Özgür Yapay Zeka v2 24M | 24,1M | 256 | CC BY-SA 4.0 | safetensors (custom) | Hugging Face + GitHub |
| Özgür Yapay Zeka v2 98M | 97,8M | 256 | CC BY-SA 4.0 | safetensors / .pt | Hugging Face + GitHub |
| GPT-2 small | 124M | 1024 | MIT | safetensors / GGUF | Hugging Face |
| SmolLM-135M | 135M | 2048 | Apache 2.0 | safetensors / GGUF | Hugging Face |

La comparativa con GPT-2 small y SmolLM-135M es orientativa por rango de tamaño; no se dispone de benchmarks comunes que permitan comparar rendimiento de forma rigurosa. Frente a ellos, el modelo de ooguz destaca por la trazabilidad y reproducibilidad del entrenamiento, no por calidad generativa.

## Limitaciones y advertencias

- Contexto muy corto (256 tokens): no admite conversaciones multi-turno ni documentos largos.
- Calidad generativa muy limitada por el tamaño (24M) y la pérdida de validación (~3,45), insuficiente para producción.
- Riesgo elevado de alucinación y de texto incoherente más allá de frases cortas.
- Idiomas limitados a turco e inglés; no se documenta soporte de castellano.
- No es compatible con el ecosistema `transformers`, vLLM, TGI ni Ollama sin adaptación; requiere el código del repositorio.
- Licencia CC BY-SA 4.0 para los pesos: obliga a compartir derivados bajo la misma licencia y a atribuir; el código es GPL-3.0-or-later, lo que impone copyleft en integraciones.
- Los datos de entrenamiento tienen sus propias licencias, lo que puede afectar a usos comerciales derivados.
- No hay información sobre sesgos evaluados ni sobre filtrado de contenido.
- Ausencia de benchmarks estándar y de evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-v2-24m
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Release `model-v2`: https://github.com/ooguz/ozgur-yz/releases/tag/model-v2
- Script de uso `kullan.py`: https://github.com/ooguz/ozgur-yz/blob/main/kullan.py
- Script de muestreo `uret.py`: https://github.com/ooguz/ozgur-yz/blob/main/uret.py
- Servidor compatible OpenAI: https://github.com/ooguz/ozgur-yz/blob/main/araclar/sunucu.py
- Configuración 24M: https://github.com/ooguz/ozgur-yz/blob/main/config_v2_es_24m.json
- Configuración 98M: https://github.com/ooguz/ozgur-yz/blob/main/config_v2_98m.json
- Dataset: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
