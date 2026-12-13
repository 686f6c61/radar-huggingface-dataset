# rikkathree/vsa-lm

## Resumen

VSA-LM es un modelo de lenguaje de 100 millones de parametros desarrollado por el usuario independiente rikkathree. Su particularidad es que sustituye la atencion softmax clasica por capas de atencion lineal con estado fijo (VSA, del ingles *variable state attention* o similar), de modo que la memoria de inferencia no crece con la longitud de la secuencia, sino que se mantiene en un tamano constante por cabeza. El modelo se publica como una comparacion controlada frente a un transformer convencional entrenado con los mismos datos y el mismo presupuesto de computo.

La motivacion del autor es empirica: comprobar si, a escala pequena, una arquitectura de memoria lineal puede igualar a un transformer estandar cuando ambos se entrenan de forma identica. La respuesta que reporta es afirmativa, con diferencias dentro del ruido estadistico, y con un consumo de memoria de inferencia notablemente menor. Ademas, la memoria fija permite una operacion que un transformer no ofrece de forma nativa: escribir un documento en la memoria y borrarlo despues de manera exacta.

El modelo tiene 8 capas, de las cuales 6 son VSA y 2 son softmax, con decaimiento aprendible por cabeza. Se entreno sobre 500 millones de tokens de FineWeb-Edu en una unica GPU T4 gratuita de Kaggle, en unas 20 horas de GPU, en fp16 con AdamW de 8 bits. No esta afinado para instrucciones ni para chat: es un modelo base de completado de texto. La ventana de posiciones esta limitada a 512 tokens, el mismo tamano que la ventana de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 6 capas de atencion lineal con estado fijo (VSA) y 2 capas de atencion softmax, con decaimiento aprendible por cabeza |
| Parametros totales | 100M (aproximadamente, segun el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio ocupa 63,9 GB, lo que sugiere que podria incluir checkpoints de entrenamiento u otros artefactos, pero el formato no se especifica) |

## Arquitectura y entrenamiento

La arquitectura combina 8 capas: 6 capas VSA de estado fijo y 2 capas de atencion softmax convencional. Cada cabeza VSA mantiene un estado de memoria de tamano constante con una tasa de decaimiento aprendible, lo que evita el crecimiento lineal del KV cache con la longitud de la secuencia. El autor implemento kernels personalizados en Triton para el entrenamiento, incluyendo un gradiente adjunto para las tasas de decaimiento. Como control de calidad, cada kernel se verifica contra una referencia en PyTorch puro antes de permitir el inicio del entrenamiento, y las pruebas estan disponibles en `vsa_lm/tests.py`.

El entrenamiento se realizo sobre 500 millones de tokens del dataset FineWeb-Edu, en una sola GPU T4 de Kaggle, durante aproximadamente 20 horas de GPU, en precision fp16 con el optimizador AdamW de 8 bits. El autor senala que 500M de tokens representa en torno al 5 % de lo que un modelo de este tamano deberia leer en condiciones ideales, y que tanto el modelo VSA como la linea base transformer estan limitados por datos, por lo que la comparacion no permite extrapolar conclusiones a regimenes de 10 000 millones de tokens o mas. No se menciona el uso de RLHF, DPO ni ninguna fase de alineacion.

## Capacidades

- Generacion de texto por completado, con gramatica razonable segun el autor.
- Razonamiento basico y continuacion de texto en ingles.
- Memoria de estado fijo con operaciones de escritura y borrado exacto de documentos, una capacidad que los transformers con atencion softmax no ofrecen de forma nativa.
- Inferencia con memoria constante, independiente de la longitud de la secuencia procesada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso de forma nativa.
- No esta afinado para instrucciones ni para conversacion.
- Multilingue: no, solo ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Investigacion en arquitecturas de atencion lineal: sirve como referencia reproducible para comparar capas VSA frente a atencion softmax con el mismo dataset y presupuesto de computo, gracias a los kernels Triton y las pruebas incluidas en el repositorio.
- Experimentos de memoria editable: el modelo permite escribir un documento en su memoria de estado fijo y borrarlo despues de forma exacta, lo que resulta util para estudiar mecanismos de olvido controlado y actualizacion de conocimiento sin reentrenamiento.
- Prototipado de completado de texto en ingles sobre hardware modesto: con 100M de parametros y memoria de inferencia constante, se puede ejecutar en GPUs de consumo para probar pipelines de generacion de texto.
- Educacion y divulgacion: el hecho de que se entrenara en una T4 gratuita de Kaggle en unas 20 horas lo convierte en un caso practico para ensenar entrenamiento de modelos pequenos con kernels personalizados.
- Pruebas de concepto de inferencia de memoria acotada: util para validar infraestructura de despliegue en entornos donde el KV cache creciente es un cuello de botella, aunque la ventana de 512 tokens limita su aplicacion real.
- Base para fine-tuning experimental: al estar bajo licencia MIT y ser un modelo pequeno, puede servir como punto de partida para experimentos de ajuste en tareas concretas de completado de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta que, en su comparacion controlada a 500M de tokens, el modelo VSA iguala a la linea base transformer dentro del ruido, con un uso de memoria de inferencia mucho menor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 100M de parametros, en fp16 los pesos ocupan aproximadamente 200 MB, y en cuantizaciones de 8 o 4 bits seria considerablemente menos; a ello hay que sumar el estado de memoria fija de las capas VSA, que no crece con la secuencia.
- GPU recomendadas: el modelo se entreno en una T4, por lo que cualquier GPU con al menos esa capacidad es suficiente para inferencia.
- GPU de consumo: si, cabe holgadamente en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs con menos VRAM.
- Opciones de despliegue: no se especifican en la informacion disponible. El autor publica codigo y scripts de entrenamiento en GitHub, pero no se detallan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| VSA-LM (rikkathree) | 100M | 512 | Hibrida VSA + softmax | MIT | Memoria de inferencia fija, memoria editable |
| GPT-2 small (OpenAI) | 124M | 1024 | Transformer softmax | MIT | Referencia clasica de modelos pequenos; contexto mayor |
| Pythia-160M (EleutherAI) | 160M | 2048 | Transformer softmax | Apache 2.0 | Suite de investigacion con checkpoints intermedios |
| MobileLLM-125M (Meta) | 125M | 2048 | Transformer optimizado para movil | no disponible | Orientado a despliegue en dispositivos |

La comparacion con GPT-2 small, Pythia-160M y MobileLLM-125M es orientativa: son modelos de tamano similar, pero no se dispone de resultados de benchmarks de VSA-LM que permitan una comparacion cuantitativa de rendimiento. La diferencia principal de VSA-LM es arquitectonica (memoria de estado fijo y editable) y su contexto es notablemente menor (512 frente a 1024 o 2048 tokens).

## Limitaciones y advertencias

- Entrenado con solo 500M de tokens, aproximadamente el 5 % de lo recomendable para su tamano; esta limitado por datos y el autor advierte que la comparacion no extrapola a regimenes de mayor escala.
- Ventana de contexto de solo 512 tokens, correspondiente a la ventana de entrenamiento.
- No esta afinado para instrucciones ni para chat; no debe usarse como asistente conversacional.
- Genera "sinsentidos con seguridad" en cuestiones factuales, segun el propio autor: alto riesgo de alucinacion en contenido factual.
- La memoria mantiene cientos de tokens de forma limpia, no bibliotecas completas.
- Solo soporta ingles.
- No se han publicado evaluaciones de sesgos; se desconoce el comportamiento del modelo en este aspecto.
- Licencia MIT, que permite uso comercial, pero sin garantias y con las limitaciones tecnicas anteriores.
- El repositorio ocupa 63,9 GB, muy por encima de lo que ocuparian los pesos de un modelo de 100M, por lo que conviene revisar su contenido antes de descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rikkathree/vsa-lm
- Codigo y scripts de entrenamiento: https://github.com/Rikka3/vsa-lm
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
