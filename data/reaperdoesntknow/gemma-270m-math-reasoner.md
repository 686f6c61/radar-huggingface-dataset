# reaperdoesntknow/gemma-270m-math-reasoner

## Resumen

`reaperdoesntknow/gemma-270m-math-reasoner` es un checkpoint experimental de 270 millones de parametros obtenido mediante ajuste fino de `google/gemma-3-270m` para producir razonamiento matematico paso a paso. Lo publica el usuario `reaperdoesntknow` (Convergent Intelligence LLC) bajo licencia Apache 2.0 y esta pensado como artefacto de investigacion, no como modelo de produccion.

El modelo ha aprendido la *forma* del razonamiento: genera cadenas de pasos y llega a una respuesta final, pero con 268 millones de parametros la aritmetica se degrada a menudo a mitad de la cadena, especialmente en problemas verbales de varios pasos. Su interes es estudiar hasta donde transfiere el entrenamiento en formato de razonamiento a escala muy pequena, servir de linea base frente a destilaciones mayores y cubrir experimentos en dispositivo o edge. El autor anuncia una variante de 1B en preparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), segun la libreria y el tipo de modelo declarados |
| Parametros totales | 268.098.176 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m`, un transformer decoder-only de la familia Gemma 3 con 268 millones de parametros, y se ajusta para emitir razonamiento matematico en pasos. La model card no documenta la arquitectura interna ni innovaciones tecnicas adicionales; el unico dato estructural disponible es el tipo `gemma3_text` y el pipeline `text-generation`.

Los detalles de entrenamiento estan sin completar en la model card: el dataset o fuente de trazas, el metodo (SFT o destilacion), las epocas, la tasa de aprendizaje y el hardware aparecen como campos vacios. El autor describe el entrenamiento como una prueba rapida de capacidad y lo clasifica explicitamente como experimental. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico en formato paso a paso: escribe los pasos y busca una respuesta final.
- Aritmetica basica y problemas verbales de varios pasos, con fiabilidad limitada por el tamano.
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible.
- Vision, audio, modo de pensamiento explicito: no disponible.

## Casos de uso

- Investigacion sobre transferencia de formato de razonamiento a escala minima: permite medir cuanta estructura de cadena de pensamiento se aprende con 268M de parametros y comparar con destilaciones de mayor tamano.
- Linea base en experimentos de destilacion: sirve como referencia inferior frente a variantes de 1B o mas para cuantificar la ganancia de capacidad.
- Experimentos en dispositivo y edge: con 268M de parametros y pesos safetensors de ~1,1 GB, cabe en entornos con memoria muy reducida y sin GPU dedicada.
- Prototipado de interfaces de chat matematico: util para validar plantillas de prompt y pipelines de evaluacion antes de pasar a un modelo mayor.
- Generacion de datos sinteticos de formato de razonamiento: sus cadenas pueden usarse como ejemplos negativos o de estructura en procesos de filtrado y curacion.
- Docencia y demostraciones: ilustra de forma visible el fenomeno de cadenas de razonamiento que parecen correctas pero fallan en la aritmetica intermedia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo aun no ha sido evaluado formalmente y deja pendiente una ejecucion sobre un subconjunto de GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,1 GB solo para pesos, mas activaciones y cache KV.
- En bf16/fp16: aproximadamente 0,55 GB de pesos, mas overhead de ejecucion.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; tambien A100/H100 si se integra en un servicio mayor.
- Cabe holgadamente en GPU consumer y en hardware de borde.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), `text-generation-inference` (tag `text-generation-inference` y `endpoints_compatible`). No se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-270m-math-reasoner | 268M | No disponible | Razonamiento matematico experimental | Apache 2.0 | Hugging Face |
| google/gemma-3-270m | 270M | No disponible en esta ficha | Modelo base generalista | Gemma Terms (segun el modelo base) | Hugging Face |
| Gemma-3-270m-Opus-Distil (mismo autor) | ~270M | No disponible | Destilacion experimental | No disponible en esta ficha | Hugging Face |

La comparativa con alternativas de la misma categoria (modelos de razonamiento matematico de menos de 1B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor lo califica de checkpoint experimental y recomienda no usarlo como modelo matematico de produccion.
- Riesgo alto de alucinacion aritmetica: produce cadenas de aspecto convincente que se desvian a mitad del razonamiento, sobre todo en problemas verbales multi-paso.
- No hay evaluacion formal publicada, por lo que no existe evidencia cuantitativa de su precision.
- No se documentan sesgos conocidos ni idiomas soportados.
- Licencia Apache 2.0 declarada en el Hub, pero el modelo base es `google/gemma-3-270m`, sujeto a los terminos de Gemma; conviene revisar la compatibilidad para uso comercial.
- Los campos de entrenamiento (datos, metodo, hardware) estan sin completar, lo que dificulta la reproducibilidad.
- No se ofrecen cuantizaciones ni formatos GGUF, lo que limita el despliegue en herramientas de inferencia local sin conversion manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/gemma-270m-math-reasoner
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Gemma-3-270m-Opus-Distil: https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Qwen3.5-0.8-Cyber-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Qwen3.5-2B-CyberSec-GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Symiotic-14B: https://huggingface.co/reaperdoesntknow/Symiotic-14B
