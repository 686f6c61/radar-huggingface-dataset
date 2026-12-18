# RikkaBotan/NexteraBERTv2-extratiny-gguf

## Resumen

NexteraBERTv2-extratiny-gguf es la version cuantizada en formato GGUF de NexteraBERTv2-extratiny, un encoder preentrenado con cabeza de masked language modeling (MLM) desarrollado por RikkaBotan, investigador independiente japones centrado en procesamiento de lenguaje natural. El modelo base contiene 19.607.762 parametros y esta orientado a tareas de relleno de mascaras (fill-mask) en ingles.

La relevancia de esta publicacion reside en que ofrece los pesos en el contenedor GGUF con los formatos de cuantizacion de ggml (los mismos que usa llama.cpp), cubriendo desde F32 sin cuantizar hasta Q4_K_M de 4 bits. Sin embargo, la arquitectura NexteraBERTv2 no es reconocida por llama.cpp, por lo que los ficheros no cargan en `llama-server` ni en `llama-embedding`: requieren el cargador propio `nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.

Cada fichero GGUF es autocontenido e incluye pesos, hiperparametros, tokenizador y cabeza del modelo. El repositorio ocupa 0,2 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT con cabeza de masked language modeling (NexteraBERTv2) |
| Parametros totales | 19.607.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor GGUF con cuantizacion ggml); modelo base en safetensors/PyTorch |

## Arquitectura y entrenamiento

NexteraBERTv2-extratiny es un encoder transformer bidireccional con cabeza MLM, en la linea de BERT. El modelo base se distribuye como pesos PyTorch y esta publicado por el mismo autor en `RikkaBotan/NexteraBERTv2-extratiny`. Los ficheros GGUF se generaron con la herramienta NexteraBERTv2.cpp y conservan la arquitectura original: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que las normas, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en float de 32 bits.

La cuantizacion sigue la regla de llama.cpp para los tipos K: requieren filas con un numero de pesos multiplo de 256, y las filas que no cumplen esa condicion usan el tipo uniforme mas cercano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Relleno de mascaras (fill-mask): predice el token enmascarado en una secuencia, que es la tarea declarada en el pipeline del modelo.
- Representaciones contextuales bidireccionales: al ser un encoder, genera embeddings de secuencia utiles para clasificacion, extraccion de caracteristicas y similitud semantica.
- Procesamiento en ingles exclusivamente, segun el campo `language` de la model card.
- No soporta generacion autoregresiva de texto, tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es un encoder MLM, no un modelo generativo de instrucciones.
- Carga mediante el cargador propio de NexteraBERTv2.cpp; no es compatible con el ecosistema llama.cpp estandar.

## Casos de uso

- Relleno de huecos en textos en ingles: dado un fragmento con un token `[MASK]`, el modelo devuelve la distribucion de vocabulario en esa posicion; adecuado para prototipos de autocompletado o correccion de texto.
- Clasificacion de texto por fine-tuning: las representaciones del encoder sirven como base para tareas de analisis de sentimiento, deteccion de spam o clasificacion de temas en ingles, con un coste de entrenamiento bajo dado el tamano de 19,6 M de parametros.
- Extraccion de caracteristicas para busqueda semantica: los embeddings de secuencia pueden alimentar indices vectoriales para recuperacion de documentos en ingles en entornos con recursos muy limitados.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de fidelidad frente al modelo fp32 (top-1 MLM, acuerdo y coseno), lo que lo convierte en un banco de pruebas reproducible para estudiar el impacto de Q4_K_M, Q5_K_M, Q6_K y Q8_0 en encoders pequenos.
- Despliegue en dispositivos con memoria restringida: el fichero Q4_K_M ocupa 15,7 MiB, lo que permite ejecutar inferencia en CPU o en microcontroladores y entornos embebidos con presupuestos de memoria minimos.
- Investigacion sobre arquitecturas BERT alternativas: el par de repositorios (modelo base y GGUF) permite comparar el comportamiento de una implementacion propia de encoder frente a BERT estandar en tareas MLM.

## Benchmarks y rendimiento

La model card publica resultados de fidelidad de la cuantizacion frente al modelo fp32, evaluados sobre 1370 ejemplos de validacion (posiciones enmascaradas). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de fichero | MLM top-1 | Acuerdo con fp32 | Coseno con fp32 |
|---|---:|---:|---:|
| PyTorch fp32 | 37,30 | - | - |
| F32 | 37,30 | 99,85 | 1,0000 |
| F16 | 37,37 | 99,93 | 1,0000 |
| Q8_0 | 37,15 | 98,25 | 0,9998 |
| Q6_K | 37,30 | 92,85 | 0,9980 |
| Q5_K_M | 37,30 | 90,73 | 0,9966 |
| Q4_K_M | 35,84 | 82,41 | 0,9911 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, SQuAD u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; el fichero mas grande (F32) ocupa 78,2 MiB en disco y el mas pequeno (Q4_K_M) 15,7 MiB.
- GPU recomendadas: cualquier GPU consumer o incluso CPU es suficiente; no se requiere A100, H100 ni RTX 4090. El modelo cabe en cualquier GPU con mas de 1 GB de memoria.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta, incluidos portatiles y sistemas integrados.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI. La unica via documentada es el cargador `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que desquantiza los pesos a PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-extratiny-gguf | 19,6 M | no disponible | fill-mask (encoder MLM) | MIT | GGUF via cargador propio |
| BERT-tiny (Google) | ~4,4 M | 512 | encoder MLM | Apache 2.0 | safetensors, compatible con transformers |
| DistilBERT-base | ~66 M | 512 | encoder MLM/clasificacion | Apache 2.0 | safetensors, compatible con transformers |
| ALBERT-base | ~12 M (11,8 M con weight sharing) | 512 | encoder MLM | Apache 2.0 | safetensors, compatible con transformers |

La ventaja principal de NexteraBERTv2-extratiny-gguf frente a estos modelos es el formato GGUF autocontenido y la publicacion de metricas de fidelidad por cuantizacion; su principal desventaja es la falta de compatibilidad con el ecosistema llama.cpp y transformers, que obliga a usar un cargador especifico.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp: aunque el contenedor es GGUF, la arquitectura NexteraBERTv2 no esta soportada por `llama-server` ni `llama-embedding`; intentar cargarlo con esas herramientas fallara.
- Solo ingles: el campo `language` declara unicamente `en`; no hay soporte multilingue documentado.
- Modelo muy pequeno (19,6 M de parametros): la precision en tareas MLM es limitada (top-1 de 37,30 en la validacion interna), insuficiente para aplicaciones de produccion que requieran alta exactitud.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo, razonamiento ni agentes.
- Riesgo de alucinacion y sesgos: no hay informacion sobre el dataset de entrenamiento ni sobre evaluaciones de sesgo; al ser un encoder MLM, el riesgo se manifiesta como predicciones de mascara sesgadas o incorrectas.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La fecha de creacion del repositorio (2026-12-18) es posterior a la fecha actual; conviene verificar la integridad y procedencia de los ficheros antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-extratiny
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
