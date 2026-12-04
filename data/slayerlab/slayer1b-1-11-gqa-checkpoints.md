# SlayerLab/Slayer1B-1.11-GQA-checkpoints

## Resumen

Slayer1B 1.11-GQA es un modelo de lenguaje base de tipo text completion desarrollado por SlayerLab y financiado por Fabryka AI. Se trata de la conversión del modelo Slayer1B 1.10 desde atencion multi-cabeza (MHA) a atencion de consultas agrupadas (GQA), manteniendo las 16 cabezas de consulta y reduciendo las 16 cabezas clave/valor a 4 grupos clave/valor. El repositorio publica los checkpoints intermedios y el final del proceso de uptraining, no un unico modelo empaquetado.

El modelo parte de los pesos de Slayer1B 1.10 en el update 9,530 y se entrena adicionalmente sobre unos 12.500 millones de tokens con contexto de 4.096 tokens, con una mezcla del 70% de ingles y 30% de polaco que incluye matematicas, codigo y texto web nuevo en ambos idiomas. El checkpoint final (update 11.920) se publica junto a checkpoints intermedios cada 1.000 updates desde el 4.000.

Es relevante porque documenta de forma transparente el proceso de conversion MHA a GQA con criterios de aceptacion fijados de antemano (cotas de confianza sobre BoolQ y bits por byte en lectura), y porque publica pesos en float32 con codigo de carga y checksums verificables. El autor advierte que, hasta que un checkpoint cumpla esos limites, el modelo MHA 1.10 sigue siendo el recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con grouped-query attention (16 cabezas de consulta, 4 grupos clave/valor) |
| Parametros totales | 948.083.731 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; extension a 32.768 planificada como etapa posterior |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), con tokenizer.json, load_slayer.py, train_gpt_ref_r23.py y SHA256SUMS por checkpoint |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de aproximadamente 948 millones de parametros en float32. La innovacion principal es la sustitucion de la atencion multi-cabeza por grouped-query attention: se conservan las 16 cabezas de consulta y se agrupan las 16 cabezas clave/valor originales en 4 grupos, lo que reduce el coste de memoria de la cache KV en inferencia. El tokenizer es Slayer v6 con 32.768 tokens, donde el id 0 corresponde a fin de texto.

El uptraining se realizo sobre el mismo corpus que llevo al modelo MHA 1.10 del update 9.530 al 21.450, unos 12.500 millones de tokens (70% ingles, 30% polaco; matematicas, codigo y texto web nuevo). Cada update equivale a 1.048.576 tokens y el entrenamiento finalizo en el update 11.920 el 2 de diciembre de 2026. Los criterios de aceptacion se fijaron antes de la ejecucion: en BoolQ balanceado la cota inferior del 95% de la diferencia frente a MHA 9.530 debe superar −1 punto, y en lectura la cota superior debe quedar por debajo de +0.003 bits por byte, por separado en ingles y polaco. El checkpoint final tambien se compara con MHA 21.450. No se menciona RLHF ni DPO; se trata de un modelo base, no de un modelo de chat.

## Capacidades

- Generacion de texto y text completion en ingles y polaco.
- Razonamiento basico y resolucion de problemas matematicos, dado que el corpus de entrenamiento incluye matematicas.
- Generacion de codigo, al haberse entrenado con datos de codigo.
- Modelado de lenguaje medido en bits por byte sobre lectura en ingles y polaco.
- Respuesta a preguntas de comprension lectora tipo BoolQ.
- No dispone de modo chat, tool calling, function calling, capacidades de agente, vision ni audio segun la informacion disponible.

## Casos de uso

- Completado de texto en polaco e ingles: el modelo puede usarse como base para autocompletado o generacion de texto en aplicaciones editoriales, aprovechando su entrenamiento bilingue con el 30% de datos en polaco.
- Evaluacion de tecnicas de atencion eficiente: sirve como referencia reproducible para estudiar el impacto de GQA frente a MHA, ya que publica checkpoints intermedios y curvas de evaluacion comparables.
- Investigacion sobre uptraining: los checkpoints cada 1.000 updates permiten analizar la evolucion de la perdida y de las metricas durante el reentrenamiento con contexto de 4.096 tokens.
- Generacion de codigo como modelo base: puede afinarse para tareas de autocompletado de codigo en entornos de desarrollo, dado que el corpus incluye datos de codigo.
- Fine-tuning para tareas especificas en polaco: al ser un modelo base con licencia Apache-2.0, es adecuado como punto de partida para ajuste supervisado en dominios como atencion al cliente o documentacion tecnica en polaco.
- Reproducibilidad y auditoria: los paquetes incluyen checksums SHA-256 y codigo de carga, lo que facilita verificar que los pesos corresponden a los evaluados en cada checkpoint.
- Base para extension de contexto: el autor planifica extender el contexto de 4.096 a 32.768 tokens desde el checkpoint final, por lo que el modelo sirve como punto de partida para experimentos de ampliacion de ventana.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card describe los criterios de evaluacion (BoolQ balanceado y bits por byte en lectura en ingles y polaco) y enlaza las curvas de entrenamiento y evaluacion en Track, pero no incluye una tabla con valores concretos de MMLU, HumanEval, GSM8K ni de las metricas citadas.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,8 GB solo para los pesos (948 millones de parametros), mas la memoria de activaciones y cache KV, que con 4 grupos clave/valor es menor que en la version MHA equivalente.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo cabe en GPU de consumo con suficiente VRAM en float32 o tras cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en float32, aunque el dato exacto no se especifica.
- Opciones de despliegue: el autor proporciona load_slayer.py para carga en PyTorch en CPU y modo eval; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slayer1B 1.11-GQA | 948.083.731 | 4.096 | GQA (16 Q, 4 KV) | Apache-2.0 | Pesos en HF (checkpoints) |
| Slayer1B 1.10 (MHA) | no disponible en la informacion | 4.096 | MHA (16 Q, 16 KV) | Apache-2.0 | Pesos en HF, recomendado por el autor |
| Slayer1B 1.10 (MHA, update 21.450) | no disponible en la informacion | 4.096 | MHA | Apache-2.0 | Referencia de comparacion en la model card |

La model card no incluye comparaciones con modelos de otros autores; solo compara internamente con las variantes MHA del propio Slayer1B 1.10.

## Limitaciones y advertencias

- Es un modelo base de text completion, no un modelo de chat; no esta alineado para conversacion ni sigue instrucciones de forma fiable.
- El autor indica que, hasta que un checkpoint cumpla los limites de aceptacion fijados, el modelo MHA 1.10 sigue siendo el recomendado, lo que sugiere que la conversion a GQA puede no estar a la par en calidad.
- Cobertura linguistica limitada a polaco e ingles; el rendimiento en otros idiomas no esta documentado.
- Contexto de entrenamiento de solo 4.096 tokens; la extension a 32.768 esta planificada pero no completada.
- Riesgo de alucinacion inherente a los modelos de lenguaje base, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias licencias descritas en las data cards enlazadas.
- El checkpoint step-10000 no existe por una preempcion de la maquina; los demas checkpoints estan completos.
- El repositorio ocupa 30,3 GB y contiene multiples checkpoints, no un unico paquete de modelo.

## Enlaces

- Repositorio de checkpoints: https://huggingface.co/SlayerLab/Slayer1B-1.11-GQA-checkpoints
- Modelo base Slayer1B 1.11-GQA: https://huggingface.co/SlayerLab/Slayer1B-1.11-GQA
- Checkpoints de Slayer1B 1.10 (punto de partida): https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints/tree/0d58660fa0e0e3498ad1f615f7a60f632cdd3698/step-09530
- Data card de 1.11-GQA: https://huggingface.co/datasets/SlayerLab/Slayer1B-1.11-GQA-data
- Dataset Slayer1B: https://huggingface.co/datasets/SlayerLab/Slayer1B-Dataset
- Curvas de entrenamiento y evaluacion en Track: https://track.fabryka.ai/run/577fd5f4-b687-5caf-98f9-75504001d96e
