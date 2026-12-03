# ramgpt/Looped-Qwen3.8-27B-Q2_K-GGUF

## Resumen

Looped-Qwen3.8-27B-Q2_K-GGUF es una conversión a formato GGUF del modelo Qwen3.8-27B con el adaptador LoopedQwen v3.1 aplicado, que introduce profundidad recurrente sobre un tronco cuantizado a 2 bits. El modelo ejecuta 80 capas lógicas manteniendo una única copia del tronco de 64 capas, de modo que cada pasada recurrente reutiliza los mismos pesos pero mantiene estado independiente de atención y de Gated DeltaNet. Lo publica el usuario ramgpt como integración independiente, no el equipo de Qwen.

La relevancia de esta ficha es doble: por un lado demuestra una técnica de profundidad recurrente (looping) aplicada a un modelo ya cuantizado de forma agresiva, recuperando parte de la calidad perdida por la cuantización Q2_K; por otro, el resultado no funciona con llama.cpp, Ollama ni LM Studio estándar, sino que requiere un runtime específico (GGUF LoopAdapter) compilado desde fuente. Esto lo convierte en una pieza experimental más que en un modelo listo para producción.

El repositorio ocupa 10,7 GB y contiene dos ficheros GGUF (el modelo recurrente y los pesos LoRA convertidos) más sumas de verificación. El modelo base es Qwen3.8-27B, bajo licencia Apache-2.0, y el adaptador LoopedQwen se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looping) sobre tronco Qwen3.8-27B; 64 capas físicas ejecutadas como 80 capas lógicas en configuración T=2 |
| Parametros totales | 37.191.168 (según safetensors del repo base); el modelo base se denomina comercialmente 27B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 69.632 tokens configurado en el runtime (probado con CONTEXT=69632, BUDGET=65536); configuración por defecto de 4.096 |
| Tipos de cuantizacion | Q2_K (2 bits) en el tronco; LoRA en GGUF separado |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (modelo base); MIT (adaptador LoopedQwen) |
| Formato de pesos | GGUF (loop-t2.gguf y loop-t2-lora.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso, cuantizado a Q2_K por bartowski, y le aplica el adaptador LoopedQwen v3.1, que introduce profundidad recurrente: el tronco de 64 capas se recorre dos veces (T=2) para producir 80 capas lógicas efectivas. Cada pasada recurrente mantiene su propio estado de atención y de Gated DeltaNet, de modo que el modelo no repite exactamente el mismo cálculo sino que acumula información en estados separados. Los pesos del tronco se comparten entre pasadas en lugar de duplicarse, lo que ahorra aproximadamente 2 GiB de memoria frente a una implementación con núcleo duplicado.

La conversión a GGUF la realiza el proyecto GGUF LoopAdapter, que preserva los 851 tensores retenidos del modelo base byte a byte y convierte los pesos LoRA por pasada y de coda a un fichero GGUF independiente. La validación numérica reportada compara 192 salidas del mixer CUDA frente a la implementación original en PyTorch, con un error RMS relativo máximo de 4,2e-8. No se documenta en la información disponible el proceso de entrenamiento del adaptador (número de tokens, composición del dataset, uso de RLHF o DPO); solo se indica que el adaptador LoopedQwen v3.1 es un checkpoint publicado por su autor original, Jason Titus.

## Capacidades

- Generación de texto autoregresiva con modo de razonamiento (thinking budget configurable, por defecto 2.048 tokens, hasta 65.536 en la configuración de contexto largo).
- Razonamiento multi-paso gracias a la profundidad recurrente, que permite reutilizar cómputo en pasadas sucesivas.
- Conversión de chat compatible con la API de OpenAI (`/v1/chat/completions`) a través del runtime GGUF LoopAdapter.
- Capacidad multilingüe: heredada del modelo base Qwen3.8-27B, aunque el repositorio no declara idiomas soportados.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.
- No implementa MTP (multi-token prediction) ni LoopCD según la model card.

## Casos de uso

- Investigación sobre profundidad recurrente: permite reproducir y extender los experimentos de LoopedQwen sobre un modelo cuantizado, comparando T=2, T=3 y T=4 con el conversor del repositorio de GitHub.
- Recuperación de calidad en entornos con poca VRAM: al ejecutar 80 capas lógicas sobre un tronco de 64 capas cuantizado a Q2_K, ofrece una alternativa a modelos mayores que no cabrían en una GPU de consumo.
- Evaluación de cuantización agresiva: sirve como banco de pruebas para medir cuánto se recupera de la pérdida de precisión de Q2_K al aplicar looping, usando el panel de regresión de ocho preguntas incluido.
- Prototipado de asistentes conversacionales con contexto largo: la configuración de 68K de contexto permite mantener conversaciones multi-turno extensas en una sola RTX 4090, con unos 15,7 GiB de VRAM al arrancar el servidor.
- Integración en pipelines de investigación con API compatible OpenAI: el endpoint de chat permite conectar el modelo a frameworks de agentes existentes sin adaptadores adicionales, siempre que se acepte el runtime propietario.
- Validación de conversores GGUF: el proyecto incluye instrucciones de verificación (SHA256SUMS, regression-results.json, comparación numérica frente a PyTorch) útiles para quien desarrolle herramientas de conversión similares.

## Benchmarks y rendimiento

Resultados del panel de regresión de ocho preguntas (cuatro fallos históricos de Q2 y cuatro aciertos emparejados), en una RTX 4090 con contexto de 4.096 y presupuesto de razonamiento de 2.048 tokens. El propio autor advierte que no son estimaciones representativas de precisión.

| Configuración | Aciertos | Fallos recuperados | Aciertos retenidos | Tokens/s mediana (decodificación) |
|---|---:|---:|---:|---:|
| Q2_K original | 4/8 | 0/4 | 4/4 | 68,74 |
| Looped T=2 (esta release) | 7/8 | 3/4 | 4/4 | 51,94 |
| Looped T=3 | 6/8 | 2/4 | 4/4 | 42,89 |
| Looped T=4 | 6/8 | 2/4 | 4/4 | 36,26 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 10,6 GiB con contexto de 4.096 y presupuesto de 2.048; unos 15,7 GiB con contexto de 69.632 y presupuesto de 65.536, medidos en el arranque del servidor.
- GPU recomendada: RTX 4090 (probada, CUDA_ARCH=89). No se ha validado en otras GPU, en CPU ni en configuraciones multi-GPU.
- Cabe en GPU de consumo con al menos 12-16 GiB de VRAM, aunque solo se ha verificado en RTX 4090.
- Despliegue: exclusivamente mediante el runtime GGUF LoopAdapter (compilado con CMake, toolkit CUDA y compilador C++). No funciona con llama.cpp estándar, Ollama ni LM Studio.
- Throughput: mediana de 51,94 tokens/s en decodificación con T=2 en RTX 4090; baja a 42,89 con T=3 y a 36,26 con T=4.
- Dependencias: Python, huggingface_hub para la descarga, y verificación de integridad mediante SHA256SUMS.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en panel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-27B-Q2_K (T=2) | 27B (tronco 64 capas, 80 lógicas) | hasta 69.632 | 7/8 en panel de 8 | Apache-2.0 + MIT | GGUF con runtime propio |
| Qwen3.8-27B Q2_K original | 27B | no disponible | 4/8 en panel de 8 | Apache-2.0 | GGUF estándar (llama.cpp) |
| Looped-Qwen3.8-27B T=3 | 27B | hasta 69.632 | 6/8 en panel de 8 | Apache-2.0 + MIT | Generable con el conversor |
| Looped-Qwen3.8-27B T=4 | 27B | hasta 69.632 | 6/8 en panel de 8 | Apache-2.0 + MIT | Generable con el conversor |

No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, otras variantes de Qwen3.8 o modelos de 27B en Q2) en la información proporcionada.

## Limitaciones y advertencias

- El panel de regresión de ocho preguntas no es una estimación representativa de precisión; el autor lo advierte explícitamente.
- No hay paridad numérica completa con el runtime original de LoopedQwen; solo se valida el mixer CUDA frente a PyTorch con error RMS de 4,2e-8.
- No se ha validado en CPU ni en configuraciones multi-GPU.
- No implementa MTP ni LoopCD.
- Requiere compilar el runtime GGUF LoopAdapter desde un commit concreto; no es compatible con herramientas estándar del ecosistema GGUF.
- La cuantización Q2_K es muy agresiva y puede degradar la calidad en tareas fuera del panel evaluado.
- No se declaran idiomas soportados ni sesgos conocidos; se heredan los del modelo base Qwen3.8-27B, no documentados en esta ficha.
- Riesgo de alucinación inherente a un modelo de 27B cuantizado a 2 bits, sin evaluación específica disponible.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero el adaptador LoopedQwen es MIT y el runtime GGUF LoopAdapter es un proyecto independiente cuya licencia debe verificarse en su repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ramgpt/Looped-Qwen3.8-27B-Q2_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización Q2_K original: https://huggingface.co/bartowski/Qwen3.8-27B-GGUF
- Adaptador LoopedQwen v3.1: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Runtime GGUF LoopAdapter: https://github.com/bettercallcaleb/gguf-loopadapter
- Instrucciones de validación: https://github.com/bettercallcaleb/gguf-loopadapter/blob/e15f743324b686b095c94a3cc06467dd2ec95438/docs/validation.md
- Proyecto LoopedQwen original: https://github.com/jasontitus/loopedqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
