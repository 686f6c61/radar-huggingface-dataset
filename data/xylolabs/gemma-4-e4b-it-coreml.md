# Xylolabs/gemma-4-E4B-it-CoreML

## Resumen

gemma-4-E4B-it-CoreML es una conversion a Core ML del modelo de generacion de texto google/gemma-4-E4B-it, preparada por Xylolabs para su ejecucion en el Apple Neural Engine (ANE) de los chips de Apple silicon. El paquete incluye los pesos cuantizados a 8 bits y una ventana maxima de 4.096 tokens compartida entre prompt y respuesta, con un tamano de repositorio de 8,4 GB.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de la familia Gemma 4 de forma local en Macs con Neural Engine, con cifras medidas de rendimiento y fidelidad frente al original en FP32. En un Mac mini con M4 el modelo lee prompts a 541 tokens por segundo con un consumo de 0,013 J por token y genera respuestas a 11,8 tokens por segundo con 0,50 J por token, manteniendo esas cifras hasta el limite de 4.096 tokens.

No se dispone de informacion sobre el numero de parametros totales, la arquitectura interna ni los idiomas oficialmente soportados en la documentacion proporcionada; la model card solo menciona pruebas de fidelidad en textos en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (prompt y respuesta combinados) |
| Tipos de cuantizacion | pesos a 8 bits (8-bit weights) |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en ingles y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquetes para Apple Neural Engine) |

| Otro dato | Valor |
|---|---|
| Libreria | coreml (coremltools) |
| Tamano del repositorio | 8,4 GB |
| Espacio libre en disco recomendado | unos 18 GB (la mitad para la copia preparada por macOS para el Neural Engine) |
| Requisitos de sistema | Apple silicon con macOS 15 o posterior |
| Pipeline | text-generation |
| Modelo base | google/gemma-4-E4B-it |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna del modelo base google/gemma-4-E4B-it (tipo de transformer, mecanismos de atencion, datos de entrenamiento, uso de RLHF o DPO). La model card de esta publicacion solo describe el proceso de conversion: empaquetado de los pesos del modelo de texto a 8 bits en formato Core ML para ejecucion en el Neural Engine, con una ventana maxima de 4.096 tokens.

La innovacion tecnica documentada es la propia conversion y su validacion de fidelidad: frente al modelo original en FP32 ejecutado en el Neural Engine, la divergencia KL es de 0,0016 en WikiText-2, 0,0015 en Wikipedia en coreano y 0,0011 en conversaciones en ingles y coreano. El porcentaje de coincidencia en el token mas probable es del 98,3 %, 99,4 % y 98,9 % respectivamente. La model card remite a BENCHMARKS.md para la misma tabla frente al original en BF16. El repositorio asociado del autor es XylolabsInc/tensix-bfp-gptq.

## Capacidades

- Generacion de texto autoregresiva a traves de Core ML, con acceso a `read` (procesado del prompt) y `logits` (distribucion de salida) para construir bucles de muestreo propios.
- Ejecucion local en el Apple Neural Engine de chips Apple silicon, sin GPU dedicada.
- Ventana de contexto de 4.096 tokens compartida entre prompt y respuesta, con velocidad y consumo estables hasta ese limite.
- Uso mediante un script de referencia (`gemma.py`) y descarga con `huggingface_hub`.
- Idiomas: no disponible; las evaluaciones publicadas cubren ingles y coreano.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Asistentes locales en Mac para equipos de desarrollo: el modelo se ejecuta integramente en el Neural Engine con unos 18 GB de disco libre, lo que permite tener un asistente de texto privado en un portatil o Mac mini sin depender de la nube.
- Preguntas y respuestas sobre documentacion tecnica corta: con 4.096 tokens de ventana compartida, cabe un prompt de contexto moderado y una respuesta, y el procesado del prompt a 541 tokens/s en un M4 reduce la espera inicial a unos pocos segundos.
- Generacion de texto en aplicaciones de escritorio macOS: la libreria coreml y la API `Model` con `read` y `logits` facilitan integrar generacion en apps nativas con bucles de muestreo personalizados.
- Procesamiento por lotes de textos cortos en local: el bajo consumo de 0,013 J por token en lectura de prompt y 0,50 J por token en generacion hace viable ejecutar muchas peticiones en un Mac mini con consumo energetico reducido.
- Traduccion o redaccion en ingles y coreano: las evaluaciones de fidelidad del autor incluyen Wikipedia y conversaciones en coreano, lo que respalda el uso en esos idiomas.
- Prototipado y evaluacion de modelos cuantizados: la tabla de divergencia KL frente al original en FP32 y BF16 permite usar este paquete como referencia para comparar tecnicas de cuantizacion en Apple silicon.

## Benchmarks y rendimiento

Fidelidad frente al modelo original en FP32 ejecutado en el Neural Engine (menor KL es mejor):

| Texto | Divergencia KL | Coincidencia en el token mas probable |
|---|---:|---:|
| WikiText-2 | 0,0016 | 98,3 % |
| Wikipedia en coreano | 0,0015 | 99,4 % |
| Conversaciones en ingles y coreano | 0,0011 | 98,9 % |

Velocidad y consumo en un Mac mini con chip M4:

| Tarea | Velocidad | Consumo |
|---|---:|---:|
| Respuesta (generacion) | 11,8 tokens/s | 0,50 J por token |
| Lectura de prompt | 541 tokens/s | 0,013 J por token |

Ambas cifras se mantienen hasta los 4.096 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica que BENCHMARKS.md contiene la misma tabla de fidelidad frente al original en BF16.

## Requisitos de hardware

- Ejecucion en Apple silicon con macOS 15 o posterior; el destino es el Apple Neural Engine.
- Disco: alrededor de 18 GB libres, la mitad para la copia que macOS prepara para el Neural Engine; el repositorio ocupa 8,4 GB.
- Memoria: no disponible en la informacion proporcionada.
- GPU recomendadas: no aplica una GPU dedicada; el rendimiento reportado corresponde a un Mac mini con chip M4.
- Cabe en hardware de consumo de Apple (chips M-series), siempre que el modelo con macOS habilite el Neural Engine.
- Despliegue: coremltools y el script `gemma.py` incluido en el repositorio, tras instalar `coremltools`, `numpy`, `tokenizers` y `huggingface_hub`.
- Arranque: la primera ejecucion tarda unos 77 segundos mientras macOS prepara la copia para el Neural Engine; las siguientes, aproximadamente 1 segundo.
- Latencia y throughput medidos en Mac mini M4: 541 tokens/s en lectura de prompt y 11,8 tokens/s en generacion, con 0,013 J y 0,50 J por token respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento reportado | Licencia |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-CoreML | no disponible | 4.096 tokens | Core ML 8 bits | 541 tok/s lectura, 11,8 tok/s generacion en M4 | Apache-2.0 |
| google/gemma-4-E4B-it (original) | no disponible | no disponible | no disponible | Referencia FP32/BF16 para las metricas de fidelidad | no disponible |
| Otros modelos cuantizados para Apple silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La ventana de contexto queda fijada en 4.096 tokens compartidos entre prompt y respuesta; no sirve para tareas que requieran prompts o salidas mas largas.
- Solo se ejecuta en Apple silicon con macOS 15 o posterior y Neural Engine; no es portable a GPUs NVIDIA/AMD ni a Linux o Windows mediante las herramientas documentadas.
- Requiere unos 18 GB libres de disco, el doble del tamano del repositorio, por la copia que prepara macOS para el Neural Engine.
- Las metricas de fidelidad demuestran cercania al original, no calidad absoluta de la generacion; como cualquier modelo de lenguaje, puede alucinar o producir texto incorrecto.
- Idiomas: no hay lista oficial de idiomas soportados; la evidencia de fidelidad se limita a ingles y coreano.
- No se documentan capacidades de tool calling, agentes, vision ni razonamiento extendido en esta publicacion.
- Licencia Apache-2.0, la misma que el modelo original; consultar LICENSE y NOTICE del repositorio y las condiciones del modelo base google/gemma-4-E4B-it antes de uso comercial.
- No se detallan sesgos conocidos en la informacion disponible.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-CoreML
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio del autor para el pipeline de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (tabla de fidelidad frente al original en BF16, referenciada en la model card)
- LICENSE y NOTICE dentro del repositorio del modelo
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
