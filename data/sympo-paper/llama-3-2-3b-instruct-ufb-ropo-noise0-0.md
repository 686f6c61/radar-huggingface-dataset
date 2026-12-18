# sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.0

## Resumen

Llama-3.2-3B-Instruct-UFB-ROPO-noise0.0 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el grupo de investigacion sympo-paper (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama) como parte del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo aplica ROPO, un metodo de optimizacion de preferencias basado en perdidas simetricas, sobre el conjunto de datos UltraFeedback binarizado sin ruido de etiquetas (configuracion de referencia del articulo).

El modelo parte del checkpoint SFT intermedio `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT` y ejecuta una epoca de entrenamiento con hiperparametros concretos: α = 14, β = 0.1, learning rate de 5e-6, batch size de 64 y precision bfloat16. Su relevancia radica en ser el punto de comparacion "limpio" (sin ruido de etiquetas) para evaluar la robustez de metodos de optimizacion de preferencias frente a preferencias ruidosas, un problema habitual en datos de feedback humano.

Al estar construido sobre Llama 3.2 3B Instruct, hereda la arquitectura transformer decoder-only de Meta, una ventana de contexto de 128 000 tokens y la plantilla de chat oficial de Llama 3, con licencia Llama 3.2 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3 212 749 824 (aproximadamente 3,2 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de llama.cpp/GGUF al ser pesos safetensors en bfloat16 |
| Idiomas soportados | no disponible en la model card; Llama 3.2 declara soporte oficial para ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer decoder-only Llama-3.2-3B-Instruct, inicializado desde el checkpoint SFT `Llama-3.2-3B-Instruct-UFB-SFT`. Sobre esa base se aplica ROPO (α = 14, β = 0.1), un metodo de optimizacion de preferencias derivado de perdidas simetricas propuesto en el articulo de TMLR 2026. El entrenamiento se realiza sobre la particion `train_prefs` de `HuggingFaceH4/ultrafeedback_binarized`, sin inyeccion de ruido en las etiquetas (noise = 0.0), durante 1 epoca, con AdamW, learning rate 5e-6, 150 pasos de warmup, batch size 64, longitud maxima de 512 tokens y longitud maxima de prompt de 256 tokens, en precision bfloat16 y semilla 0.

La innovacion tecnica del trabajo es el uso de perdidas simetricas para hacer robusta la optimizacion de politicas frente a preferencias ruidosas. Este checkpoint concreto actua como control sin ruido, permitiendo medir el efecto del ruido en variantes equivalentes del mismo metodo. No se documentan innovaciones de inferencia como decodificacion especulativa ni atencion lineal; el modelo conserva la arquitectura y el tokenizador originales de Llama 3.2, incluida la plantilla de chat de Llama 3.

## Capacidades

- Generacion de texto conversacional en formato chat con la plantilla oficial de Llama 3.
- Razonamiento general y respuesta a instrucciones, heredados de Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas, propias de la familia Llama 3.2 Instruct.
- Capacidad de seguir instrucciones multi-turno dentro de la ventana de contexto de 128 000 tokens.
- Soporte multilingue segun la declaracion oficial de Llama 3.2 (ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes), aunque la model card no detalla evaluaciones por idioma.
- No se documenta soporte explicito de tool calling, function calling, agentes o modo de razonamiento extendido en la model card.
- No dispone de capacidades de vision ni audio (el modelo base es solo texto).

## Casos de uso

- Investigacion en optimizacion de preferencias: el checkpoint sirve como referencia sin ruido para comparar la robustez de ROPO frente a variantes con ruido de etiquetas en UltraFeedback, usando el codigo de `nissymori/SymPO`.
- Reproduccion de experimentos academicos: permite regenerar las curvas de recompensa y win-rate del articulo TMLR 2026 con la configuracion exacta (α = 14, β = 0.1, semilla 0).
- Evaluacion de metodos de RLHF/DPO alternativos: al estar inicializado desde un SFT intermedio conocido, se puede usar como punto de partida controlado para comparar nuevos algoritmos de optimizacion de preferencias.
- Asistente conversacional ligero en local: con 3,2 mil millones de parametros y cuantizacion de 4 bits cabe en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB o superiores), adecuado para prototipos de chat en ingles o espanol.
- Generacion de respuestas en pipelines de evaluacion automatica: su formato chat compatible con transformers y text-generation-inference facilita integrarlo en harnesses de benchmarking como lm-evaluation-harness.
- Analisis de sesgo en datos de preferencia: comparar sus respuestas con las de la variante con ruido permite estudiar como el ruido en las etiquetas afecta al estilo y la verbosidad de las respuestas generadas.
- Fine-tuning posterior en dominios concretos: al ser un checkpoint intermedio con licencia Llama 3.2, se puede continuar entrenando con LoRA o QLoRA para tareas especificas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones de win-rate frente a otros modelos; solo describe la configuracion de entrenamiento y remite al articulo de TMLR 2026 para los resultados experimentales.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM.
- VRAM estimada con cuantizacion de 4 bits (GGUF Q4_K_M): alrededor de 2-2,5 GB de pesos, viable en GPUs de 4-6 GB.
- GPUs recomendadas: NVIDIA A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en bfloat16 sin problemas; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para inferencia cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y desde 6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag `text-generation-inference` en el Hub), vLLM, llama.cpp y Ollama mediante conversion a GGUF, y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-UFB-ROPO-noise0.0 | 3,2 B | 128 000 | ROPO sobre UltraFeedback sin ruido | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 000 | RLHF oficial de Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,2 B | 128 000 | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 768 | SFT + RLHF | Apache 2.0 | Hugging Face (Qwen) |

La comparativa se limita a parametros, contexto y licencia porque no hay datos de rendimiento publicados para este checkpoint. Frente a Llama-3.2-3B-Instruct, la diferencia es el algoritmo de alineamiento (ROPO en lugar de RLHF de Meta); frente al checkpoint SFT, anade la etapa de optimizacion de preferencias; frente a Qwen2.5-3B-Instruct, este modelo ofrece mayor contexto (128 000 frente a 32 768 tokens) pero una licencia mas restrictiva.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Riesgo de alucinacion inherente a un modelo de 3,2 mil millones de parametros; no se han publicado evaluaciones de fidelidad factual.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; al heredar de Llama 3.2, arrastra los sesgos del modelo base y de UltraFeedback.
- El entrenamiento se limita a 1 epoca con longitud maxima de 512 tokens; el comportamiento en contextos muy largos (hasta 128 000 tokens) no esta validado para este checkpoint.
- La licencia Llama 3.2 Community License impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales), obligaciones de atribucion y cumplimiento de la Acceptable Use Policy; no es una licencia permisiva tipo Apache 2.0.
- El modelo esta orientado a experimentos de optimizacion de preferencias; no se recomienda su uso directo como asistente general sin evaluacion previa frente al Llama-3.2-3B-Instruct original.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling.
- Los idiomas soportados no se detallan en la model card; las capacidades multilingues son las heredadas de Llama 3.2 y no estan verificadas para este ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Articulo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
