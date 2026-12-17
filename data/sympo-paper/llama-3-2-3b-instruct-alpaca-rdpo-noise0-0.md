# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.0

## Resumen

Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.0 es un ajuste fino de `meta-llama/Llama-3.2-3B-Instruct` publicado por el grupo `sympo-paper` como parte del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se inicializa desde un punto de control SFT intermedio (`Llama-3.2-3B-Instruct-Alpaca-SFT`) y se entrena con la variante rDPO de una pérdida simétrica para optimización de preferencias, en el escenario de ruido de etiquetas nulo (ε = 0), donde la pérdida coincide exactamente con DPO estándar.

Se trata de un modelo de 3.212.749.824 parámetros con arquitectura transformer Llama 3.2 y ventana de contexto de 128 000 tokens heredada del modelo base de Meta. Su relevancia es fundamentalmente metodológica: sirve como referencia experimental limpia (sin ruido en las preferencias) para comparar frente a las variantes con ruido del mismo estudio, y demuestra cómo aplicar pérdidas simétricas en la optimización de políticas con preferencias ruidosas.

El entrenamiento utiliza los datos de comparación de Alpaca de GPT-4-LLM (`comparison_data_v2.json`), con 2 000 prompts reservados como conjunto de test. El modelo se distribuye bajo la Llama 3.2 Community License y en formato safetensors, listo para su uso con `transformers` y con el template de chat de Llama 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens (heredada de Llama 3.2-3B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Llama 3.2 soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | Llama 3.2 Community License (con Llama 3.2 Acceptable Use Policy) |
| Formato de pesos | safetensors (repo de 6.4 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Llama 3.2, con 3.212.749.824 parámetros y 128 000 tokens de contexto máximo. Se inicializa desde `sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT`, un punto de control intermedio obtenido tras un ajuste supervisado sobre datos Alpaca, y se entrena posteriormente con rDPO, una variante de DPO derivada de una pérdida simétrica para optimización de políticas con preferencias ruidosas. En esta configuración concreta el ruido de etiquetas es nulo (ε = 0), por lo que la pérdida aplicada coincide con la de DPO estándar y el modelo actúa como línea base sin ruido del estudio.

Los hiperparámetros del entrenamiento son: β = 0.1, 1 época, learning rate 5e-6, 150 pasos de warmup, optimizador AdamW, batch size 64, longitud máxima 512 tokens (prompt máximo 256), precisión bfloat16 y semilla 0. Los datos provienen de `comparison_data_v2.json` del proyecto GPT-4-LLM: para cada instrucción de Alpaca se comparan las respuestas de tres modelos puntuadas por GPT-4, formando el par de preferencia con la respuesta mejor y peor puntuada (los empates se descartan). Se reservan 2 000 prompts como split de test mediante `train/make_alpaca_split.py`. La innovación técnica principal es el uso de pérdidas simétricas para robustecer la optimización de preferencias frente a ruido en las etiquetas, aunque en esta variante concreta el ruido es cero.

## Capacidades

- Generación de texto conversacional en formato chat, con el template de Llama 3 conservado en el tokenizer.
- Razonamiento de un solo turno y multi-turno heredado de Llama-3.2-3B-Instruct.
- Generación de código y resolución de problemas matemáticos básicos, capacidades heredadas del modelo base.
- Soporte de tool calling / function calling heredado de Llama 3.2 Instruct.
- Capacidades multilingües limitadas a las del modelo base (8 idiomas oficiales de Llama 3.2).
- No dispone de modo de razonamiento explícito (etiquetas think), visión, audio ni otras modalidades.
- El ajuste con rDPO sobre pares de preferencia de Alpaca refuerza la alineación con preferencias humanas simuladas por GPT-4.

## Casos de uso

- Línea base experimental en investigación sobre optimización de preferencias: el modelo sirve como referencia sin ruido (ε = 0) para comparar frente a variantes con ruido de etiquetas del mismo estudio, permitiendo medir el impacto del ruido en la alineación.
- Reproducción de resultados del artículo SymPO: con el código `nissymori/SymPO` se puede cargar el modelo directamente y reproducir las evaluaciones del paper sobre el split de test de 2 000 prompts.
- Ajuste fino posterior sobre preferencias: al estar inicializado desde un checkpoint SFT y entrenado con DPO, es un punto de partida adecuado para experimentos adicionales de RLHF/DPO sobre dominios específicos.
- Asistente conversacional ligero en entornos con recursos limitados: con 3.2B parámetros en bfloat16 (unos 6.4 GB de pesos) cabe en GPUs de consumo de 8-12 GB con cuantización, útil para prototipos de chat.
- Evaluación de robustez de métodos de alineación: comparar sus respuestas frente a las de las variantes con ruido del mismo grupo permite analizar cómo el ruido en las preferencias afecta a la calidad de las respuestas.
- Generación de código y tareas de instrucción general en pipelines de investigación: hereda las capacidades de Llama-3.2-3B-Instruct y puede integrarse en `transformers` o TGI para experimentos de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 6.4 GB en bfloat16 (solo pesos); en torno a 7-8 GB con overhead de activaciones y KV cache para contextos moderados.
- En cuantización de 8 bits: aproximadamente 3.5-4 GB; en 4 bits: aproximadamente 2-2.5 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en bfloat16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bfloat16 y en tarjetas de 6-8 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; también es compatible con llama.cpp/Ollama/vLLM tras conversión a los formatos correspondientes, aunque el autor no publica pesos GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.0 | 3.2B | 128 000 | Llama 3.2 Community License | Ajuste DPO sin ruido sobre Alpaca; referencia experimental del paper SymPO |
| meta-llama/Llama-3.2-3B-Instruct | 3.2B | 128 000 | Llama 3.2 Community License | Modelo base oficial de Meta; alineación RLHF general |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3.2B | 128 000 | Llama 3.2 Community License | Checkpoint SFT intermedio del que parte este modelo |
| Variantes con ruido del mismo grupo (RDPO-noise>0) | 3.2B | 128 000 | Llama 3.2 Community License | Mismo método con ruido de etiquetas inyectado; comparación directa del estudio |

## Limitaciones y advertencias

- Modelo de investigación: 0 descargas y 0 likes en el Hub en el momento de la ficha; no hay evidencia de uso en producción ni evaluaciones independientes.
- Riesgo de alucinación heredado de Llama-3.2-3B-Instruct, acentuado por el ajuste sobre preferencias generadas por GPT-4 en lugar de anotadores humanos.
- Sesgos conocidos: los datos Alpaca de GPT-4-LLM tienen sesgos propios del modelo generador y de las instrucciones de Alpaca, que se trasladan al ajuste.
- Limitaciones de contexto: aunque el modelo base soporta 128 000 tokens, el entrenamiento se realizó con longitud máxima de 512 tokens (prompt máximo 256), por lo que el rendimiento en contextos largos no está garantizado.
- Restricciones de licencia: sujeta a la Llama 3.2 Community License y a la Llama 3.2 Acceptable Use Policy; el uso comercial requiere cumplir ambas.
- El checkpoint está pensado como referencia sin ruido (ε = 0); no debe interpretarse como un modelo optimizado para producción, sino como parte de un estudio comparativo.
- Idiomas soportados no documentados en la model card; se asumen los del modelo base, pero no hay evaluación específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-RDPO-noise0.0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Paper (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código: https://github.com/nissymori/SymPO
- Datos GPT-4-LLM: https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
