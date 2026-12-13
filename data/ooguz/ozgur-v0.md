# ooguz/ozgur-v0

## Resumen

Özgür Yapay Zeka v0 (identificador `ooguz/ozgur-v0`) es un modelo de lenguaje de tipo GPT a nivel de byte, desarrollado por el autor independiente ooguz como primer hito del proyecto Özgür Yapay Zeka. Se trata de un modelo de escala muy reducida, con 10.844.160 parámetros en precisión float32, entrenado desde cero sobre un corpus de Wikipedia en turco (657.479 artículos). No emplea tokenizador: opera directamente sobre secuencias de bytes, lo que simplifica el pipeline y elimina el vocabulario cerrado.

Su relevancia no reside en el rendimiento bruto, sino en la reproducibilidad y la transparencia: el proyecto publica código de entrenamiento, datos, manifiestos de verificación y sumas SHA-256 de los pesos, de modo que cualquier tercero puede regenerar el modelo y comprobar que obtiene los mismos logits. Está pensado como referencia educativa y como base mínima para experimentación en turco sobre hardware modesto (la plataforma de referencia es una estación de trabajo HP Z240 con CPU Intel Xeon E3-1245 v6 y sin GPU).

El modelo aprende ortografía y estilo enciclopédico del turco, pero su coherencia semántica es débil y tiende a la repetición con decodificación voraz. No es un modelo apto para producción ni para tareas de razonamiento; su valor es metodológico y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT a nivel de byte (transformer decoder-only, sin tokenizador) |
| Parametros totales | 10.844.160 (float32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de entrenamiento fija de 8.192 bytes (según la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 para los pesos; código GPL-3.0-or-later; datos con sus licencias originales |
| Formato de pesos | safetensors (`model.safetensors`, float32); checkpoint original `ozgur-tr-v0.pt` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only definido en la clase `GPT` de los scripts `egit.py` / `egit_gpu_v3.py` del repositorio del proyecto, no en formato `transformers`. Trabaja a nivel de byte, con una ventana de contexto fija de 8.192 bytes. El fichero `model.safetensors` contiene los pesos en float32; el tensor `bas.weight` está atado (weight tying) a `tok.weight` y por eso no aparece duplicado en el fichero.

El entrenamiento se realizó durante 20.000 pasos (9 de octubre de 2026, 7 h 32 min) sobre el corpus `trwiki-20251229-cirrussearch-content.json.gz` (657.479 artículos de Wikipedia en turco, SHA-256 `1a109a5c…`). La pérdida final de entrenamiento fue 0,861 y la de validación 1,0345 nat/byte (~1,49 bit/byte), con una desviación típica de 0,0035 sobre un conjunto fijo de 8.192 ventanas y 6 semillas. No se documenta RLHF, DPO ni ajuste por instrucciones. La innovación destacable es la trazabilidad: se publican sumas SHA-256 de pesos y datos, un manifiesto de datos y resultados de reproducibilidad en tres plataformas (Z240 x86_64, Apple M1 arm64 y Colab T4), con diferencias de pérdida dentro de ±2σ y salidas bit a bit idénticas en la misma plataforma.

## Capacidades

- Generación de texto en turco a nivel de byte, con aprendizaje de ortografía y formato enciclopédico de Wikipedia.
- Continuación de texto con decodificación voraz determinista (`kullan.py`, `uret.py`).
- Muestreo con semilla fija y tamaño de lote 1, reproducible byte a byte en la misma plataforma.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio ni multimodalidad.
- Multilingüismo limitado al turco; no se documenta capacitación en otros idiomas.
- No se distribuye en formato `transformers`, por lo que no es directamente compatible con pipelines estándar de Hugging Face.

## Casos de uso

- Docencia y divulgación de fundamentos de LLM: permite entrenar y reproducir un modelo completo desde cero en una CPU, mostrando el ciclo datos-pesos-verificación con sumas SHA-256.
- Verificación de pipelines de entrenamiento: sirve como referencia para comprobar que una implementación propia reproduce la pérdida de validación documentada (1,0345 nat/byte) dentro del intervalo aceptado.
- Experimentos de tokenización alternativa: al ser byte-level, es una base para comparar el efecto de tokenizadores frente a modelos a nivel de byte en turco.
- Generación de texto de relleno con estilo enciclopédico: útil para pruebas de maquetación o de sistemas de detección de texto generado en turco, asumiendo baja coherencia semántica.
- Pruebas de determinismo y reproducibilidad en infraestructura: el binario `uret.py` y el servidor compatible con OpenAI del repositorio permiten validar entornos de ejecución comparando salidas bit a bit.
- Investigación sobre limitaciones de escala: modelo de 10,8 M de parámetros útil para estudiar repetición, degradación semántica y curvas de pérdida en corpus pequeños.
- Demostración de despliegue mínimo en CPU: el proyecto incluye un servidor compatible con la API de OpenAI (`araclar/sunucu.py`) para entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las pérdidas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento final | 0,861 |
| Perdida de validacion final | 1,0345 nat/byte (~1,49 bit/byte) |
| Desviacion tipica (6 semillas, ventana fija) | 0,0035 |
| Intervalo de aceptacion (Z240, 3 semillas, ±2σ) | [0,99592, 1,04174] nat/byte |
| Perdida media en Colab T4 (6 semillas) | 1,0268419 (σ 0,0031702) |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en float32 (10,8 M de parámetros, ~43 MB de pesos); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; la plataforma de referencia es una CPU Intel Xeon E3-1245 v6 con 4 núcleos y 61 GiB de RAM. Se ha validado también en Apple M1 (arm64, Accelerate) y en Tesla T4 (Colab).
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque el modelo está diseñado para ejecutarse en CPU.
- Opciones de despliegue: scripts propios del repositorio (`kullan.py`, `uret.py`, `araclar/sunucu.py` con API compatible con OpenAI). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo de 20.000 pasos requirió 7 h 32 min en la plataforma de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ooguz/ozgur-v0 | 10,8 M | 8.192 bytes | tr | CC BY-SA 4.0 (pesos) / GPL-3.0-or-later (codigo) | safetensors float32 |
| Modelos GPT-2 pequeños (referencia) | 124 M | 1.024 tokens | en (principalmente) | MIT / Apache 2.0 según variante | safetensors, GGUF |
| Modelos tipo nanoGPT (referencia) | 10-100 M | variable | en | MIT | pytorch, safetensors |

No se dispone de benchmarks comparativos publicados en la información disponible. La comparación se limita a escala, contexto y licencia; el modelo de ooguz es sustancialmente menor que GPT-2 small (10,8 M frente a 124 M) y está especializado en turco a nivel de byte.

## Limitaciones y advertencias

- Coherencia semántica débil: aprende ortografía y formato de Wikipedia, pero no mantiene el significado a lo largo de la generación.
- Tendencia a la repetición con decodificación voraz, documentada por el propio autor.
- La estimación de la desviación típica de la pérdida se basa solo en 3 semillas en la plataforma de referencia.
- No es compatible con `transformers` de Hugging Face; requiere el código del repositorio para cargar los pesos.
- Licencia CC BY-SA 4.0 en los pesos: impone compartir-al-igual y atribución, lo que condiciona el uso comercial y la redistribución de derivados.
- El código está bajo GPL-3.0-or-later, con las obligaciones de copyleft asociadas.
- Los datos de entrenamiento conservan sus licencias originales (Wikipedia en turco, CC BY-SA 4.0).
- Riesgo de alucinación y de generar texto gramaticalmente plausible pero factualmente incorrecto.
- No apto para producción, atención al cliente, generación de código ni tareas de razonamiento.
- Sin soporte multilingüe ni de instrucciones; no se ha ajustado con RLHF ni DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-v0
- Repositorio del proyecto: https://github.com/ooguz/ozgur-yz
- Release v0: https://github.com/ooguz/ozgur-yz/releases/tag/v0
- Script de muestreo: https://github.com/ooguz/ozgur-yz/blob/main/uret.py
- Servidor compatible con OpenAI: https://github.com/ooguz/ozgur-yz/blob/main/araclar/sunucu.py
- Resultados en Colab T4: https://github.com/ooguz/ozgur-yz/blob/main/sonuclar/colab_t4_v0/sonuclar_t4.md
- Dataset de entrenamiento: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
