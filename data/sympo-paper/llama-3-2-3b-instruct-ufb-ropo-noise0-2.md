# sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-ROPO-noise0.2 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, desarrollado por el equipo del paper SymPO (Soichiro Nishimori, Yu-Jie Zhang, Thanawat Lodkaew y Masashi Sugiyama) y publicado por el usuario sympo-paper en Hugging Face. Se trata de un modelo de 3.212.749.824 parametros orientado a generacion de texto conversacional, derivado de una inicializacion SFT (Llama-3.2-3B-Instruct-UFB-SFT) y optimizado mediante ROPO, un metodo de optimizacion de preferencias disenado para robustez frente a ruido en las etiquetas.

Su relevancia es fundamentalmente metodologica: sirve como artefacto reproducible para evaluar el paper "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre el split `train_prefs` de UltraFeedback binarizado, con un 20% de las etiquetas de preferencia invertidas aleatoriamente (seed 0) para simular ruido de anotacion. La arquitectura subyacente es la de Llama 3.2 3B (transformer decoder-only denso, licencia Llama 3.2 Community License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la ficha; la configuracion de entrenamiento usa max length 512 y max prompt length 256 (la ventana nativa de Llama 3.2 3B es de 128K tokens segun el modelo base, pero no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, tipicamente bfloat16) |
| Idiomas soportados | no disponible en la model card; hereda los del modelo base Llama 3.2 (multilingue oficial: 8 idiomas) |
| Licencia | Llama 3.2 Community License (Copyright Meta Platforms, Inc.) |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se inicializa desde el checkpoint SFT `sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT`. Sobre esa base se aplica el metodo ROPO (con hiperparametro alpha = 14 y beta = 0,1), una variante de optimizacion de preferencias derivada del marco DPO que emplea perdidas simetricas para ser robusta frente a etiquetas de preferencia ruidosas. El dataset de entrenamiento es `HuggingFaceH4/ultrafeedback_binarized` (split `train_prefs`), al que se le ha introducido ruido sintetico: en el 20% de los pares de entrenamiento, las etiquetas chosen y rejected se intercambian de forma independiente con probabilidad 0,2 (seed 0).

La configuracion de entrenamiento reportada es: 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, max length 512 y max prompt length 256, precision bfloat16 y seed 0. No se reportan innovaciones arquitectonicas propias: el interes tecnico reside en la funcion de perdida (ROPO) y en el protocolo de evaluacion con ruido controlado, no en cambios estructurales del transformer. No se menciona uso de RLHF adicional, DPO estandar ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato chat, con la plantilla de chat de Llama 3 que el tokenizer conserva.
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas en la model card).
- Soporte multilingue heredado del modelo base Llama 3.2 (la model card no detalla idiomas).
- Capacidad de tool calling / function calling: no documentada en la model card para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente.
- No se mencionan modos de pensamiento (etiquetas think), vision, audio ni otras modalidades.

## Casos de uso

- Investigacion academica sobre robustez a ruido en optimizacion de preferencias: el checkpoint permite reproducir los experimentos del paper SymPO y comparar ROPO frente a DPO/IPO en condiciones de ruido del 20%, ejecutando el pipeline del repositorio `nissymori/SymPO` con `python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.2`.
- Evaluacion de alineacion con modelos pequenos: sirve como baseline de 3B parametros para medir como afecta el ruido de etiquetas a la calidad de las respuestas en tareas de instruccion, con coste de inferencia reducido.
- Prototipado de asistentes conversacionales ligeros: al conservar la plantilla de chat de Llama 3, puede desplegarse en entornos de desarrollo con una sola GPU consumer para probar flujos conversacionales antes de pasar a modelos mayores.
- Generacion de respuestas en pipelines de investigacion de RLHF: util como policy de referencia o checkpoint intermedio en estudios que comparan metodos de optimizacion de preferencias con distintos niveles de ruido (0%, 10%, 20%, etc.).
- Estudio de sesgos y degradacion por ruido: el checkpoint con 20% de etiquetas invertidas permite analizar empíricamente como se manifiestan los efectos del ruido en la salida del modelo frente al checkpoint SFT o a variantes sin ruido.
- Docencia y demostraciones de metodos de alineacion: el modelo es un ejemplo concreto y reproducible de como una perdida simetrica (ROPO) modifica el comportamiento de un modelo de 3B frente a un ajuste SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (pesos completos, repo de 6,4 GB); en cuantizacion de 8 bits alrededor de 3,5 GB y en 4 bits alrededor de 2 GB (estimaciones basadas en el numero de parametros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia en bfloat16 a gran escala; RTX 4090 o RTX 3090 sobradas para bfloat16 en una sola tarjeta.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas de 4-6 GB con cuantizacion 4 u 8 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference` presente en el Hub) y endpoints compatibility; llama.cpp, Ollama o vLLM no estan documentados para este checkpoint, aunque al ser un modelo Llama 3.2 3B estandar son compatibles en la practica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.2 | 3,21B | no disponible (base: 128K) | ROPO con 20% ruido en etiquetas | Llama 3.2 Community License | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21B | no disponible (base: 128K) | SFT sobre UltraFeedback | Llama 3.2 Community License | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K | RLHF/DPO oficial de Meta | Llama 3.2 Community License | Hugging Face |
| Qwen2.5-3B-Instruct | ~3,1B | 32K (128K en variantes) | SFT + DPO | Apache 2.0 | Hugging Face |

La comparativa mas directa es con el checkpoint SFT del mismo equipo y con el Llama-3.2-3B-Instruct original: los tres comparten arquitectura y licencia, y difieren unicamente en el metodo de alineacion. Frente a alternativas como Qwen2.5-3B-Instruct, la ventaja de este checkpoint no es el rendimiento bruto sino la reproducibilidad del protocolo con ruido etiquetado.

## Limitaciones y advertencias

- El modelo se ha entrenado deliberadamente con un 20% de etiquetas de preferencia invertidas; su calidad de alineacion puede ser inferior a la del modelo base Llama-3.2-3B-Instruct en tareas estandar, y no se reportan benchmarks que lo cuantifiquen.
- No se han publicado evaluaciones de sesgos, toxicidad ni tasas de alucinacion para este checkpoint.
- La model card no documenta idiomas soportados ni capacidades de tool calling, agentes o contexto extendido; cualquier uso en produccion deberia validarse empiricamente.
- La licencia Llama 3.2 Community License impone restricciones de uso (incluida la Acceptable Use Policy y obligaciones de atribucion); no es una licencia permisiva tipo Apache o MIT y debe revisarse antes de uso comercial.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; es un artefacto de investigacion sin soporte ni mantenimiento declarado.
- El entrenamiento se realizo con max length 512 y max prompt length 256, por lo que el comportamiento en contextos largos no esta garantizado aunque el modelo base soporte 128K.
- No se proporcionan datos de latencia, throughput ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-ROPO-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de inicializacion: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Repositorio de codigo SymPO: https://github.com/nissymori/SymPO
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
