# netprojects/SenseNova-Loop-9B-Preview-MLX-4bit

## Resumen

SenseNova-Loop-9B-Preview-MLX-4bit es una conversión a formato MLX con cuantización de 4 bits del modelo SenseNova-Loop-9B-Preview, publicado originalmente por SenseTime/SenseNova el 30 de octubre de 2026. El modelo base es un transformer de 8.956.949.376 parámetros construido sobre la arquitectura Qwen3.5, al que se le añaden dos modificaciones estructurales: ejecución en bucle (looped execution) de las capas intermedias y un mecanismo de dos flujos residuales denominado mHC (multi-head communication o mixing). El resultado son 56 pasadas de capa por token en lugar de las 32 de un transformer convencional de profundidad equivalente.

Esta build concreta, publicada por NetProjects (Internet Projects Ltd, sin afiliación con SenseTime), convierte los pesos originales a MLX con cuantización afín de grupo 64, generando un repositorio de 5,1 GB optimizado para Apple Silicon. Está pensada para ejecutarse en Macs con mlx-lm 0.32 o superior y Python 3.11 o superior. La model card advierte que esta build ha sido superada por SenseNova-Loop-9B-LayerFit-MLX-4bit, que mantiene el mismo tamaño pero se aproxima más al modelo original, y que esta versión se conserva únicamente por compatibilidad con instalaciones existentes.

La relevancia del modelo radica en su arquitectura: demuestra que es posible incrementar la profundidad efectiva de un transformer reutilizando pesos (layers 4-27 se ejecutan dos veces) sin aumentar el número de parámetros, a costa de duplicar el coste computacional en esas capas. La cuantización a 4 bits reduce el peso a 5,1 GB y permite su despliegue en equipos Apple Silicon de gama alta, aunque con una fidelidad respecto al original notablemente inferior a las builds de 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con ejecución en bucle (looped) y dos flujos residuales mHC |
| Parametros totales | 8.956.949.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit afín, group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B-Preview parte de Qwen3.5 e incorpora dos modificaciones principales. La primera es la ejecución en bucle: las capas 0-3 se ejecutan una vez, las capas 4-27 se ejecutan dos veces compartiendo pesos, y las capas 28-31 se ejecutan una vez, totalizando 56 pasadas de capa por token. Cada pasada dispone de su propia ranura de caché: KV cache para atención completa y estado convolucional y recurrente para Gated DeltaNet. La segunda modificación es el mecanismo mHC de dos flujos sobre las capas 4-27: el estado oculto se divide en dos flujos residuales enrutados por pequeños routers en float32 (gates pre/post y una matriz de mezcla 2x2 Sinkhorn con 20 iteraciones). Los 96 tensores de router permanecen en float32 y no se cuantizan.

La conversión a MLX ha sido realizada por Paris Michalas (NetProjects) e incluye el código del modelo en `sensenova_loop.py`, cargado mediante `trust_remote_code=True`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La build de 4 bits se ha generado con cuantización afín de grupo 64, y la model card indica que el proceso de conversión y cuantización está documentado en el repositorio de GitHub del proyecto.

## Capacidades

- Generación de texto conversacional y de propósito general, con plantilla de chat compatible con el tokenizador de Qwen.
- Modo de razonamiento (thinking mode) activable mediante `enable_thinking=True` en la plantilla de chat.
- Razonamiento matemático: la model card reporta resultados en GSM8K (50 preguntas) del 92,0% para esta build de 4 bits.
- Razonamiento de sentido común y conocimiento general: resultados en ARC-Challenge del 45,7% (acc) y 45,0% (acc_norm) para esta build.
- Ejecución de código Python mediante mlx-lm, con soporte de servidor local (`mlx_lm.server`) para exponer el modelo como API.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Entrada de imagen: no incluida en esta build (la model card indica que la entrada de imagen no forma parte de esta conversión).
- Decodificación MTP (multi-token prediction): no incluida en esta build; sí está presente en la release final SenseNova-Loop-9B.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse íntegramente en un MacBook Pro con chip M5 Max y 128 GB de memoria unificada, sin conexión a internet, gracias a sus 5,1 GB de pesos cuantizados y su integración con mlx-lm. Adecuado para prototipos de asistentes personales con privacidad de datos.
- Razonamiento matemático en entornos educativos: con un 92,0% en GSM8K (50 preguntas), el modelo puede resolver problemas aritméticos de nivel escolar y explicar el razonamiento paso a paso activando el modo thinking, útil en herramientas de tutorización offline.
- Servidor de inferencia local para desarrollo: mediante `mlx_lm.server` se puede exponer el modelo como endpoint compatible con la API de chat, permitiendo integrarlo en pipelines de desarrollo y pruebas sin depender de servicios en la nube.
- Evaluación de arquitecturas looped: investigadores interesados en arquitecturas con reutilización de pesos pueden usar esta build para experimentar con el comportamiento de las capas 4-27 ejecutadas dos veces y comparar con modelos de profundidad equivalente sin bucle.
- Prototipado de aplicaciones de texto en Apple Silicon: el tamaño reducido (5,1 GB) permite cargar el modelo en Macs con memoria unificada moderada, facilitando el desarrollo de aplicaciones de generación de texto con latencia aceptable (unas 22 tokens/s en M5 Max).
- Pruebas de cuantización y fidelidad: esta build sirve como referencia para estudiar el impacto de la cuantización 4-bit frente a las builds de 6 y 8 bits del mismo modelo, con métricas de acuerdo de token superior (89,2% frente a 97,2% y 97,6%) y divergencia KL (0,064 frente a 0,0037 y 0,0011).
- Generación de texto en entornos con restricciones de licencia: al estar bajo Apache 2.0, puede integrarse en productos comerciales sin las restricciones de licencias más permisivas o restrictivas de otros modelos.

## Benchmarks y rendimiento

Resultados publicados en la model card para esta build y sus variantes, medidos con el mismo arnés (primeras 300 preguntas de ARC-Challenge con log-likelihood sobre 4 opciones; primeras 50 preguntas de GSM8K con plantilla de chat, thinking desactivado y decodificación greedy):

| Metrica | bf16 | 8-bit | 6-bit | 4-bit (esta build) |
|---|---|---|---|---|
| ARC-Challenge acc | 48,7 | 48,7 | 47,7 | 45,7 |
| ARC-Challenge acc_norm | 51,0 | 50,3 | 49,0 | 45,0 |
| GSM8K (50) | no disponible | 94,0 | 88,0 | 92,0 |
| Mismo token top que referencia | no disponible | 97,6% | 97,2% | 89,2% |
| Divergencia KL en último token | no disponible | 0,0011 | 0,0037 | 0,064 |
| Tamano | no disponible | 9,6 GB | 7,3 GB | 5,1 GB |

La model card advierte que GSM8K sobre 50 preguntas varía 2 puntos por pregunta, por lo que las diferencias en esa métrica no deben interpretarse como significativas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,1 GB de pesos, más overhead de caché KV y estados recurrentes; en la práctica se recomienda al menos 8-16 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon con memoria unificada; la model card reporta unas 22 tokens/s de decodificación en un MacBook Pro M5 Max con 128 GB.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no está pensado para GPUs NVIDIA (formato MLX).
- Opciones de despliegue: mlx-lm 0.32 o superior (Python 3.11 o superior), con soporte de servidor mediante `mlx_lm.server`. No compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: aproximadamente 22 tokens/s en decodificación sobre M5 Max (ejecución corta). La model card señala que el bucle duplica el trabajo de las 24 capas intermedias, por lo que es más lento que un modelo plano de 9B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Preview-MLX-4bit (esta build) | 8,96 B | no disponible | Apache 2.0 | MLX safetensors 4-bit | 5,1 GB; 89,2% acuerdo con referencia |
| SenseNova-Loop-9B-Preview-MLX-6bit | 8,96 B | no disponible | Apache 2.0 | MLX safetensors 6-bit | 7,3 GB; 97,2% acuerdo; recomendada por el autor |
| SenseNova-Loop-9B-Preview-MLX-8bit | 8,96 B | no disponible | Apache 2.0 | MLX safetensors 8-bit | 9,6 GB; 97,6% acuerdo |
| SenseNova-Loop-9B (release final) | no disponible | no disponible | Apache 2.0 | MLX con imagen y MTP | Aproximadamente 1,7x más rápida según la model card |

No se dispone de datos de benchmarks de modelos de otras familias (por ejemplo, Qwen3.5 base, Llama u otros) en la información proporcionada para establecer una comparación cuantitativa adicional.

## Limitaciones y advertencias

- Esta build ha sido superada por SenseNova-Loop-9B-LayerFit-MLX-4bit, que mantiene el tamaño pero se aproxima más al modelo original; se conserva solo por compatibilidad.
- La fidelidad respecto al modelo original es la más baja de las tres builds: 89,2% de mismo token top y divergencia KL de 0,064, frente a 97,2-97,6% y 0,0011-0,0037 en las builds de 6 y 8 bits.
- El modelo base es una versión Preview, no la release final; la release final SenseNova-Loop-9B incluye entrada de imagen y decodificación MTP (aproximadamente 1,7x más rápida).
- No incluye entrada de imagen en esta build.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico ni limitaciones idiomáticas.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión (NetProjects) no está afiliado a SenseTime/SenseNova; conviene verificar la licencia del modelo base en su repositorio original.
- Requiere Python 3.11 o superior y mlx-lm 0.32 o superior; el Python 3.9 del sistema macOS solo obtiene una versión antigua de mlx-lm que no puede cargar el modelo.
- El rendimiento es más lento que un modelo plano de 9B debido al bucle de las capas 4-27.
- Solo funciona en Apple Silicon; no es desplegable en GPUs NVIDIA ni en entornos CUDA.
- Los resultados de GSM8K sobre 50 preguntas tienen una variabilidad de 2 puntos por pregunta, por lo que no deben compararse de forma estricta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-4bit
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-Preview
- Release final del modelo: https://huggingface.co/sensenova/SenseNova-Loop-9B
- Build superadora LayerFit 4-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/SenseNova-Loop-9B-Preview-MLX-8bit
- Builds MLX de la release final: https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-6bit, https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-8bit, https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-4bit, https://huggingface.co/netprojects/SenseNova-Loop-9B-MLX-bf16
- SenseNova 6.8 Code2Video MLX: https://huggingface.co/netprojects/SenseNova-6.8-Code2Video-MLX-6bit
- Repositorio GitHub del proyecto: https://github.com/internet-projects/sensenova-loop-mlx
- Colección de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
