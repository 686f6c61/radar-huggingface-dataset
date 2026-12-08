# Outlier-Ai/Outlier-Nano-4B-MLX-4bit

## Resumen

Outlier Nano 4B (MLX 4-bit) es una conversión cuantizada del modelo Qwen3.5-4B de Alibaba, publicada por Outlier-Ai como el nivel "Nano" de su aplicación de escritorio para macOS. No se trata de un fine-tune ni de un merge: el autor ha tomado los pesos del modelo base, ha eliminado el codificador de visión (quedando un modelo exclusivamente de texto) y los ha convertido al formato MLX en 4 bits para su ejecución nativa en Apple Silicon. Con 4.205.751.296 parámetros totales y un tamaño de descarga de 2,37 GB, el objetivo es ofrecer inferencia local, privada y sin conexión en Macs con un mínimo de 6 GB de memoria unificada.

La relevancia de esta ficha es doble. Por un lado, documenta un caso práctico de despliegue edge en el ecosistema Apple: cuantización de 4 bits sobre MLX, integración con `mlx-lm` y una app de escritorio que descarga exactamente estos ficheros. Por otro, sirve como referencia de las capacidades reales de un modelo de 4B en la gama Qwen3.5, con soporte declarado de razonamiento (etiquetas think), tool calling y 15 idiomas, incluido el español.

El modelo se distribuye bajo licencia Apache 2.0, la del modelo base, y está pensado para tareas conversacionales, generación de texto y uso de herramientas en local. Los datos de rendimiento publicados son escasos y de muestra pequeña: únicamente un 52,0 % de accuracy en una muestra de 200 preguntas de MMLU, sin resultados de HumanEval ni SWE-bench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), convertido a MLX; sin codificador de visión |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); no se documentan otras variantes en este repo |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es una conversión directa de Qwen/Qwen3.5-4B, un transformer decoder-only denso de aproximadamente 4,2 mil millones de parámetros. Outlier-Ai no ha realizado entrenamiento adicional ni ajuste fino: la model card indica explícitamente "no fine-tune, no merge". La única modificación estructural es la eliminación del codificador de visión del modelo base, de modo que el resultado es text-only.

La innovación técnica reside en la cadena de conversión y despliegue, no en el entrenamiento: pesos cuantizados a 4 bits en formato MLX, optimizados para el framework Metal de Apple Silicon y consumibles directamente con `mlx-lm`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base; esos datos corresponden a la model card original de Qwen3.5-4B, que no se ha proporcionado.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct/chat.
- Razonamiento con modo thinking (etiquetas think), según los tags de la model card.
- Tool calling y function calling, orientado a integración con agentes.
- Soporte multilingüe en 15 idiomas, entre ellos español, inglés, chino, francés, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución 100 % local y offline, sin cloud ni cuenta de usuario en la app.
- Inferencia en Apple Silicon (M1, M2, M3, M4) mediante Metal y MLX.
- Sin capacidades de visión: el codificador visual fue eliminado en la conversión.

## Casos de uso

- Asistente conversacional privado en el escritorio: el modelo puede mantener diálogos multi-turno sin enviar datos a ningún servidor, lo que encaja en entornos con requisitos de confidencialidad (legal, sanidad, investigación) donde no se permite usar APIs en la nube.
- Automatización de tareas con tool calling en local: al soportar function calling, puede invocar scripts, consultar ficheros locales o encadenar acciones en un flujo de agente sobre macOS, sin depender de conectividad.
- Prototipado rápido de aplicaciones LLM en Mac: con `mlx-lm` y una sola línea de comando se puede cargar el modelo para validar prompts, plantillas de chat y esquemas de herramientas antes de migrar a un modelo mayor.
- Generación de texto y resúmenes en editores o herramientas ofimáticas: su tamaño de 2,37 GB y su requisito de 6 GB de memoria unificada permiten integrarlo como servicio local en un MacBook Air o Mac mini para resumir documentos y redactar borradores.
- Soporte multilingüe en atención al cliente de pymes: con 15 idiomas declarados, puede gestionar consultas en español, inglés, francés o portugués desde una única instancia local, reduciendo costes de API.
- Evaluación de modelos pequeños en investigación: sirve como baseline de 4B cuantizado para comparar latencia, calidad y comportamiento de razonamiento frente a alternativas en el mismo rango de parámetros.
- Uso educativo y demos sin conexión: en aulas o entornos con red restringida, el modelo puede ejecutarse íntegramente en el portátil del alumno, mostrando el funcionamiento de un LLM sin infraestructura externa.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Test | Resultado | Metodología |
|---|---|---|
| MMLU | 52,0 % (104/200) | Muestra de 200 preguntas, build 1.11.804, 2026-08-24 |
| HumanEval | No medido | - |
| SWE-bench Verified (agéntico) | No medido | - |
| Velocidad de decodificación | 71,7 tok/s | Medido en M1 Ultra el 2026-04-29 |

El propio autor advierte que, con n=200, el dato de MMLU puede desviarse hasta 7 puntos en cualquier dirección, y que la app descargable es una build posterior a la medida, por lo que las cifras no se han vuelto a ejecutar sobre ella. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima: 6 GB según la model card; el tag `8gb-mac` sugiere que 8 GB es el objetivo cómodo.
- Tamaño de descarga: 2,37 GB (repo de 4,8 GB en Hugging Face).
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4), incluidas variantes Pro, Max y Ultra; no hay soporte CUDA en este repo.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada; no está pensado para GPUs NVIDIA/AMD.
- Despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`) o la app Outlier para macOS (`brew install --cask outlier-host/tap/outlier`).
- Rendimiento: 71,7 tok/s de decodificación medidos en un M1 Ultra; no se dispone de cifras para otros chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Nano 4B (MLX 4-bit) | 4,2 B | No disponible | 4 bits MLX | Apache 2.0 | Hugging Face + app macOS |
| Outlier Lite 9B (MLX 4-bit) | ~9 B (no confirmado) | No disponible | 4 bits MLX | No disponible | Hugging Face + app macOS (free) |
| Outlier Quick 26B (MoE, MLX 4-bit) | ~26 B (no confirmado) | No disponible | 4 bits MLX | No disponible | Hugging Face + app macOS (Pro) |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | FP16/BF16 | Apache 2.0 | Hugging Face |

La comparación con alternativas de otros ecosistemas (Llama, Gemma, Phi en el rango de 4B) no está disponible en la información proporcionada, ya que no se han facilitado sus especificaciones ni resultados bajo las mismas condiciones.

## Limitaciones y advertencias

- Solo texto: la eliminación del codificador de visión impide cualquier tarea multimodal que el modelo base pudiera realizar.
- Solo Apple Silicon: la conversión MLX no es portable a CUDA, ROCm ni CPU x86 sin reconvertir los pesos.
- Muestra de benchmark muy pequeña: el 52,0 % de MMLU procede de 200 preguntas con un margen de error declarado de ±7 puntos; no debe tratarse como una medida fiable de calidad general.
- Sin datos de HumanEval, SWE-bench ni otros benchmarks de código o razonamiento agéntico.
- Riesgo de alucinación inherente a un modelo de 4B: no se han publicado evaluaciones de fidelidad factual ni de tasa de alucinación.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento, que tampoco se detallan.
- Longitud de contexto no especificada: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperación sobre documentos extensos.
- Idiomas declarados por tags, pero sin evaluación publicada por idioma; el rendimiento en español, árabe o tailandés puede ser inferior al de inglés y chino.
- Licencia Apache 2.0 permite uso comercial, pero el autor recuerda que la autoría del modelo corresponde a los autores de Qwen3.5-4B; conviene conservar los avisos de atribución.
- El checkpoint experimental `combined-v1` (mayo de 2026) no ha superado las pruebas de release de la app y no debe usarse en producción; la rama `main` es la conversión probada.
- Las cifras de rendimiento se midieron en una build anterior a la publicada; no se han revalidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- App Outlier para macOS: https://outlier.host/
- Benchmarks por tier: https://outlier.host/data/outlier-tier-benchmarks-2026-08/
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B (MoE): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Plus 397B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.5-397B-A17B-4bit
- Outlier Vision 3.8 27B (conversión comunitaria): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Repositorio `mlx-lm`: https://github.com/ml-explore/mlx-lm
