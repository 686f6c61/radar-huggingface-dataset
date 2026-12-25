# proofbird/gector-bert-pt-br

## Resumen

gector-bert-pt-br es un modelo de corrección gramatical del portugués de Brasil desarrollado por Proofbird, un asistente de escritura que funciona en local. Se basa en la arquitectura GECToR: un etiquetador de secuencias construido sobre el encoder BERTimbau (neuralmind/bert-base-portuguese-cased) que predice etiquetas de edición token a token en lugar de reescribir el texto. El modelo se exporta a ONNX en precisión fp32 para ejecutarse en CPU sin GPU ni clave de API.

La versión publicada es la 2.2.1 (run 2026-12-17-2048), con 378 etiquetas de edición y una cabeza adicional de detección de errores. El entrenamiento es completamente sintético y combina tres fuentes hasta un total de 3.245.199 frases, incluyendo Wikipedia en portugués y un corpus de discursos parlamentarios brasileños. El modelo está pensado para integración en editores y asistentes de escritura en dispositivo, con aplicación iterativa de ediciones (hasta cinco pasadas) y devolución de sugerencias con posiciones de carácter sobre el texto original.

Su relevancia radica en ofrecer corrección gramatical local para portugués brasileño con licencia Apache 2.0, un formato ligero de despliegue (ONNX) y un enfoque conservador que solo propone ediciones locales sin parafrasear.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GECToR (etiquetador de secuencias) sobre encoder BERT (BERTimbau base) |
| Parametros totales | No disponible (modelo base BERTimbau base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX fp32 (sin cuantizaciones publicadas) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: en lugar de generar texto nuevo, predice para cada token una etiqueta de edición entre 378 posibles (mantener, eliminar, reemplazar por una palabra, añadir una palabra, cambiar mayúsculas, cambiar la forma verbal, restaurar acentos). Las ediciones se aplican y la frase se vuelve a etiquetar hasta cinco veces. Sobre el encoder BERTimbau se añaden una cabeza de etiquetado de ediciones y una cabeza de detección de errores.

El entrenamiento es exclusivamente sintético, con 3.245.199 frases de tres fuentes: 1.500.000 frases de Wikipedia en portugués (wikimedia/wikipedia, versión 20231101.pt) filtradas para conservar solo artículos con ortografía y uso brasileños, 1.500.000 frases de discursos parlamentarios brasileños y pares de entrenamiento dirigidos con, mayoritariamente, un error por frase. No se menciona uso de RLHF ni DPO en la información disponible.

## Capacidades

- Corrección de concordancia sujeto-verbo en presente y pasado, incluyendo sujetos nominales.
- Corrección de la persona verbal tras pronombre en presente, pretérito, imperfecto, futuro y condicional.
- Corrección del subjuntivo futuro escrito como infinitivo.
- Concordancia de género y número en adjetivos y participios, y participio tras "ter".
- Corrección de artículos, cuantificadores, demostrativos y posesivos antes de sustantivo.
- Corrección de preposiciones unidas a artículo incorrecto, contracciones y crasis.
- Corrección de palabras homófonas o escritas juntas/separadas, acentos faltantes o sobrantes.
- Corrección ortográfica anterior al acuerdo de 2009 y mayúsculas en meses.
- Eliminación de palabras duplicadas y capitalización al inicio de frase.
- Funciona sobre texto sin punto final.
- Devuelve sugerencias con posición de carácter (start, length), original y reemplazo.
- No parafrasea; solo propone ediciones locales.

## Casos de uso

- Asistentes de escritura en dispositivo: el modelo se ejecuta en CPU vía ONNX Runtime sin GPU ni conexión, lo que permite subrayar errores y ofrecer correcciones en editores locales manteniendo el texto en la máquina del usuario.
- Corrección en tiempo real en editores de texto y campos web: la salida de sugerencias con posiciones de carácter facilita integrar subrayado y reemplazo directo en interfaces de escritura.
- Revisión de textos académicos y profesionales en portugués brasileño: corrige concordancia, acentos y ortografía anterior a 2009 en documentos extensos procesados frase a frase.
- Limpieza de corpus y datos de entrenamiento: al aplicar ediciones conservadoras sin parafrasear, puede normalizar errores gramaticales en conjuntos de texto sin alterar el contenido semántico.
- Preprocesado para pipelines de NLP: normalizar concordancia y ortografía antes de tareas posteriores como clasificación o extracción de información.
- Herramientas educativas de idioma: mostrar sugerencias con posición y reemplazo permite explicar al estudiante qué cambia y dónde, útil en plataformas de aprendizaje de portugués.
- Integración en aplicaciones de mensajería o formularios: validación gramatical ligera en cliente sin coste de servidor ni latencia de red, adecuada para entornos con privacidad estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se exporta a ONNX fp32 para ejecutarse en CPU con ONNX Runtime, sin necesidad de GPU.
- VRAM: no aplica para ejecución en CPU; no se dispone de datos de VRAM para GPU.
- GPU recomendadas: no disponible; el diseño está orientado a CPU.
- Cabe en GPU consumer: no disponible (no es el objetivo del despliegue).
- Opciones de despliegue: ONNX Runtime (quickstart.py incluido); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamaño del repositorio es de 1,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gector-bert-pt-br | BERTimbau base | No disponible | GECToR ONNX, portugués BR | Apache 2.0 | Hugging Face (proofbird/gector-bert-pt-br) |
| Modelo de portugués europeo de Proofbird | No disponible | No disponible | GECToR, portugués PT | No disponible | Mencionado en la model card, sin enlace |
| BERTimbau base (neuralmind) | BERT base | No disponible | Encoder base sin corrección | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos; el rendimiento sobre errores reales no está documentado con benchmarks.
- Diseñado específicamente para portugués de Brasil: deja sin corregir ortografía y usos de portugués europeo (facto, equipa, autocarro, está a trabalhar).
- No parafrasea ni reescribe; solo propone ediciones locales, por lo que no corrige problemas de estilo o coherencia global.
- Aplica ediciones hasta cinco pasadas; el comportamiento en frases muy largas o con múltiples errores interdependientes no está documentado.
- Longitud de contexto no disponible; se procesa frase a frase.
- Riesgo de falsos positivos en nombres repetidos (el modelo deja intactos nombres como Wagga Wagga, pero no hay garantía general).
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantías de precisión en producción.
- No se mencionan sesgos específicos; al entrenarse con Wikipedia y discursos parlamentarios brasileños, puede heredar sesgos de esas fuentes.

## Enlaces

- Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-br
- Versión fijada v2.2.1: https://huggingface.co/proofbird/gector-bert-pt-br/tree/v2.2.1
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.ipynb
- Script quickstart.py: https://huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.py
