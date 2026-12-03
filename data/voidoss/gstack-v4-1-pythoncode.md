# VoidOSS/GStack-v4.1-PythonCode

## Resumen

GStack v4.1 PythonCode es un modelo de lenguaje experimental desarrollado por VoidOSS, un autor independiente que publica arquitecturas propias bajo la etiqueta "from-scratch". Se trata de un modelo de 9.410.628 parámetros (9,41 M) entrenado desde cero sobre código fuente Python a nivel de carácter, es decir, sin tokenizador BPE ni vocabulario de subpalabras: el modelo consume y emite caracteres crudos. Su interés no reside en la capacidad de generar código útil, sino en la arquitectura híbrida que propone, denominada GStack, que combina capas de atención lineal con memoria asociativa y dos capas de atención cuadrática selectiva.

La propuesta técnica central es reducir el coste de la caché KV manteniendo la recuperación literal de tokens. Para ello, dos tercios de las capas usan horizontes de memoria lineal de complejidad O(n) con tamaños fijos potencia de dos (128, 256, 512, 1024 y 2048) y cuatro ranuras de memoria de trabajo autolimpiables, mientras que solo dos de las seis capas emplean atención cuadrática con QK-RMSNorm y RoPE. El autor reporta una reducción del 67 % en memoria de caché KV y una eficiencia de datos 1,54 veces superior a un transformer convencional de 10,70 M parámetros en su propio benchmark.

El modelo es relevante como pieza de investigación reproducible: fue entrenado en 5,02 minutos sobre una única RTX 4060 Ti de 8 GB, con coste de nube de 0,00 dólares, y publica el código de modelado (`modeling_gstack.py`) junto a los pesos. No obstante, sus capacidades generativas son muy limitadas y no debe confundirse con un modelo de código de uso profesional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida propietaria GStack v4.1: atención lineal con memoria neural de contexto, atención asociativa con ranuras de memoria de trabajo, y 2 capas de atención cuadrática (UltraFlashAttention) con QK-RMSNorm + RoPE |
| Parámetros totales | 9.410.628 (9,41 M) |
| Parámetros activos | No aplica (no es MoE); el FFN usa un núcleo SwiGLU BF16 más 4 "órbitas" de bajo rango seleccionadas dinámicamente por token |
| Longitud de contexto | No disponible como valor nominal; el autor demuestra escalado plano de 2K a 32K caracteres en 8 GB de VRAM |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente BF16/FP32; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible; entrenado exclusivamente sobre código Python (caracteres ASCII y Unicode presentes en el corpus) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería PyTorch; requiere cargar `modeling_gstack.py` del repositorio) |

## Arquitectura y entrenamiento

GStack v4.1 es un transformer híbrido de 6 capas con tres mecanismos de memoria diferenciados. El 67 % de las capas (4 de 6) implementa "Neural Context": cinco horizontes de memoria lineal de complejidad O(n) con tamaños fijos de 128, 256, 512, 1024 y 2048, lo que evita el crecimiento cuadrático de la atención estándar. Estas mismas capas incorporan "Associative Neural Attention", cuatro ranuras de memoria de trabajo de 24 × 48 estados clave-valor con evicción suave diferenciable, que actúan como memoria de trabajo autolimpiable. Las capas 3 y 6 son "UltraFlashAttention Sniper Layers", con atención cuadrática completa, QK-RMSNorm y RoPE, destinadas a la recuperación literal de tokens; al ser solo dos de seis, la caché KV se reduce a un tercio.

El bloque feed-forward no es estático: cada capa dispone de un núcleo SwiGLU dedicado en BF16 más cuatro "órbitas" especializadas de bajo rango (Galaxyweights) que la atención neural selecciona dinámicamente por token. La entrada es a nivel de carácter, con un mecanismo de "char-glue" causal multiescala de ventanas k=3 y k=7 para capturar dependencias locales sin tokenizador.

El entrenamiento se realizó sobre 2.584 archivos `.py` de entrenamiento (39,80 M caracteres) y 287 archivos de validación completamente no vistos (5,28 M caracteres), con separación estricta a nivel de archivo. La release publicada usó 24,5 M caracteres en 1.494 pasos con schedule WSD coseno, durante 5,02 minutos en una RTX 4060 Ti de 8 GB. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto a nivel de carácter especializada en sintaxis Python: produce continuaciones de código con indentación, palabras clave y estructura de bloques.
- Completado de funciones Python a partir de una firma y un docstring inicial.
- Razonamiento sobre estructura léxica de código (paréntesis, comillas, bloques `if`/`elif`/`with`), aunque con coherencia semántica muy limitada.
- Memoria de contexto largo con coste lineal: el autor reporta escalado plano de 2K a 32K caracteres en 8 GB de VRAM.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas más allá de los caracteres presentes en código Python.
- No dispone de modo thinking, visión ni audio.
- Capacidad de recuperación literal de tokens gracias a las dos capas de atención cuadrática.

## Casos de uso

- Investigación en arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible para estudiar el equilibrio entre atención lineal y cuadrática en modelos pequeños, con código de modelado incluido y entrenamiento de minutos en hardware de consumo.
- Estudio de eficiencia de datos: permite replicar la comparación reportada de 1,54× frente a un transformer FlashAttention + RoPE + SwiGLU de tamaño similar, útil para validar hipótesis sobre memoria asociativa frente a atención densa.
- Docencia de arquitecturas transformer: su tamaño de 9,41 M parámetros y su entrenamiento en 5 minutos lo hacen adecuado para demostraciones prácticas en cursos sobre atención, caché KV y modelado a nivel de carácter.
- Pruebas de modelado a nivel de carácter: útil para experimentos sobre tokenización alternativa en código, comparando BPC frente a tokenizadores BPE en corpus Python pequeños.
- Prototipado de autocompletado trivial: puede generar continuaciones sintácticamente plausibles de firmas de funciones en entornos de experimentación, siempre con revisión humana y sin uso en producción.
- Benchmark de escalado de contexto en VRAM limitada: el autor demuestra ejecución de 2K a 32K caracteres en 8 GB, lo que permite estudiar el comportamiento de la caché KV en GPUs de consumo.
- Reproducción de bajo coste: con coste de nube de 0,00 dólares, sirve para validar pipelines de entrenamiento desde cero en una sola GPU consumer.

## Benchmarks y rendimiento

El autor reporta resultados en su benchmark propio de QA de causalidad estricta (zero-leakage, `past_diff = 0.00e+00`), medido en bits por carácter (BPC) sobre 287 archivos `.py` no vistos:

| Modelo | Parámetros | Caché KV | Datos vistos | BPC en validación no vista |
|---|---|---|---|---|
| FlashRoPE-TF (baseline transformer, 2,0 m) | 10,70 M | 100 % (6/6) | 14,8 M caracteres | 1,2796 |
| GStack v4.1 (benchmark de 3 min) | 9,41 M | 33 % (2/6) | 14,4 M caracteres | 1,0802 (48b: 1,1107; 1,54× eficiencia de datos) |
| GStack v4.1 (release publicada, 5,0 min) | 9,41 M | 33 % (2/6) | 24,5 M caracteres (1.494 pasos) | 0,9602 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden exclusivamente del benchmark interno del autor y no son comparables con evaluaciones convencionales de modelos de código.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en BF16 (9,41 M parámetros ≈ 19 MB) más la caché KV, que el autor cifra en un tercio de la de un transformer equivalente; el conjunto cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entrenó y evaluó en una NVIDIA RTX 4060 Ti de 8 GB. GPUs de datacenter (A100, H100) no aportan ventaja para este tamaño.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma nativa, ya que requiere cargar `modeling_gstack.py` del repositorio mediante `from_pretrained` de Hugging Face. El despliegue está limitado a PyTorch con código personalizado.
- Latencia y throughput: no disponibles. El autor solo reporta tiempos de entrenamiento (5,02 minutos, 1.494 pasos) y demuestra escalado de contexto de 2K a 32K caracteres en 8 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GStack v4.1 PythonCode | 9,41 M | Hasta 32K caracteres demostrados | Híbrido lineal + atención selectiva, nivel de carácter | MIT | Hugging Face, código de modelado incluido |
| FlashRoPE-TF (baseline del autor) | 10,70 M | No disponible | Transformer denso FlashAttention + RoPE + SwiGLU | No disponible | Referencia interna del autor, no publicada como modelo |
| Modelos de código pequeños convencionales (p. ej. variantes de menos de 50 M con tokenizador BPE) | 10-50 M | 512-2.048 tokens | Transformer denso con tokenizador BPE | Variables | Amplia disponibilidad en Hugging Face |

La comparación directa solo es posible con el baseline del propio autor, ya que no existen modelos públicos de 9,41 M parámetros a nivel de carácter con arquitectura comparable. Frente a modelos de código pequeños convencionales, GStack v4.1 ofrece menor tamaño y coste de caché KV, pero carece de tokenizador, de ajuste por instrucciones y de evaluación en benchmarks estándar.

## Limitaciones y advertencias

- Calidad generativa muy baja: el ejemplo de completado incluido en la model card produce código sintácticamente inválido y semánticamente incoherente (`filepath = filepath.size() * size`), lo que evidencia que el modelo no es apto para uso real en generación de código.
- Riesgo elevado de alucinación y de continuaciones plausibles pero incorrectas; no debe usarse sin revisión humana en ningún contexto.
- Sesgos conocidos: no documentados, pero al entrenarse solo con código Python hereda los sesgos de estilo y las convenciones del corpus, sin cobertura de otros lenguajes.
- Limitaciones de idioma: no soporta lenguajes naturales ni otros lenguajes de programación de forma documentada.
- Restricciones de licencia: MIT permite uso comercial, pero la ausencia de garantías y la baja calidad desaconsejan cualquier despliegue en producción.
- Dependencia de código personalizado: requiere cargar `modeling_gstack.py` del repositorio, lo que impide usar ecosistemas estándar de inferencia (vLLM, llama.cpp, TGI) y complica el mantenimiento.
- Sin evaluación en benchmarks estándar: los únicos datos son del benchmark propio del autor, con una única semilla y un corpus reducido, por lo que la cifra de 1,54× de eficiencia de datos no es verificable de forma independiente.
- Contexto no especificado formalmente: el escalado a 32K caracteres se demuestra empíricamente, pero no se declara una longitud máxima de contexto ni se evalúa la degradación más allá de esa cifra.
- Modelo de investigación: no ha pasado por RLHF, DPO ni ajuste por instrucciones, por lo que no responde a prompts en el sentido convencional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoidOSS/GStack-v4.1-PythonCode
- Código de modelado: `modeling_gstack.py` incluido en el repositorio de Hugging Face
- Perfil del autor: https://huggingface.co/VoidOSS
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
