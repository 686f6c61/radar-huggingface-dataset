# OpenMed/Qwen3.5-2B-MedVL-GGUF

## Resumen

OpenMed/Qwen3.5-2B-MedVL-GGUF es la version cuantizada en formato GGUF de Qwen3.5-2B-MedVL, un modelo de vision-lenguaje especializado en pregunta-respuesta visual medica (VQA) desarrollado por OpenMed. Se trata de un fine-tune de Qwen/Qwen3.5-2B (Alibaba, Apache-2.0) orientado a radiologia e imagenes clinicas, donde el modelo recibe una imagen y una pregunta corta en ingles y devuelve una respuesta breve, de una o dos palabras, tal y como estan formulados los conjuntos de VQA medica.

El modelo tiene 1.881.825.088 parametros en los pesos completos (segun metadatos del Hub) y se distribuye en tres archivos GGUF: el modelo de lenguaje en Q8_0 (2,01 GB) y Q4_K_M (1,29 GB), y el proyector de vision en F16 (0,67 GB), necesario para procesar imagenes. El repo completo ocupa 4,0 GB. La relevancia practica reside en que permit162 ejecutar inferencia multimodal medica en local con llama.cpp, sin depender de APIs externas, algo critico para datos clinicos sensibles.

Segun la model card, sobre 8 preguntas publicas de radiologia del test set de VQA-RAD, el archivo Q8_0 coincidio con el modelo completo en 8 de 8 respuestas y Q4_K_M en 6 de 8, por lo que se recomienda empezar por Q8_0. La licencia Apache-2.0 y el soporte de endpoints compatibles con OpenAI facilitan su integracion en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje Qwen3.5-2B + proyector de vision) |
| Parametros totales | 1.881.825.088 (pesos completos segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M (modelo de lenguaje); F16 para el proyector de vision (mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 4,0 GB |
| Pipeline | image-text-to-text |
| Entrada | Una imagen y una pregunta en ingles |
| Salida | Respuesta corta (una o dos palabras) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal construido sobre Qwen/Qwen3.5-2B del equipo Qwen de Alibaba (Apache-2.0), al que OpenMed incorpora un proyector de vision y realiza un fine-tune especifico para VQA medica y radiologia. El modelo base habilita un modo de razonamiento controlado por la plantilla de chat, que abre un bloque think por defecto; el fine-tune de OpenMed responde en una o dos palabras sin cerrar dicho bloque, por lo que en llama.cpp debe desactivarse el modo think (`enable_thinking: false`) para que la respuesta aparezca en el campo `content` y no en `reasoning_content`.

Los archivos GGUF se generaron con llama.cpp en el commit `115deee8ecfb`: `convert_hf_to_gguf.py` convirtio el checkpoint publico en un GGUF F16 y, con `--mmproj`, genero el proyector de vision en F16; posteriormente `llama-quantize` produjo Q8_0 y Q4_K_M a partir del F16. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Pregunta-respuesta visual medica (VQA) sobre imagenes clinicas y radiologicas.
- Interpretacion de imagenes de rayos X de torax (por ejemplo, deteccion de cardiomegalia, derrame pleural o ensanchamiento del mediastino).
- Generacion de respuestas cortas, de una o dos palabras, adaptadas al formato de conjuntos de VQA medica.
- Inferencia local con llama.cpp y endpoints compatibles con la API de OpenAI.
- Procesamiento de imagenes mediante el proyector de vision (mmproj) en formato F16.
- Modo de razonamiento opcional mediante la plantilla de chat (etiquetas think), desactivado por recomendacion del autor.
- No se documentan capacidades de tool calling, agentes, multi-step reasoning ni multilingues mas alla del ingles.

## Casos de uso

- Triage radiologico asistido en local: el modelo recibe una radiografia de torax y una pregunta directa ("is the heart enlarged?") y devuelve una respuesta breve, util como primera capa de cribado en entornos con restricciones de privacidad de datos clinicos.
- Educacion medica y simulacion: en plataformas de formacion, integrar el modelo via API compatible con OpenAI permite generar preguntas y respuestas sobre imagenes radiologicas de practica sin exponer datos a servicios en la nube.
- Investigacion over datasets de VQA medica: el formato GGUF con llama.cpp permite ejecutar el modelo en portatiles o estaciones de trabajo modestas para reproducir experimentos o evaluar conjuntos como VQA-RAD sin GPU dedicada.
- Integracion en pipelines de documentacion clinica: el modelo puede consumirse desde un endpoint local (`/v1/chat/completions`) y combinarse con herramientas como el SDK de OpenMed para de-identificacion y procesamiento de FHIR/HL7 antes o despues de la pregunta visual.
- Prototipado de asistentes de imagen clinica en el borde: los archivos pesan 2,01 GB (Q8_0) mas 0,67 GB (mmproj), lo que permite desplegarlos en entornos donde no cabe un modelo VLM mayor.
- Verificacion de coherencia de preguntas por reparametrizacion: el autor recomienda formular la misma pregunta de varias maneras, un patron util para construir scripts de auditoria automatica sobre respuestas medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una comparativa cualitativa de 8 preguntas del test set de VQA-RAD (CC0) con decodificacion greedy, que no constituye un benchmark sino una comprobacion de que los archivos GGUF se comportan como el modelo fuente:

| Pregunta | Respuesta del dataset | Modelo completo | Q8_0 | Q4_K_M |
|---|---|---|---|---|
| Which side of the heart border is obscured? | right | right | right | right |
| What bright white structures form an x? | lateral ventricles | the ventricles | the ventricles | the lateral ventricles |
| Is there a widened mediastinum? | yes | no | no | no |
| Is the mediastinum wider than normal? | yes | yes | yes | no |
| Is the heart enlarged? | yes | yes | yes | yes |
| Is there cardiomegaly? | yes | yes | yes | yes |
| Is there fluid in the lung? | yes | no | no | no |
| Is this a pleural effusion? | yes | yes | yes | yes |

Coincidencias con el modelo completo: Q8_0 en 8 de 8; Q4_K_M en 6 de 8.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,7 GB con Q8_0 mas el proyector F16 (2,01 GB + 0,67 GB), y aproximadamente 2,0 GB con Q4_K_M mas el proyector F16 (1,29 GB + 0,67 GB), sin contar el espacio adicional de contexto y KV cache.
- GPU recomendadas: no se indican GPU especificas en la informacion disponible; por tamano, el modelo cabe en GPU de consumo (por ejemplo, RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090) y tambien en Apple Silicon con Metal mediante llama.cpp.
- Despliegue: llama.cpp (`llama-server -hf OpenMed/Qwen3.5-2B-MedVL-GGUF:Q8_0 --port 8080 --jinja --chat-template-kwargs '{"enable_thinking":false}'`), con la opcion `-hf` que descarga el proyector de vision junto con la cuantizacion elegida.
- Throughput y latencia: no disponibles. El autor recomienda Q8_0 salvo que la memoria sea escasa, porque Q4_K_M cambio 2 de 8 respuestas respecto al modelo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenMed/Qwen3.5-2B-MedVL-GGUF | 1.881.825.088 (pesos completos) | No disponible | Apache-2.0 | GGUF (Q8_0, Q4_K_M) + mmproj F16 | Fine-tune VQA medica en GGUF para llama.cpp |
| OpenMed/Qwen3.5-2B-MedVL | No disponible | No disponible | Apache-2.0 | Checkpoint transformers | Modelo fuente; su card contiene los resultados de benchmark |
| Qwen/Qwen3.5-2B | 2B (segun nombre) | No disponible | Apache-2.0 | Transformers | Base general de Alibaba; sin fine-tune medico |
| Otros modelos VQA medica comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- No es un dispositivo medico ni sirve para diagnostico: las respuestas deben ser revisadas por un cualificado.
- Responde en una o dos palabras y puede cambiar de respuesta ante reformulaciones de la misma pregunta; el propio autor recomienda preguntar lo mismo de varias formas antes de confiar en el resultado (por ejemplo, "is there a widened mediastinum?" frente a "is the mediastinum wider than normal?").
- La cuantizacion altera los pesos: Q4_K_M ya difiere del modelo completo en 2 de las 8 preguntas del test, una de ellas con un cambio de "yes" a "no"; usar Q8_0 salvo restriccion de memoria.
- Solo soporta ingles como idioma.
- El modo think debe desactivarse en llama.cpp (`enable_thinking: false`); en caso contrario la respuesta queda en `reasoning_content` y el campo `content` vuelve vacio.
- Riesgo de alucinacion en datos clinicos; la evaluacion publicada se limita a 8 preguntas y no sustituye a una validacion clinica.
- Licencia Apache-2.0: permisiva para uso comercial con las obligaciones estandar de atribucion y aviso.
- No se documentan sesgos conocidos, longitud de contexto ni rendimiento en benchmarks mas alla de la comparacion cualitativa citada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL-GGUF
- Modelo fuente: https://huggingface.co/OpenMed/Qwen3.5-2B-MedVL
- Perfil de OpenMed: https://huggingface.co/OpenMed
- Repositorio del SDK de OpenMed: https://github.com/maziyarpanahi/openmed
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset VQA-RAD: https://huggingface.co/datasets/flaviagiammarino/vqa-rad
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil en X de OpenMed: https://x.com/OpenMed_AI
