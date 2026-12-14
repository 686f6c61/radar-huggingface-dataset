# qrv0/mnsm-transformer-70m-enwik8

## Resumen

El modelo `qrv0/mnsm-transformer-70m-enwik8` es un Transformer de 71,8 millones de parámetros a nivel de byte (vocabulario de 256 tokens) entrenado sobre el corpus enwik8 (unos 100 MB del volcado de Wikipedia en inglés). Lo desarrolla el usuario qrv0 como **línea base de comparación estructural** frente a otra arquitectura del mismo autor, Memory-NLS (`qrv0/mnsm-memnls-70m-enwik8`), con idéntica forma arquitectónica (d_model 768, 10 capas, 12 cabezas).

No es un modelo pensado para competir en benchmarks ni para uso en producción: su propósito declarado es demostrar empíricamente que una arquitectura Transformer estándar, sin mecanismos explícitos anti-colapso, puede sufrir una degradación catastrófica de la perplejidad durante el entrenamiento sostenido. En la model card se documenta que alcanzó una perplejidad de validación mínima de 2,54 en el paso 22.500 y que colapsó entre los pasos 28.000 y 34.000 hasta una perplejidad de 27,17, terminando en 4,87.

Es relevante ahora como artefacto de investigación reproducible: el checkpoint, la configuración y el código de modelado están publicados, y los datos de entrenamiento (50.000 pasos, 3,2 horas en una RTX 4060 Laptop) permiten replicar el experimento y contrastarlo con la variante Memory-NLS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pre-norm estándar con self-attention causal multi-cabeza y bloques MLP (sin RoPE, RMSNorm ni SwiGLU) |
| Parametros totales | 71.863.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (max_seq_len) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | inglés (enwik8 es texto de Wikipedia en inglés) |
| Licencia | TriadLang Proprietary Source-Available License (no es open source; código público como prueba de autoría) |
| Formato de pesos | safetensors (model.safetensors) con config.json y modeling.py; repositorio de 0,3 GB |

Detalles arquitectónicos adicionales: `d_model` 768, `n_layers` 10, `n_heads` 12, `ffn_mult` 4, `vocab_size` 256 (byte-level).

## Arquitectura y entrenamiento

Transformer pre-norm convencional: atención causal multi-cabeza más bloques feedforward con factor de expansión 4. El autor indica explícitamente que no se emplearon innovaciones modernas (RoPE, RMSNorm, SwiGLU, atención lineal ni decodificación especulativa) para mantener la arquitectura paralela a la del modelo Memory-NLS con el que se compara. El tokenizador es byte-level puro, con un vocabulario de 256 entradas, lo que elimina el sesgo de un tokenizador BPE y facilita la comparación estructural.

El entrenamiento se realizó sobre enwik8 con 50.000 pasos, longitud de secuencia 1.024, batch size 8, optimizador AdamW (β = 0,9 / 0,95, weight decay 0,01), schedule coseno de 3e-4 a 3e-5 con 500 pasos de warmup, precisión mixta en bfloat16 y semilla aleatoria 42. Todo el run consumió 3,2 horas en una NVIDIA RTX 4060 Laptop GPU. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo de modelado de lenguaje puro. El fenómeno central documentado es el colapso de la perplejidad de validación entre los pasos 28.000 y 34.000 (de 3,10 a 27,17, una degradación de 8,8× en 5.000 pasos), con recuperación parcial posterior pero sin volver al mínimo previo.

## Capacidades

- Generación de texto a nivel de byte en inglés, condicionada por un prefijo (prompt) codificado en UTF-8.
- Modelado de lenguaje autorregresivo con ventana de contexto de 1.024 bytes.
- Generación con muestreo configurable: temperatura y top-k (el ejemplo de la model card usa temperature 0,8 y top_k 40).
- No dispone de modo de razonamiento, etiquetas think, visión, audio ni capacidades multimodales.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés, y de hecho limitada al dominio de Wikipedia en inglés presente en enwik8.

## Casos de uso

- Reproducción de experimentos de dinámica de entrenamiento: el checkpoint y la configuración permiten replicar el run de 50.000 pasos y verificar el colapso de perplejidad documentado entre los pasos 28.000 y 34.000, útil para investigar estabilidad de arquitecturas Transformer.
- Línea base de comparación arquitectónica: sirve como referencia cuantitativa (perplejidad final 4,87, mínimo 2,54) frente a Memory-NLS (perplejidad final 4,27) en estudios de diferenciación estructural con forma arquitectónica idéntica.
- Estudio de tokenización byte-level: al operar sobre bytes UTF-8 sin tokenizador BPE, es adecuado para analizar cómo afecta la representación a nivel de byte a la perplejidad y a la generación en corpus de texto natural.
- Docencia y formación en modelado de lenguaje: su tamaño (71,8 M de parámetros, 0,3 GB de pesos) y su código de modelado autocontenido (`modeling.py`) lo hacen manejable para ilustrar el ciclo completo de entrenamiento e inferencia de un Transformer.
- Análisis de fallos de entrenamiento: el registro de colapso y recuperación parcial permite estudiar empíricamente el efecto de parches de ingeniería (skip connections, layer norm, gradient clipping, scheduling) sobre la pérdida de capacidad representacional.
- Pruebas de infraestructura de inferencia: como checkpoint pequeño en safetensors con código PyTorch propio, es útil para validar pipelines de carga de pesos, generación y evaluación de perplejidad en entornos de investigación.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados en la información disponible son métricas de perplejidad y pérdida del propio entrenamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Perplejidad de validación final | 4,87 |
| Perplejidad de validación mínima | 2,54 (paso 22.500, 45 % del entrenamiento, antes del colapso) |
| Pérdida de entrenamiento final | 1,5121 |
| Pérdida de validación final | 1,5825 |
| Colapso catastrófico | Pasos 28.000–34.000, pico de perplejidad de validación 27,17 |
| Perplejidad de validación de Memory-NLS (referencia del autor) | 4,27 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3 GB en fp32 para los pesos (71,8 M de parámetros), más el estado de atención para secuencias de hasta 1.024 tokens; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó el modelo en una NVIDIA RTX 4060 Laptop GPU, por lo que una RTX 3060, RTX 4060, RTX 4090 o superiores son más que suficientes. También es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer modernas, e incluso en equipos integrados con varios GB de memoria compartida.
- Opciones de despliegue: el modelo se carga con PyTorch y safetensors mediante el `modeling.py` incluido en el repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser una arquitectura personalizada con código propio no es esperable que funcione sin adaptación en esos motores.
- Latencia y throughput estimados: no disponible en la información proporcionada; el entrenamiento completo de 50.000 pasos con batch 8 y secuencia 1.024 tardó 3,2 horas en una RTX 4060 Laptop, lo que da una referencia indirecta del coste computacional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad val. (enwik8) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qrv0/mnsm-transformer-70m-enwik8 | 71,8 M | 1.024 | 4,87 (mín. 2,54) | TriadLang Proprietary Source-Available | Hugging Face |
| qrv0/mnsm-memnls-70m-enwik8 | ~70 M (misma forma) | 1.024 | 4,27 | no disponible | Hugging Face |
| Transformer byte-level de referencia (p. ej. variantes de enwik8 de 70 M) | ~70 M | variable | no disponible | variable | no disponible |

La única comparación directa documentada es con Memory-NLS del mismo autor, entrenado con infraestructura idéntica y forma arquitectónica equivalente; el Transformer obtiene peor perplejidad final (4,87 frente a 4,27) y muestra colapso durante el entrenamiento. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo sufrió un colapso catastrófico de perplejidad durante el entrenamiento (pico de 27,17) y no recuperó su mínimo previo; su calidad final es inferior a la de su mejor checkpoint intermedio.
- Es un modelo de investigación para comparación estructural, no un modelo de propósito general: no ha pasado por ajuste por instrucciones ni por RLHF/DPO.
- Tokenización byte-level: genera secuencias de bytes UTF-8, por lo que puede producir texto mal formado o caracteres inválidos; el ejemplo de la model card decodifica con `errors="replace"`.
- Ventana de contexto muy corta (1.024 bytes, equivalente a unos pocos cientos de caracteres en inglés), insuficiente para tareas que requieran contexto largo.
- Entrenado únicamente con enwik8 (Wikipedia en inglés): el dominio y el idioma están fuertemente restringidos; el rendimiento fuera de ese dominio no está evaluado.
- Riesgo de alucinación y de texto incoherente elevado dado el tamaño, la tokenización byte-level y la perplejidad final de 4,87.
- Licencia propietaria source-available de TriadLang: no es open source, por lo que el uso comercial y la redistribución están sujetos a restricciones; el código se publica como prueba de autoría.
- No se documentan sesgos específicos, pero al derivar de Wikipedia en inglés hereda los sesgos de esa fuente.
- No hay soporte documentado de tool calling, agentes ni modos de razonamiento; no debe emplearse en pipelines de producción que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qrv0/mnsm-transformer-70m-enwik8
- Modelo de comparación Memory-NLS: https://huggingface.co/qrv0/mnsm-memnls-70m-enwik8
- Repositorio del proyecto MNLS: https://github.com/triadlang/machine-learning/tree/main/mnls
- Dataset enwik8: https://huggingface.co/datasets/enwik8
