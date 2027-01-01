# pranavupadhyaya52/gemma-3.2-1b-nanoquant

## Resumen

Gemma-3.2-1b-nanoquant es un checkpoint experimental de google/gemma-3-1b-it (1.000 millones de parámetros aproximados según el modelo base, 324.059.736 pesos almacenados en el Hub) comprimido a 1 bit mediante el pipeline NanoQuant, desarrollado por el usuario pranavupadhyaya52. Cada capa lineal se factoriza en dos matrices binarias de signos con vectores de escala por elemento, de modo que cada peso queda reducido a un único bit de signo.

El modelo resuelve un problema de eficiencia: pasa de unos 2,5 GB en bf16 a un checkpoint de 690 MB, con embeddings y layernorms en bf16 y 182 capas lineales cuantizadas. Es ejecutable en CPU con AVX2; el autor lo validó en un Intel i7-4770 de 2013 de cuatro núcleos a aproximadamente 3 tokens por segundo en decodificación.

Su relevancia actual es de investigación: es un artefacto de referencia para cuantización de muy bajo bit y experimentos de inferencia en CPU o dispositivos de borde. El propio autor lo califica como smoke-grade, con solo una época de ajuste, por lo que no está pensado para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 3 (base google/gemma-3-1b-it) con capas lineales sustituidas por NanoQuantLinear binarias factorizadas de bajo rango |
| Parámetros totales | 324.059.736 según metadatos del Hub (pesos completos); el modelo base declara 1B |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens en la configuración de carga del ejemplo del autor |
| Tipos de cuantización | 1 bit (matrices de signo empaquetadas 32 por int32) más escalas pre, mid y post; embeddings y layernorms en bf16 |
| Idiomas soportados | No disponible (heredados del modelo base Gemma 3, no declarados en la ficha del Hub) |
| Licencia | other (se aplican las restricciones del modelo base Gemma, que es gated) |
| Formato de pesos | safetensors empaquetado (no es un state dict estándar de transformers); hace falta el cargador de NanoQuant |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it y factoriza cada una de las 182 capas lineales en dos matrices de signos, U (out × rank) y V (rank × in), con la magnitud concentrada en tres vectores de escala: scale_pre de dimensión in, scale_mid de dimensión rank y scale_post de dimensión out. El rango usado es 1024. Las operaciones de atención y la acumulación de las GEMM se realizan en fp32, con semántica de clamping replicada de los kernels CUDA.

El proceso de cuantización usó calibración RazorCal (Nickyang/RazorCal) con 2.048 muestras de chat de 7 dominios renderizadas con la plantilla de chat de Gemma, precondicionamiento acumulativo en línea con secuencia de 2.048 tokens, factorización por ADMM (tipo nanoquant) con 400 iteraciones externas y 5 internas y rank 1024. El ajuste posterior de bloques y la destilación del modelo (KD por forward KL con logits del profesor en fp) se hicieron con una sola época cada uno, lo que lo convierte en un checkpoint de prueba de concepto.

Los kernels AVX2 están verificados bit a bit contra los kernels CUDA de referencia: la batería incluye diferenciales bit a bit escalar frente a SIMD, invarianza entre hilos, paridad con el golden CUDA, unos 1.500 casos de fuzzing y pruebas de integración extremo a extremo. Se requiere Python con PyTorch ≥ 2.6, transformers, accelerate, huggingface_hub, safetensors y la extensión AVX2 binary_kernels compilada con gcc usando -mavx2 -mfma -mf16c -mbmi2.

## Capacidades

- Generación de texto conversacional sobre la base instruct de Gemma 3 1B, con plantilla de chat.
- Razonamiento y conocimiento general limitados por el modelo base de 1B y degradados por la cuantización a 1 bit y el ajuste de una sola época.
- Ejecución completa en CPU con AVX2, sin GPU, incluido el núcleo de atención en fp32.
- Carga mediante cargador específico que descomprime al vuelo los tensores empaquetados en módulos NanoQuantLinear con caché de desempaquetado.
- Soporte de generación con sampling (temperature 0.8, top_p 0.9, repetition_penalty 1.1 recomendados para mitigar la degeneración).
- No se ha documentado soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en cuantización ultra-baja: sirve como artefacto reproducible para estudiar el impacto de pesos de 1 bit en el rendimiento lingüístico y para validar nuevas técnicas de factorización binaria frente a los resultados del autor.
- Inferencia en CPU de bajo coste: el modelo se ejecuta en un i7-4770 de cuatro núcleos a unos 3 tokens por segundo, lo que lo hace viable para prototipos de chatbot en equipos de sobremesa sin GPU.
- Evaluación en dispositivos de borde: el checkpoint de 690 MB puede alojarse en entornos con pocos recursos, útiles para experimentos de despliegue sin acelerador.
- Desarrollo y prueba de kernels SIMD: la disciplina de verificación bit a bit del kernel AVX2 lo convierte en banco de pruebas para trabajo de optimización de operaciones binarias en CPU.
- Docencia y demostraciones: un modelo conversacional de 1 bit ejecutable en CPU es un ejemplo práctico para explicar cuantización, rango bajo y formatos empaquetados.
- Validación de pipelines de destilación: el repositorio soporta checkpointing incremental y permite repetir el pipeline con los tiempos de ajuste completos de 8 épocas que el autor recomienda para calidad de investigación.
- Experimentos de prompt y plantilla de chat: permite comparar muestreo frente a greedy decoding, ya que el modo greedy produce bucles de repetición característicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es el del autor: aproximadamente 3 tokens por segundo en decodificación sobre un Intel i7-4770 de cuatro núcleos con AVX2, con el núcleo de atención en fp32.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo está pensado para ejecutarse en CPU. El checkpoint ocupa 690 MB, sustancialmente menos que los aproximadamente 2,5 GB del modelo base en bf16.
- GPU recomendadas: no se documenta ninguna; el pipeline está validado en CPU con AVX2.
- CPU recomendada: microprocesador x86 con AVX2, FMA, F16C y BMI2 (validado en Intel i7-4770 de 2013).
- Cabe en hardware de consumo: sí, en CPU doméstica; no requiere GPU.
- Opciones de despliegue: cargador de NanoQuant con la extensión binary_kernels compilada localmente; no se ha confirmado compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 3 tokens por segundo en decodificación en el i7-4770 citado; el resto de métricas, no disponible.
- Demostración turnkey: existe un Space de chat en CPU construido sobre este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranavupadhyaya52/gemma-3.2-1b-nanoquant | 324,1 M empaquetados (base 1B) | 2.048 tokens en la carga de ejemplo | 1 bit con escalas | other (restringida por Gemma) | Hugging Face, cargador propio |
| google/gemma-3-1b-it | 1B | 32.000 tokens según el modelo original (no confirmado en esta ficha) | bf16 | Gemma (gated) | Hugging Face, transformers estándar |
| Modelos similares de 1B cuantizados a 4-8 bits: no disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un checkpoint smoke-grade: el ajuste posterior y la destilación usan una sola época frente a las 8 recomendadas, por lo que la fluidez es notablemente degradada respecto al modelo base.
- Degeneración característica de 1 bit: con decodificación greedy aparecen bucles de repetición; se recomienda muestreo con temperature 0.8, top_p 0.9 y repetition_penalty 1.1.
- No apto para despliegue en producción como asistente al nivel de ajuste actual.
- Formato no estándar: model.safetensors contiene pesos empaquetados con claves *_packed y metadatos *_shape; no funciona con transformers sin el cargador de NanoQuant y la extensión AVX2 compilada.
- Requiere compilación local de binary_kernels con gcc y flags específicas de AVX2; no hay ruedas precompiladas documentadas.
- Licencia other: se aplican la licencia y las restricciones de uso de Gemma del modelo base, que es gated; el tokenizador se redistribuye en el repositorio por conveniencia, aunque en el ejemplo de uso se pide acceso a la versión de Hugging Face de google/gemma-3-1b-it.
- El solapamiento entre el corpus de calibración (RazorCal, muestra de chat) y datos de evaluación no fue auditado.
- Idiomas soportados no declarados en la ficha del Hub; las capacidades multilingües dependen de lo heredado de Gemma 3 1B.
- Riesgo de alucinación inherente al modelo base de 1B, agravado por la pérdida de precisión de la cuantización y el ajuste parcial.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/pranavupadhyaya52/gemma-3-2-1b-nanoquant
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Repositorio NanoQuant-AVX2: https://github.com/pranav-upd/NanoQuant-AVX2
- Space de chat en CPU: https://huggingface.co/spaces/pranavupadhyaya52/nanoquant-gemma-cpu
- Corpus de calibración RazorCal: https://huggingface.co/Nickyang/RazorCal
- Script oficial de conversión de safetensors: https://github.com/safetensors/safetensors/blob/main/bindings/python/convert.py
- Artículo referenciado en las etiquetas: arxiv:2609.30465
