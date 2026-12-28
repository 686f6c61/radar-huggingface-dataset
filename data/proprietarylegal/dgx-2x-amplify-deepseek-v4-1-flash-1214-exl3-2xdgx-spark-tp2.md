# ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un paquete de pesos cuantizados a 2,8 bits por peso (EXL3, precisión mixta) del modelo DeepSeek-V4.1-Flash-1214, preparado por ProprietaryLegal para ejecutarse en dos NVIDIA DGX Spark con paralelismo de tensores (TP2) mediante su propio motor de inferencia. No es un modelo nuevo: recopila los 45 archivos de pesos de la cuantización de Plus-Ten, añade seis tensores Engram procedentes del paquete de Mia-AiLab y un índice actualizado, e incluye configuraciones, tokenizador y suma de comprobación SHA256.

El modelo base es un Mixture-of-Experts multimodal (pipeline image-text-to-text) con 40 capas, torre de visión, drafter MTP (modelo de predicción especulativa en tres módulos) y capas Engram. El repositorio ocupa 203,8 GB y su licencia es MIT, heredada de DeepSeek.

Es relevante porque demuestra un patrón de despliegue especializado: pesos empaquetados exclusivamente para un motor concreto (ExLlamaV3 con soporte de Engram y tensorfold en GB10) sobre dos DGX Spark. No es un checkpoint de propósito general: Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo, por lo que solo resulta útil a quien vaya a reproducir esa configuración de servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1-Flash-1214), multimodal con torre de visión, capas Engram y drafter MTP; cuantización EXL3 con precisión mixta |
| Parámetros totales | No disponible (el autor indica que el alcance del recuento de parámetros no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 2,8 bits por peso (precisión mixta; algunos expertos en medio bit) |
| Idiomas soportados | No disponible |
| Licencia | MIT (copyright DeepSeek) |
| Formato de pesos | safetensors (40 capas, 3 módulos MTP, top, visión y Engram) + SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-V4.1-Flash-1214, es una arquitectura Mixture-of-Experts multimodal (image-text-to-text) con 40 capas, torre de visión (model-vision.safetensors, 1,0 GB), los módulos de embedding, norma final y cabeza de salida consolidados en model-top.safetensors (1,8 GB), tres módulos drafter de predicción especulativa (model-mtp0 a model-mtp2, 7,2 GB) y capas Engram en las capas 1 y 14 cuyos tensores k_weight, q_weight y wkv.weight se incorporan desde el paquete de Mia-AiLab (0,6 GB).

Esta ficha no contiene información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO). La cuantización EXL3 a 2,8 bpw la realizó Plus-Ten; ProprietaryLegal no cuantizó ni convirtió nada. El añadido propio es únicamente el archivo de tensores Engram y un model.safetensors.index.json con esos seis nombres extra. El motor asociado emplea paralelismo de tensores (TP2) sobre dos DGX Spark y técnicas de tensorfold en GB10.

## Capacidades

- Generación de texto conversacional en el modelo base DeepSeek-V4.1-Flash-1214.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante torre de visión, con image-text-to-text como tarea declarada.
- Decodificación especulativa mediante los tres módulos drafter MTP incluidos.
- Las capas Engram se recuperan mediante pesos específicos, no como recuperación externa genérica.
- Capacidades de tool calling, agentes, razonamiento matemático y multilingüismo: no detalladas en la información disponible.

## Casos de uso

- Inferencia de un MoE multimodal cuantizado a 2,8 bpw sobre un par de DGX Spark: el paquete existe para servir este modelo con TP2 y un motor parcheado que lee las capas Engram del paquete; se usaría con el servidor del repositorio de GitHub y su script de descarga.
- Evaluación de precisión a 2,8 bpw frente al modelo completo: el autor remite a las mediciones en GitHub y a la página de Plus-Ten, de modo que sirve como referencia reproducible para comparar calidad por bit.
- Reproducción de la receta de Mia-AiLab para dos Spark: los tensores Engram y la estructura de archivos siguen su receta de servidor, útil para validar esa configuración de hardware.
- Despliegue con decodificación especulativa en entornos con VRAM muy limitada: la inclusión de tres drafter MTP permite experimentar con aceptación de tokens en GB10.
- Laboratorio de cuantización mixta: como caso de estudio de cómo se organizan pesos de precisión heterogénea (expertos con anchura propia y medio bit) en un índice safetensors.
- Verificación de integridad de despliegues: SHA256SUMS y descarga anclada a una revisión concreta permiten auditar que los 52 archivos son idénticos a los medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 203,8 GB; suma de archivos de pesos: 193,1 GB (40 capas) + 7,2 GB (drafter) + 1,8 GB (top) + 1,0 GB (visión) + 0,6 GB (Engram).
- Hardware objetivo: dos NVIDIA DGX Spark (GB10), con paralelismo de tensores TP2.
- VRAM recomendada: no disponible; el modelo está pensado para ejecutarse repartido entre las dos Spark.
- Compatibilidad con GPU de consumo: no disponible; el paquete no está verificado en otras pipelines.
- Opciones de despliegue: únicamente el motor del repositorio MegaSpeed-Honeypot (ExLlamaV3 parcheado). Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo.
- Dependencia externa: el servidor necesita además los archivos 47 y 48 del checkpoint de DeepSeek (203 GB, revisión 1589ebaad349c28fa53ee02584ff0b48c1728522), ya que las tablas Engram no están incluidas.
- Latencia y throughput: no disponibles; el autor remite a la sección Speed del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 | no disponible (repo 203,8 GB) | no disponible | no disponible | MIT | HF, solo con el motor MegaSpeed-Honeypot |
| Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | mediciones en la página de Plus-Ten | MIT | HF, cuantización original |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | no disponible | no disponible | no disponible | MIT | HF, paquete alternativo con Engram |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | MIT | HF, modelo base completo (203 GB) |

## Limitaciones y advertencias

- Cuantizado a 2,8 bits por peso: no es el modelo completo y su pérdida de precisión no se cuantifica en esta ficha; el autor remite a las mediciones publicadas en GitHub y en la página de Plus-Ten.
- No es un checkpoint de propósito general: Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo, lo que restringe su uso a un único motor con parches.
- Requiere descargar los archivos 47 y 48 del checkpoint de DeepSeek (203 GB adicionales) para las tablas Engram; sin ellos el servidor no funciona.
- Los pesos base DeepSeek-V4.1-Flash-1214 pueden romper una respuesta ante saludos muy cortos («Hi»); el servidor incluye una protección activada por defecto, pero los archivos no.
- Los archivos Plus-Ten encoding/, inference/, tools/ y ablit/ no están incluidos: quien los necesite debe descargarlos de la página original.
- Idiomas soportados, longitud de contexto y sesgos: no disponibles.
- El autor acumula fusiones de tres fuentes (DeepSeek, Plus-Ten, Mia-AiLab) con revisiones fijadas; cualquier cambio de motor obliga a revisar el índice y las sumas SHA256.
- Licencia MIT heredada, permisiva para uso comercial; sin embargo, la práctica real depende de que el motor parcheado y la versión de ExLlamaV3 admitan esta configuración.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio del motor: https://github.com/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Créditos: https://github.com/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/CREDITS.md
- Script de fusión Engram: https://github.com/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
- Cuantización original: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Paquete de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- PLI Labs: https://proprietarylegal.com/labs.html
- Sitio del autor: https://proprietarylegal.com
- ExLlamaV3: https://github.com/turboderp-org
