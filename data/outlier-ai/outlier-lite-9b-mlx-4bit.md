# Outlier-Ai/Outlier-Lite-9B-MLX-4bit

## Resumen

Outlier-Lite-9B-MLX-4bit es una conversión a MLX en cuantización de 4 bits del modelo Qwen3.5-9B, publicada por Outlier-Ai. No incorpora ajuste fino ni fusión de pesos: es el modelo base de Qwen convertido para ejecutarse en Apple Silicon mediante Metal y la librería mlx-lm. Forma parte del nivel Lite de la aplicación Outlier para macOS, que descarga exactamente estos archivos.

El modelo está orientado a inferencia local y privada en equipos Mac con memoria unificada de al menos 12 GB, con un tamaño de descarga de 5,04 GB y el repositorio ocupando 5,1 GB. La etiqueta de parámetros (9B) procede del modelo base y no está verificada en el repositorio. La licencia es Apache 2.0, heredada de Qwen3.5-9B.

Su relevancia actual radica en ofrecer una vía sencilla para ejecutar un modelo de razonamiento y tool calling de 9B en portátiles y equipos de sobremesa Apple sin conexión a la nube, con soporte declarado para 15 idiomas y un formato listo para mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5 (etiqueta qwen3_5); detalles internos no disponibles |
| Parametros totales | 9B segun la etiqueta del modelo base (recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, pesos cuantizados a 4 bits) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B, un transformer de la familia Qwen3.5 con capacidades declaradas de razonamiento (etiquetas think), tool use y generación de texto. Outlier-Ai no ha realizado entrenamiento adicional: la model card indica explícitamente que no hay ajuste fino ni fusión, solo la conversión de los pesos a MLX en 4 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá de la cuantización a 4 bits para Apple Silicon. La librería de referencia es mlx-lm y el pipeline declarado es text-generation.

## Capacidades

- Generación de texto en modo chat conversacional e instruct.
- Razonamiento con modo thinking (etiquetas think) según las etiquetas del modelo.
- Soporte de tool calling y function calling (etiquetas tool-use y function-calling).
- Capacidades multilingües declaradas para 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local y offline en Apple Silicon (etiquetas no-cloud, offline, on-device, private-ai).
- Modelo solo de texto: no se declaran capacidades de visión ni audio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno en modo chat sin conexión a la nube, lo que resulta adecuado para usuarios que necesitan privacidad y ejecución en un MacBook Air, MacBook Pro o Mac mini con 12 GB o más de memoria unificada.
- Integración en la aplicación Outlier: el nivel Lite de la app Outlier descarga exactamente estos archivos y ofrece el modelo de forma gratuita sin cuenta, por lo que es el caso de uso principal declarado por el autor.
- Automatización con tool calling: las etiquetas de function calling y tool use permiten integrar el modelo en flujos que invocan funciones locales (calendario, archivos, scripts) dentro de un entorno de escritorio.
- Razonamiento asistido en local: el modo thinking permite resolver tareas de análisis y planificación paso a paso en un equipo personal, sin enviar datos a servicios externos.
- Prototipado de aplicaciones MLX: los desarrolladores pueden cargar los pesos con mlx-lm y evaluar el comportamiento del modelo base Qwen3.5-9B en cuantización 4 bits antes de decidir un despliegue mayor.
- Atención multilingüe en escritorio: con 15 idiomas declarados, el modelo puede atender consultas y generar respuestas en español, francés, alemán, japonés o árabe en aplicaciones locales de productividad.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de la cuantización 4-bit frente al modelo base en tareas de generación de texto.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card:

| Test | Resultado | Metodología |
|---|---|---|
| MMLU | 77,0 % (154/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | — |
| SWE-bench Verified | No medido | — |

El autor advierte que con n=200 el resultado de MMLU puede desviarse hasta 7 puntos en cualquier dirección, y que la aplicación descargable es una build posterior a la medida, por lo que las cifras no se han vuelto a ejecutar sobre ella. No hay datos de comparación con otros modelos en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima declarada: 12 GB en Apple Silicon.
- Tamaño de descarga: 5,04 GB (repositorio de 5,1 GB).
- GPU: Apple Silicon (M1, M2, M3, M4) con Metal; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer Apple como MacBook Air, MacBook Pro, Mac mini y Mac Studio con al menos 12 GB de memoria unificada.
- Despliegue: mlx-lm (`python -m mlx_lm.generate --model Outlier-Ai/Outlier-Lite-9B-MLX-4bit`) o la aplicación Outlier para macOS (`brew install --cask outlier-host/tap/outlier`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Lite-9B-MLX-4bit | 9B (sin verificar) | no disponible | 77,0 % (n=200) | Apache 2.0 | Hugging Face, app Outlier |
| Outlier-Nano-4B-MLX-4bit | 4B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Outlier-Quick-26B-MLX-4bit (MoE) | 26B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (Pro) |
| Outlier-Core-27B-MLX-4bit | 27B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (Pro) |

Los tres modelos comparables pertenecen a la misma organización y a la misma familia de conversiones MLX 4-bit; no se dispone de sus fichas técnicas ni de benchmarks en la información proporcionada. El modelo base Qwen/Qwen3.5-9B es la referencia directa, pero no se han incluido sus datos de rendimiento.

## Limitaciones y advertencias

- El recuento de parámetros (9B) no está verificado y procede de la etiqueta del modelo base.
- La medición de MMLU se hizo sobre una muestra de 200 preguntas, con un margen de error de hasta 7 puntos, y no se ha repetido sobre la build actual de la aplicación.
- No hay mediciones de HumanEval ni SWE-bench Verified, por lo que el rendimiento en código y tareas de ingeniería no está cuantificado.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base; no se documenta la magnitud de esa pérdida.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo convertido.
- El modelo está restringido a Apple Silicon con MLX; no es directamente utilizable en entornos CUDA sin reconversión.
- La model card incluye promociones comerciales de la aplicación Outlier (descuentos Pro) que no afectan a las características técnicas del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Aplicación Outlier: https://outlier.host/
- Datos de benchmarks del autor: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Qwen3.5-397B-A17B 4-bit (comunidad): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Qwen3.8-27B 4-bit (comunidad): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
