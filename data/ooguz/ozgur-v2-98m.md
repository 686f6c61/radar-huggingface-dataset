# ooguz/ozgur-v2-98m

## Resumen

Özgür Yapay Zeka v2 98M es un modelo de lenguaje de tipo GPT entrenado desde cero por el desarrollador independiente ooguz, como parte del proyecto Özgür Yapay Zeka (código, datos y proceso de entrenamiento abiertos y reproducibles). Se trata de un transformer decoder-only de 97.835.520 parámetros con 12 capas y dimensión de modelo 768, entrenado durante 732.422 pasos con semilla 1234 sobre la plataforma de referencia NVIDIA DGX Spark.

El modelo resuelve el problema de disponer de un modelo de lenguaje pequeño, completamente reproducible y auditable: el autor publica los hashes SHA-256 de los pesos, los scripts de entrenamiento, la configuración exacta y las pruebas de reproducibilidad bit a bit. Está orientado a generación de texto en turco e inglés con una ventana de contexto muy reducida (256 tokens).

Su relevancia es principalmente metodológica y educativa: demuestra un pipeline de entrenamiento reproducible sobre hardware concreto (GPU GB10, sm_121, aarch64), con verificación de igualdad bit a bit entre ejecuciones. No es un modelo competitivo en capacidades generales frente a modelos de su tamaño entrenados con corpus masivos, sino una pieza de infraestructura abierta para investigación sobre reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (clase `GPT` propia, no formato `transformers`) |
| Parametros totales | 97.835.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | CC BY-SA 4.0 (pesos); codigo GPL-3.0-or-later; datos con sus licencias originales |
| Formato de pesos | safetensors (float32); tokenizer BPE a nivel de byte (`merges.txt`, `bpe.json`) |

Otros datos: 12 capas, d_model 768, batch 16, warmup 2000 pasos, tamano del repo 0,4 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only clasico definido en la clase `GPT` de los scripts `egit.py` / `egit_gpu_v3.py` (y `egit_gpu_v2.py` para el entrenamiento en Spark). No usa el formato de Hugging Face `transformers`, sino una implementacion propia; la conversion a safetensors se realizo con `hf_hazirla.py` y se verifico que produce logits identicos a nivel de bit respecto al checkpoint original. El tokenizer es un BPE a nivel de byte.

El entrenamiento se ejecuto sobre NVIDIA DGX Spark (GPU GB10, sm_121, aarch64) con PyTorch 2.14.1+cu130, durante 70,3 horas y 732.422 pasos con semilla 1234. El dataset es `ooguz/ozgur-yz-veri` (version v2): datos de la v1 mas repositorios de documentos, LibreTexts, ParlaMint-TR y datos en turco con un factor de repeticion x5. No se documenta el numero total de tokens ni el uso de RLHF, DPO o ajuste por instrucciones. La innovacion principal es la reproducibilidad: el autor demuestra igualdad bit a bit entre dos ejecuciones completas (mismo hash de checkpoint y mismas 732.422 lineas de log), asi como entre el checkpoint original y la conversion a safetensors.

## Capacidades

- Generacion de texto autoregresiva basica en turco e ingles.
- Decodificacion codiciosa determinista mediante `kullan.py` (misma salida en la misma plataforma).
- Muestreo y servidor compatible con la API de OpenAI mediante `uret.py` y `araclar/sunucu.py` del repositorio.
- Continuacion de texto y completado de secuencias cortas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada a turco e ingles, sin datos de calidad por idioma.

## Casos de uso

- Investigacion sobre reproducibilidad de entrenamiento: el modelo sirve como referencia verificable para estudiar igualdad bit a bit entre ejecuciones y entre formatos de checkpoint, gracias a los hashes publicados y a los scripts de reanudacion.
- Docencia y formacion en LLM: permite recorrer un pipeline completo (tokenizer BPE, entrenamiento, conversion a safetensors, inferencia) con codigo abierto y un modelo de menos de 100M de parametros que cabe en hardware modesto.
- Pruebas de infraestructura y portabilidad: util para validar toolchains de PyTorch en arquitecturas aarch64/sm_121 o comparar comportamiento CPU frente a GPU con el modelo vekil de 24M.
- Generacion de texto corto en turco para tareas acotadas, como completar frases o plantillas de hasta 256 tokens en entornos controlados.
- Baseline en experimentos academicos: punto de comparacion para estudios sobre scaling, tokenizers o composicion de datasets en turco.
- Pruebas de integracion de servidores compatibles con OpenAI: el script `araclar/sunucu.py` permite ejercitar clientes y pipelines contra un modelo local sin dependencias de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica perdidas de validacion en ventanas fijas:

| Modelo | egitim_ici | son_tr | son_en | son_ortalama |
|---|---|---|---|---|
| 98M, paso final (732.422), Spark | 3,075772 | 3,091913 | 3,120009 | 3,105961 |
| 98M, paso 80.000, Spark | 3,694070 | 3,810403 | 3,718446 | 3,764424 |
| 24M vekil, Z240, semilla 1001 | 3,4012 | 3,4469 | 3,4357 | 3,4413 |

La perdida de validacion final del modelo vekil de 24M es 3,44964.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 97,8M de parametros en float32, aproximadamente 0,4 GB de pesos; con activaciones y overhead de inferencia, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; el autor uso NVIDIA DGX Spark (GB10) como plataforma de referencia para entrenamiento, no se documentan requisitos de inferencia.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: scripts propios del repositorio (`kullan.py` para decodificacion codiciosa, `uret.py` para muestreo, `araclar/sunucu.py` para servidor compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no usa el formato `transformers`.
- Latencia y throughput: no disponibles; el entrenamiento completo en DGX Spark tardo 70,3 horas para 732.422 pasos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparativa de rendimiento fiable con alternativas. A modo de contexto estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ozgur-v2-98m | 97,8M | 256 | CC BY-SA 4.0 | safetensors (propio) |
| GPT-2 small (referencia) | 124M | 1024 | MIT | transformers |
| Modelos GPT pequenos de dominio turco | no disponible | no disponible | no disponible | no disponible |

La comparativa de rendimiento con GPT-2 small u otros modelos de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens, muy inferior a la de modelos contemporaneos; limita tareas de contexto largo.
- Entrenado sin ajuste por instrucciones ni RLHF documentado; no es un modelo de chat ni sigue instrucciones de forma fiable.
- Perdidas de validacion en torno a 3,1 indican una calidad de modelado limitada; riesgo alto de incoherencias y alucinaciones en generacion libre.
- Cobertura limitada a turco e ingles; no hay evaluacion de sesgos ni de calidad por idioma.
- No compatible con el ecosistema `transformers`; requiere el codigo propio del repositorio, lo que complica su integracion en pipelines estandar.
- Licencia CC BY-SA 4.0 para los pesos: permite uso comercial pero obliga a compartir obras derivadas bajo la misma licencia y a dar atribucion; el codigo es GPL-3.0-or-later y los datos conservan sus licencias originales, lo que puede imponer restricciones adicionales.
- Sin descargas ni likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- El determinismo bit a bit solo esta garantizado en la misma plataforma; en otras puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-v2-98m
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Release de pesos model-v2: https://github.com/ooguz/ozgur-yz/releases/tag/model-v2
- Script de muestreo y servidor OpenAI: https://github.com/ooguz/ozgur-yz/blob/main/uret.py y https://github.com/ooguz/ozgur-yz/blob/main/araclar/sunucu.py
- Configuracion del modelo 98M: https://github.com/ooguz/ozgur-yz/blob/main/config_v2_98m.json
- Configuracion del modelo vekil 24M: https://github.com/ooguz/ozgur-yz/blob/main/config_v2_es_24m.json
- Codigo de entrenamiento: https://github.com/ooguz/ozgur-yz/blob/main/spark/egitim/egit_gpu_v2.py
- Informe de entrenamiento en Spark: https://github.com/ooguz/ozgur-yz/blob/main/sonuclar/spark_v2_98m/spark_v2_98m_son_2026-11-01.md
- Prueba de igualdad bit a bit: https://github.com/ooguz/ozgur-yz/blob/main/sonuclar/spark_v2_98m/spark_v2_98m_bit_esitligi_2026-11-05.md
- Dataset: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
