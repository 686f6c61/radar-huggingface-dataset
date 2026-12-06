# yoitsmeyusuf/turkmorph-hourglass-360m

## Resumen

turkmorph-hourglass-360m es un modelo de lenguaje base de 369,5 millones de parámetros desarrollado por el autor independiente yoitsmeyusuf, diseñado específicamente para el turco y entrenado sobre tokens morfológicos generados por la herramienta turkmorph. Su particularidad es la arquitectura "hourglass" (reloj de arena): una pila de 4 bloques a nivel de token, un cuello de botella de 16 bloques a nivel de palabra y una vuelta a 4 bloques de token, de modo que la computación pesada se realiza una vez por palabra en lugar de una vez por token. El modelo es, ante todo, un checkpoint de investigación y el contrapunto arquitectónico de turkmorph-gpt-360m, que comparte con él datos, tokens, pasos de entrenamiento e hiperparámetros.

El problema que aborda es el coste computacional de modelar lenguajes aglutinantes como el turco, donde una sola palabra puede acumular varios morfemas. Al agrupar los tokens en palabras y operar a nivel de palabra, el modelo reduce el número de posiciones procesadas por la pila central (unas 0,51 posiciones por token) y, según el autor, entrena un 19 % más rápido que el modelo plano equivalente. Sin embargo, esa ganancia de velocidad viene acompañada de una pérdida de calidad: 2,9 % peor en bits por carácter (BPC) en test. El propio autor recomienda usar el modelo plano para cualquier aplicación práctica.

Se trata de un modelo preentrenado desde cero, sin ajuste por instrucciones ni alineación de seguridad, con una ventana de contexto de 2.048 tokens y licencia Apache 2.0. No utiliza la arquitectura estándar de `transformers`: el código vive en `model.py` (clase `Hourglass`) y la generación se ejecuta con `generate.py`. Es relevante ahora como referencia reproducible para quienes investigan modelos a nivel de palabra o jerárquicos, y como evidencia empírica de que ciertas ventajas observadas en ablaciones pequeñas no se mantienen al escalar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "hourglass" a nivel de token y de palabra (no estándar, clase `Hourglass`) |
| Parametros totales | 369.583.404 (369,5M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos exportados en bf16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería PyTorch |

Otros datos técnicos: dimensión del modelo 1.024, 16 cabezas de atención, embeddings atados (tied embeddings), tamaño del repositorio 0,7 GB.

## Arquitectura y entrenamiento

La arquitectura se organiza en tres tramos: 4 bloques de token, un pool por palabra, 16 bloques a nivel de palabra, un desplazamiento de una palabra y otros 4 bloques de token que predicen el siguiente token. La regla de agrupación de turkmorph decide qué tokens forman una palabra (raíz más sufijos, ediciones, apóstrofo y marcas de mayúsculas). Cada palabra se representa mediante la concatenación del estado de su último token y la media de los estados de sus tokens, y un embedding de posición intra-palabra (raíz = 0, primer sufijo = 1, etc.) permite a la pila previa ver el orden de los morfemas. El desplazamiento de una palabra garantiza que los tokens de la palabra *k* reciben el estado de la palabra *k−1*, evitando fugas de información.

El entrenamiento usó 1.000 millones de caracteres: 300 millones de la Wikipedia turca (CC BY-SA 4.0) y 700 millones de FineWeb-2 `tur_Latn` (ODC-By 1.0). Se realizó una sola pasada de 344 millones de tokens en 13.343 pasos, con batch de 16 × 2.048, optimizador AdamW (β 0,9/0,95, weight decay 0,1), learning rate 8e-4, warmup de 300 pasos y decaimiento coseno hasta el 10 %. El entrenamiento se ejecutó en bf16 sobre una única H100 y duró 43,9 minutos. No se documenta RLHF ni DPO; es un modelo base puro. La innovación destacable es el procesamiento jerárquico palabra-token con pooling last+mean y posiciones intra-palabra, que en una ablación de 33M de parámetros resultó un 0,4 % mejor que el modelo plano, aunque esa ventaja no se mantuvo a 370M.

## Capacidades

- Generación de texto en turco: continuación de texto libre sobre tokens morfológicos, con muestreo por semilla.
- Modelado morfológico: mantiene la morfología turca de forma comparable al modelo plano, según las muestras del autor.
- Razonamiento y matemáticas: no documentado; al ser un modelo base de 370M sin ajuste, no hay evidencia de capacidades específicas.
- Código: no documentado ni esperado en un modelo centrado en turco.
- Tool calling / function calling: no soportado (modelo base sin ajuste).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: únicamente turco.
- Capacidad especial: arquitectura jerárquica palabra-token con agrupación morfológica; no hay modo thinking ni visión ni audio.
- Generación con `--show-tokens` para inspeccionar la tokenización morfológica durante la inferencia.

## Casos de uso

- Investigación en modelos jerárquicos o a nivel de palabra: sirve como referencia reproducible para comparar arquitecturas que operan sobre unidades lingüísticas (palabras) en lugar de tokens, con el mismo corpus y presupuesto que el modelo plano.
- Estudio de tokenización morfológica en turco: permite analizar cómo la agrupación raíz-sufijos de turkmorph afecta a la perplejidad y a la coherencia, usando `--show-tokens` para trazar la segmentación.
- Reproducción de experimentos: al compartir datos, tokens, pasos e hiperparámetros con turkmorph-gpt-360m, facilita replicar la comparación de BPC y tiempos de entrenamiento en un solo H100.
- Evaluación de técnicas de pooling: el esquema last+mean y las posiciones intra-palabra pueden probarse o sustituirse en este checkpoint para medir su impacto a 370M.
- Generación de texto turco con morfología controlada: en entornos de investigación donde interese que las terminaciones y sufijos se mantengan, aunque el modelo derive de tema antes que el plano.
- Docencia y divulgación: ejemplo compacto (0,7 GB, 370M) de arquitectura no estándar que cabe en una GPU de consumo para demostrar flujos token-palabra-token.
- Base para posteriores ajustes: punto de partida para fine-tuning experimental sobre turco, siempre que se asuma su peor BPC frente al modelo plano.

## Benchmarks y rendimiento

El autor solo publica evaluación en bits por carácter (BPC) sobre datos reservados, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Modelo | Parámetros | Tiempo de entrenamiento | BPC validación | BPC test |
|---|---:|---:|---:|---:|
| flat GPT (turkmorph-gpt-360m) | 364M | 54,4 min | **1,1850** | **1,1577** |
| hourglass (este modelo) | 370M | 43,9 min | 1,2192 | 1,1910 |

Los pesos bf16 exportados reevalúan en validación con 1,2194. En la ablación de 33M de parámetros y 30M de caracteres, las posiciones intra-palabra y el pooling last+mean hicieron al hourglass un 0,4 % mejor que el plano; la ventaja no se mantuvo a 370M. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, unos 0,75 GB solo para pesos (369,5M × 2 bytes), más activaciones y estados intermedios; en la práctica, menos de 2 GB en bf16 y alrededor de 1 GB en fp16/int8 si se convierte.
- GPU recomendadas: el entrenamiento se hizo en una H100, pero la inferencia cabe holgadamente en cualquier GPU moderna.
- GPU de consumo: sí, cabe en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 e incluso en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: no es compatible con `transformers`, vLLM, TGI ni llama.cpp de forma nativa; requiere el paquete `turkmorph==0.2.*`, PyTorch, safetensors y huggingface_hub, ejecutando `generate.py`. Ollama no está soportado sin conversión previa a GGUF, que el autor no proporciona.
- Latencia y throughput: no documentados. La generación no tiene KV cache, por lo que cada paso recomputa todo el prefijo; una palabra solo entra en la pila de palabra cuando se conoce su último morfema, lo que penaliza la latencia en secuencias largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (BPC test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| turkmorph-hourglass-360m (este) | 370M | 2.048 | 1,1910 | Apache 2.0 | Hugging Face, código propio |
| turkmorph-gpt-360m | 364M | 2.048 | **1,1577** | Apache 2.0 | Hugging Face, código propio |
| Modelos base turcos de ~300-400M | No disponible | No disponible | No disponible | Variable | No disponible en la información |

La comparación directa solo es posible con turkmorph-gpt-360m, su gemelo plano: misma tokenización, mismos datos y mismos hiperparámetros, con 6M menos de parámetros, 10,5 minutos más de entrenamiento y mejor BPC. No se dispone de datos de otros modelos turcos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación: modelo base sin ajuste por instrucciones ni alineación de seguridad; no debe usarse como asistente.
- Alucinación: el autor advierte explícitamente que inventa hechos.
- Calidad inferior al modelo plano: 2,9 % peor en BPC de test y deriva del tema antes, lo que sugiere que comprimir una palabra en un solo estado pierde contexto.
- Un solo seed: la comparación con el modelo plano no se replicó con múltiples semillas, y el hourglass no recibió pasos extra por el tiempo ahorrado, por lo que la comparación de calidad no está igualada en cómputo.
- Generación de longitud fija: no se entrenó un token de fin de texto, así que no detiene la generación de forma natural.
- Sin KV cache: la inferencia recomputa el prefijo completo en cada paso, lo que limita su uso en producción interactiva.
- Idioma: solo turco; no hay capacidades multilingües.
- Ecosistema: no es una arquitectura `transformers`, por lo que no funciona con las herramientas estándar de despliegue sin trabajo adicional.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones de los datos de entrenamiento (Wikipedia CC BY-SA 4.0 y FineWeb-2 ODC-By 1.0) pueden imponer obligaciones de atribución sobre el corpus original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoitsmeyusuf/turkmorph-hourglass-360m
- Modelo plano de comparación: https://huggingface.co/yoitsmeyusuf/turkmorph-gpt-360m
- Repositorio de turkmorph: https://github.com/yoitsmeyusuf/turkmorph
- Dataset Wikipedia (turco): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
