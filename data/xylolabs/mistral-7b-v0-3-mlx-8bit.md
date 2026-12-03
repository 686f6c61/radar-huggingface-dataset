# Xylolabs/Mistral-7B-v0.3-MLX-8bit

## Resumen

Mistral-7B-v0.3-MLX-8bit es una cuantizacion de 8 bits del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion de los pesos originales al formato MLX (Apple Silicon) con cuantizacion afina de 8 bits y grupo de 64, manteniendo escalas y normas en bfloat16. El objetivo es permitir la inferencia del Mistral-7B original en hardware Apple (chips M1, M2, M3, M4) con una perdida de calidad minima respecto al modelo en BF16.

El modelo hereda la arquitectura y capacidades de Mistral-7B-v0.3: un transformer decoder de 7.248 millones de parametros con atencion de ventana deslizante, tokenizer de 32.768 tokens y ventana de contexto de 32.768 tokens. La version v0.3 del modelo base amplia el vocabulario y el contexto respecto a v0.1/v0.2, y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un modelo de 7B en Mac con una fidelidad numerica alta: el autor reporta una divergencia KL de 0.000401 frente al BF16 en WikiText-2 y un acuerdo top-1 del 98.68%, con un tamano de repo de 7,7 GB. Es, por tanto, una opcion orientada a desarrollo local y prototipado en entornos Apple, no a despliegues en GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | 8-bit afina, grupo 64, escalas y normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint mistralai/Mistral-7B-v0.3, que emplea una arquitectura transformer decoder con atencion de ventana deslizante (sliding window attention) y 32.768 tokens de contexto. No se ha realizado entrenamiento adicional: la model card solo documenta el proceso de cuantizacion, no datos de entrenamiento, tokens vistos ni fases de RLHF o DPO. Toda la informacion de entrenamiento del modelo subyacente corresponde al modelo base de Mistral AI y no se reproduce en esta ficha.

La innovacion tecnica de esta publicacion es la cuantizacion afina de 8 bits con grupo de 64 y escalas/normas en bfloat16, implementada para el framework MLX de Apple. El autor publica metricas de fidelidad frente al BF16: divergencia KL de 0.000401 y acuerdo top-1 del 98.68% en WikiText-2, y 0.000544 / 98.59% en un conjunto held-out. Para comparar, su version de 4 bits reporta KL de 0.017051 y top-1 del 93.00%, lo que situa a la variante de 8 bits como la opcion de mayor fidelidad dentro de la familia publicada por Xylolabs. El repo incluye un CSV con el detalle por tamano y graficas de KL y top-1 frente a tamano.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, segun las capacidades del modelo base Mistral-7B-v0.3.
- Razonamiento y respuesta a instrucciones en formato conversacional, aunque el checkpoint es un modelo base y no un modelo ajustado por instrucciones.
- Generacion de codigo y matematicas basicas, limitada por el hecho de ser un modelo base sin fine-tuning especifico.
- No se documenta soporte nativo de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modos especiales (thinking mode, vision, audio) en esta publicacion.

## Casos de uso

- Prototipado local en Mac: ejecutar el modelo con `mlx-lm` en un chip Apple Silicon para experimentar con generacion de texto sin depender de GPU NVIDIA ni de servicios en la nube, aprovechando la fidelidad de 8 bits respecto al BF16.
- Evaluacion de calidad de cuantizaciones: usar las metricas de KL y top-1 publicadas para comparar el impacto de la cuantizacion de 8 bits frente a 4 bits en una tarea concreta antes de decidir el formato de despliegue.
- Generacion de texto en aplicaciones de escritorio: integrar el modelo en herramientas macOS nativas mediante MLX, con un peso de 7,7 GB que cabe en el almacenamiento y la memoria unificada de un Mac moderno.
- Fine-tuning ligero sobre el modelo base: partir de estos pesos cuantizados o del modelo BF16 original para adaptar el modelo a un dominio concreto, dado que la licencia Apache-2.0 lo permite.
- Investigacion sobre cuantizacion: reproducir los experimentos de divergencia KL y acuerdo top-1 del autor usando el CSV y las graficas incluidas en el repo.
- Desarrollo de pipelines de generacion offline: desplegar el modelo en entornos sin conectividad o con requisitos de privacidad, ejecutandolo localmente en Apple Silicon.
- Educacion y demos: mostrar el funcionamiento de un transformer de 7B en un portatil Apple sin infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 7,70 GB | 4,20 GB |
| WikiText-2 KL | 0,000401 | 0,017051 |
| WikiText-2 top-1 | 98,68% | 93,00% |
| Held-out KL | 0,000544 | 0,016665 |
| Held-out top-1 | 98,59% | 92,97% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas anteriores miden fidelidad frente al modelo BF16, no calidad absoluta en tareas.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 7,7 GB; en MLX sobre Apple Silicon se recomienda al menos 16 GB de memoria unificada para cargar el modelo y dejar margen para el contexto.
- GPU recomendadas: chips Apple M1, M2, M3 y M4 (incluidas variantes Pro, Max y Ultra); no esta pensado para GPU NVIDIA.
- Cabe en consumer hardware: si, en Mac con memoria unificada suficiente; no es compatible con CUDA de forma nativa.
- Opciones de despliegue: `mlx-lm` (libreria oficial de MLX), con el comando `mlx_lm.generate` documentado en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-MLX-8bit | 7,25B | 32.768 | MLX safetensors 8-bit | Apache-2.0 | Hugging Face (60 descargas) |
| Xylolabs/Mistral-7B-v0.3-MLX-4bit | 7,25B | 32.768 | MLX safetensors 4-bit | Apache-2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (BF16) | 7,25B | 32.768 | safetensors BF16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad absoluta para comparar el rendimiento en tareas entre estas variantes; la comparativa se limita a formato, tamano y fidelidad de cuantizacion.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: puede requerir prompting cuidadoso para tareas conversacionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7B, sin mitigaciones especificas documentadas en esta publicacion.
- La cuantizacion introduce una perdida de fidelidad respecto al BF16 (KL de 0.000401 en WikiText-2), pequena pero no nula.
- Compatibilidad limitada a MLX y hardware Apple; no es un formato portable a vLLM, llama.cpp o TGI sin conversion adicional.
- Idiomas soportados no documentados en la model card; no se garantiza un rendimiento multilingue optimo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repo para los cambios respecto al modelo base.
- El modelo tiene muy pocas descargas (60) y cero likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-4bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- CSV de precision: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-MLX-8bit/blob/main/accuracy-by-size.csv
