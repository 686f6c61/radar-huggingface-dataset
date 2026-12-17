# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT

## Resumen

Llama-3.2-3B-Instruct-Alpaca-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario sympo-paper como parte del trabajo de investigacion "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre los datos de comparacion de Alpaca generados por GPT-4 (GPT-4-LLM, `comparison_data_v2.json`), usando como objetivos las respuestas preferidas de cada par.

Se trata de un modelo de 3.212.749.824 parametros con arquitectura transformer decoder-only de la familia Llama 3.2, orientado a generacion de texto conversacional. Su relevancia es fundamentalmente metodologica: sirve como punto de partida o linea base en experimentos de optimizacion de politicas con preferencias ruidosas, no como un modelo de proposito general para produccion. El repositorio ocupa 6,4 GB y se distribuye en formato safetensors compatible con transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct y se ajusta mediante SFT sobre las respuestas preferidas de los pares de comparacion de Alpaca. Los datos provienen de `comparison_data_v2.json` de GPT-4-LLM: tres respuestas de distintos modelos a cada instruccion de Alpaca, puntuadas por GPT-4; se forma el par preferencia con la respuesta mejor y peor puntuada (descartando empates) y se reservan 2.000 prompts como split de test. Los hiperparametros reportados son 1 epoca, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud maxima 512 y longitud maxima de prompt 256, precision bfloat16 y semilla 0.

No se reportan innovaciones arquitectonicas propias: el interes tecnico reside en el marco de entrenamiento del paper asociado (perdidas simetricas para optimizacion de politicas con preferencias ruidosas), del que este checkpoint actua como referencia SFT. El tokenizador conserva la plantilla de chat de Llama 3 con la que se entreno el modelo base.

## Capacidades

- Generacion de texto conversacional en formato chat (plantilla Llama 3).
- Razonamiento y respuesta a instrucciones heredados del modelo base Llama-3.2-3B-Instruct.
- Generacion de codigo y matematicas basicas (capacidades del modelo base, no verificadas especificamente en este fine-tune).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el pipeline declarado es text-generation.

## Casos de uso

- Linea base en experimentos de preferencia ruidosa: el checkpoint sirve como referencia SFT frente a metodos de optimizacion de politicas (DPO, SymPO) en el codigo del paper, permitiendo medir la ganancia de metodos robustos al ruido en etiquetas.
- Reproduccion de resultados academicos: con los hiperparametros y el split documentados (semilla 0, 2.000 prompts de test) se puede reproducir el punto de partida de los experimentos del paper.
- Evaluacion de tecnicas de alineacion en modelos pequenos: al ser un 3B, permite iterar rapidamente en GPUs de consumo para estudiar efectos de SFT, DPO y variantes con perdidas simetricas.
- Generacion de respuestas instructivas en entornos de bajo recursos: un modelo de 3,2B en bfloat16 (aproximadamente 6,4 GB de pesos) cabe en GPUs consumer de 8-12 GB con cuantizacion o en 16 GB sin ella, adecuado para prototipos de asistentes conversacionales.
- Investigacion sobre calidad de datos sinteticos: permite analizar como el filtrado por puntuacion GPT-4 (pares mejor/peor, descarte de empates) afecta al comportamiento del modelo ajustado.
- Punto de partida para ajustes posteriores: al mantener la plantilla de chat de Llama 3 y la licencia llama3.2, puede reutilizarse como inicializacion en pipelines de fine-tuning adicionales dentro de los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (pesos de 3,21B parametros); en cuantizacion de 8 bits alrededor de 3,5-4 GB y en 4 bits alrededor de 2-2,5 GB (estimaciones teoricas, no reportadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para inferencia local sin cuantizar.
- Cabe en GPU consumer: si, en GPUs de 8 GB o mas con cuantizacion (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070); en 16 GB o mas sin cuantizar.
- Opciones de despliegue: transformers (snippet incluido en la model card con `torch_dtype="bfloat16"`), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y el codigo del paper (`python -m train.sample sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT ...`). Otras opciones como vLLM, llama.cpp u Ollama no estan confirmadas en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | no disponible | sin benchmarks publicados | llama3.2 | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | no disponible en la informacion proporcionada | modelo base de referencia de Meta | llama3.2 | Hugging Face (oficial) |
| Alternativas de ~3B ajustadas con SFT/DPO | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Llama 3.2 y de datos Alpaca generados por GPT-4, hereda los sesgos del modelo base y de los datos sinteticos.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo de 3B ajustado con SFT, por lo que la fiabilidad factual no esta garantizada.
- Limitaciones de contexto o idioma: no se reportan idiomas soportados; el entrenamiento SFT uso longitud maxima 512 y prompt maximo 256, lo que puede degradar el rendimiento en prompts muy largos respecto al modelo base.
- Restricciones de licencia: uso sujeto a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; es necesario revisar `LICENSE.txt` y `USE_POLICY.md` antes de uso comercial.
- Caveats para produccion: el modelo se publica como artefacto de investigacion (0 descargas y 0 likes en el momento de la consulta), sin evaluaciones de seguridad ni de calidad publicadas; no esta pensado como modelo de produccion sin validacion adicional.
- El ajuste SFT sobre respuestas preferidas no incorpora necesariamente optimizacion de preferencias completa (DPO/RLHF), por lo que su comportamiento conversacional puede diferir del modelo base en tareas de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo del paper (GitHub): https://github.com/nissymori/SymPO
- Datos Alpaca de GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
