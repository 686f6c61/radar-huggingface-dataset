# Outlier-Ai/Outlier-Quick-26B-MLX-4bit

## Resumen

Outlier Quick 26B (MLX 4-bit) es una conversión a 4 bits en formato MLX del modelo google/gemma-4-26b-a4b-it, un transformer de arquitectura mixture-of-experts (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token. Lo publica Outlier-Ai, el equipo de la aplicación homónima para macOS, y no introduce ningún ajuste fino ni fusión de pesos: es una cuantización directa del modelo base de Google para ejecutarse en Apple Silicon mediante MLX.

Su relevancia radica en que permite ejecutar un modelo MoE de 26B en un Mac con 16 GB de memoria unificada como mínimo, con un tamaño de descarga de 15,61 GB, sin conexión a la nube. El modelo conserva las capacidades de conversación, razonamiento con modo de pensamiento (etiquetas think), tool calling y multilingüismo (15 idiomas declarados) del modelo original. La licencia es Apache 2.0, la del modelo base.

La ficha se basa exclusivamente en la información pública de Hugging Face y en los datos declarados por el autor; no se han verificado de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), base google/gemma-4-26b-a4b-it |
| Parametros totales | 26B (aprox., segun nombre y base model) |
| Parametros activos | ~4B por token (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, `4bit`) |
| Idiomas soportados | 15: en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un mixture-of-experts derivado de Gemma 4 26B-A4B en su variante instruct (`google/gemma-4-26b-a4b-it`), con un total aproximado de 26.000 millones de parámetros y unos 4.000 millones activos por token. Esta relación de activación permite un coste de cómputo por token propio de un modelo mucho más pequeño que el total de parámetros almacenados.

No hay información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación) en la información disponible. La conversión de Outlier-Ai es únicamente una cuantización a 4 bits con la librería MLX; la model card indica explícitamente que no hay fine-tune ni merge y que el modelo es trabajo de los autores del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno (`chat`, `conversational`).
- Razonamiento con modo de pensamiento (`thinking`, `reasoning`), mediante etiquetas think en el prompt/formato del modelo.
- Tool calling y function calling (`tool-use`, `function-calling`).
- Capacidad multilingüe en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución completamente local y offline en Apple Silicon (`no-cloud`, `private-ai`, `on-device`).
- Integración con la aplicación Outlier para Mac y carga directa mediante `mlx-lm`.
- No se declaran capacidades de visión, audio ni de agentes multi-paso complejos; no hay información al respecto.

## Casos de uso

- Asistente de chat privado en macOS: el modelo puede ejecutarse en local con `mlx-lm` o con la app de Outlier sobre Apple Silicon con 16 GB de memoria unificada, lo que permite conversaciones con datos que no salen del dispositivo.
- Soporte multilingüe en escritorio: al cubrir 15 idiomas, se puede usar como asistente de redacción o traducción local en español, francés, alemán, japonés, etc., sin depender de servicios en la nube.
- Automatización con tool calling en aplicaciones de escritorio: su soporte de function calling permite conectar el modelo a herramientas locales (calendario, correo, scripts) en un asistente personal dentro de una app nativa de macOS.
- Generación de código asistida en un flujo de desarrollo local: para autocompletado y explicación de código con privacidad de repositorio, aunque no está validado para tareas de resolución de problemas de software complejos (ver benchmarks: 0/50 en SWE-bench Verified).
- Prototipado de asistentes conversacionales sin coste de nube: para equipos que desarrollan en Mac y quieren iterar sobre prompts y plantillas de razonamiento con el modo thinking sin gastar créditos de API.
- Investigación sobre cuantización 4-bit: sirve como referencia reproducible de cuantización MLX de un MoE de 26B, ya que el autor publica las cifras de MMLU sobre una muestra pequeña.
- Evaluación interna de infraestructura edge-ai: permite medir latencia y consumo de memoria unificada en portátiles Apple para decidir si un modelo MoE de este tamaño es viable como componente local.

## Benchmarks y rendimiento

| Test | Resultado | Metodo |
|---|---|---|
| MMLU | 81,0 % (162/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24; no verificado |
| HumanEval | No medido | — |
| SWE-bench Verified | 0 % (0/50) | Muestra aleatoria de 50 tareas (semilla 42), a ciegas, build 1.11.788; todos los parches vacíos |

Nota: el autor advierte que con n=200 el resultado de MMLU puede variar hasta 7 puntos en cualquier dirección. Las mediciones se hicieron sobre una build anterior a la aplicación distribuida actualmente y no se han repetido.

## Requisitos de hardware

- Memoria unificada mínima declarada: 16 GB en Apple Silicon (serie M1, M2, M3, M4).
- Tamaño de descarga: 15,61 GB (pesos MLX 4-bit en safetensors).
- GPUs no Apple: el formato MLX está diseñado para Metal en Apple Silicon; no hay información de ejecución en GPUs NVIDIA/AMD.
- Cabe en MacBook Air, MacBook Pro, Mac mini y Mac Studio con 16 GB o más de memoria unificada.
- Opciones de despliegue: aplicación Outlier para Mac (`brew install --cask outlier-host/tap/outlier`) o `mlx-lm` (`python -m mlx_lm.generate --model Outlier-Ai/Outlier-Quick-26B-MLX-4bit ...`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Quick 26B (MLX 4-bit) | 26B totales / ~4B activos | no disponible | MMLU 81,0 % (n=200) | Apache 2.0 | Hugging Face + app Outlier |
| Outlier Nano 4B (MLX 4-bit) | ~4B | no disponible | no disponible | no disponible | Hugging Face |
| Outlier Lite 9B (MLX 4-bit) | ~9B | no disponible | no disponible | no disponible | Hugging Face |
| Outlier Core 27B (MLX 4-bit) | ~27B | no disponible | no disponible | no disponible | Hugging Face |
| google/gemma-4-26b-a4b-it | 26B / ~4B activos | no disponible | no disponible | Apache 2.0 | modelo base |

No hay datos públicos de benchmarks de los modelos comparables en la información disponible; la comparativa se limita a tamaño, familia, licencia y disponibilidad.

## Limitaciones y advertencias

- La cuantización a 4 bits puede degradar la precisión frente al modelo base en tareas de razonamiento o código; no se publican comparativas cuantizado vs. base.
- El resultado de MMLU se basa en una muestra de 200 preguntas y el autor reconoce un margen de error de hasta 7 puntos; la métrica figura como no verificada.
- SWE-bench Verified da 0 % (0/50) con parches vacíos: no es adecuado para resolución autónoma de incidencias de software.
- No hay datos de contexto máximo declarados; no se debe asumir una ventana mayor a la del modelo base.
- Riesgo de alucinación no evaluado en la información disponible.
- Sesgos: no se documentan; hereda los del modelo base Gemma 4.
- Licencia Apache 2.0 permite uso comercial, pero la model card aclara que el modelo es trabajo de los autores del base model y que Outlier solo realizó la conversión.
- Requiere Apple Silicon con Metal; no es portable a CUDA sin reconversión.
- Las cifras publicadas corresponden a una build anterior de la aplicación y no se han reejecutado en la versión actual.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Aplicación Outlier: https://outlier.host/
- Benchmarks Outlier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
