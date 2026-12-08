# YoussefSah05/qwen3-0.6b-math-sft-baseline

## Resumen

Qwen3-0.6B-Math-SFT-Baseline es un ajuste fino supervisado (SFT) del modelo base Qwen3-0.6B-Base, desarrollado por el usuario YoussefSah05 como experimento de destilación de conocimiento matemático. El modelo se entrenó sobre 1.190 soluciones generadas por un profesor mayor, Qwen3-4B en cuantización AWQ de 4 bits y en modo no-thinking, a partir de problemas de los conjuntos MATH (train) y OpenR1-Math-220k, filtradas mediante rechazo por muestreo y verificadas con Math-Verify. Se trata de la línea base (E2) de un proyecto de investigación que compara distintas estrategias de destilación.

El modelo cuenta con 596.049.920 parámetros (aproximadamente 0,6 mil millones) y está pensado exclusivamente para la resolución de problemas matemáticos de estilo competición en inglés. Su relevancia radica en que demuestra hasta qué punto un modelo pequeño puede aproximarse al rendimiento de un profesor mucho mayor cuando se le entrena con soluciones verificadas de alta calidad: alcanza un 44,5 % de precisión comprometida en MATH-500, frente al 82,3 % del profesor Qwen3-4B, lo que ilustra la brecha de capacidad entre ambos tamaños.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, con un tamaño de repositorio de 1,2 GB. No está pensado para producción general, sino como artefacto de investigación reproducible dentro de un estudio comparativo de técnicas de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la generacion de evaluacion usa hasta 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el profesor se cuantizo en AWQ 4-bit, no el modelo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only de la familia Qwen3. El ajuste fino es completo (full fine-tuning), no con adaptadores, realizado con el `SFTTrainer` de TRL, con la funcion de perdida aplicada unicamente sobre la solucion (no sobre el enunciado del problema). La configuracion de entrenamiento fue: learning rate de 2e-5 con calentamiento del 3 % y decaimiento coseno hasta el 10 %, 32 secuencias por actualizacion, 157 actualizaciones totales, precision mixta en float16 y una sola GPU T4, con un coste de 0,70 horas-GPU.

Los datos de entrenamiento consisten en 1.190 soluciones correctas generadas por Qwen3-4B (AWQ 4-bit, modo no-thinking) sobre 1.500 problemas de MATH (train) y OpenR1-Math-220k. El filtrado se realizo por muestreo de rechazo simple: se conservaba la primera muestra del profesor solo si era correcta (verificada con Math-Verify), completa y libre de bucles de repeticion. No se menciona en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa. El modelo espera la plantilla de chat de Qwen3 en modo no-thinking, con la instruccion anadida al enunciado del problema, tal como se hizo durante el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso orientado a problemas de competicion.
- Resolucion de problemas de MATH y OpenR1-Math-220k, con salida de respuesta final dentro de `\boxed{}`.
- Generacion en modo no-thinking (el modelo no esta entrenado para el modo thinking de Qwen3).
- Capacidad multilingue limitada: solo se declara ingles y la evaluacion se realizo en ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Investigacion en destilacion de conocimiento: sirve como linea base (E2) reproducible para comparar con las variantes E3a (SFT curado) y E3b (SFT curado + destilacion on-policy), todas entrenadas con el mismo numero de actualizaciones (157) para aislar el efecto de cada estrategia.
- Generacion de soluciones matematicas de estilo competicion en ingles: el modelo produce razonamientos paso a paso con respuesta final en `\boxed{}`, adecuado para experimentos de evaluacion con MATH-500 y protocolos de budget forcing.
- Estudio de comportamiento de parada en modelos pequenos: con una tasa de parada del 84,4 % y problemas dificiles donde el modelo itera hasta el limite de tokens, es util para analizar bucles de repeticion y estrategias de forzado de respuesta final.
- Prototipado de pipelines de evaluacion matematica: permite montar rapidamente un sistema de verificacion con Math-Verify y comparar metricas committed, forced y pass@2 sin depender de modelos grandes.
- Educacion e investigacion docente: como ejemplo didactico de ajuste fino completo con TRL en una sola GPU T4 (0,70 horas-GPU), replicable por estudiantes con recursos limitados.
- Analisis de brecha profesor-alumno: cuantifica la diferencia de rendimiento (44,5 % frente a 82,3 % en MATH-500) entre un modelo de 0,6B entrenado por destilacion y su profesor de 4B, util para estudiar la relacion entre tamano y capacidad matematica.

## Benchmarks y rendimiento

Resultados en MATH-500 con dos muestras por problema (temperatura 0,6, top-p 0,95, top-k 20, hasta 4.096 tokens). "Committed" indica que la ultima respuesta en `\boxed{}` es correcta; "Forced" aplica budget forcing a las muestras que alcanzan el limite de tokens; "Stop rate" es la proporcion de muestras que terminan por si solas.

| Modelo | Committed | Forced | Stop rate | Pass@2 | Tokens |
|---|---|---|---|---|---|
| Qwen3-4B AWQ profesor (non-thinking) | 82,3 | 82,8 | 95,9 | 87,8 | 894 |
| E2: baseline SFT (este modelo) | 44,5 | 45,0 | 84,4 | 55,2 | 1214 |
| E3a: SFT curado | 45,2 | 46,6 | 81,9 | 53,6 | 1292 |
| E3b: SFT curado + destilacion on-policy | 44,7 | 46,7 | 70,4 | 52,0 | 1663 |

Las diferencias entre E2, E3a y E3b estan dentro de un punto; todos los intervalos bootstrap pareados al 95 % contienen cero (por ejemplo, E3a menos E2: +0,7 puntos, [-2,3, +3,7]).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 0,6B en float16, requiere aproximadamente 1,2 GB solo para los pesos, mas la memoria del contexto (hasta 4.096 tokens de generacion en la evaluacion). En cuantizacion de 8 bits o 4 bits cabria en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una unica T4, y la inferencia puede ejecutarse en GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe holgadamente en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con cuantizacion.
- Opciones de despliegue: transformers (ejemplo oficial de la model card con `AutoModelForCausalLM` y `apply_chat_template`); no se documentan en la informacion disponible integraciones verificadas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (committed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B-Math-SFT-Baseline (este) | 596 M | no disponible | 44,5 | Apache 2.0 | Hugging Face |
| Qwen3-4B AWQ (profesor) | 4B (aprox.) | no disponible | 82,3 | no disponible en la informacion | usado como profesor, no es el modelo publicado |
| E3a: SFT curado | 596 M (misma base) | no disponible | 45,2 | Apache 2.0 (mismo proyecto) | variante del mismo proyecto |
| E3b: SFT curado + destilacion on-policy | 596 M (misma base) | no disponible | 44,7 | Apache 2.0 (mismo proyecto) | variante del mismo proyecto |

La comparacion mas informativa es con las variantes del mismo proyecto (E3a y E3b), ya que comparten base, numero de actualizaciones y protocolo de evaluacion. Frente al profesor Qwen3-4B, la brecha de rendimiento es de casi 38 puntos en MATH-500, coherente con la diferencia de tamano (0,6B frente a 4B). No se dispone de datos de otros modelos de 0,6B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 0,6B entrenado con aproximadamente 1.200-1.700 soluciones del profesor y una sola semilla: alta varianza y capacidad limitada.
- Frecuentemente no logra detenerse en problemas dificiles e itera hasta el limite de tokens (tasa de parada del 84,4 %); requiere budget forcing para extraer la respuesta final en esos casos.
- Evaluado unicamente en ingles y en problemas de estilo competicion; no hay evidencia de generalizacion a otros dominios ni idiomas.
- Las diferencias con las variantes E3a y E3b no son estadisticamente significativas (intervalos bootstrap que contienen cero), por lo que no debe interpretarse como una mejora o empeoramiento claro.
- Riesgo de alucinacion en razonamientos largos y de bucles de repeticion, como muestra la propia evaluacion.
- No se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de calidad para produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia integrarse en pipelines que dependan de esas capacidades sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoussefSah05/qwen3-0.6b-math-sft-baseline
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de destilacion: https://huggingface.co/datasets/YoussefSah05/qwen3-4b-math-distillation
- Repositorio del proyecto con el informe: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
