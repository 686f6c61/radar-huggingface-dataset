# Nishanthax/Audora-FromScratch

## Resumen

Audora FromScratch es un modelo de lenguaje de 1,87 millones de parametros entrenado desde cero por el autor Nishanthax, con tokenizador, corpus y pesos propios, sin partir de ningun modelo preentrenado existente. El objetivo declarado es construir un modelo pequeno especializado en hinglish (mezcla de hindi y romanizacion del hindi con ingles) y en hindi en escritura devanagari, con licencia MIT y publicado en Hugging Face bajo el pipeline de generacion de texto.

Arquitectura transformer de 4 capas, 4 cabezas de atencion, dimension de embedding 128 y longitud de bloque 256, con un tokenizador BPE de 8.192 merges entrenado sobre un corpus propio de 5.021 filas (307.901 tokens). El entrenamiento completo se ejecuto en una Tesla T4 gratuita de Google Colab en 256,3 segundos, con una perdida final de entrenamiento de 1,9183 y una perdida de validacion de 7,7384.

El propio autor advierte de que la brecha entre perdida de entrenamiento y de validacion indica que el modelo memoriza el corpus y no generaliza: reproduce la forma y el alfabeto del prompt pero inventa el contenido. Es, por tanto, una pieza experimental y educativa sobre entrenamiento desde cero, no un modelo listo para produccion. Su relevancia radica en la transparencia total del proceso (codigo, configuracion, logs y curva de perdida publicados) y en la demostracion de que un modelo pequeno puede entrenarse integramente en hardware gratuito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (4 capas, 4 cabezas, n_embd 128, bloque 256) |
| Parametros totales | 1.872.640 (1,87 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud de bloque de entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch `model.pt`; sin versiones GGUF publicadas) |
| Idiomas soportados | hindi (devanagari) e ingles; corpus orientado a hinglish |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`, state dict + config + losses) |

## Arquitectura y entrenamiento

Transformer decoder-only de 4 capas y 4 cabezas de atencion, con dimension de embedding de 128, longitud de bloque de 256, dropout de 0,1 y optimizador con tasa de aprendizaje 1e-3 y calendario coseno. El tokenizador es un BPE de 8.192 merges entrenado especificamente sobre el corpus del autor, no heredado de otro modelo.

El corpus consta de 5.021 filas escritas por el autor, con 815.470 caracteres y 307.901 tokens en total. Durante el entrenamiento el modelo vio 24.576.000 tokens en 3.000 pasos (paso de 16 secuencias de 256 tokens, doble pasada por paso), con un throughput de 95.888 tokens/s en una Tesla T4. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion. La perdida final de entrenamiento fue 1,9183 frente a 7,7384 en validacion, lo que evidencia sobreajuste severo y memorizacion del corpus.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt, con longitud de contexto de 256 tokens.
- Conservacion del guion y la escritura del prompt: mantiene el hinglish en alfabeto latino o el hindi en devanagari segun la entrada.
- Produccion de respuestas cortas con forma gramatical plausible en hinglish.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a hindi (devanagari), ingles y mezcla hinglish, segun el corpus de entrenamiento.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles.

## Casos de uso

- Experimentacion educativa sobre entrenamiento desde cero: el repositorio publica `model.py`, `train.py`, `config.json` y `log.csv`, lo que permite reproducir el pipeline completo (tokenizador BPE propio, bucle de entrenamiento y evaluacion de perdida) en una GPU gratuita y estudiar el fenomeno de sobreajuste con un caso real.
- Investigacion sobre tokenizacion BPE para hinglish: el tokenizador de 8.192 merges entrenado sobre 307.901 tokens sirve como punto de partida para analizar como un BPE pequeno segmenta mezclas de hindi romanizado e ingles, util para disenar tokenizadores mayores.
- Generacion de datos sinteticos de formato hinglish: el modelo reproduce la forma y el alfabeto del prompt, por lo que puede usarse para generar borradores de texto con la estructura superficial del hinglish que luego se revisan manualmente, no como fuente de contenido fiable.
- Docencia y demostraciones de arquitectura transformer: con 1,87 M de parametros y una configuracion de 4 capas y 4 cabezas, el modelo cabe en cualquier entorno y permite ilustrar atencion, embeddings y decodificacion con pesos reales entrenados.
- Pruebas de infraestructura de inferencia en PyTorch: sirve como modelo de juguete para validar pipelines de carga de state dict, configuracion y generacion con top-k y temperatura antes de pasar a modelos mayores.
- Analisis de curvas de aprendizaje y sobreajuste: la curva de perdida publicada (`loss_curve.png`) y el `log.csv` con cada paso permiten estudiar la relacion entre tamano de corpus, numero de parametros y capacidad de generalizacion en un regimen de datos muy limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de entrenamiento y ejemplos cualitativos de generacion:

| Metrica | Valor |
|---|---|
| Perdida final de entrenamiento | 1,9183 |
| Perdida final de validacion | 7,7384 |
| Tokens vistos en entrenamiento | 24.576.000 |
| Throughput | 95.888 tokens/s (Tesla T4) |
| Tiempo total de entrenamiento | 256,3 s |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,87 M de parametros en fp32 el peso ocupa aproximadamente 7,5 MB, mas el estado de la cache KV para 256 tokens.
- GPU recomendadas: cualquier GPU consumer, incluso integradas; el entrenamiento se realizo en una Tesla T4 de Colab gratuita.
- Cabe en GPU consumer: si, en cualquier RTX, GTX o incluso CPU.
- Opciones de despliegue: inferencia directa en PyTorch con `model.py` y `model.pt`; no se publican pesos en GGUF, por lo que llama.cpp, Ollama o vLLM requeririan una conversion previa no documentada.
- Latencia y throughput estimados: no disponible para inferencia; el unico dato es el throughput de entrenamiento de 95.888 tokens/s en T4.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia cualitativa de la categoria de modelos muy pequenos entrenados desde cero:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audora FromScratch | 1,87 M | 256 tokens | MIT | Hugging Face, PyTorch |
| Modelos de juguete tipo nanoGPT | variable (tipicamente 10-100 M) | variable | MIT | repositorios abiertos |
| Modelos BPE pequenos de investigacion | variable | variable | variable | Hugging Face |

Los datos concretos de rendimiento de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sobreajuste severo: perdida de entrenamiento 1,9183 frente a 7,7384 en validacion, con 307.901 tokens de corpus para 1,87 M de parametros; el modelo memoriza y no generaliza.
- Alucinacion practicamente garantizada fuera del corpus: el autor muestra ejemplos en los que el modelo conserva el formato del prompt pero inventa el contenido, incluidos calculos erroneos (por ejemplo, al preguntar por el 18% de 500).
- No es un modelo de chat ni un asistente: el propio autor indica que no es un modelo conversacional y que nada en su proyecto lo usa en produccion.
- Contexto muy limitado: 256 tokens, insuficiente para conversaciones multi-turno o documentos.
- Idiomas restringidos: hindi, ingles y hinglish; no hay cobertura documentada de otras lenguas.
- Licencia MIT: permite uso comercial, pero la calidad del modelo lo desaconseja para cualquier aplicacion en produccion.
- Sin pesos cuantizados ni formatos GGUF publicados: el despliegue requiere cargar el state dict de PyTorch con el codigo del repositorio.
- Repositorio de 0,0 GB segun los metadatos de Hugging Face: conviene verificar la integridad de los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Nishanthax/Audora-FromScratch
- Archivos incluidos en el repositorio: `model.pt`, `tokenizer.json`, `model.py`, `train.py`, `config.json`, `log.csv`, `loss_curve.png`
