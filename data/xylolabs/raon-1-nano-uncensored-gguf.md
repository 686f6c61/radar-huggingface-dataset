# Xylolabs/Raon-1-nano-Uncensored-GGUF

## Resumen

Raon-1-nano-Uncensored-GGUF es la version cuantizada y "abliterated" (sin los mecanismos de rechazo habituales) del modelo KRAFTON/Raon-1-nano, publicada por Xylolabs. Se distribuye exclusivamente en formato GGUF para su uso con llama.cpp y otros motores compatibles, e incluye cuantizaciones generadas con calibracion imatrix. El modelo base cuenta con aproximadamente 3.130 millones de parametros y esta orientado a generacion de texto conversacional.

La relevancia de esta ficha radica en que combina tres factores poco frecuentes: un modelo base de tamano "nano" (3B), un proceso de abliteration que elimina las capas de rechazo del modelo original, y un empaquetado GGUF listo para ejecutarse en hardware de consumo. Los idiomas declarados son coreano (ko) e ingles (en), y la licencia es Apache 2.0, lo que facilita su integracion en proyectos comerciales siempre que se respete el acceso restringido del repositorio.

El repositorio tiene un tamano de 17,7 GB, coherente con un conjunto amplio de cuantizaciones de un modelo de 3B de parametros. En el momento de redactar esta ficha cuenta con 19.401 descargas y 1 like en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base KRAFTON/Raon-1-nano) |
| Parametros totales | 3.130.811.440 (~3,13 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado, con calibracion imatrix (niveles concretos no disponibles) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KRAFTON/Raon-1-nano en la informacion proporcionada. Los metadatos del Hub indican que se trata de un modelo de generacion de texto de aproximadamente 3,13 mil millones de parametros, y que la variante publicada por Xylolabs deriva de un proceso de finetuning/abliteration sobre ese base (etiquetas `base_model:KRAFTON/Raon-1-nano` y `base_model:finetune:KRAFTON/Raon-1-nano`).

El proceso de abliteration consiste en identificar y modificar las direcciones de activacion responsables de los comportamientos de rechazo del modelo original, de modo que el modelo deje de negarse a responder a determinadas peticiones. Las cuantizaciones incluyen calibracion imatrix, una tecnica que ajusta los factores de cuantizacion por capa usando estadisticas de activacion de un corpus de calibracion, lo que suele preservar mejor la calidad en niveles bajos de bits que la cuantizacion uniforme. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y generacion de texto general, heredados del modelo base.
- Modo conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue mediante APIs compatibles con OpenAI.
- Ejecucion local mediante llama.cpp y motores derivados (Ollama, LM Studio, entre otros).
- Comportamiento sin rechazos (uncensored) en las areas donde el modelo base aplicaba filtros.
- Soporte de tool calling / function calling: no disponible.
- Soporte de vision, audio o modalidades adicionales: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- **Generacion de texto en local en hardware de consumo**: al ser un GGUF de ~3B de parametros, puede ejecutarse en GPU de gama media o incluso en CPU con cuantizaciones bajas, lo que lo hace adecuado para prototipos y aplicaciones de escritorio sin conexion a la nube.
- **Asistentes conversacionales en coreano e ingles**: el modelo declara soporte para ambos idiomas, por lo que puede emplearse en chatbots bilingues donde se requiera privacidad y ejecucion local.
- **Investigacion sobre seguridad y alineacion**: la variante abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, lo que resulta util para analizar sesgos, riesgos y efectos de la abliteration en modelos pequenos.
- **Generacion de contenido creativo sin filtros**: escritura de ficcion, guiones o dialogos donde el modelo base aplicaria rechazos innecesarios; el modelo puede usarse como generador creativo en pipelines editoriales con revision humana.
- **Integracion via API compatible con endpoints**: la etiqueta `endpoints_compatible` permite desplegarlo detras de una capa compatible con OpenAI para sustituir llamadas a modelos en la nube en tareas de generacion de texto de baja complejidad.
- **Aplicaciones de texto en tiempo real**: un modelo de ~3B cuantizado tiene baja latencia en GPU de consumo, lo que permite respuestas interactivas en interfaces de chat o asistentes de escritorio.
- **Procesamiento de texto offline en dispositivos**: adecuado para dispositivos con recursos limitados donde no se quiere enviar datos a servidores externos, como herramientas de notas o correccion de texto en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: para un modelo de ~3,13B de parametros, las cuantizaciones Q4 rondaran los 2-2,5 GB de VRAM, las Q8 en torno a 3,5 GB y las FP16 aproximadamente 6,5 GB (estimaciones genericas basadas en el tamano de parametros; los niveles exactos del repositorio no estan disponibles).
- **GPU recomendadas**: cualquier GPU con 4 GB o mas de VRAM puede ejecutar cuantizaciones bajas; una RTX 3060 (12 GB) o superior permite ejecutar las cuantizaciones de mayor calidad con margen para el contexto. No se dispone de datos especificos del modelo sobre rendimiento en A100 o H100.
- **Consumer GPU**: si, es un modelo disenado para caber en GPUs de consumo; cabe en tarjetas de 4-8 GB con cuantizaciones Q4-Q8.
- **Opciones de despliegue**: llama.cpp (formato nativo), Ollama, LM Studio, KoboldCpp, y servidores compatibles con endpoints OpenAI. El soporte de vLLM o TGI no esta confirmado en la informacion proporcionada.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Raon-1-nano-Uncensored-GGUF | ~3,13B | no disponible | Apache 2.0 | GGUF (cuantizado, imatrix) | Variante abliterated del base KRAFTON/Raon-1-nano; idiomas ko/en |
| KRAFTON/Raon-1-nano | ~3,13B (base) | no disponible | Apache 2.0 (segun modelo base) | no disponible | Modelo original sin abliteration |
| Otros GGUF abliterated de ~3B (p. ej. familias Llama-3.2-3B / Qwen2.5-3B abliterated) | ~3B | 8K-32K segun familia | segun modelo | GGUF | Alternativas comerciales habituales; requiere verificar licencia y calidad de cuantizacion |

La comparativa con modelos concretos no puede completarse con datos de la informacion proporcionada; solo se confirman los datos del modelo base y de esta variante.

## Limitaciones y advertencias

- **Acceso restringido (gated)**: el repositorio requiere aceptar condiciones en Hugging Face antes de la descarga, lo que condiciona el uso automatizado y la distribucion.
- **Sesgos conocidos**: el proceso de abliteration puede amplificar sesgos y comportamientos indeseados del modelo base; no se han publicado evaluaciones de sesgo en la informacion disponible.
- **Riesgo de alucinacion**: como modelo de ~3B de parametros, la tendencia a inventar datos es mayor que en modelos grandes; se recomienda validacion humana en usos sensibles.
- **Idiomas limitados**: solo se declaran coreano e ingles; el rendimiento en castellano no esta garantizado y probablemente sea deficiente.
- **Sin datos de contexto**: no se especifica la longitud de contexto, lo que complica dimensionar ventanas para tareas de contexto largo.
- **Uso comercial**: la licencia Apache 2.0 permite uso comercial, pero la naturaleza "uncensored" del modelo puede implicar riesgos legales y de reputacion si se emplea en produccion sin moderacion adicional; las condiciones del acceso restringido pueden anadir restricciones.
- **Ausencia de benchmarks**: no hay datos publicados de MMLU, HumanEval, GSM8K ni similares, por lo que no es posible evaluar su calidad frente a alternativas.
- **Conjunto de cuantizaciones no detallado**: no se listan los niveles exactos de cuantizacion disponibles en el repo (pese a los 17,7 GB de tamano), lo que obliga a inspeccionar los archivos antes de elegir.

## Enlaces

- [Hugging Face - Xylolabs/Raon-1-nano-Uncensored-GGUF](https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-GGUF)
- [Modelo base - KRAFTON/Raon-1-nano](https://huggingface.co/KRAFTON/Raon-1-nano)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Ollama](https://ollama.com)
