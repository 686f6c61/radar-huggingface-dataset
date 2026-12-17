# philipjohnbasile/Nonian-Crisp-1.0-0.45B

## Resumen

Nonian Crisp 1.0 (0.45B) es un modelo de lenguaje en inglés de 451 millones de parámetros desarrollado por Philip John Basile (Wisp Science Lab) y publicado en Hugging Face bajo licencia Apache 2.0. Su rasgo diferencial es arquitectónico: 27 de sus 36 capas sustituyen la atención estándar por una memoria recurrente de tamaño fijo (KDA+), y todas las capas combinan sus entradas mediante "depth attention", un mecanismo que pondera las salidas de todas las capas anteriores en lugar de acumularlas en un residuo único.

El modelo se entrenó desde cero en una única GPU de portátil, con ventanas de 1.024 tokens, sobre una mezcla de corpus educativos y matemáticos (FineWeb-Edu, FineMath, SmolLM-Corpus, MegaMath, OpenR1-Math, NuminaMath-CoT, StarCoderData y Python-Edu). El autor lo publica explícitamente como investigación sobre arquitectura, no como asistente: según su propia evaluación, la versión instruct supera 3 de 32 tareas frente a las 10 de Qwen2.5-0.5B-Instruct.

Su interés actual reside en la comparación empírica de diseños híbridos recurrente-atención y en la memoria de estado fijo (6,75 MiB en precisión completa, independiente de la longitud), con una caché de atención que crece a 2.304 números por token frente a 57.344 en Qwen3-0.6B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 36 capas, 27 con memoria recurrente (KDA+) y 9 con atención (cada cuarta capa); depth attention entre capas; convolución causal de 4 tokens; MLP con compuerta y clamp al estilo gpt-oss |
| Parametros totales | 451.277.440 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de 1.024 tokens; longitud máxima soportada no disponible |
| Tipos de cuantizacion | 8 bits (carpeta `mlx`); precisión completa en PyTorch (carpetas raíz e `instruct`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch y MLX); requiere `custom_code` / `trust_remote_code` |

## Arquitectura y entrenamiento

Cada capa construye su entrada con depth attention: una mezcla ponderada del embedding y de lo que añadieron todas las capas anteriores, con softmax de 4 cabezas y una query aprendida por capa (2.048 parámetros por capa). A continuación aplica una convolución causal de 4 tokens y, o bien memoria recurrente, o bien atención. La memoria recurrente KDA+ mantiene 16 cabezas con una matriz S de 64 × 64 que se atenúa (α), se borra parcialmente (β) y se actualiza con la clave k y el valor v, con tres compuertas aprendidas independientes; la lectura se hace con la query q. Las capas de atención (una de cada cuatro) tienen 8 cabezas de query que comparten una única cabeza de clave/valor de 128 números. Cada capa emite solo el incremento que añade, y las actualizaciones se escalan por 1/3. El MLP es de 2.000 unidades, con padding a 2.016 (PyTorch) o 2.048 (MLX). La memoria y la atención se reinician en `<|endoftext|>`.

El entrenamiento parte de cero y usa una mezcla de datasets: FineWeb-Edu, FineMath, SmolLM-Corpus, MegaMath, OpenR1-Math-220k, NuminaMath-CoT, StarCoderData y Python-Edu-Cleaned. No se indica el número total de tokens de entrenamiento. El autor documenta una comparación de 14 diseños de unos 100M de parámetros entrenados con los mismos 10M de tokens: el transformer plano obtiene perplejidad 74,3, el híbrido recurrente 73,2, el híbrido con value residual 69,7, el híbrido con 18 capas 63,0, el híbrido con depth attention 54,5, y el híbrido con ambas técnicas 51,7 (12 capas) y 50,0 (18 capas). El autor advierte que con una sola ejecución por diseño las dos mejores variantes son indistinguibles y que no probó depth attention sobre el transformer plano. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés.
- Memoria recurrente de estado fijo: 6,75 MiB en precisión completa con independencia de la longitud de la secuencia.
- Caché de atención reducida: 2.304 números por token frente a 57.344 en Qwen3-0.6B.
- Capacidad de recuperación exacta de tokens previos gracias a las 9 capas con atención.
- Aislamiento entre documentos empaquetados mediante reinicio de estado en `<|endoftext|>`.
- Versión instruct ajustada con instrucciones cortas y versión MLX de 8 bits con script de chat y servidor local para Apple silicon.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento: no disponible.

## Casos de uso

- Investigación sobre arquitecturas híbridas recurrente-atención: el modelo sirve como referencia reproducible para medir perplejidad, coste de memoria y velocidad frente a transformers de tamaño similar; los CSV de `results` incluyen la curva de entrenamiento y la comparación de diseños.
- Experimentos de memoria de estado fijo en dispositivos con restricciones: el estado recurrente constante permite probar inferencia en entornos donde una caché KV creciente no cabe, aunque el autor no ha demostrado aún ventajas prácticas.
- Prototipado de inferencia local en Apple silicon: la carpeta `mlx` incluye pesos de 8 bits (0,5 GB), un script de chat y un servidor local, adecuados para pruebas en portátiles con chip Apple.
- Estudio de mecanismos de agregación entre capas: la depth attention es implementable con 2.048 parámetros por capa, lo que facilita aislar su efecto en ablaciones controladas.
- Evaluación de técnicas de entrenamiento desde cero en hardware modesto: el autor documenta el entrenamiento completo en una GPU de portátil, útil como caso de estudio de viabilidad.
- Base para fine-tuning exploratorio en tareas cortas en inglés: al ser de código abierto bajo Apache 2.0 y con 451M de parámetros, permite ajustes rápidos en una sola GPU, siempre que el objetivo sea investigación y no producción.
- No se recomienda para atención al cliente, generación de código en producción ni tareas que requieran fiabilidad factual: el propio autor señala que inventa datos, falla en aritmética y a veces se repite.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 32 tareas: la versión instruct supera 3 y Qwen2.5-0.5B-Instruct supera 10. También informa de que el modelo falló las seis pruebas de contexto largo que aplicó, igual que los dos modelos Qwen comparados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Evaluación | Nonian Crisp 1.0 instruct | Qwen2.5-0.5B-Instruct |
|---|---|---|
| Tareas superadas (32 pruebas propias) | 3 | 10 |
| Pruebas de contexto largo | 0 de 6 | 0 de 6 |

| Diseño (100M parámetros, 10M tokens) | Perplejidad |
|---|---|
| Transformer plano | 74,3 |
| Híbrido recurrente | 73,2 |
| Híbrido con value residual | 69,7 |
| Híbrido con 18 capas | 63,0 |
| Híbrido con depth attention | 54,5 |
| Híbrido con depth attention y value residual, 12 capas | 51,7 |
| Híbrido con depth attention y value residual, 18 capas | 50,0 |

## Requisitos de hardware

- VRAM estimada: unos 1,8 GB en precisión completa para los pesos; aproximadamente 0,5 GB en la versión MLX de 8 bits.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una GPU de portátil y la inferencia de 451M de parámetros cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM en precisión completa; no hay mediciones publicadas.
- Opciones de despliegue: PyTorch con `transformers` y `custom_code` (`trust_remote_code=True`); MLX para Apple silicon con script de chat y servidor local. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor indica que el diseño híbrido de 18 capas entrenó aproximadamente la mitad de rápido que el transformer plano.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nonian Crisp 1.0 (0.45B) | 451M | Entrenado a 1.024 tokens | 3 de 32 tareas propias; perplejidad de diseño 50,0–54,5 a 100M | Apache 2.0 | Hugging Face, PyTorch y MLX |
| Qwen2.5-0.5B-Instruct | ~0,5B | No disponible en la información | 10 de 32 tareas propias; 0 de 6 en contexto largo | No disponible en la información | Hugging Face |
| Qwen3-0.6B | ~0,6B | No disponible en la información | No disponible; se cita su caché de 57.344 números por token | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El autor lo publica como modelo de investigación arquitectónica, no como asistente.
- Alucinación: inventa hechos y falla en aritmética según la model card.
- Repetición: puede repetirse en la generación.
- Contexto: entrenado con ventanas de 1.024 tokens y falla las seis pruebas de contexto largo del autor.
- Idioma: solo inglés.
- Sesgos: no se documentan sesgos específicos; el entrenamiento sobre corpus web y matemáticos puede heredar los de esos datasets.
- Rendimiento instruct bajo: 3 de 32 tareas, frente a 10 de Qwen2.5-0.5B-Instruct.
- Licencia Apache 2.0 permite uso comercial, pero la fiabilidad del modelo no lo hace apto para producción sin validación exhaustiva.
- Requiere `trust_remote_code` por el código personalizado de la arquitectura.
- La eficiencia de la memoria recurrente no está demostrada empíricamente por el autor.
- No se dispone de datos sobre tool calling, agentes ni capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B
- Carpeta del modelo base: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B/tree/main
- Carpeta instruct: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B/tree/main/instruct
- Carpeta MLX: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B/tree/main/mlx
- Resultados y comparación de diseños: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B/blob/main/results/design_comparison.csv
- Referencias arXiv citadas en los metadatos: 2611.34051, 2611.27109, 2510.26692, 2412.06464, 2603.15031, 2607.27230, 2610.13630, 2410.17897, 2512.17351, 1911.02150, 2505.01618 (títulos no disponibles)
- Datasets: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/IFM/MegaMath, https://huggingface.co/datasets/open-r1/OpenR1-Math-220k, https://huggingface.co/datasets/project-numina/NuminaMath-CoT, https://huggingface.co/datasets/bigcode/starcoderdata, https://huggingface.co/datasets/Avelina/python-edu-cleaned
