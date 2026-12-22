# Yiriru/gemma-4-12B-it-pure-GGUF

## Resumen

Yiriru/gemma-4-12B-it-pure-GGUF es una cuantizacion en formato GGUF del modelo google/gemma-4-12B-it, publicada por el usuario Yiriru en Hugging Face. Se trata de un modelo conversacional de aproximadamente 11.907 millones de parametros (11,9 B) derivado del modelo base de Google, redistribuido bajo licencia Apache 2.0. El repo ocupa 53,4 GB y emplea cuantizacion con imatrix (importance matrix), una tecnica que reduce el error de cuantizacion ponderando los pesos segun su importancia en activaciones reales.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de la familia Gemma 4 de 12 B en hardware de consumo mediante llama.cpp u otros motores compatibles con GGUF. Al ser una cuantizacion pura (pure) sin modificaciones adicionales del modelo original, su comportamiento deberia ser fiel al modelo base de Google, con las perdidas propias de la cuantizacion.

La model card publicada es minima: solo declara la licencia y el modelo base, sin detallar arquitectura, datos de entrenamiento ni capacidades. Por ello, buena parte de las especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-12B-it; familia Gemma 4) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 53,4 GB |
| Modelo base | google/gemma-4-12B-it |
| Tags | gguf, imatrix, conversational, endpoints_compatible |
| Descargas / likes | 0 / 1 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base google/gemma-4-12B-it en la informacion proporcionada. Por la nomenclatura de la familia Gemma y el tamano de 11,9 B de parametros, se trata previsiblemente de un transformer denso de la cuarta generacion de Gemma, pero no se confirma en los datos disponibles. Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La unica innovacion tecnica documentada en esta ficha es el uso de imatrix para la cuantizacion GGUF. La importance matrix se calcula a partir de activaciones de calibracion y permite asignar mas precision a los pesos con mayor impacto, lo que reduce la degradacion de calidad respecto a una cuantizacion uniforme. El sufijo "pure" sugiere que no se han aplicado modificaciones adicionales (por ejemplo, merges o fine-tuning) sobre el modelo base.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Compatibilidad con endpoints de inferencia (tag "endpoints_compatible").
- Capacidades de razonamiento, codigo o matematicas: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con llama.cpp u Ollama en una estacion de trabajo para mantener conversaciones multi-turno sin enviar datos a la nube, gracias a su formato GGUF y a su tamano de 11,9 B.
- Prototipado de aplicaciones con endpoints compatibles: el tag endpoints_compatible permite servirlo con motores tipo vLLM o servidores compatibles con la API de OpenAI, facilitando pruebas de integracion en pipelines existentes.
- Evaluacion comparativa de cuantizaciones: al ser una cuantizacion "pure" con imatrix, sirve como referencia para medir la perdida de calidad frente al modelo base en tareas de generacion.
- Generacion de texto en entornos con GPU de consumo: con cuantizaciones de 4 a 8 bits cabe en GPUs de 16-24 GB, permitiendo uso offline en portatiles o equipos de escritorio.
- Investigacion academica sobre cuantizacion: util para estudiar el efecto de imatrix en modelos de ~12 B comparando perplejidad y calidad de salida.
- Despliegue en entornos aislados o air-gapped: al ser un artefacto GGUF autocontenido con licencia Apache 2.0, puede distribuirse en redes internas sin dependencias de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en cuantizacion Q4_K_M, 10-12 GB en Q5/Q6 y 13-15 GB en Q8_0 (estimacion orientativa basada en 11,9 B de parametros; los niveles exactos de cuantizacion del repo no estan documentados).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB) o RTX 3090 (24 GB) para cuantizaciones altas; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion Q4/Q5; en 12 GB solo con cuantizaciones bajas o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y servidores compatibles con GGUF; el tag endpoints_compatible sugiere soporte en motores con API tipo OpenAI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yiriru/gemma-4-12B-it-pure-GGUF | 11,9 B | no disponible | Apache 2.0 | GGUF | Cuantizacion imatrix del base |
| google/gemma-4-12B-it | 11,9 B | no disponible | no disponible | safetensors (previsible) | Modelo base oficial |
| Otras cuantizaciones GGUF de Gemma 4 12B | 11,9 B | no disponible | segun autor | GGUF | Sin datos comparativos disponibles |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al derivar del modelo base de Google hereda los sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable como en cualquier LLM de ~12 B.
- La cuantizacion introduce degradacion de calidad respecto al modelo original, especialmente en niveles bajos; los niveles incluidos en el repo no estan documentados.
- Licencia Apache 2.0 declarada por el autor de la cuantizacion; conviene verificar que el modelo base google/gemma-4-12B-it permite esa redistribucion, ya que la licencia del base no aparece en los datos.
- Repositorio con 0 descargas y 1 like: sin evidencia de uso en produccion ni validacion comunitaria.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano sin evaluacion previa.
- Longitud de contexto no disponible: limita el diseno de aplicaciones que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Yiriru/gemma-4-12B-it-pure-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
