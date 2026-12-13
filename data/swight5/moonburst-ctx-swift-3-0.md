# Swight5/Moonburst-CTX-Swift-3.0

## Resumen

Moonburst-CTX-Swift-3.0 es un adaptador DoRA (variante de LoRA con descomposicion de magnitud y direccion) publicado por el usuario Swight5 (Chuck Lee) para un modelo padre multimodal cuantizado de la familia Moonburst. El adaptador esta especializado en transcripcion visual y lectura de texto en imagenes: su autor reporta 817 respuestas correctas sobre 1000 prompts de OCRBench. No es un modelo autonomo, sino un conjunto de pesos que debe aplicarse sobre el modelo padre correspondiente mediante un runtime DoRA.

El adaptador contiene 88.694.784 parametros entrenados distribuidos en 252 capas objetivo, con rango 32. El modelo pre-fusion combinado (padre mas adaptador) declara 9.460.482.450 parametros unicos, lo que situa al conjunto en la categoria de aproximadamente 9,5 mil millones de parametros. El entrenamiento se completo en 100 pasos de optimizador con un pico de asignacion de 13,601 GB en Apple Silicon, dentro de un presupuesto de 18 GB.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, cuya model card omite el identificador exacto del modelo padre y el runtime necesario, de modo que una descarga limpia no permite ejecutar inferencia sin trabajo adicional de identificacion. Resulta util como ejemplo de adaptacion eficiente (DoRA de bajo rango sobre modelo cuantizado) y como caso de evaluacion multimodal con resultados mixtos: bueno en OCR, perfecto en reconocimiento de modalidad termica y nulo en audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (rank 32) sobre modelo padre multimodal cuantizado; arquitectura del padre no disponible |
| Parametros totales | 88.694.784 en el adaptador; 9.460.482.450 en el modelo pre-fusion combinado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | el adaptador requiere un padre cuantizado; formatos concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + adapter_config.json; SHA256SUMS incluido |

## Arquitectura y entrenamiento

El artefacto es un adaptador DoRA de rango 32 aplicado sobre 252 capas objetivo de un modelo padre multimodal cuantizado. DoRA descompone cada matriz de pesos en magnitud y direccion, lo que suele permitir ajustes de mayor calidad que LoRA estandar con el mismo presupuesto de parametros. El adaptador no incluye cabeza reflex auxiliar, modelo de navegador ni motor de razonamiento separado, segun la model card.

El entrenamiento consistio en 100 pasos de optimizador (100/100 completados) con un pico de 13,601 GB de asignacion en Apple Silicon, dentro de un presupuesto de 18 GB. La coleccion de datos incluye PixMo, con selecciones especificas por tarea de COCO y FineGym; el aviso NOTICE menciona derechos de medios no resueltos. No se detallan el numero total de tokens, la composicion exacta del dataset ni si hubo RLHF o DPO. La evaluacion se realizo sobre un conjunto congelado con tres tareas: OCRBench, Thermal (reconocimiento de modalidad) y Audio.

## Capacidades

- Transcripcion visual y lectura de texto en imagenes: 817 respuestas correctas de 1000 en OCRBench, el resultado mas solido del adaptador.
- Reconocimiento de modalidad termica: 160 de 160 correctas, aunque la propia model card aclara que esta tarea mide unicamente reconocimiento de modalidad, no comprension termica.
- Procesamiento multimodal de imagen y consulta de texto: el diagrama de la model card describe el flujo imagen + query a traves del padre y el adaptador hasta una prediccion.
- Audio: no soportado en la practica; las 202 salidas de la tarea de audio fueron invalidas bajo la regla de puntuacion original.
- Tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Digitalizacion de documentos impresos: el adaptador puede leer texto en imagenes y devolver transcripciones, adecuado para pipelines de captura de facturas o formularios, aunque el autor recomienda probar la letra pequena por separado antes de confiar en el para trabajo documental.
- Extraccion de texto en capturas de pantalla: util para convertir imagenes de interfaz en texto estructurado en herramientas de accesibilidad o automatizacion de QA.
- Preprocesado OCR en flujos de archivo: combinado con el padre cuantizado, puede servir como paso de lectura previo a un motor de busqueda documental, con la ventaja de un adaptador de solo 0,4 GB de repositorio.
- Clasificacion de modalidad de imagen: el resultado perfecto en la tarea Thermal sugiere uso como filtro para distinguir imagenes termicas de otro tipo antes de enviarlas a un modelo especializado.
- Investigacion sobre adaptacion eficiente: el adaptador es un caso reproducible de DoRA rank 32 sobre 252 capas con presupuesto de 18 GB en Apple Silicon, util para estudiar tecnicas de ajuste con recursos limitados.
- Prototipado en macOS: el flujo de descarga y verificacion con `hf download` y `shasum -a 256 -c SHA256SUMS` esta documentado para Terminal, lo que facilita experimentos locales en equipos de Apple.
- Evaluacion comparativa de robustez multimodal: las tres tareas congeladas (OCR, termica, audio) permiten medir donde falla un adaptador pequeno antes de integrarlo en produccion.

## Benchmarks y rendimiento

| Tarea | Correctas / total | Invalidas | Latencia p95 (ms) |
|---|---:|---:|---:|
| OCRBench | 817 / 1.000 | 0 | 4.093,6 |
| Thermal | 160 / 160 | 0 | 418,4 |
| Audio | 0 / 202 | 202 | 379,5 |

Las salidas invalidas se mantienen en el denominador. Thermal mide solo reconocimiento de modalidad. Las 202 salidas de audio fueron invalidas bajo la regla de puntuacion original. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el autor advierte que el pico de 13,601 GB durante entrenamiento en Apple Silicon no garantiza el consumo de memoria en otra maquina.
- Modelo combinado de 9.460.482.450 parametros: en cuantizacion de 4 bits requeriria del orden de 5-6 GB solo para pesos, mas overhead de activaciones y vision; en 8 bits, alrededor de 10 GB; en FP16, unos 19 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo combinado encaja en RTX 4090 (24 GB) en cuantizaciones de 4 y 8 bits, y en A100/H100 con margen amplio.
- Cabe en GPU de consumo: probablemente si en RTX 3090/4090 y tarjetas con 16 GB o mas en cuantizacion de 4 bits, sujeto a verificacion empirica.
- Opciones de despliegue: el autor indica cargar el padre cuantizado y su procesador en un runtime DoRA, aplicando `model.safetensors` con los targets y la escala de `adapter_config.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con ellos no esta confirmada.
- Latencia y throughput: solo se publican latencias p95 por tarea (4.093,6 ms en OCRBench, 418,4 ms en Thermal, 379,5 ms en Audio); no hay datos de throughput.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma familia ni resultados cruzados con otros adaptadores o modelos multimodales de tamano similar.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo padre cuantizado exacto, cuyo identificador y runtime se omiten en el paquete, por lo que una descarga limpia no basta para ejecutar inferencia.
- El autor recomienda detener la carga ante cualquier target ausente o desajuste de forma en `adapter_config.json`.
- Rendimiento nulo en audio: 202 de 202 salidas invalidas; no debe usarse para tareas de audio.
- El resultado en Thermal mide solo reconocimiento de modalidad, no comprension del contenido termico.
- El propio autor advierte de probar la letra pequena por separado antes de confiar en el modelo para trabajo documental.
- Derechos de medios no resueltos en la coleccion de entrenamiento (PixMo, COCO, FineGym), segun NOTICE; conviene revisar la atribucion antes de uso comercial pese a la licencia Apache 2.0.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Modelo con cero descargas y cero likes en el momento de la consulta: sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Swight5/Moonburst-CTX-Swift-3.0
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
