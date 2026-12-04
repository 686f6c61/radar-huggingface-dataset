# soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF

## Resumen

Este repositorio aloja una cuantizacion GGUF en formato MXFP4 de un modelo identificado por el autor como Qwen4-35B-A3B, en una variante etiquetada como "Uncensored", con ajuste para japones ("ja-fixed") y publicada bajo licencia Apache 2.0. Por la nomenclatura, se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones de parametros activos por token, si bien la model card no confirma ninguno de estos datos. El autor es el usuario de Hugging Face soyaakinohara y el repositorio se creo el 4 de diciembre de 2026, sin descargas ni interacciones registradas en el momento de redactar esta ficha.

El interes practico del repositorio es acotado: la model card publicada esta practicamente vacia (solo contiene la declaracion de licencia), de modo que no hay informacion verificable sobre el proceso de cuantizacion, el dataset de ajuste, los hiperparametros empleados ni las capacidades reales del modelo resultante. Cualquier evaluacion seria exige descargar los pesos y validarlos por cuenta propia.

La relevancia de esta ficha es, por tanto, principalmente documental: sirve para dejar constancia de la existencia del artefacto, de su licencia declarada y de las precauciones que conviene tomar antes de integrarlo en un pipeline de produccion, dado el vacio de informacion tecnica disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la nomenclatura sugiere transformer MoE, sin confirmar) |
| Parametros totales | no disponible (la nomenclatura sugiere ~35B, sin confirmar) |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato GGUF) |
| Idiomas soportados | no disponible (la etiqueta "ja" sugiere japones, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion MXFP4) |

## Arquitectura y entrenamiento

No hay informacion en la model card sobre la arquitectura del modelo base ni sobre el proceso de entrenamiento. La denominacion "Qwen4-35B-A3B" apunta a un transformer con mezcla de expertos, donde "A3B" indicaria unos 3.000 millones de parametros activos sobre un total de 35.000 millones, pero se trata de una inferencia a partir del nombre y no de un dato documentado en el repositorio. Tampoco se especifica el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni las tecnicas de alineacion aplicadas.

Respecto al sufijo "Uncensored", no se documenta que tipo de ajuste se realizo para eliminar restricciones de rechazo, ni que dataset se uso, ni si se aplico algun proceso de abliteration o fine-tuning especifico. El sufijo "ja-fixed" sugiere una correccion o ajuste orientado al japones, pero no se detalla en que consistio ni que problemas previos resolvia. La cuantizacion MXFP4 en formato GGUF es el unico elemento tecnico concreto del repositorio, y aun asi no se indica la herramienta de conversion empleada (por ejemplo, llama.cpp), el tamano final del archivo ni la verificacion de perplejidad tras la cuantizacion.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Por la nomenclatura del modelo base cabria esperar generacion de texto, razonamiento y codigo, pero no hay confirmacion en el repositorio.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la etiqueta "ja" sugiere enfasis en japones, sin confirmar.
- Modo de razonamiento extendido (thinking), vision o audio: no disponible.

## Casos de uso

- Evaluacion comparativa de cuantizaciones: descargar el GGUF y medir perplejidad y calidad de generacion frente al modelo base en tareas controladas, para determinar si la cuantizacion MXFP4 introduce degradacion significativa.
- Pruebas de despliegue en llama.cpp: cargar el archivo en llama.cpp u Ollama para verificar compatibilidad del formato MXFP4 y medir velocidad de generacion en hardware local.
- Investigacion sobre ajustes "uncensored": analizar el comportamiento del modelo ante prompts que el modelo base rechazaria, documentando tasas de rechazo y calidad de respuesta.
- Validacion de soporte del japones: ejecutar baterias de evaluacion en japones para comprobar si el ajuste "ja-fixed" corrige los problemas que motivaron su publicacion.
- Experimentacion en entornos de investigacion con requisitos de licencia permisiva: al declararse Apache 2.0, el artefacto puede usarse en prototipos internos, siempre que se verifique la licencia del modelo base original.
- Analisis de robustez y sesgos: someter el modelo a pruebas de sesgo y alucinacion para caracterizar el efecto del ajuste sin censura sobre la fiabilidad factual.

En todos los casos, el uso en produccion exigiria una evaluacion previa propia, dado que el repositorio no aporta evidencia de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Como referencia orientativa, un modelo de ~35B parametros en cuantizacion de 4 bits requiere del orden de 18-22 GB solo para los pesos, mas overhead de contexto y cache KV; esta cifra es una estimacion generica y no un dato del repositorio.
- GPU recomendadas: no disponible. Por el tamano estimado, serian necesarias GPU con 24 GB o mas (RTX 3090, RTX 4090, A6000, L40S, A100) o configuraciones multi-GPU.
- Compatibilidad con GPU de consumo: probable en GPUs de 24 GB con cuantizacion de 4 bits y contexto reducido, sin confirmacion del autor.
- Opciones de despliegue: llama.cpp y Ollama son las opciones naturales para GGUF; vLLM y TGI requeririan conversion a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no identifica con precision el modelo base ni sus caracteristicas, por lo que no es posible establecer una comparacion fiable con alternativas de la misma categoria.

## Limitaciones y advertencias

- La model card esta practicamente vacia: no hay documentacion sobre arquitectura, entrenamiento, evaluacion ni limitaciones.
- El sufijo "Uncensored" implica que el modelo puede generar contenido que otros modelos rechazarian; no hay evaluacion de seguridad publicada.
- Riesgo elevado de alucinacion y de comportamiento impredecible al no existir benchmarks ni evaluaciones de calidad.
- La cuantizacion MXFP4 puede degradar la calidad respecto al modelo original; no se aporta ninguna medicion de perplejidad.
- La licencia Apache 2.0 se declara en el repositorio, pero no se verifica que el modelo base original permita la redistribucion bajo esos terminos; conviene comprobar la licencia del modelo fuente antes de uso comercial.
- El ajuste "ja-fixed" no esta documentado: se desconoce que se corrigio y si la correccion es completa.
- Sin descargas ni interacciones registradas, no hay evidencia de la comunidad sobre el funcionamiento del artefacto.
- No se indica la herramienta de cuantizacion ni el hash de los pesos, lo que dificulta la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/soyaakinohara/Qwen4-35B-A3B-Uncensored-ja-fixed-MXFP4-GGUF
- No se han encontrado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
