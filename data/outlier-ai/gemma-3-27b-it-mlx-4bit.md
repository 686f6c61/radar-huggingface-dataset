# Outlier-Ai/gemma-3-27b-it-MLX-4bit

## Resumen

`gemma-3-27b-it-MLX-4bit` es una conversión cuantizada a 4 bits en formato MLX del modelo `google/gemma-3-27b-it`, publicada por Outlier-Ai para ejecutar inferencia local sobre Apple Silicon (M1, M2, M3 y M4). No es un modelo nuevo: hereda arquitectura, pesos y licencia del modelo base de Google, y su aportación es el empaquetado en MLX con cuantización de 4 bits para macOS con Metal.

El modelo resuelve el problema de desplegar un LLM de 27.000 millones de parámetros en un Mac sin depender de la nube, manteniendo capacidades conversacionales, de razonamiento, generación de código y function calling. El repositorio ocupa 15,2 GB y se carga mediante `mlx-lm`, con soporte declarado para 14 idiomas (inglés, alemán, francés, español, italiano, portugués, neerlandés, polaco, rumano, checo, húngaro, sueco, danés y finés).

Es relevante porque las conversiones MLX 4-bit de modelos instruct de gran tamaño son la vía práctica para IA privada y offline en hardware de consumo de Apple, y porque Outlier-Ai publica además una app propietaria (`outlier.host`) que usa conversiones similares, aunque esta conversión concreta no se distribuye con la app.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3 de Google; detalles finos no disponibles en la ficha) |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | en, de, fr, es, it, pt, nl, pl, ro, cs, hu, sv, da, fi |
| Licencia | gemma (heredada de `google/gemma-3-27b-it`) |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base: solo indica que se trata de una conversión cuantizada a 4 bits de `google/gemma-3-27b-it` con relación `quantized` respecto al original. La arquitectura, los datos de entrenamiento, el número de tokens y si hubo RLHF o DPO son los del modelo base de Google, no descritos en esta model card.

La innovación técnica de esta publicación es exclusivamente el pipeline de cuantización a 4 bits en MLX, orientado a Apple Silicon con Metal, y su empaquetado para carga directa con `mlx-lm`. La model card advierte de que las cifras que aparecen en sus experimentos internos no proceden de tests de release, y que esta conversión no se envía dentro de la app Outlier.

## Capacidades

- Generación de texto y conversación multi-turno en modo instruct (`chat`, `conversational`).
- Razonamiento y conocimiento general (el widget de ejemplo incluye una pregunta sobre modelos mixture-of-experts).
- Generación de código y resúmenes técnicos (ejemplo de la model card sobre cuantización 4-bit frente a 8-bit).
- Soporte de tool calling y function calling (etiquetas `function-calling` y `tool-use`).
- Capacidades multilingües en 14 idiomas europeos, incluido el español.
- Ejecución local y offline en macOS sobre Apple Silicon, sin nube.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente privado en un Mac: ejecutar un chat instruct de 27B en local con `mlx-lm` para consultas internas sin enviar datos a servicios externos, aprovechando el soporte multilingüe en español y otras 13 lenguas.
- Automatización de herramientas con function calling: integrar el modelo en un agente local que invoque APIs o scripts del sistema mediante tool calling, con el modelo corriendo en el Mac del desarrollador.
- Resumen y análisis de documentación técnica: usar la ventana de contexto del modelo base (no especificada aquí) para condensar informes, RFC o documentación de proyecto en local.
- Generación de código en estaciones de trabajo Apple: asistencia de programación en editores o scripts CLI que llamen a `mlx_lm.generate`, sin coste por token.
- Prototipado de aplicaciones de IA en edge: validar prompts, flujos de agente y evaluaciones cualitativas en un MacBook antes de mover la carga a un servidor.
- Cumplimiento y privacidad en sectores regulados: procesar texto confidencial (legal, sanitario, financiero) en un equipo controlado por la organización, con la licencia Gemma como marco de uso.
- Educación e investigación: reproducir experimentos de prompting y comparativas de cuantización 4-bit frente a otras precisiones en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de latencia o throughput para esta conversión.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 15,2 GB, por lo que se necesita al menos ese espacio de memoria unificada más margen para el contexto y el runtime de MLX; no se proporciona una cifra oficial de VRAM.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con Metal; la model card etiqueta MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU de consumo Apple: sí, siempre que el equipo tenga memoria unificada suficiente (16 GB es el mínimo ajustado; 24 GB o más da margen para contexto largo).
- Opciones de despliegue: `mlx-lm` (comando `python -m mlx_lm.generate`), y la app Outlier para Mac/Windows como vía alternativa (aunque esta conversión no se distribuye con la app).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/gemma-3-27b-it-MLX-4bit | 27B | No disponible | 4-bit MLX | gemma | Hugging Face, 821 descargas |
| google/gemma-3-27b-it | 27B | No disponible | BF16/FP16 (original) | gemma | Hugging Face (modelo base) |
| Outlier-Ai/gemma-3-4b-it-MLX-4bit | 4B | No disponible | 4-bit MLX | gemma | Hugging Face, 87 descargas |
| Outlier-Ai/Outlier-Core-27B-MLX-4bit | 27B | No disponible | 4-bit MLX | no disponible | Hugging Face, 55 descargas |

La comparativa se limita a conversiones de la misma familia y del mismo autor; no hay datos de rendimiento publicados que permitan comparar calidad entre ellas.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión frente al modelo base en BF16/FP16; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Riesgo de alucinación inherente a los modelos de lenguaje instruct; no hay datos específicos de esta conversión.
- La longitud de contexto no está documentada en la ficha, lo que impide planificar cargas de contexto largo con garantías.
- La licencia `gemma` impone restricciones de uso comercial y obligaciones de atribución; hay que revisar los términos del modelo base antes de desplegar en producción.
- El modelo está empaquetado exclusivamente para MLX/Apple Silicon; no es directamente usable en CUDA, vLLM ni llama.cpp sin reconversión.
- La model card incluye avisos comerciales de la app Outlier y enlaces con parámetros de seguimiento; esta conversión no forma parte de los modelos enviados con la app.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/gemma-3-27b-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- App Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- Conversión gemma-3-4b-it MLX 4-bit: https://huggingface.co/Outlier-Ai/gemma-3-4b-it-MLX-4bit
- Conversión DeepSeek-R1-Distill-Qwen-7B MLX 4-bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Conversión Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Conversión Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Conversión Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
