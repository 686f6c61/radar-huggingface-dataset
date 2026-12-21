# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF

## Resumen

`Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF` es una cuantizacion en formato GGUF de un derivado "heretic" (abliterated) del modelo Mistral Small 3.2 24B Instruct (version 2506), publicado por el usuario `richardyoung`. El modelo base es `richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic`, que a su vez parte de Mistral Small 3.2 24B Instruct de Mistral AI. El objetivo declarado es ofrecer una variante sin los mecanismos de rechazo habituales (uncensored/abliterated) para investigacion, manteniendo la arquitectura y capacidades del modelo original.

El repositorio contiene pesos cuantizados en GGUF con tecnicas de imatrix, pensados para su uso con llama.cpp y Ollama. El modelo tiene 23.572.403.200 parametros y un tamano de repositorio de 75,5 GB, lo que indica multiples niveles de cuantizacion. La licencia declarada es Apache 2.0 y el acceso esta restringido (gated): requiere aceptar condiciones en Hugging Face.

Su relevancia es limitada y muy especifica: se trata de un modelo de investigacion con muy pocas descargas (2) y sin likes, orientado a experimentacion con tecnicas de abliteration sobre un modelo de 24B, no a despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Mistral Small 3.2 24B Instruct; detalles especificos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un derivado "heretic" (abliterated) de Mistral Small 3.2 24B Instruct 2506, cuantizado a GGUF mediante imatrix. La tecnica de abliteration consiste en modificar los pesos para eliminar la direccion de rechazo aprendida durante el ajuste, de modo que el modelo deja de negarse a responder a determinadas peticiones. No se dispone de detalles sobre el proceso de abliteration aplicado, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales.

El repositorio incluye la etiqueta `arxiv:2611.17846`, que sugiere la existencia de un articulo asociado a la tecnica o al modelo, pero no se dispone del contenido de dicho articulo en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas especificas mas alla de la cuantizacion con imatrix y la propia abliteration.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Mistral Small 3.2 24B Instruct (no verificable en la informacion proporcionada).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del Hub.
- Modo "thinking" o vision: no disponible en la informacion proporcionada.
- Comportamiento "uncensored": el ajuste heretic/abliterated reduce los rechazos del modelo base, lo que constituye su rasgo diferencial declarado.

## Casos de uso

- Investigacion sobre abliteration y seguridad de modelos: el modelo permite estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo base, comparando respuestas antes y despues del ajuste.
- Evaluacion de cuantizaciones GGUF con imatrix: sirve para medir la perdida de calidad de distintos niveles de cuantizacion sobre un modelo de 24B en tareas de generacion de texto.
- Experimentos de generacion de texto en local con llama.cpp u Ollama: al estar en formato GGUF, puede ejecutarse en equipos con GPU de consumo aceptando los niveles de cuantizacion mas bajos.
- Analisis de sesgos y robustez: util para estudiar que tipo de contenido emerge cuando se retiran los mecanismos de rechazo, en entornos controlados de investigacion.
- Prototipado de asistentes conversacionales sin filtros: en contextos de investigacion donde se necesita observar el comportamiento sin rechazos, con las advertencias de seguridad correspondientes.
- Benchmarking comparativo de derivados heretic: permite comparar este derivado con otras variantes abliterated del mismo modelo base en tareas estandar de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; para un modelo de 23,57B parametros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 13-15 GB de VRAM, las de 8 bits unos 25 GB y FP16 unos 47 GB (estimaciones generales, no confirmadas en la informacion proporcionada).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, encajaria en A100 40/80 GB, H100 y, con cuantizacion agresiva, en RTX 4090 (24 GB).
- Cabe en GPU de consumo: previsiblemente si con cuantizaciones de 4 bits o inferiores en GPUs de 16-24 GB, aunque no esta confirmado en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama (segun los tags del repositorio); vLLM y TGI no estan documentados para este repositorio GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF (este) | 23,57B | No disponible | Apache 2.0 | GGUF | Gated en Hugging Face |
| Mistral Small 3.2 24B Instruct (modelo base original) | ~24B | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo base declarado) | Safetensors (original) | Publico en Hugging Face |
| Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic (modelo base de este repo) | 23,57B | No disponible | Apache 2.0 | No disponible | Gated en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste heretic/abliterated elimina los mecanismos de rechazo del modelo base, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtros; no es apto para produccion sin capas de moderacion adicionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de un derivado modificado, la calidad puede degradarse respecto al modelo base.
- Soporte de idiomas limitado al ingles segun los metadatos del Hub.
- Longitud de contexto no documentada en la informacion disponible.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que condiciona su distribucion y uso.
- Licencia Apache 2.0 declarada, pero el modelo base y el proceso de abliteration pueden introducir obligaciones o caveats no documentados; conviene revisar la licencia del modelo original de Mistral AI antes de uso comercial.
- Repositorio con muy poca traccion (2 descargas, 0 likes) y sin documentacion tecnica detallada en la informacion proporcionada; la reproducibilidad y el soporte son limitados.
- El tamano del repositorio (75,5 GB) implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic-GGUF
- Modelo base en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-ARA-heretic
- Referencia arXiv indicada en los tags: arxiv:2611.17846 (contenido no disponible en la informacion proporcionada)
- Resultado de busqueda web sin relacion con el modelo: https://fr.scribd.com/document/465151293/Downloaded-From-BabuPC-com (guia de instalacion de software, no relevante)
