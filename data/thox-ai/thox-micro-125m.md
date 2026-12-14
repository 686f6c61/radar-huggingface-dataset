# Thox-ai/thox-micro-125m

## Resumen

thox-micro-125m es un modelo de lenguaje de tipo decoder, entrenado desde cero por THOX.ai LLC, con 123,6 millones de parámetros y una arquitectura basada en Llama (12 capas). Se distribuye como modelo base (base/completion), no como asistente instruido, y está pensado para inferencia en dispositivos de borde (edge) y locales, con un tamaño de archivo que va desde 81 MB en cuantización q4_0 hasta 249 MB en f16. Es relevante por su enfoque explícitamente orientado a hardware de gama muy baja (placas Allwinner A733, módulos ESP32-S3, RV1103) y por publicar mediciones de consumo de RAM y de precisión en un conjunto de evaluación propio y reproducible.

El modelo declara una longitud de contexto entrenada de 1.024 tokens, aunque la model card recomienda configuraciones de contexto de hasta 8.192 y 32.768 tokens en los dispositivos ThoxAir, ThoxMini, ThoxClip y ThoxKey. Los resultados publicados son muy modestos: 0,7 % en GSM8K, 1,3 % en MATH niveles 1-4 y 5,3 % en ARC-Challenge, lo que sitúa al modelo muy por debajo de la utilidad práctica para tareas de razonamiento. No soporta tool calling nativo.

La licencia es Apache-2.0 y el modelo solo declara inglés como idioma. El repositorio incluye pesos en safetensors, GGUF en Q4_0, Q4_K_M y f16, y un Modelfile de Ollama. Por su tamaño y su naturaleza de modelo base, su interés principal es la experimentación en entornos embebidos y el estudio de modelos entrenados desde cero, no la producción en tareas de razonamiento o generación de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder tipo Llama (12 capas) |
| Parametros totales | 123.587.328 (123M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens entrenados; configuraciones de 8.192 y 32.768 en dispositivos THOX |
| Tipos de cuantizacion | q4_0, Q4_K_M, q8_0, f16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (q4_0, Q4_K_M, q8_0, f16), Modelfile de Ollama |

## Arquitectura y entrenamiento

thox-micro-125m es un decoder transformer de 12 capas con arquitectura tipo Llama, entrenado desde cero por THOX.ai LLC. El autor indica que el modelo alcanzó una mejor pérdida de validación de 2,6099. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste por instrucciones; la model card indica explícitamente que se trata de un modelo base/completion y remite a una variante instruida separada (Thox-ai/thox-micro-125m-instruct) para uso conversacional.

No se documentan innovaciones técnicas destacables como decodificación especulativa, atención lineal o arquitecturas híbridas. El foco del autor está en el despliegue en hardware de muy baja capacidad: la model card publica mediciones de RAM pico en dispositivos concretos (520 MB en ThoxAir con contexto de 8.192; 1.505 MB en ThoxMini, ThoxClip y ThoxKey con contexto de 32.768) y versiones GGUF optimizadas para llama.cpp y Ollama.

## Capacidades

- Generación de texto y completion de secuencias en inglés, en modo base (sin instrucciones).
- Razonamiento aritmético y matemático muy limitado: 0,7 % en GSM8K y 1,3 % en MATH niveles 1-4.
- Razonamiento de sentido común y científico limitado: 5,3 % en ARC-Challenge.
- No soporta tool calling ni function calling: la model card indica "not supported" y el modelo de Ollama no declara la capacidad de tools.
- No se documentan capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés declarado.
- Ejecución local en dispositivos de borde mediante Ollama y llama.cpp.

## Casos de uso

- Experimentación con modelos entrenados desde cero: sirve como referencia reproducible para estudiar el comportamiento de un decoder de 123M parámetros con pérdida de validación publicada y conjunto de evaluación propio.
- Despliegue en hardware embebido de gama muy baja: con 85 MB en Q4_K_M y 520 MB de RAM pico en ThoxAir (Allwinner A733 con 4 GB), es viable en placas con recursos muy limitados donde no caben modelos mayores.
- Generación de texto corta y completion en local-first: adecuado para autocompletar o generar texto breve en aplicaciones de escritorio o dispositivos sin conexión, dado su tamaño reducido y su licencia permisiva.
- Pruebas de integración con Ollama y llama.cpp: el repositorio incluye Modelfile y builds GGUF, lo que facilita validar pipelines de inferencia local y comparar cuantizaciones (q4_0, Q4_K_M, q8_0, f16).
- Base para ajuste fino (fine-tuning) en tareas concretas: al ser un modelo base con licencia Apache-2.0 y pesos safetensors, puede servir de punto de partida para especializar en dominios acotados, siempre que la tarea no requiera razonamiento complejo.
- Evaluación comparativa de cuantizaciones en edge: los tamaños publicados (81, 85, 133 y 249 MB) y las mediciones de RAM permiten estudiar el compromiso entre precisión y consumo en dispositivos concretos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la evaluación estándar THOX (una ejecución el 2026-12-03, modelo de Ollama, 150 ítems por conjunto, ollama 0.40.17, sin modo de pensamiento, semilla por ítem, prompt de sistema plano). El autor advierte de que los conjuntos pequeños implican ±4 puntos a 150 ítems y ±7 a 50 ítems, y que no hay columna de modelo base porque es un modelo original sin base comparable.

| Test | thox-micro-125m |
|---|---|
| GSM8K accuracy | 0,7 % |
| MATH L1-4 accuracy | 1,3 % |
| ARC-Challenge accuracy | 5,3 % |
| GSM8K mediana de tokens de respuesta | 470 |
| MATH mediana de tokens de respuesta | 267 |
| ARC mediana de tokens de respuesta | 330 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 81 MB (q4_0), 85 MB (Q4_K_M), 133 MB (q8_0) y 249 MB (f16) de pesos; la RAM pico medida es de 520 MB con contexto de 8.192 y de 1.505 MB con contexto de 32.768.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y a placas embebidas (Allwinner A733, módulos XIAO ESP32-S3 Sense, RV1103 en el dispositivo ThoxKey).
- Cabe en cualquier GPU de consumo e incluso en dispositivos de 4 GB de RAM; no requiere GPU dedicada.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thox-micro-125m`), llama.cpp (builds GGUF), transformers con safetensors, y text-generation-inference según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A continuación se comparan únicamente características estructurales conocidas.

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| thox-micro-125m | 123M | 1.024 (entrenado) | Apache-2.0 | Edge y on-device, modelo base |
| Thox-ai/thox-micro-125m-instruct | no disponible | no disponible | no disponible | Variante instruida del mismo autor |
| Alternativas de ~100-150M | no disponible | no disponible | no disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en razonamiento: 0,7 % en GSM8K, 1,3 % en MATH y 5,3 % en ARC-Challenge, lo que lo hace inadecuado para tareas que requieran cálculo, lógica o conocimiento factual fiable.
- No es un modelo instruido: es un modelo base/completion; para uso conversacional el autor remite a la variante instruct.
- No soporta tool calling ni function calling, lo que limita su integración en pipelines de agentes.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Contexto entrenado de 1.024 tokens: las configuraciones de 8.192 y 32.768 en dispositivos THOX no implican que el modelo haya sido entrenado para esa longitud, por lo que el rendimiento más allá de 1.024 tokens puede degradarse.
- Riesgo elevado de alucinación y de respuestas incoherentes dado su tamaño y sus resultados de evaluación.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero el autor lo etiqueta como "RESEARCH MODEL", por lo que se recomienda cautela en producción.
- Las mediciones de benchmarks provienen de una única ejecución con conjuntos pequeños y márgenes de error amplios; el propio autor advierte de que las cifras cercanas deben tratarse como empates.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/thox-micro-125m
- Variante instruida: https://huggingface.co/Thox-ai/thox-micro-125m-instruct
- Repositorio GGUF: https://huggingface.co/Thox-ai/thox-micro-125m-GGUF
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales relevantes para este modelo.
