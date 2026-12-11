# Tonic/halo-kernel-w-sft-gptoss20b

## Resumen

Halo-kernel-w-sft-gptoss20b es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base openai/gpt-oss-20b, desarrollado por el usuario Tonic para la competición White Circle Halo (pista ft-hf, con fecha de corte el 10 de diciembre de 2026). El adaptador se ha entrenado con el script `scripts/training/sft.py` de Halo, empleando r=64, learning rate 1e-4, una época y el modelo base cuantizado en 4-bit NF4, sobre 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`. El entrenamiento se realizó en una RTX 4090 del entorno Daytona.

El propósito declarado del adaptador es el de "kernel-writer", es decir, el ajuste del modelo base para la escritura de kernels (probablemente kernels de cómputo tipo CUDA o similares) dentro del contexto de la competición Halo. Al tratarse de un adaptador PEFT y no de un modelo completo, no redefine la arquitectura subyacente: hereda íntegramente las capacidades, el tokenizador y la ventana de contexto del modelo openai/gpt-oss-20b.

La relevancia de esta ficha es limitada y muy específica: se trata de un artefacto de competición con cero descargas y cero "likes" en el momento de la consulta, sin model card extendida, sin idiomas declarados y sin resultados de benchmarks publicados. Es útil únicamente como referencia para quienes sigan la competición Halo o quieran reproducir el pipeline de SFT con LoRA sobre gpt-oss-20b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer openai/gpt-oss-20b (arquitectura del base: no detallada en la informacion disponible) |
| Parametros totales | No disponible (adaptador LoRA con r=64; el base gpt-oss-20b tiene 20 mil millones según su denominación) |
| Parametros activos | No disponible (el base gpt-oss-20b es un modelo MoE según su nomenclatura, pero el dato no se confirma en la información proporcionada) |
| Longitud de contexto | No disponible (heredada del base openai/gpt-oss-20b) |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4; el adaptador se distribuye en safetensors (precision del adaptador: no disponible) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 aplicado sobre openai/gpt-oss-20b. El entrenamiento consistió en un SFT de una sola época con learning rate 1e-4, utilizando el modelo base cuantizado en 4-bit NF4, lo que permite ajustar un modelo de 20 mil millones de parámetros en una única GPU RTX 4090. El conjunto de datos son 1955 filas verificadas procedentes de `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a la generación de kernels.

No se detalla en la información disponible la composición del dataset más allá del número de filas, ni si hubo etapas de RLHF o DPO posteriores, ni innovaciones técnicas específicas del adaptador. Al ser un LoRA, no modifica la arquitectura del transformer subyacente; únicamente añade matrices de bajo rango entrenables en las capas seleccionadas por el script de entrenamiento.

## Capacidades

- Generación de kernels: el adaptador está especializado, según su nombre y dataset, en la escritura de kernels dentro del contexto de la competición Halo.
- Generación de texto y razonamiento: heredadas del modelo base openai/gpt-oss-20b.
- Código y matemáticas: capacidades del base, presumiblemente reforzadas en el dominio de kernels por el SFT.
- Tool calling / function calling: no confirmado en la información disponible; depende de las capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Generación de kernels de cómputo en el marco de la competición Halo: el adaptador se usaría para producir kernels candidatos a partir de especificaciones, aprovechando el SFT sobre 1955 trayectorias verificadas del dominio.
- Reproducción de experimentos de SFT con LoRA: sirve como referencia para replicar el pipeline (`scripts/training/sft.py`, r=64, lr 1e-4, 4-bit NF4) sobre gpt-oss-20b en una GPU de consumo.
- Investigación sobre ajuste eficiente de modelos de 20B: permite estudiar el efecto de un SFT ligero (una época, ~2k filas) sobre un modelo base grande en una sola RTX 4090.
- Evaluación comparativa dentro de la pista ft-hf: útil para quienes comparen adaptadores de la misma competición con el mismo base y dataset.
- Punto de partida para ajustes posteriores: el adaptador puede servir como inicialización para SFT adicionales o para DPO sobre el mismo dominio de kernels.
- Docencia y divulgación: ejemplo práctico y reproducible de LoRA SFT con cuantización 4-bit NF4 sobre un modelo de 20B en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; al ser un adaptador sobre gpt-oss-20b, los requisitos son los del modelo base. El entrenamiento se realizó con el base en 4-bit NF4 en una RTX 4090 (24 GB), lo que da una referencia práctica del orden de magnitud.
- GPU recomendadas: RTX 4090 (usada en el entrenamiento); para inferencia del base, GPUs con VRAM suficiente según la cuantización elegida (A100, H100 para precisión completa; RTX 4090 o similar para cuantizaciones de 4 bits).
- ¿Cabe en GPU de consumo? El entrenamiento del adaptador sí cupo en una RTX 4090 con base en 4-bit NF4; la inferencia del base completo depende de la cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base openai/gpt-oss-20b y aplicar el adaptador mediante la librería `peft`; opciones de servicio como vLLM, TGI o llama.cpp no están confirmadas para este artefacto en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores comparables de la misma competición ni alternativas equivalentes con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Artefacto de competición: creado para la White Circle Halo Competition con fecha de corte el 10 de diciembre de 2026; su mantenimiento y soporte no están garantizados.
- Sin métricas publicadas: no hay benchmarks, evaluaciones ni resultados de la competición en la información disponible, por lo que su calidad real es desconocida.
- Sin idiomas declarados: no se especifica qué lenguas soporta el adaptador; se asume que hereda las del base, pero no está confirmado.
- Riesgo de alucinación: inherente a los modelos generativos; el SFT sobre un dataset pequeño (1955 filas) no elimina este riesgo y puede incluso acentuarlo en dominios fuera de los kernels.
- Sesgos: no documentados; al no haber model card extendida, no se han evaluado sesgos sociales, de género o culturales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base openai/gpt-oss-20b tiene su propia licencia que debe respetarse al combinar ambos artefactos.
- Dependencia del base: el adaptador no funciona de forma autónoma; requiere descargar y cargar openai/gpt-oss-20b, con los requisitos de hardware y licencia asociados.
- Cero adopción: cero descargas y cero "likes" en el momento de la consulta, lo que reduce la evidencia externa sobre su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gptoss20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- No se han encontrado en la búsqueda web enlaces relevantes al modelo, la competición Halo o el autor Tonic.
