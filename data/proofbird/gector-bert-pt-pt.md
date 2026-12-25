# proofbird/gector-bert-pt-pt

## Resumen

`gector-bert-pt-pt` es un modelo de corrección gramatical (GEC) para portugués europeo desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura proofbird.app. Se basa en la arquitectura GECToR, un enfoque de etiquetado de secuencias (token classification) en el que el modelo no reescribe el texto completo, sino que predice una etiqueta de edición por token (mantener, borrar, sustituir, insertar, cambiar mayúsculas, corregir acentos) que se aplica iterativamente hasta cinco veces. Sobre el encoder `neuralmind/bert-base-portuguese-cased` (BERTimbau) se añaden una cabeza de etiquetado con 350 etiquetas de edición y una cabeza de detección de errores.

El modelo está exportado a ONNX en precisión fp32 para ejecutarse en CPU, lo que lo hace apto para corrección gramatical en dispositivo (on-device) sin GPU ni conexión a servicios externos. Es relevante porque cubre específicamente portugués europeo (uso de `estar a` + infinitivo, enclisis, formas de `tu`, léxico como `equipa` o `autocarro`), un área con mucha menos cobertura que el portugués de Brasil, y porque publica un ONNX inspeccionable que cualquiera puede auditar y ejecutar localmente con ONNX Runtime.

Según la model card, la versión 2.3.1 corresponde a la ejecución de entrenamiento `2026-12-18-2124` y es la que descarga la aplicación Proofbird. El modelo se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) con cabeza GECToR de etiquetado de tokens; 350 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (encoder base: BERT base, ~110 M de parámetros según arquitectura de referencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitación propia de BERT base, no indicada explícitamente en la ficha) |
| Tipos de cuantizacion | exportación ONNX fp32; no se documentan otras precisiones (int8, fp16) |
| Idiomas soportados | portugués europeo (pt-PT); tolera variantes brasileñas sin corregirlas |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fp32); repositorio de 1,3 GB |
| Modelo base | neuralmind/bert-base-portuguese-cased (BERTimbau, MIT) |
| Tarea (pipeline) | token-classification |
| Librería | onnx |

## Arquitectura y entrenamiento

El modelo sigue el enfoque GECToR: un encoder BERT base cased preentrenado sobre texto portugués por el grupo Neuralmind (BERTimbau, licencia MIT) al que se superponen dos cabezas. La primera predice, para cada token, una de 350 etiquetas de edición: mantener, borrar, sustituir por una palabra del vocabulario, añadir una palabra, cambiar mayúsculas, cambiar la forma verbal o restaurar acentos. La segunda es una cabeza de detección de errores. En inferencia, las ediciones predichas se aplican y la frase se reetiqueta en un bucle de hasta cinco iteraciones; el modelo solo propone ediciones locales y no genera paráfrasis.

El entrenamiento es sintético y consta de 2 708 380 frases procedentes de tres fuentes; la model card menciona aproximadamente 1 260 000 frases de Wikipedia en portugués (`wikimedia/wikipedia`) y el resto de las fuentes no queda detallado en la información disponible. El encoder base fue preentrenado con texto de Brasil, de modo que la señal de portugués europeo proviene únicamente del ajuste fino con esos datos sintéticos. No se documenta uso de RLHF ni DPO; el propio carácter de etiquetado de ediciones hace innecesario un ajuste con preferencias humanas a nivel de texto generado.

## Capacidades

- Corrección de concordancia sujeto-verbo en presente, pasado, futuro y condicional, también con sujetos nominales.
- Corrección de la persona verbal tras pronombre (`Nós vai` → `vamos`, `Tu conhece` → `conheces`) y de subjuntivo futuro escrito como infinitivo (`Se eu ter tempo` → `tiver`).
- Concordancia de género y número en adjetivos y participios, incluido el participio tras `ter` (`tinha falados` → `falado`).
- Corrección de artículos, cuantificadores, demostrativos y posesivos antes del nombre, incluidas contracciones (`de o` → `do`, `em a` → `na`) y crase (`a praia` → `à praia`).
- Corrección de palabras homófonas o escritas juntas o separadas (`a dez anos` → `há dez anos`, `porisso` → `por isso`, `mais` → `mas`).
- Restauración de acentos ausentes o eliminación de acentos sobrantes (`esta` → `está`, `juíz` → `juiz`).
- Corrección de plurales irregulares (`informaçãos` → `informações`), palabras duplicadas y mayúsculas al inicio de frase.
- Funcionamiento sobre texto sin punto final.
- Salida explícita de sugerencias con posición de carácter (`start`, `length`), texto original y reemplazo, apta para subrayar errores en una interfaz.
- Acepta tanto la ortografía anterior al Acuerdo Ortográfico de 1990 como la posterior (`acção`/`ação`, `objectivo`/`objetivo`).
- Deja intacto léxico y usos de portugués de Brasil (`fato`, `ônibus`, `está estudando`) y nombres repetidos (`Wagga Wagga`).
- No soporta tool calling, agentes, visión ni audio, dado que es un etiquetador de errores locales.

## Casos de uso

- Corrección en tiempo real en editores y procesadores de texto: el modelo ONNX se ejecuta en CPU y devuelve sugerencias con posiciones exactas de carácter, por lo que puede integrarse en la barra de corrección de un editor para subrayar y ofrecer arreglos sin enviar el texto a la nube.
- Escritura de correo y documentación en portugués europeo: resulta adecuado para revisar concordancia sujeto-verbo y de género en textos administrativos, con especial valor en usos propios de Portugal que otras herramientas corrigen erróneamente hacia el portugués de Brasil.
- Integración en pipelines de control de calidad editorial: como el modelo caben en CPU y produce etiquetas deterministas, puede ejecutarse en lote sobre artículos antes de publicar para detectar errores básicos de concordancia y acentuación de forma reproducible.
- Corrección offline en dispositivos y aplicaciones sin conexión: la exportación ONNX fp32 y el bucle de hasta cinco iteraciones permiten desplegar el modelo en ordenadores personales o servidores modestos donde una GPU no es viable.
- Preprocesado de corpus para entrenamiento de modelos: limpiar errores sintéticos introducidos en textos portugueses antes de usar esos datos en tareas posteriores, como clasificación o alineamiento.
- Penyor / asistencia en aplicaciones educativas de portugués europeo: mostrar al estudiante qué palabra falla y con qué edición se corrige, sin reescribir la frase original ni alterar el estilo del alumno.
- Filtrado de transcripciones o formularios: normalizar acentos, contracciones y errores de tipeo frecuentes en datos introducidos por usuarios antes de almacenarlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta en ONNX fp32 para ejecutarse en CPU con ONNX Runtime, sin GPU.
- VRAM estimada: no característica; al ejecutarse en CPU, el uso de memoria es de RAM del sistema. No se publican cifras exactas.
- GPU recomendadas: no aplica prioritariamente; puede cargarse en cualquier GPU con soporte de ONNX Runtime, pero no se documentan requisitos específicos.
- Cabe en hardware de consumo: sí, por diseño on-device; no se publican mínimos concretos de RAM.
- Opciones de despliegue: ONNX Runtime (probado en el `quickstart.py` del repositorio); no se documentan otros backends como vLLM, Ollama o TGI, que no son aplicables a este pipeline.
- Latencia y throughput: no disponibles. El reparcheo en bucle de hasta cinco iteraciones se añade al coste de inferencia por frase.

## Comparativa con modelos similares

| Modelo | Tarea | Base | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| proofbird/gector-bert-pt-pt | GEC (token classification) | BERTimbau base | ONNX fp32 | Apache 2.0 | pt-PT |
| proofbird/gector-bert-pt-br | GEC (token classification) | no disponible en la ficha | no disponible | no disponible | pt-BR |
| neuralmind/bert-base-portuguese-cased | Encoder de propósito general | BERT base | safetensors | MIT | pt |

No hay datos públicos de comparación directa de calidad con otros correctores gramaticales en la información disponible; el modelo hermano `gector-bert-pt-br` cubre portugués de Brasil, y BERTimbau es el encoder del que parte este modelo, no un corrector gramatical.

## Limitaciones y advertencias

- Solo propone ediciones locales: no parafrasea ni reordena frases, por lo que no corrige problemas de estilo, estructura argumental o errores que requieran reescritura amplia.
- El encoder base se preentrenó con texto de Brasil y la señal europea proviene únicamente del ajuste fino con datos sintéticos; puede haber sesgos residuales hacia el portugués brasileño.
- Entrenamiento sintético exclusivamente: el modelo puede fallar en errores reales cuya distribución no esté cubierta por los datos generados, y la model card no documenta tasas de error por tipo de falta.
- El bucle de reprocesado (hasta cinco iteraciones) añade coste de latencia no cuantificado.
- No se ofrecen benchmarks ni evaluaciones independientes publicadas; la calidad real no está contrastada públicamente.
- Licencia Apache 2.0: permite uso comercial con las condiciones habituales de atribución y aviso de cambios; el modelo base BERTimbau tiene licencia MIT.
- No se documenta la longitud máxima de secuencia soportada; frases muy largas pueden truncarse o procesarse por segmentos.
- Exige texto en portugués europeo; el texto en portugués brasileño se deja mayoritariamente sin corregir, lo que puede generar falsos negativos en aplicaciones mixtas.
- No hay comprobación de cobertura de otros idiomas ni de variedades como el portugués de Angola o Mozambique.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-pt
- Aplicación Proofbird: https://proofbird.app
- Modelo hermano portugués de Brasil: https://huggingface.co/proofbird/gector-bert-pt-br
- Etiqueta de versión v2.3.1: https://huggingface.co/proofbird/gector-bert-pt-pt/tree/v2.3.1
- Notebook de inicio rápido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.ipynb
- Script `quickstart.py`: https://huggingface.co/proofbird/gector-bert-pt-pt/blob/main/quickstart.py
- Encoder base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Conjunto de datos Wikipedia (portugués): https://huggingface.co/datasets/wikimedia/wikipedia
