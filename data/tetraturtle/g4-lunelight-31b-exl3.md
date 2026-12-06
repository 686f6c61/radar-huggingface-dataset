# tetraturtle/G4-LuneLight-31B-exl3

## Resumen

G4-LuneLight-31B-exl3 es una cuantizacion EXL3 del modelo zerofata/G4-LuneLight-31B, un modelo de lenguaje de aproximadamente 31.000 millones de parametros. La cuantizacion la ha realizado el usuario tetraturtle mediante la herramienta exllamav3, y el repositorio se ha generado de forma automatica con ezexl3. El objetivo es ofrecer versiones comprimidas del modelo original para facilitar su despliegue en hardware con VRAM limitada, manteniendo en lo posible la calidad de la distribucion de salida respecto al modelo de referencia.

El autor indica que su motivacion inicial era conseguir una cuantizacion que cupiera en una GPU de 16 GB, pero comprobo que ese objetivo no era viable con este tamano de modelo y que bajar de 3.0 bits por peso (bpw) no compensaba en terminos de calidad. Por ello, las revisiones publicadas arrancan en 3.00 bpw, con un peso en disco de 14,29 GiB, y llegan hasta 6.0 bpw, que actua como cuantizacion donante de calibracion.

La relevancia de esta ficha es doble: por un lado, documenta un ejemplo practico de cuantizacion EXL3 con calibracion automatica (Self-Calibrated) y sus parametros concretos; por otro, advierte de que el autor no ha probado manualmente las cuantizaciones y no garantiza que no esten rotas. No se dispone de informacion sobre arquitectura, contexto, datos de entrenamiento ni benchmarks del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base G4-LuneLight-31B) |
| Parametros totales | aproximadamente 31.000 millones (por el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 3.00, 3.10, 3.50, 4.00, 4.25 y 6.00 bpw (segun revisiones del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (exllamav3) |
| Tamano del repo | 148,5 GB |
| Tamano de la revision 3.00 bpw | 14,29 GiB |
| Tamano de la revision 3.10 bpw | 14,63 GiB |
| Cuantizacion donante | 6.0 bpw (no es Self-Calibrated) |
| Metodo de calibracion | Self-Calibrated (SC) con MIN_K, MAX_K, K_STEP y ALPHA |
| Herramienta de cuantizacion | exllamav3 + ezexl3 |
| Hardware de cuantizacion | Runpod |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base zerofata/G4-LuneLight-31B en los datos proporcionados: no se especifica si es un transformer denso, un MoE, un modelo hibrido ni detalles sobre atencion o capas. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

Lo que si se documenta es el proceso de cuantizacion. Las revisiones de 3.0 a 3.5 bpw son cuantizaciones Self-Calibrated con MIN_K=2, MAX_K=4, K_STEP=0.5 y ALPHA=2. Las de 4.0 y 4.25 bpw tambien son Self-Calibrated, pero con MIN_K=3, MAX_K=6, K_STEP=1.0 y ALPHA=2; el autor senala que podria haber cometido un error en esta eleccion y que un MIN_K de 2 podria ser mejor. La revision de 6.0 bpw no es Self-Calibrated, sino la cuantizacion donante de calibracion. El repositorio incluye graficas de divergencia KL media frente a bits por peso, perplejidad frente a bits por peso y distribuciones de divergencia KL por token, lo que permite evaluar la perdida de calidad de cada revision de forma cuantitativa.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base, sin detalles adicionales disponibles.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Vision: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas del repo aparece vacio.
- Modo thinking u otras capacidades especiales: no disponible.
- Inferencia eficiente con EXL3: soporte de pesos cuantizados de 3 a 6 bpw para ejecucion con exllamav3.

## Casos de uso

- Despliegue en GPU de consumo con VRAM ajustada: la revision de 3.00 bpw ocupa 14,29 GiB, por lo que puede intentar ejecutarse en tarjetas de 16 GB o superiores mediante exllamav3, aunque el autor advierte que en su caso no logro que cupiera comodamente. Es adecuada para prototipos y pruebas locales.
- Evaluacion de calidad de cuantizacion: las graficas de divergencia KL y perplejidad permiten comparar el impacto de cada bpw antes de elegir una revision para produccion, usando el 6.0 bpw como referencia donante.
- Servicio de generacion de texto en servidores con GPU de 24 GB o mas: las revisiones de 4.0 y 4.25 bpw ofrecen un equilibrio entre tamano y fidelidad al modelo original para endpoints de inferencia.
- Investigacion sobre tecnicas Self-Calibrated: los parametros MIN_K, MAX_K, K_STEP y ALPHA documentados sirven como caso de estudio reproducible para ajustar la calibracion EXL3 en modelos de 31B.
- Fine-tuning o evaluacion comparativa de variantes cuantizadas: al mantener la licencia Apache 2.0, se puede integrar en pipelines de evaluacion interna para medir degradacion por cuantizacion.
- Despliegue en entornos con almacenamiento limitado: las revisiones de 3.00 y 3.10 bpw reducen el peso a unos 14-15 GiB, lo que facilita su distribucion y almacenamiento en comparacion con el repo completo de 148,5 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye unicamente graficas de divergencia KL media, perplejidad y distribuciones de divergencia KL por token frente a bits por peso, sin valores numericos textuales en la model card.

## Requisitos de hardware

- VRAM estimada: la revision de 3.00 bpw pesa 14,29 GiB y la de 3.10 bpw 14,63 GiB; a ello hay que sumar el espacio de cache KV y overhead del runtime, por lo que en la practica se necesita mas VRAM que el peso de los pesos.
- GPU de consumo: el autor indica que intento que las cuantizaciones EXL3 cupieran en su tarjeta de 16 GB y no lo consiguio; por tanto, no se garantiza su funcionamiento en GPUs de 16 GB.
- GPU recomendadas: no disponibles de forma explicita; por el tamano del modelo, se necesitarian GPUs con 24 GB o mas para las revisiones de 3-4 bpw, y mas VRAM para 6.0 bpw.
- Opciones de despliegue: exllamav3 (formato EXL3). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato de cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- El autor declara explicitamente que no ha probado manualmente estas cuantizaciones y que no garantiza que no esten rotas.
- Las revisiones de 4.0 y 4.25 bpw podrian tener un error de calibracion (MIN_K=3 en lugar de 2), segun el propio autor.
- La cuantizacion a 3 bpw o menos puede degradar la calidad; el autor considera que bajar de 3.0 bpw no compensa.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia y las condiciones del modelo base zerofata/G4-LuneLight-31B antes de un despliegue en produccion.
- El repo tiene un tamano total de 148,5 GB, lo que exige planificar el almacenamiento si se descargan varias revisiones.
- No se dispone de datos de benchmarks que permitan validar la calidad final de cada revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tetraturtle/G4-LuneLight-31B-exl3
- Modelo base: https://huggingface.co/zerofata/G4-LuneLight-31B
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Herramienta ezexl3: https://github.com/UnstableLlama/ezexl3
