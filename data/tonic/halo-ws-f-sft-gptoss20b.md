# Tonic/halo-ws-f-sft-gptoss20b

## Resumen

Halo-ws-f-sft-gptoss20b es un adaptador LoRA de ajuste fino supervisado (SFT) construido sobre el modelo base openai/gpt-oss-20b. Lo publica el usuario Tonic en Hugging Face como artefacto de la White Circle Halo Competition, en la pista `ft-hf` con fecha de corte el 10 de diciembre de 2026. El nombre interno lo identifica como "F weight-bit-writer", un adaptador entrenado en espacio de pesos para una tarea concreta del certamen.

El adaptador se entreno con el script `scripts/training/sft.py` del proyecto Halo, con rango LoRA r=64, tasa de aprendizaje 1e-4, una epoca sobre 36000 filas verificadas del conjunto `Tonic/halo-ws-data-ws4/train.jsonl`, y con el modelo base cuantizado en 4 bits NF4. El entrenamiento se realizo en una RTX 4090 dentro de la plataforma Daytona, segun la model card.

Su relevancia es acotada: no es un modelo de proposito general, sino un adaptador experimental de competicion que hereda las capacidades del modelo base gpt-oss-20b de OpenAI. El repositorio pesa 0,4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base openai/gpt-oss-20b) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base gpt-oss-20b tiene 20 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | Base entrenado en 4 bits NF4; el adaptador se distribuye en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA con rango 64, entrenado mediante SFT sobre el modelo openai/gpt-oss-20b. La model card indica que el modelo base se mantuvo cuantizado en 4 bits NF4 durante el entrenamiento, lo que reduce el consumo de memoria y permite ejecutar el ajuste en una unica RTX 4090. El conjunto de entrenamiento consta de 36000 filas verificadas del fichero `Tonic/halo-ws-data-ws4/train.jsonl`, con una sola epoca y tasa de aprendizaje 1e-4.

No se especifican en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion arquitectonica propia: el adaptador modifica los pesos del base en el espacio de pesos ("weight-space") segun la etiqueta del repositorio, pero no se documenta el mecanismo concreto ni que capas se adaptan.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base gpt-oss-20b.
- Ajuste especifico para la tarea "F weight-bit-writer" definida en la competicion Halo, cuyo alcance no se detalla en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del base, no confirmado para el adaptador).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de adaptadores en competiciones de ajuste fino: sirve como referencia reproducible para comparar estrategias LoRA (r=64, lr 1e-4, una epoca) sobre gpt-oss-20b en la pista `ft-hf` de la White Circle Halo Competition.
- Investigacion sobre entrenamiento en 4 bits NF4: el adaptador documenta un flujo completo de SFT con base cuantizado en una RTX 4090, util para replicar recetas de bajo coste.
- Experimentos de "weight-space" adapters: permite estudiar como un adaptador de espacio de pesos se comporta frente a LoRA convencional sobre el mismo base y dataset.
- Generacion de texto asistida por un modelo de 20 mil millones de parametros: al cargar el adaptador sobre gpt-oss-20b se obtiene un modelo capaz de redactar y resumir, aunque sin garantias de calidad especificas del adaptador.
- Reproduccion de pipelines de SFT: el script `scripts/training/sft.py` y el dataset `Tonic/halo-ws-data-ws4` permiten reconstruir el entrenamiento y auditar los 36000 ejemplos verificados.
- Base para ajustes posteriores: al ser un adaptador PEFT ligero (0,4 GB), se puede combinar o continuar entrenando con otros datasets sin reentrenar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base gpt-oss-20b en 4 bits NF4 requiere del orden de 10-12 GB, y en precision completa supera los 40 GB (estimacion general, no confirmada en la model card).
- GPU recomendadas: la model card solo confirma entrenamiento en una RTX 4090; para inferencia se puede usar cualquier GPU con VRAM suficiente para el base cuantizado.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 y tarjetas con 16 GB o mas al usar el base en 4 bits; no confirmado por el autor.
- Opciones de despliegue: PEFT sobre transformers; compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tonic/halo-ws-f-sft-gptoss20b | Adaptador LoRA sobre 20B | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| openai/gpt-oss-20b (base) | 20B | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros adaptadores de la Halo Competition | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto de competicion: el adaptador se creo para la White Circle Halo Competition y no se ha validado para uso en produccion.
- Sin descargas ni likes: no hay evidencia de uso comunitario ni de validacion externa.
- Sin benchmarks publicados: no se puede afirmar nada sobre su calidad frente al modelo base.
- Sesgos: no documentados; hereda los del modelo base gpt-oss-20b.
- Riesgo de alucinacion: no evaluado para este adaptador.
- Idiomas: no declarados; se desconoce si el ajuste degrada el multilingüismo del base.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador depende de las condiciones del modelo base openai/gpt-oss-20b, que deben verificarse por separado.
- Entrenamiento en 4 bits NF4: puede introducir perdida de precision respecto a un ajuste en punto flotante completo.
- Fecha de creacion futura (2026-12-11): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft-gptoss20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4
- Paper, blog o repositorio del proyecto Halo: no disponibles en la informacion proporcionada.
- Resultados de la busqueda web: ninguno relevante (los resultados corresponden a Tonic App, agua tonica y recetas de gin tonic, sin relacion con el modelo).
