# Uniboshi/Inkling-2-Mini-Uncensored-V1-mPHOTON-Preview1

## Resumen

Inkling-2-Mini-Uncensored-V1-mPHOTON-Preview1 es un adaptador (adapter) publicado por el usuario Uniboshi sobre el modelo base Uniboshi/Inkling-2-Mini-Uncensored-V1. Se distribuye como un repositorio de 0,6 GB en formato safetensors, etiquetado como conversacional y de tipo image-text-to-text, lo que indica que el modelo base maneja entradas multimodales de imagen y texto. La nomenclatura y las etiquetas (moe, abliterated, chiraliterated, uncensored, mphoton, photon, long-context) sugieren una arquitectura de mezcla de expertos (MoE) con modificaciones orientadas a eliminar o atenuar los mecanismos de rechazo del modelo original.

El modelo se enmarca en la práctica del "abliteration", una técnica de edición de pesos que busca suprimir la dirección de rechazo aprendida durante el ajuste por alineamiento, junto con la etiqueta "chiraliterated", que apunta a una variante de ese procedimiento. La versión "mPHOTON-Preview1" parece ser una iteración experimental de un adaptador denominado PHOTON, orientado a contexto largo según las etiquetas. El modelo está sujeto a acceso restringido (gated) en Hugging Face y se publica bajo licencia Apache 2.0.

Es relevante como ejemplo de la corriente de modelos "uncensored" derivados de bases alineadas, un fenómeno creciente en la comunidad open source que plantea preguntas sobre seguridad, reproducibilidad y responsabilidad en la distribución de pesos modificados. No obstante, la información pública disponible es muy limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se detallan parámetros, contexto ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiqueta "moe"; detalles concretos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (etiqueta "long-context", sin cifra) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (repositorio de 0,6 GB, compatible con vLLM segun etiquetas) |

## Arquitectura y entrenamiento

La arquitectura del modelo base se etiqueta como MoE, aunque no se especifican el número de expertos, los parámetros totales ni los activos. El repositorio corresponde a un adaptador sobre Uniboshi/Inkling-2-Mini-Uncensored-V1, por lo que el modelo efectivo combina el adaptador con los pesos del base. Las etiquetas indican capacidades de image-text-to-text y de contexto largo, pero no se documentan la composición del dataset de entrenamiento, el número de tokens empleados ni si hubo fases de RLHF o DPO.

Las innovaciones declaradas se centran en la modificación de pesos: "abliterated" y "chiraliterated" describen procedimientos de edición orientados a suprimir la dirección de rechazo del modelo alineado, y "mPHOTON" hace referencia a un adaptador experimental con soporte declarado de contexto largo. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia. El artículo referenciado en las etiquetas (arxiv:2512.20687) no ha podido verificarse en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Procesamiento de entradas imagen-texto (image-text-to-text), según las etiquetas del repositorio.
- Contexto largo declarado mediante la etiqueta "long-context", sin cifra concreta.
- Comportamiento "uncensored": el modelo está modificado para reducir rechazos en consultas sensibles, lo que implica una menor adherencia a políticas de seguridad del modelo original.
- Compatibilidad declarada con vLLM para despliegue.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Investigación sobre edición de pesos y alineamiento: el modelo sirve como objeto de estudio para analizar cómo el abliteration afecta al comportamiento de rechazo y a la calidad general de las respuestas, comparando el adaptador con el modelo base.
- Evaluación de robustez de salvaguardas: equipos de seguridad pueden usar el modelo para probar la eficacia de filtros y políticas en pipelines que reciben modelos de terceros.
- Generación creativa sin restricciones temáticas: escritura de ficción o guiones que abordan temas sensibles, donde el modelo base aplicaría rechazos; requiere revisión humana por el riesgo de contenido inapropiado.
- Procesamiento de documentos con imágenes: gracias a la etiqueta image-text-to-text, podría emplearse en tareas de descripción o extracción de información de imágenes acompañadas de texto, siempre que se valide su calidad real.
- Conversaciones de contexto largo: la etiqueta "long-context" sugiere su uso en diálogos o análisis de documentos extensos, aunque la ausencia de cifras impide garantizar el rendimiento.
- Despliegue experimental con vLLM: el modelo puede integrarse en servidores de inferencia compatibles con vLLM para pruebas de rendimiento y comparativas con el base.
- Estudio de adaptadores sobre modelos MoE: como ejemplo de cómo se aplica un adaptador a un modelo de mezcla de expertos y qué impacto tiene en el tamaño del repositorio (0,6 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio del adaptador ocupa 0,6 GB, pero el modelo base no tiene tamaño documentado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no se puede determinar sin conocer el tamaño del modelo base.
- Opciones de despliegue: vLLM (según etiquetas); otras opciones como llama.cpp, Ollama o TGI no están documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (adaptadores uncensored sobre bases MoE multimodales) ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar el modelo.
- Modelo "uncensored" basado en abliteration: la supresión de la dirección de rechazo puede degradar la calidad general, aumentar la probabilidad de contenido dañino y reducir la fiabilidad en tareas que requieren matices éticos.
- Riesgo de alucinación: no se han publicado evaluaciones; los modelos modificados mediante edición de pesos pueden presentar degradaciones no documentadas.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento en castellano u otros idiomas.
- Longitud de contexto no cuantificada: la etiqueta "long-context" no viene acompañada de cifra verificable.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal y ética del contenido generado por un modelo sin salvaguardas.
- Repositorio sin tracción (0 descargas, 0 likes): no hay evidencia comunitaria de calidad ni de mantenimiento.
- El artículo referenciado (arxiv:2512.20687) no ha podido verificarse en la información disponible; conviene comprobar su existencia antes de citarlo.
- Fecha de creación declarada en 2026: dato inusual que conviene contrastar en la ficha original de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/Uniboshi/Inkling-2-Mini-Uncensored-V1-mPHOTON-Preview1
- Modelo base: https://huggingface.co/Uniboshi/Inkling-2-Mini-Uncensored-V1
- Artículo referenciado (no verificado): https://arxiv.org/abs/2512.20687
