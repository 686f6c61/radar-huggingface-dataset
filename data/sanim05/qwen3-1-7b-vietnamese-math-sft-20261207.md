# sanim05/qwen3-1.7b-vietnamese-math-sft-20261207

## Resumen

El modelo `sanim05/qwen3-1.7b-vietnamese-math-sft-20261207` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen3-1.7B, especializado en la resolución de problemas matemáticos en vietnamita. Lo desarrolla el usuario sanim05 y se publica bajo licencia Apache 2.0. No se trata de un modelo completo, sino de un adaptador PEFT (0,3 GB) que debe cargarse sobre los pesos originales de Qwen3-1.7B; el repositorio incluye también el tokenizador.

El problema que aborda es la brecha de razonamiento matemático en vietnamita para modelos pequeños: parte de un transformer denso de 1.700 millones de parámetros con contexto nativo de Qwen3 y lo afina con datos de instrucción matemática traducidos al vietnamita. La relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de QLoRA de bajo coste (entrenado en Modal A100) sobre una base compacta; por otro, sirve como referencia experimental para evaluar técnicas de test-time scaling en matemáticas elementales en vietnamita.

Es un artefacto de investigación con descargas muy bajas (45) y una sola valoración positiva, por lo que debe tratarse como una prueba de concepto más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con adaptador LoRA (PEFT) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | Base entrenada en 4-bit QLoRA; pesos del adaptador en safetensors (no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) + tokenizador |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer denso de la familia Qwen3. El entrenamiento se realizó con QLoRA de 4 bits sobre la base, con rango LoRA 16, alpha 32, `use_rslora=False`, learning rate 1e-4 y semilla 42. Se ejecutaron dos pasadas consecutivas de SFT de una época cada una sobre el mismo split: la segunda continuó desde el adaptador de la primera, no desde el modelo base. El adaptador publicado corresponde a la segunda pasada (8 de diciembre de 2026), aunque el nombre del repositorio conserva la fecha de la primera.

Los datos provienen del dataset `5CD-AI/Vietnamese-meta-math-MetaMathQA-40K-gg-translated`; tras filtrado y partición se usaron 25.947 ejemplos de entrenamiento y 1.476 de validación. El entrenamiento se ejecutó en Modal A100. El repositorio público solo contiene ficheros de inferencia: no incluye datos crudos, estado del optimizador ni artefactos PPO. La pérdida de entrenamiento se registró cada 20 pasos de optimizador y la de validación cada 50 pasos, pero solo se publica la gráfica de la primera época.

## Capacidades

- Generación de texto conversacional en vietnamita con formato de chat (chat template de Qwen3).
- Resolución de problemas matemáticos elementales paso a paso, con instrucción explícita de presentar el razonamiento y encapsular la respuesta final en la etiqueta `answer`.
- Formato de respuesta estructurado mediante la etiqueta `answer` (no se mencionan etiquetas think en la model card).
- Aprendizaje por few-shot dentro del prompt: el ejemplo de la model card incluye un problema resuelto como referencia.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá del encadenamiento de pasos matemáticos.
- No se documentan capacidades de visión, audio ni thinking mode.
- Multilingüismo limitado al vietnamita según la metadata del modelo.

## Casos de uso

- Tutoría de matemáticas elementales en vietnamita: el adaptador genera soluciones paso a paso para problemas aritméticos y algebraicos sencillos, adecuado para prototipos de asistentes educativos en ese idioma.
- Generación de ejercicios resueltos: con el formato de prompt de la model card se pueden producir pares problema-solución para material didáctico, revisando siempre la aritmética por las limitaciones declaradas.
- Evaluación de técnicas de test-time scaling: el modelo sirve como sujeto de experimentos (por ejemplo, comparación de estrategias de muestreo o verificación) en el contexto de matemáticas elementales en vietnamita, tal como sugiere la literatura encontrada.
- Investigación sobre SFT de bajo coste: el flujo QLoRA de dos pasadas sobre A100 con Modal es reproducible y útil para estudiar el efecto de pasadas consecutivas de SFT en modelos pequeños.
- Clasificación y reescritura de enunciados matemáticos: al estar afinado sobre instrucciones matemáticas en vietnamita, puede reformular o normalizar problemas antes de pasarlos a un modelo mayor.
- Filtrado y aumento de datasets: puede generar candidatos de solución para el dataset MetaMathQA vietnamita y usarse en un pipeline de anotación asistida, con verificación posterior.
- Despliegue en hardware modesto: al ser un adaptador sobre una base de 1.700 millones de parámetros, cabe en GPU de consumo para pruebas locales de inferencia en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una gráfica de pérdida de la primera época de SFT; no hay cifras de MMLU, GSM8K ni de conjuntos matemáticos en vietnamita.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,3 GB; los requisitos reales vienen del modelo base Qwen3-1.7B.
- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en FP16 para la base de 1.700 millones de parámetros, más el adaptador; en 4 bits, en torno a 1,5-2 GB.
- GPU recomendadas: A100 (usada en entrenamiento), H100 o RTX 4090 para inferencia holgada; una RTX 3060 de 12 GB o similar es suficiente para FP16.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en FP16 y desde 4 GB en cuantización de 4 bits.
- Opciones de despliegue: Transformers + PEFT (flujo documentado en la model card), vLLM y TGI (previo fusionado del adaptador con la base), llama.cpp u Ollama (requieren convertir el modelo fusionado a GGUF, no incluido en el repositorio).
- Latencia y throughput: no disponibles. La model card advierte que la inferencia en CPU es posible pero lenta para un modelo de 1.700 millones de parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanim05/qwen3-1.7b-vietnamese-math-sft-20261207 | 1,7 B (base) + LoRA r16 | no disponible | Matemáticas en vietnamita (SFT) | apache-2.0 | Hugging Face, 45 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7 B | no disponible en la informacion proporcionada | Propósito general multilingüe | apache-2.0 | Hugging Face, ampliamente usado |
| Alternativas de matemáticas en vietnamita de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador experimental de investigación, no un modelo listo para producción; la model card lo declara explícitamente.
- Frecuentemente no produce la etiqueta `answer` requerida dentro de los 384 tokens de generación configurados en el ejemplo.
- Puede cometer errores aritméticos; hay que verificar los cálculos antes de usar la salida.
- Los datos de entrenamiento son instrucciones matemáticas traducidas y el filtrado no garantiza eliminar todos los problemas casi duplicados entre fuentes.
- Solo se declara soporte de vietnamita; el rendimiento en castellano u otros idiomas no está documentado.
- No se publican datos crudos, estado del optimizador ni artefactos PPO, lo que limita la reproducibilidad exacta del entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y las limitaciones declaradas desaconsejan su uso en producción sin una evaluación propia.
- Riesgo de sesgos y alucinaciones inherente al modelo base y al dataset traducido; no se documenta ninguna mitigación específica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanim05/qwen3-1.7b-vietnamese-math-sft-20261207
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/5CD-AI/Vietnamese-meta-math-MetaMathQA-40K-gg-translated
- Repositorio de código y procedimiento: https://github.com/Tuancoolboy/Qwen1.7B-SFT-RLHF
- Paper relacionado sobre razonamiento matemático en vietnamita con Qwen3-1.7B: http://go/v1/AUsnxFSgaInPaxyczAHseKxjwqM2Duqm02pHvvJSgZAbIVfwDrU-zumrlGddf2TLs-kq86IbCMRsvudriMdXnMUUmdm_KWIPwW1XlNkvMz1qKeE0eVOb-ENIP9ITPWl1VFsaLSG9g_zdjVVzmRWH-G8-Qko8Xg7kwFiTGFSyE6G_DydCW5ifQi56yzzHqicXP_MD
