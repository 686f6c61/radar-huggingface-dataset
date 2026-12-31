# ReedZyd/datasense-bench-qwen3-4b

## Resumen

DataSense-Bench (Qwen3-4B) es una coleccion de 136 modelos Qwen3-4B ajustados completamente (full fine-tuning), uno por cada subconjunto de entrenamiento seleccionado. El repositorio lo publica el usuario ReedZyd como material de investigacion para estudiar la seleccion de datos de entrenamiento: cada subconjunto se eligio de un pool fijo de candidatos mediante un agente de seleccion de datos o mediante un metodo de referencia. El modelo base es Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros con 32.768 tokens de contexto nativo.

El interes practico no esta en un unico modelo, sino en el diseno experimental: 125 modelos para la pista BFCL (evaluacion de function calling) y 11 para TBLite, organizados por track, agente, ejecucion y semilla, lo que permite comparar de forma controlada el efecto de distintas politicas de seleccion de datos sobre el rendimiento final. Los pesos son identicos entre semillas salvo por el entrenamiento; para reproducir la evaluacion BFCL se usa una configuracion alternativa con extrapolacion YaRN a 64K de contexto.

El repositorio ocupa 2.205,4 GB, lo que refleja que contiene 136 checkpoints completos en safetensors. No hay resultados de benchmarks ni detalles de hiperparametros publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B, modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4.000 millones (heredados del modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativo; 65.536 tokens en BFCL mediante YaRN (factor 2.0) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles en la model card |
| Licencia | other |
| Formato de pesos | safetensors (cada carpeta incluye pesos, config y tokenizer) |
| Tamano del repositorio | 2.205,4 GB (136 modelos) |
| Numero de modelos | 136 (125 BFCL + 11 TBLite) |

## Arquitectura y entrenamiento

Los modelos parten de Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parametros con ventana de contexto nativa de 32.768 tokens. Sobre esa base se aplica full fine-tuning, no adaptadores, de modo que cada carpeta contiene un modelo completo e independiente cargable con `transformers` o vLLM apuntando directamente al directorio.

El eje del experimento es la seleccion de datos: cada subconjunto de entrenamiento se extrae de un pool fijo de candidatos, bien mediante un agente de seleccion de datos, bien mediante un metodo de referencia (baselines). La estructura `<track>/<agent>/run<k>/group<j>/seed<s>/` y `<track>/baselines/<method>/seed<s>/` permite aislar el efecto del agente, de la ejecucion y de la semilla. Para la pista BFCL se evalua con 64K de contexto aplicando extrapolacion YaRN (factor 2.0 sobre los 32.768 originales) mediante `config_64k.json`, sin modificar los pesos. Los modelos TBLite no requieren esa configuracion. No se documentan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento heredados de Qwen3-4B.
- Function calling y tool calling, evaluado especificamente en la pista BFCL.
- Razonamiento multi-paso y uso de agentes, relevante para el track TBLite y BFCL.
- Contexto extendido a 64K tokens en los modelos BFCL mediante YaRN.
- Capacidades multilingues: no disponibles en la model card.
- Modo thinking de Qwen3: no confirmado para estos checkpoints en la informacion disponible.

## Casos de uso

- Investigacion sobre seleccion de datos: comparar los 125 modelos BFCL y los 11 TBLite para medir como distintas politicas de seleccion de subconjuntos afectan al rendimiento en function calling, usando `index.csv` y los scores del dataset asociado.
- Reproduccion de experimentos de data-centric AI: cargar un modelo concreto por su ruta `<track>/<agent>/run<k>/group<j>/seed<s>/` y replicar la evaluacion BFCL con `config_64k.json` para validar resultados publicados.
- Estudio de varianza por semilla: entrenar y evaluar las semillas 42, 43 y 44 del mismo subconjunto para cuantificar la variabilidad introducida por el seed frente al efecto de la seleccion de datos.
- Evaluacion de agentes de seleccion de datos: contrastar los modelos entrenados con subconjuntos elegidos por el agente frente a los baselines de referencia en la misma pista.
- Punto de partida para fine-tuning adicional: usar cualquiera de los checkpoints como inicializacion para tareas de tool calling en dominios concretos, aprovechando que son modelos completos con tokenizer y config incluidos.
- Despliegue de referencia en produccion de function calling: emplear el mejor checkpoint BFCL como modelo de 4B con contexto de 64K en un servicio de agentes que invoque APIs, siempre que la licencia "other" lo permita tras revisar sus terminos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `ReedZyd/datasense-bench` (selecciones y scores por modelo) y a `ReedZyd/datasense-bench-evaluations` (salidas crudas de evaluacion), pero los valores concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para pesos mas cache KV; en cuantizacion de 8 bits, en torno a 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones a partir de 4.000 millones de parametros, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40GB, H100 80GB o L40S; para cuantizacion 4/8 bits, RTX 4090, RTX 3090 o RTX A6000.
- Cabe en GPU de consumo: si, en RTX 4090, 3090 o incluso GPUs de 8 GB con cuantizacion de 4 bits.
- Opciones de despliegue: `transformers` y vLLM, segun la model card; llama.cpp u Ollama no estan documentados, aunque al ser un transformer denso de 4B serian viables convirtiendo los pesos.
- Contexto de 64K en BFCL: requiere reemplazar `config.json` por `config_64k.json`; el coste de cache KV crece de forma proporcional a la ventana, por lo que conviene planificar memoria para secuencias largas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataSense-Bench Qwen3-4B | 4.000 M | 32K (64K en BFCL con YaRN) | Coleccion de 136 fine-tunes para estudio de seleccion de datos | other | Hugging Face (ReedZyd) |
| Qwen/Qwen3-4B (base) | 4.000 M | 32K | Modelo generalista de referencia | no disponible en esta ficha | Hugging Face (Qwen) |
| reedzzzz/datasense-bfcl-qwen3-4b-checkpoints | 4.000 M | 32K / 64K | Checkpoints BFCL de la semilla 42 del mismo proyecto | no disponible en esta ficha | Hugging Face (reedzzzz) |

La comparativa con otros modelos de 4B orientados a function calling no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Son modelos de investigacion sobre seleccion de datos, no modelos afinados para produccion; su rendimiento depende del subconjunto concreto y puede variar entre checkpoints.
- Riesgo de alucinacion y sesgos heredados de Qwen3-4B: no se documentan en la model card.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- El contexto de 64K solo aplica a los modelos BFCL y requiere usar `config_64k.json`; sin el, la ventana efectiva es de 32.768 tokens.
- El repositorio pesa 2.205,4 GB; descargar el conjunto completo es inviable en la mayoria de entornos, por lo que conviene descargar solo las carpetas necesarias.
- No hay resultados de benchmarks publicados en la informacion disponible, lo que impide validar el rendimiento sin ejecutar evaluaciones propias.
- La model card menciona etiquetas think del modelo base, pero no confirma su comportamiento en estos checkpoints.

## Enlaces

- Repositorio principal: https://huggingface.co/ReedZyd/datasense-bench-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoints BFCL de la semilla 42: https://huggingface.co/reedzzzz/datasense-bfcl-qwen3-4b-checkpoints
- Dataset con pools, selecciones y scores: https://huggingface.co/datasets/ReedZyd/datasense-bench
- Salidas crudas de evaluacion: https://huggingface.co/datasets/ReedZyd/datasense-bench-evaluations
