# tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview

## Resumen

Moon-Beam-2-8B-A1B-NVFP4-Research-Preview es una cuantizacion GGUF en precision mixta NVFP4 del modelo MoE Moon-Beam 2 Research Preview, desarrollado por tablinum. Se trata de un retrofit de bucle (loop) sobre Moon-Beam 1: un adaptador pequeno entrenado con 14M de tokens y una ventana de contexto de 131K tokens, fusionado sobre el tronco base. El modelo completo declara 7.893.392.800 parametros totales con aproximadamente 1B activos por token, siguiendo el esquema de mezcla de expertos.

La relevancia de esta publicacion es doble. Por un lado, demuestra una estrategia de cuantizacion mixta: las capas L1-L19 de expertos enrutados se almacenan en NVFP4 con escalado por bloques, mientras que las capas L20-L23 y la columna de atencion se mantienen en Q8_0 para preservar fidelidad. Por otro, el autor publica mediciones de divergencia (KLD de 0,0100 en mezcla y 0,0249 en wiki) y de coincidencia top-1 (97,02% y 92,85% respectivamente) frente al modelo de referencia, lo que permite evaluar el coste de la cuantizacion.

Es un artefacto de investigacion, no un modelo final: el propio autor lo etiqueta como Research Preview y remite a la version de Stage 3 como release definitiva. Los pesos se ejecutan como modelo de una sola pasada en llama.cpp y mlx-lm estandar, aunque el bucle de dos pasadas requiere el script loopmb.py. La licencia es MIT, heredada del modelo base inclusionAI/Ling-3.0-tiny.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (loop) y enrutado por bandas; cuantizacion mixta NVFP4/Q8_0 |
| Parametros totales | 7.893.392.800 |
| Parametros activos | Aproximadamente 1B (denominacion A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 con escalado por bloques (expertos L1-L19) y Q8_0 (expertos L20-L23 y columna de atencion) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero Moon-Beam-2-8B-A1B-RP-NVFP4.gguf, 5,48 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) con un mecanismo de bucle que reaplica el tronco en dos pasadas. Esta version concreta es un retrofit de la ronda 2: se entreno un adaptador LoRA sobre Moon-Beam 1 con 14M de tokens y se fusiono en el tronco, adaptando ademas los enrutadores de banda. El resultado corre como modelo de una sola pasada en runtimes estandar, mientras que el comportamiento de dos pasadas necesita el runner loopmb.py.

La innovacion principal de esta publicacion es la cuantizacion mixta. Los expertos enrutados de las capas L1 a L19 se comprimen a NVFP4 con escalado por bloques, mientras que las capas superiores (L20-L23) y la columna de atencion se mantienen en Q8_0. El autor reporta la fidelidad medida frente al modelo de referencia: KLD de 0,0100 y top-1 del 97,02% en el conjunto de mezcla, y KLD de 0,0249 con top-1 del 92,85% en wiki. No se detalla la composicion del dataset de entrenamiento mas alla del numero de tokens del adaptador, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de razonamiento multi-paso mediante modo thinking.
- Razonamiento extendido: el autor recomienda mantener el thinking activado y usar temperatura 1.0 para evitar bucles de repeticion.
- Contexto largo de 131.072 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidad de bucle de dos pasadas (requiere loopmb.py) para refinamiento iterativo de la respuesta.
- Ejecucion en llama.cpp y mlx-lm como modelo de una sola pasada.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- No se documenta soporte de tool calling, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Analisis de documentos largos: con 131K tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de codigo de tamano medio y responder preguntas sobre ellos sin trocear el texto.
- Razonamiento encadenado en local: el modo thinking y el bucle de dos pasadas permiten resolver problemas de logica o matematicas paso a paso en hardware de consumo, sin depender de APIs externas.
- Despliegue en estaciones de trabajo con GPU de gama media: el fichero GGUF de 5,48 GB y la cuantizacion NVFP4 permiten servir el modelo con llama-server en una unica GPU consumer.
- Prototipado de agentes conversacionales: la ventana de contexto y el formato GGUF facilitan iterar sobre prompts de sistema largos y flujos multi-turno en entornos de investigacion.
- Evaluacion de tecnicas de cuantizacion: los datos de KLD y top-1 publicados convierten este artefacto en un caso de estudio para medir el impacto de NVFP4 frente a Q8_0 en modelos MoE.
- Investigacion sobre arquitecturas con bucle: el par de artefactos (tronco mas adaptador de bucle) permite experimentar con reutilizacion de capas y comparar una pasada frente a dos.
- Generacion de texto en ingles para entornos con requisitos de licencia permisiva: la licencia MIT elimina fricciones para uso comercial interno.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion, no resultados de benchmarks de tarea en esta model card. La tabla siguiente recoge los datos disponibles:

| Metrica | Conjunto | Valor |
|---|---|---|
| KLD | Mezcla | 0,0100 |
| Top-1 | Mezcla | 97,02% |
| KLD | Wiki | 0,0249 |
| Top-1 | Wiki | 92,85% |

La model card enlaza una imagen con resultados de referencia de ARC-C, MMLU y GSM8K de la ronda 2, pero los valores numericos no se incluyen en el texto disponible. No se han publicado en la informacion disponible resultados de benchmarks de tarea con cifras verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 5,48 GB; con overhead de contexto y cache KV para 131K tokens, se recomienda al menos 8-10 GB de VRAM.
- GPU recomendadas: A2000 (usada por el autor en las mediciones de referencia), RTX 4090, RTX 3090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), siempre que se ajuste el contexto a la VRAM disponible.
- Opciones de despliegue: llama.cpp (llama-server con -ngl 99 y -fa on), mlx-lm para Apple Silicon, y variantes MLX y NPU publicadas por el autor.
- Parametros recomendados de inferencia: temperatura 1.0, top-p 0.95, top-k 20, thinking activado; evitar decodificacion greedy.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-NVFP4-Research-Preview | 7,89B totales, ~1B activos | 131K | MIT | GGUF NVFP4/Q8_0 | Research Preview, bucle de dos pasadas |
| Moon-Beam-2-8B-A1B-Research | 7,89B totales, ~1B activos | 131K | MIT | safetensors | Tronco de referencia con adaptador de bucle |
| Moon-Beam 1 (8B-A1B) | 8B totales, ~1B activos | no disponible | MIT | BF16, GGUF, FP8, MLX, NPU | Release anterior de la familia |
| inclusionAI/Ling-3.0-tiny | no disponible | no disponible | MIT | no disponible | Modelo base de la familia |

## Limitaciones y advertencias

- Es un artefacto de investigacion (Research Preview): el autor remite a la version de Stage 3 como release definitiva, por lo que no se recomienda para produccion sin evaluacion propia.
- Solo soporta ingles; no se documentan capacidades multilingues.
- La decodificacion greedy o con temperaturas bajas provoca bucles de repeticion en razonamiento largo, segun advierte el autor.
- El bucle de dos pasadas no funciona en llama.cpp estandar; requiere el script loopmb.py hasta que se publique el runtime nativo.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de sesgo en la informacion disponible.
- La fidelidad de la cuantizacion se midio con KLD y top-1, no con benchmarks de tarea, por lo que el impacto real en calidad downstream es incierto.
- La licencia MIT es permisiva, pero conviene verificar las condiciones del modelo base inclusionAI/Ling-3.0-tiny antes de un uso comercial.
- El repositorio conserva ficheros de la ronda 2 anteriores; verificar que se descarga la version correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Release Stage 3 (NVFP4): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Modelo base de investigacion: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- GGUF de investigacion: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- MLX 4-bit mix: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- NPU Q4_0: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- Checkpoint 1 GGUF (Preview): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 BF16: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Moon-Beam 1 GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 1 FP8: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8
- Moon-Beam 1 MLX: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX
- Moon-Beam 1 NPU: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU
- Dataset Tablinum-3: https://huggingface.co/datasets/tablinum/tablinum-3
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Modelo base inclusionAI/Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
