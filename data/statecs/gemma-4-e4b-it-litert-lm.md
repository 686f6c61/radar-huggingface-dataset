# statecs/gemma-4-E4B-it-litert-lm

## Resumen

`statecs/gemma-4-E4B-it-litert-lm` es un espejo (mirror) no oficial del archivo `gemma-4-E4B-it.litertlm`, una conversión al formato LiteRT-LM del modelo `google/gemma-4-E4B-it` de Google, realizada por la comunidad `litert-community`. El repositorio no introduce modificaciones respecto al archivo original: su único propósito es fijar una dirección estable de descarga para el fichero convertido.

El modelo subyacente pertenece a la familia Gemma 4 de Google, en su variante instruct (E4B-it), orientada a generación de texto. Al tratarse de un formato LiteRT-LM, el artefacto está pensado para inferencia en dispositivos y entornos con el runtime LiteRT-LM de Google, no para despliegue en servidores con vLLM o TGI.

La relevancia de este repositorio es logística más que técnica: permite reproducir despliegues apuntando a un commit concreto del archivo cuantizado. No se dispone de información detallada sobre arquitectura, número de parámetros ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4; detalles no publicados en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato LiteRT-LM preconvertido; esquema de cuantización no especificado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamaño del repositorio | 3,7 GB |
| Modelo base | google/gemma-4-E4B-it |
| Relación con el base | quantized |
| Librería | litert-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible ningún detalle sobre la arquitectura interna del modelo (tipo de transformer, atención, capas, cabezas, etc.) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO). El identificador "E4B" sugiere una variante de la familia Gemma 4, pero no se confirma en la documentación proporcionada si se trata de un modelo denso o de mezcla de expertos, ni el número exacto de parámetros.

Lo único documentado es que el archivo es una conversión sin modificar al formato LiteRT-LM realizada por `litert-community` a partir del commit `2eee7ac325f20eb8c9ac1d0e972f7c84663062da`, y que el repositorio de `statecs` es una copia idéntica alojada en una dirección fija. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto en modo instruct (sufijo `-it` del modelo base).
- No se documentan en la información disponible capacidades específicas de razonamiento, código, matemáticas, visión, audio ni tool calling.
- No se documenta soporte multilingüe explícito; los idiomas figuran como "no disponibles".
- No se documenta modo de razonamiento extendido ni etiquetas think.
- El artefacto está orientado a ejecución mediante el runtime LiteRT-LM, lo que condiciona las capacidades de integración disponibles.

## Casos de uso

- Inferencia en dispositivo (on-device): el formato LiteRT-LM está diseñado para ejecutar modelos en dispositivos con el runtime de Google, por lo que este repositorio sirve para prototipos de generación de texto local en móviles o entornos embebidos compatibles con LiteRT-LM.
- Reproducibilidad de despliegues: al fijar una dirección y un commit concretos, permite que pipelines de descarga o tests de integración apunten a un artefacto estable sin depender de que el repositorio original permanezca disponible.
- Evaluación comparativa de cuantizaciones: útil para comparar el comportamiento del modelo base `google/gemma-4-E4B-it` frente a su versión LiteRT-LM en tareas de generación de texto, siempre que se disponga del runtime adecuado.
- Aplicaciones de asistencia textual offline: escenarios donde no hay conectividad y se requiere un generador de texto instruct ejecutado localmente con LiteRT-LM.
- Integración en aplicaciones Android o entornos LiteRT: el formato `.litertlm` es el esperado por las herramientas de LiteRT-LM, lo que facilita su carga en aplicaciones que ya usan ese stack.
- Archivado y espejo de artefactos: uso como copia de respaldo para equipos que necesitan garantizar la disponibilidad del fichero convertido a largo plazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del artefacto: 3,7 GB, lo que da una cota inferior aproximada de memoria necesaria para cargar los pesos (sin contar overhead del runtime ni buffers de contexto).
- VRAM/RAM estimada: no disponible con precisión; el tamaño del fichero sugiere que el modelo puede cargarse en dispositivos con al menos ~4 GB de memoria disponible, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible. El formato LiteRT-LM está orientado a dispositivos y aceleradores soportados por el runtime LiteRT-LM (CPU, GPU móvil, NPU en algunos casos), no a GPUs de servidor como A100 o H100.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: runtime LiteRT-LM. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| statecs/gemma-4-E4B-it-litert-lm (este repo) | no disponible | no disponible | Apache 2.0 | LiteRT-LM | Espejo no oficial |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible en la información | no disponible | Repositorio oficial de Google |
| litert-community/gemma-4-E4B-it-litert-lm | no disponible | no disponible | Apache 2.0 | LiteRT-LM | Repositorio comunitario original |

No se dispone de datos suficientes para comparar rendimiento, parámetros o contexto con alternativas de otras familias.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no está mantenido por Google ni por `litert-community`, y no se garantiza su actualización.
- El archivo no ha sido modificado, pero tampoco verificado por el autor del espejo más allá de la copia; conviene comprobar el hash frente al repositorio original.
- La licencia declarada es Apache 2.0, pero el modelo base es de Google; deben revisarse los términos del modelo base `google/gemma-4-E4B-it` antes de uso comercial.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto en la documentación proporcionada.
- El formato LiteRT-LM restringe las opciones de despliegue: no es directamente utilizable con los stacks de servidor habituales (vLLM, TGI, llama.cpp).
- El número de descargas (9) y de likes (0) indica que el repositorio no ha sido ampliamente validado por la comunidad.
- No se documenta la cuantización aplicada, por lo que no se puede estimar la pérdida de calidad respecto al modelo base.

## Enlaces

- Repositorio del espejo: https://huggingface.co/statecs/gemma-4-E4B-it-litert-lm
- Repositorio original de la conversión: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
