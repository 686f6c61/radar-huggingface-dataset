# RockTheBoat/DataDecide-300M-OPRD-D51-E-global-50

## Resumen

DataDecide-300M-OPRD-D51-E-global-50 es un modelo de lenguaje de tipo base, de caracter experimental, derivado de allenai/DataDecide-dolma1_7-300M mediante un proceso de destilacion de conocimiento identificado en las etiquetas como OPRD (knowledge-distillation, oprd). Lo publica el usuario RockTheBoat en Hugging Face y sus pesos, con 371.491.840 parametros segun los metadatos del Hub, se han convertido a la arquitectura Llama.

El modelo corresponde a un punto de control intermedio (step 50) de una ablacion denominada d51_ablation_global, partiendo de un modelo base en el paso 42500 (step42500-seed-default) y usando como profesor un modelo en el paso 45787 (step45787-seed-default). El entrenamiento empleo un tamano de lote de 64 y un pico de tasa de aprendizaje de 2e-05. La perdida NLL final en el conjunto de validacion Dolma fue de 2.3586269, frente a 2.3606719 del modelo de partida, lo que supone una mejora marginal.

Su relevancia es acotada: se trata de un artefacto de investigacion para estudiar recetas de destilacion y ablaciones de datos, no de un modelo destinado a produccion. No hay informacion publicada sobre licencia, idiomas soportados ni pipeline de inferencia en la ficha proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tamano del repositorio | 0,7 GB |
| Paso de entrenamiento | step 50 (ablacion d51_ablation_global) |
| Tamano de lote | 64 |
| Pico de tasa de aprendizaje | 2e-05 |
| Perdida NLL de validacion (Dolma) | 2.3586269 (frente a 2.3606719 del modelo inicial) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de tipo Llama, segun indican las etiquetas y la model card, con 371.491.840 parametros totales. Los pesos proceden de allenai/DataDecide-dolma1_7-300M y han sido convertidos al formato de arquitectura Llama. No se dispone de informacion detallada sobre numero de capas, dimensiones ocultas, cabezas de atencion ni mecanismos de atencion especificos.

El entrenamiento corresponde a una ablacion experimental (d51_ablation_global) ejecutada sobre un modelo de partida en el paso 42500 y con un modelo profesor en el paso 45787, ambos con semilla por defecto. Se empleo un lote de 64 y un pico de tasa de aprendizaje de 2e-05. El resultado reportado es una NLL de validacion en Dolma de 2.3586269, ligeramente inferior a la del modelo inicial (2.3606719). No se especifican el numero total de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El codigo de entrenamiento esta disponible en el repositorio OPRD-Link de GitHub.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo base de 300M de parametros.
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- No se ha documentado capacidad multilingue especifica.
- No se ha documentado modo de razonamiento (thinking), vision ni audio.
- No se ha documentado el uso de etiquetas think.
- Al ser un modelo base experimental, su principal funcion documentada es servir como punto de comparacion en estudios de destilacion y ablaciones de datos.

## Casos de uso

- Investigacion sobre destilacion de conocimiento: el modelo sirve como punto de control intermedio para medir el efecto de una receta OPRD frente al modelo de partida, comparando la NLL de validacion en Dolma (2.3586269 frente a 2.3606719).
- Ablaciones de datos y recetas de entrenamiento: al estar etiquetado como d51_ablation_global, permite reproducir y comparar variantes de configuracion (lote 64, pico de LR 2e-05) en el marco DataDecide.
- Validacion de pipelines de conversion de pesos: los pesos estan convertidos a arquitectura Llama en safetensors, por lo que el modelo puede usarse para probar la carga y la inferencia en herramientas compatibles con Llama.
- Experimentos de escalado de bajo coste: con 371.491.840 parametros y un repositorio de 0,7 GB, es adecuado para pruebas rapidas de fine-tuning o de evaluacion en entornos con recursos limitados.
- Referencia de linea base en estudios de modelos pequenos: puede emplearse como baseline en comparaciones de modelos de ~300M entrenados sobre Dolma.
- Reproduccion de resultados de investigacion: el codigo de entrenamiento publicado en OPRD-Link permite replicar el experimento y verificar la mejora de NLL reportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida NLL de validacion en Dolma: 2.3586269 para este modelo frente a 2.3606719 para el modelo de partida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 371.491.840 parametros, en precision completa (fp32) ocuparia aproximadamente 1,5 GB solo en pesos, y en fp16/bf16 alrededor de 0,75 GB, sin contar activaciones ni cache KV.
- GPU recomendadas: no disponible; por tamano, el modelo es compatible con GPU de consumo, aunque el autor no especifica ninguna.
- Cabe en GPU de consumo: si, por el tamano de parametros (371.491.840), aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponible; al estar en formato safetensors con arquitectura Llama, es potencialmente compatible con frameworks de inferencia que soporten Llama, pero no se documenta ninguna.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D51-E-global-50 | 371.491.840 | no disponible | no disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M (modelo base) | no disponible en la informacion | no disponible | no disponible | Hugging Face (allenai) |
| Otros modelos de ~300M de la familia DataDecide | no disponible | no disponible | no disponible | Hugging Face (allenai) |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo experimental: la model card lo etiqueta como experimental y corresponde a un paso intermedio (step 50) de una ablacion, no a un modelo final.
- Mejora marginal: la reduccion de NLL de validacion es de aproximadamente 0,002 (2.3586269 frente a 2.3606719), por lo que el beneficio practico frente al modelo de partida es muy limitado.
- Licencia no disponible: no se especifica la licencia, lo que impide determinar las condiciones de uso comercial.
- Idiomas no disponibles: no se documenta que idiomas soporta.
- Contexto no disponible: se desconoce la longitud maxima de contexto.
- Riesgo de alucinacion: al ser un modelo base de ~300M sin ajuste documentado, es previsible que genere texto incoherente o factualmente incorrecto; no se recomienda su uso directo en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D51-E-global-50
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
