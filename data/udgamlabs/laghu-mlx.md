# udgamlabs/Laghu-MLX

## Resumen

Laghu-MLX es la conversión al formato MLX (bf16) del modelo Laghu, un modelo de chat en inglés de 152 millones de parámetros entrenado desde cero por Udgam Labs, un laboratorio de investigación independiente. El modelo original se distribuye en safetensors y esta versión está optimizada para ejecutarse en Macs con Apple Silicon mediante la librería mlx-lm, lo que permite inferencia local y offline sin depender de servicios en la nube.

La relevancia de este modelo no reside en su rendimiento absoluto, sino en su carácter de release de investigación completamente abierto: se entrenó desde cero con un presupuesto de cómputo de pretraining de 146 dólares y se publica con métricas honestas sobre sus limitaciones. Emplea una arquitectura transformer con ventana deslizante de 512 tokens y un contexto máximo recomendado de 16.384 tokens, e incorpora un modo de razonamiento (thinking) heredado de la plantilla de chat de Gemma 4.

El modelo está pensado para uso local en Macs, experimentación e investigación sobre modelos pequeños, no para respuestas factuales ni decisiones críticas. Su licencia Apache-2.0 facilita la reutilización y el estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de texto Gemma 4, `gemma4_text`), ventana deslizante de 512 tokens |
| Parametros totales | 151.792.668 (aproximadamente 152M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens recomendado como máximo; ventana deslizante de 512 tokens |
| Tipos de cuantizacion | bf16 (esta versión); existe Laghu-MLX-8bit; no se publica build de 4 bits MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16), 303,6 MB |

## Arquitectura y entrenamiento

Laghu es un transformer decoder-only de aproximadamente 152M de parámetros entrenado desde cero por Udgam Labs. La versión MLX conserva la arquitectura del modelo base y aplica una ventana deslizante de 512 tokens durante la inferencia, tal como hace el modelo original. La conversión se realizó con `mlx_lm.convert` sobre los safetensors publicados, usando mlx-lm 0.32.0, y mantiene precisión bf16 completa.

El entrenamiento original se completó con un coste de cómputo de pretraining de 146 dólares, según indica la model card. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La plantilla de chat es la de Google Gemma 4 (Apache-2.0) e incluye un modo de razonamiento (etiquetas think) que el servidor MLX activa por defecto.

## Capacidades

- Generación de texto conversacional en inglés, con soporte multi-turno.
- Modo de razonamiento (thinking) heredado de la plantilla de chat de Gemma 4, desactivable mediante configuración.
- Soporte de tool calling / function calling, verificado en el servidor MLX según la model card.
- Ejecución local y offline en Apple Silicon mediante mlx-lm.
- Servidor compatible con la API de OpenAI (`mlx_lm.server`).
- Capacidades matemáticas e de instrucciones muy limitadas (GSM8K 7,9 % con thinking; IFEval 26,1).
- No dispone de visión, audio ni capacidades multimodales.
- Multilingüismo limitado al inglés.

## Casos de uso

- Experimentación e investigación sobre modelos pequeños: sirve como base reproducible para estudiar entrenamiento desde cero, conversión a MLX y comportamiento de modelos de 152M en tareas de chat.
- Inferencia local en Macs: con 303,6 MB en bf16 y aproximadamente 319 tokens/s en un Mac mini M6, es adecuado para prototipos offline en Apple Silicon sin GPU dedicada.
- Pruebas de pipelines de tool calling: permite validar integraciones de function calling y plantillas de chat en un servidor compatible con OpenAI antes de escalar a modelos mayores.
- Docencia y demostraciones: su tamaño reducido y su licencia Apache-2.0 lo hacen útil para mostrar el ciclo completo de un modelo de lenguaje en cursos y talleres.
- Evaluación de cuantizaciones: la comparación publicada entre bf16 y 8 bits (y el descarte del build de 4 bits) sirve para estudiar el impacto de la cuantización en modelos pequeños.
- Generación de texto creativo controlado en inglés: para borradores, variaciones y ejercicios donde no se requiera precisión factual.
- Benchmarking de infraestructura MLX: útil para medir latencia y throughput de mlx-lm en distintos equipos Apple.

## Benchmarks y rendimiento

Resultados publicados por el autor para la versión MLX (medidos el 2026-10-22 en un Mac mini Apple M6, 24 GB, mlx-lm 0.32.0):

| Metrica | Laghu-MLX (bf16) |
|---|---|
| Tamano | 303,6 MB |
| Perplejidad | 52,25 |
| KL medio vs F16 | 0,0009 |
| Acuerdo top-1 | 98,0 % |
| Velocidad de generación | aproximadamente 319 tokens/s |

La comparación se realizó sobre 32 ventanas de 2.048 tokens de texto reservado frente a la referencia GGUF F16. El autor indica que un build de 4 bits MLX pierde claramente (KL medio 0,337; acuerdo top-1 69,9 %) y por eso no lo publica.

Resultados del modelo base Laghu citados en la model card:

| Benchmark | Resultado |
|---|---|
| GSM8K (con thinking) | 7,9 % |
| IFEval | 26,1 |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni otros benchmarks adicionales.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 0,3 GB para los pesos en bf16, más overhead de contexto y runtime; cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Apple Silicon (probado en Mac mini M6 con 24 GB).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para CUDA.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), servidor compatible con OpenAI (`mlx_lm.server`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: aproximadamente 319 tokens/s en Mac mini M6 con mlx-lm 0.32.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Laghu-MLX | 152M | 16.384 (ventana 512) | Apache-2.0 | Enfoque MLX/Apple Silicon; GSM8K 7,9 %, IFEval 26,1 |
| Laghu (original) | 152M | No disponible en detalle | Apache-2.0 | Safetensors; misma base, resultados propios en su model card |
| Alternativas de tamano similar | No disponible | No disponible | No disponible | No se proporcionan datos de modelos comparables en la información disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos que permitan una comparación cuantitativa directa.

## Limitaciones y advertencias

- Modelo de investigación pequeño: débil en matemáticas (GSM8K 7,9 % con thinking) y en seguimiento de instrucciones (IFEval 26,1).
- Conocimiento factual muy limitado; no debe usarse para respuestas factuales ni decisiones que importen.
- Puede entrar en bucles con decodificación greedy.
- Solo soporta inglés.
- El servidor MLX activa el modo thinking por defecto; es necesario desactivarlo para chat normal.
- Entrenamiento de seguridad ligero; no se detallan sesgos conocidos en la información disponible.
- No se publica build de 4 bits MLX por la pérdida clara de calidad.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja usos críticos por la fiabilidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/udgamlabs/Laghu-MLX
- Modelo base: https://huggingface.co/udgamlabs/Laghu
- Demo en navegador: https://udgamlabs.com/models/laghu
- Código en GitHub: https://github.com/udgamlabs/laghu
- Informe técnico: https://udgamlabs.com/research/laghu
- Sitio del laboratorio: https://udgamlabs.com
