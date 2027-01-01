# xw1234gan/qwen2.5-1.5b-cnk12-proofwriter-token-lapo

## Resumen

`qwen2.5-1.5b-cnk12-proofwriter-token-lapo` es un checkpoint de entrenamiento experimental publicado por el usuario `xw1234gan` sobre la base de `Qwen/Qwen2.5-1.5B-Instruct`. Implementa un esquema que el autor denomina Token-LAPO: un router a nivel de token que mezcla los logits del modelo matematico base con los de un experto congelado especializado en ProofWriter, operando sobre el vocabulario completo antes de la cabeza de vocabulario. El checkpoint corresponde al paso 80 de 80 de entrenamiento.

El modelo base es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.543.714.304 parametros con ventana de contexto de 32.768 tokens en su version original. El ajuste se ha realizado con datos de NuminaMath-1.5 y ProofWriter OWA con profundidad 5, orientado a tareas de razonamiento matematico y demostracion logica.

Su relevancia es limitada pero interesante desde el punto de vista de investigacion: es un experimento de mezcla de expertos a nivel de token sobre modelos pequenos, con licencia Apache 2.0. Ademas, el modelo tiene advertencias importantes: los archivos estandar solo cargan la politica matematica, mientras que la mezcla completa requiere un router y un adaptador privado del experto ProofWriter no incluido en el repositorio. El repo ocupa 24,7 GB, muy por encima de lo esperable para 1.543 millones de parametros, lo que sugiere la presencia de multiples checkpoints o artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), con router de mezcla de logits a nivel de token |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE clasico; el router mezcla logits, no expertos por capas) |
| Longitud de contexto | no disponible en la model card; hereda la del modelo base Qwen2.5-1.5B-Instruct |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con normalizacion RMSNorm, atencion con RoPE y tokenizer Qwen2. Sobre esa base, el autor introduce un mecanismo Token-LAPO: un router que, usando el estado oculto actual del modelo matematico antes de la cabeza de vocabulario, genera una mezcla de logits sobre el vocabulario completo combinando la salida del modelo matematico y la de un experto congelado especializado en ProofWriter. Es decir, la mezcla se realiza en el espacio de logits, no a nivel de capas ni de parametros.

El entrenamiento se realizo hasta el paso 80 de 80 con datos de NuminaMath-1.5 (razonamiento matematico) y ProofWriter OWA con profundidad 5 (razonamiento logico deductivo). No se documentan en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. La configuracion se referencia mediante un enlace a un run de Weights & Biases alojado en CoreWeave, aunque los detalles del run no estan en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento matematico, orientado por los datos de NuminaMath-1.5.
- Razonamiento logico deductivo sobre problemas de tipo ProofWriter (profundidad 5), segun los datos de entrenamiento.
- Mezcla de politicas a nivel de token mediante el router, siempre que se disponga del adaptador privado del experto ProofWriter.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card; heredaria lo del modelo base si se conserva.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades multilingues: no documentadas; el modelo base Qwen2.5-Instruct soporta multiples idiomas, pero no se declara para este ajuste.
- Capacidades especiales: router de mezcla de logits sobre vocabulario completo; el autor indica que se requiere acceso al adaptador privado para cargar la mezcla completa.

## Casos de uso

- Investigacion en mezcla de expertos a nivel de token: el checkpoint sirve como punto de partida para reproducir o extender el esquema Token-LAPO, estudiando como un router sobre el estado oculto combina logits de dos politicas especializadas.
- Experimentos academicos de razonamiento logico: con acceso al adaptador privado de ProofWriter, se puede evaluar el comportamiento del modelo en problemas deductivos de profundidad 5 y comparar frente al modelo base.
- Razonamiento matematico de dominio acotado: los archivos estandar cargan la politica matematica, por lo que puede usarse como base para tareas de aritmetica y algebra de complejidad moderada en entornos de investigacion.
- Analisis de routing y atribucion de logits: el router expone decisiones por token, lo que permite estudiar que porciones del vocabulario se delegan al experto frente al modelo matematico.
- Banco de pruebas de evaluacion de checkpoints intermedios: al ser un checkpoint en el paso 80 de 80, es util para comparar curvas de aprendizaje frente a otros checkpoints de la misma serie.
- Docencia y formacion en tecnicas de interpretabilidad: el mecanismo de mezcla de logits sobre el vocabulario completo es un ejemplo didactico de intervencion en la cabeza de salida sin modificar el backbone.
- Integracion en pipelines de investigacion con vLLM o llama.cpp: al ser un modelo de 1.543 millones de parametros en safetensors, puede servirse con infraestructura ligera si se convierte o adapta al formato requerido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que las puntuaciones de evaluacion aplican exclusivamente a los splits empleados, sin ofrecer cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,1 GB solo para los pesos (1.543.714.304 parametros x 2 bytes), mas overhead de activaciones y KV cache.
- En cuantizacion de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits: alrededor de 0,9 GB. Los formatos concretos de cuantizacion no estan publicados.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas como RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en RTX 4090 con margen amplio.
- GPU recomendadas para produccion o experimentacion: A100, H100, L40S, RTX 4090; para el tamano del modelo, cualquier GPU con 8-16 GB es suficiente.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama en principio son compatibles con arquitectura Qwen2 y safetensors, aunque la mezcla completa con router y adaptador privado requeriria un runner personalizado. No hay confirmacion explicita en la model card.
- Latencia y throughput estimados: no disponibles.
- Nota: el repositorio ocupa 24,7 GB, muy superior a los pesos del modelo, por lo que conviene revisar el contenido antes de descargarlo por completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qwen2.5-1.5b-cnk12-proofwriter-token-lapo | 1.543.714.304 | no disponible (base Qwen2.5-1.5B: 32.768) | Apache 2.0 | Publico en HF; adaptador ProofWriter privado | Checkpoint experimental Token-LAPO, 80/80 pasos |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 | Apache 2.0 | Publico en HF | Modelo base oficial, sin ajuste especifico |
| Llama 3.2 1B Instruct | no disponible en el contexto | no disponible | Llama 3.2 Community License | Publico en HF | Alternativa de tamano similar con licencia no Apache |
| Gemma 2 2B Instruct | no disponible en el contexto | no disponible | Gemma Terms of Use | Publico en HF | Alternativa de tamano similar con terminos propios |

## Limitaciones y advertencias

- La mezcla completa de Token-LAPO requiere un router y un adaptador privado de ProofWriter que el autor indica como "access required"; los archivos estandar solo cargan la politica matematica. Sin acceso a ese adaptador, el modelo no reproduce el comportamiento descrito en la model card.
- El modelo es un checkpoint experimental en el paso final 80 de 80, sin evaluaciones publicadas; no es apto para produccion sin validacion propia.
- Riesgo de alucinacion: al ser un modelo pequeno (1.543 millones de parametros) ajustado con datos acotados de matematica y logica, es esperable que generalice mal fuera de esos dominios.
- Sesgos conocidos: no documentados en la model card; los sesgos del modelo base Qwen2.5-1.5B-Instruct no se analizan en este ajuste.
- Idiomas: no declarados; aunque el modelo base es multilingue, el ajuste se ha realizado con datasets en ingles mayoritariamente, por lo que el rendimiento en castellano no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite a los terminos originales del modelo base Qwen2.5 y de los datos (NuminaMath-1.5 y ProofWriter), que deben respetarse.
- El tamano del repositorio (24,7 GB) frente a los ~3 GB de pesos sugiere artefactos adicionales (posibles checkpoints intermedios u optimizador); conviene revisar archivos antes de descargar en entornos con espacio limitado.
- No se especifican metodos de cuantizacion ni formatos GGUF; la conversion a cuantizacion requerira trabajo adicional y puede alterar el comportamiento del router si se mezcla en logits.
- Las puntuaciones de evaluacion, si existen, aplican solo a los splits declarados por el autor; no hay garantia de validez externa.

## Enlaces

- Hugging Face: https://huggingface.co/xw1234gan/qwen2.5-1.5b-cnk12-proofwriter-token-lapo
- Run de Weights & Biases (CoreWeave): https://forge.coreweave.com/wandb/xigan-uc-san-diego/token-lapo/runs/c2c1bea729b705d108226ca8e7cb029577bb6a7a920ec2b392b051e4abc0af37-a01
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
