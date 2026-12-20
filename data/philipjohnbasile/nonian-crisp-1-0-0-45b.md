# philipjohnbasile/Nonian-Crisp-1.0-0.45B

## Resumen

Nonian Crisp 1.0 (0.45B) es un modelo de lenguaje de 451 millones de parámetros entrenado desde cero por Philip John Basile (Wisp Science Lab), publicado en Hugging Face bajo licencia Apache 2.0. Su propuesta es trasladar a escala reducida dos ideas arquitectónicas asociadas a modelos de gran tamaño como Kimi K3: atención sobre la profundidad (cada capa consulta lo que aportaron las anteriores) y una memoria recurrente de tamaño constante en tres de cada cuatro capas (KDA+), de modo que el coste no crece con la longitud del texto.

El modelo es un transformer híbrido con atención lineal y componentes recurrentes, con 65.536 tokens de vocabulario propio (inglés y código), entrenado con 1.78 mil millones de tokens en un portátil con GPU de 16 GB. Es un proyecto de investigación explícitamente orientado a validar el diseño, no un asistente listo para producción: el autor indica que la versión instruct supera 3 de 32 tareas de prueba, frente a 10 de Qwen2.5-0.5B-Instruct.

Su relevancia actual es metodológica: publica pesos, código de entrenamiento reutilizable a cualquier escala, resultados comparativos de 14 diseños y curvas de entrenamiento, lo que permite reproducir y escalar el experimento con más recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal y capas recurrentes (KDA+) y atención sobre la profundidad |
| Parametros totales | 451.277.440 (0,45B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento; no se especifica contexto máximo soportado en inferencia |
| Tipos de cuantizacion | 8-bit (versión MLX para Apple silicon); pesos full precision en PyTorch |
| Idiomas soportados | Inglés (y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch full precision, 1,8 GB); carpeta `mlx` en 8-bit (0,5 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer híbrido con dos innovaciones principales. La primera es la atención sobre la profundidad: en lugar de acumular todas las contribuciones de capas anteriores en un único estado residual, cada capa revisa lo que añadieron las capas previas y selecciona lo que necesita. La segunda es KDA+, una memoria recurrente de tamaño fijo aplicada en tres de cada cuatro capas, de forma que el coste de atención no crece con la longitud de la secuencia. El vocabulario se entrenó específicamente para el proyecto, con 65.536 tokens de inglés y código.

El entrenamiento se hizo desde cero con 1.78 mil millones de tokens (aproximadamente 4 tokens por parámetro), combinando fineweb-edu, finemath, smollm-corpus, MegaMath, OpenR1-Math-220k, NuminaMath-CoT, starcoderdata y python-edu-cleaned. Antes de entrenar el modelo final, el autor comparó 14 diseños de unos 100 millones de parámetros con el mismo corpus. La versión instruct se obtuvo mediante ajuste fino sobre instrucciones cortas. El autor advierte que la perplexidad seguía bajando al final del entrenamiento y que la guía habitual (20 tokens por parámetro, unos 9.000 millones de tokens) no se alcanzó.

## Capacidades

- Generación de texto en inglés y generación de código, con vocabulario propio entrenado para ambos dominios.
- Razonamiento matemático básico, con datos de entrenamiento de tipo CoT (NuminaMath-CoT, OpenR1-Math-220k, MegaMath), aunque el propio autor reconoce errores aritméticos.
- Memoria de longitud constante en tres de cada cuatro capas, pensada para secuencias largas, si bien solo se entrenó con 1.024 tokens.
- Atención sobre la profundidad, que permite a cada capa seleccionar información de capas anteriores.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible para comparar atención lineal y recurrentes frente a transformers estándar, con código de entrenamiento abierto y resultados de 14 diseños publicados.
- Reproducción y escalado en hardware modesto: `train.py` permite entrenar el diseño a cualquier tamaño (100M, 0,45B, 2,6B) en una GPU de 16 GB, lo que lo hace adecuado para laboratorios con presupuesto reducido.
- Experimentos de contexto largo: aunque solo se entrenó con 1.024 tokens, la memoria de tamaño constante permite estudiar el comportamiento en documentos largos sin coste creciente de atención.
- Prototipado de inferencia en Apple silicon: la carpeta `mlx` incluye un modelo 8-bit de 0,5 GB con script de chat y servidor local, útil para demos en portátiles Mac.
- Docencia y formación: un modelo pequeño, con código legible y curva de entrenamiento publicada, es adecuado para explicar cómo se construye un LM desde cero.
- Generación de código exploratoria en entornos de bajo recurso, con la advertencia de que no es un asistente fiable y requiere validación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta una evaluación propia: la versión instruct supera 3 de 32 tareas de prueba, frente a 10 de Qwen2.5-0.5B-Instruct. También publica en la carpeta `results` las puntuaciones, la curva de entrenamiento y la comparación de diseños en CSV.

Datos de entrenamiento reportados por el autor en una RTX 4090 Laptop GPU de 16 GB:

| Configuracion | Tokens por segundo | Memoria pico |
|---|---:|---:|
| Diseño 100M, `--micro 8` | 4.700 | 7,9 GiB |
| Diseño 0,45B, `--micro 8` | 1.500 | 13,6 GiB |
| Diseño 0,45B, `--micro 4` | 1.200 | 9,9 GiB |

El autor indica que entrenó el modelo publicado con su propio código más rápido, a unos 8.700 tokens por segundo en la misma GPU, y que en las pruebas de 100M el diseño entrena unas cuatro veces más lento que un transformer estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos full precision ocupan 1,8 GB; la versión 8-bit MLX ocupa 0,5 GB. Con overhead de activaciones, la inferencia en 8-bit cabe holgadamente en 2-4 GB de memoria unificada o VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve para inferencia; el entrenamiento del modelo de 0,45B se hizo en una RTX 4090 Laptop de 16 GB (13,6 GiB de pico con `--micro 8`).
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más para inferencia; para entrenamiento se recomienda 16 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (PyTorch); MLX en Apple silicon con script de chat y servidor local incluidos. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de inferencia; solo tasas de entrenamiento (1.500-8.700 tokens/s según código y configuración).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Nonian Crisp 1.0 0.45B | 451M | 1.024 (entrenamiento) | Apache 2.0 | Híbrido con atención lineal y KDA+; 1,78B tokens; 3/32 tareas propias |
| Qwen2.5-0.5B-Instruct | ~500M | 32.768 | Apache 2.0 | Referencia del autor; 10/32 tareas propias; entrenado con ~18T tokens |
| SmolLM2-360M | 362M | 8.192 | Apache 2.0 | Transformer estándar, ampliamente desplegable en llama.cpp y transformers |

La comparación con Qwen2.5-0.5B-Instruct es la única que aporta el autor, y es desfavorable en calidad: 3 frente a 10 tareas superadas. La ventaja de Nonian Crisp es arquitectónica y de transparencia (código y resultados abiertos), no de rendimiento.

## Limitaciones y advertencias

- Calidad muy limitada: el autor declara que "no es un asistente útil todavía"; inventa hechos, falla en aritmética y a veces se repite.
- Entrenamiento insuficiente: 1,78B tokens, unos 4 tokens por parámetro, frente a la guía habitual de 20; la perplexidad seguía bajando al terminar.
- Contexto corto: solo se entrenó con 1.024 tokens, por lo que el uso en documentos largos no está validado pese al diseño de memoria constante.
- Solo inglés y código; sin soporte multilingüe documentado.
- Sin tool calling, agentes ni capacidades multimodales documentadas.
- Rendimiento de entrenamiento: el código de referencia es unas cuatro veces más lento que un transformer estándar en pruebas de 100M.
- Requiere `trust_remote_code=True` en transformers, con el riesgo de seguridad que implica ejecutar código del repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el estado del modelo desaconseja su uso en producción sin validación exhaustiva.
- Evidencia mixta sobre la atención sobre la profundidad: el autor cita estudios con resultados positivos y negativos según escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B
- Carpeta de resultados: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B/tree/main/results
- Script de entrenamiento: https://huggingface.co/philipjohnbasile/Nonian-Crisp-1.0-0.45B/blob/main/train.py
- Kimi K3 (referencia del autor): https://huggingface.co/moonshotai/Kimi-K3
- FlashKDA: https://github.com/MoonshotAI/FlashKDA
- Paper Qwen2.5: https://arxiv.org/abs/2412.15115
