# ramziddin54/gemma-4

## Resumen

Gemma 4 es el nombre de una familia de modelos de la coleccion de Google, de la que este repositorio (`ramziddin54/gemma-4`) es un reempaquetado en formato de archivo unico para ComfyUI. No se trata de un modelo propio del autor del repositorio: es una redistribucion de los pesos de `google/gemma-4-12B-it`, `google/gemma-4-E2B-it` y `google/gemma-4-E4B-it`, orientada a su uso como text encoders dentro de flujos de trabajo de generacion de imagen en ComfyUI.

El paquete incluye variantes en `bfloat16`, `int8_convrot` y `fp8_scaled` para los tres tamanos de la familia (E2B, E4B y 12B), distribuidas como archivos `safetensors` individuales. La relevancia de este repositorio es practica: permite cargar directamente los pesos de Gemma 4 en ComfyUI sin necesidad de hacer conversion previa desde el formato original de Google.

El repositorio tiene un tamano total de 84,7 GB, esta publicado bajo licencia Apache 2.0 y no registra descargas ni likes en el momento de la consulta. La model card no proporciona informacion sobre arquitectura, entrenamiento, capacidades o benchmarks; esta ficha recoge esa ausencia de datos como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (model card no la detalla) |
| Parametros totales | no disponible para la familia; los nombres de archivo indican variantes de 2B, 4B y 12B asociadas a E2B, E4B y 12B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat16`, `int8_convrot`, `fp8_scaled` (solo E4B en fp8) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` en archivos unicos (single-file) |

## Arquitectura y entrenamiento

La model card de este repositorio no describe la arquitectura ni el proceso de entrenamiento. Los tags indican que el modelo es un `diffusion-single-file` para ComfyUI, derivado por finetuning/repackaging de `google/gemma-4-12B-it`, `google/gemma-4-E2B-it` y `google/gemma-4-E4B-it`. No se aporta informacion sobre tipo de transformer, datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF, DPO, etc.).

La unica innovacion operativa documentada es el reempaquetado: los pesos se redistribuyen como archivos `safetensors` independientes con nombres que indican modelo y precision (`gemma4_e2b_it_bf16.safetensors`, `gemma4_12b_int8_convrot.safetensors`, etc.), pensados para colocarse en `ComfyUI/models/text_encoders/`. Esto elimina la necesidad de convertir el checkpoint original antes de usar Gemma 4 como text encoder en ComfyUI.

## Capacidades

- La model card no enumera capacidades. Todo lo siguiente se deduce unicamente de los metadatos y no esta confirmado por el autor:
- Uso como text encoder en ComfyUI para pipelines de generacion de imagen (es el proposito explicito del repositorio).
- Carga en precisiones bf16, int8 (convrot) y fp8 (escalada), lo que permite ajustar el consumo de VRAM segun la GPU.
- Disponibilidad de tres tamanos (E2B, E4B y 12B) para elegir entre velocidad y calidad.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, modo de pensamiento, vision o audio: no disponible en la informacion proporcionada.
- Si la model card original de los modelos base menciona etiquetas think, esta ficha no dispone de ese dato.

## Casos de uso

- Generacion de imagen en ComfyUI: cargar `gemma4_e4b_it_bf16.safetensors` o la variante int8 en `models/text_encoders/` y usarlo como codificador de prompt en un flujo texto-a-imagen. Es el caso de uso para el que se publica este repositorio.
- Equipos con VRAM limitada: usar las variantes `int8_convrot` o `fp8_scaled` para reducir la huella de memoria del text encoder sin salir de ComfyUI.
- Flujos de trabajo livianos: emplear la variante E2B como text encoder cuando la latencia de codificacion del prompt es critica y la calidad textual exigida es moderada.
- Flujos de alta fidelidad textual: emplear la variante de 12B cuando se necesita mayor adherencia al prompt y se dispone de GPU con capacidad suficiente.
- Despliegue local reproducible: al ser archivos unicos en `safetensors`, facilita la distribucion de entornos ComfyUI con versiones fijadas de los pesos.
- Prototipado e investigacion en pipelines de difusion: permite experimentar con distintos tamanos y precisiones de text encoder sin modificar el resto del grafo de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica. Como referencia orientativa por nombre de archivo, las variantes bf16 de 2B, 4B y 12B requieren aproximadamente 4, 8 y 24 GB solo para pesos; las variantes int8 y fp8 reducen esa cifra a la mitad aproximadamente. Estos calculos son estimaciones derivadas del tamano de parametros, no datos publicados en la model card.
- GPU recomendadas: no indicadas por el autor. Por tamano de pesos, las variantes E2B y E4B en int8/bf16 son aptas para GPU de consumo tipo RTX 4090 (24 GB); la variante de 12B en bf16 encaja en A100 40/80 GB, H100 o dos GPU de 24 GB en paralelo, y en una RTX 4090 solo en int8 o fp8.
- Cabe en GPU de consumo: si para E2B y E4B; para 12B solo en cuantizacion int8/fp8.
- Opciones de despliegue: ComfyUI es el destino explicito (carpeta `models/text_encoders/`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ramziddin54/gemma-4` (este repo) | 2B / 4B / 12B (segun archivo) | no disponible | Apache 2.0 | Hugging Face, 84,7 GB, 0 descargas | Repackaging ComfyUI de Gemma 4 |
| `google/gemma-4-12B-it` | 12B | no disponible | no disponible en esta ficha | Hugging Face (repo oficial) | Modelo base original |
| `google/gemma-4-E4B-it` | 4B | no disponible | no disponible en esta ficha | Hugging Face (repo oficial) | Modelo base original |
| `google/gemma-4-E2B-it` | 2B | no disponible | no disponible en esta ficha | Hugging Face (repo oficial) | Modelo base original |

## Limitaciones y advertencias

- Repositorio de terceros: no es la fuente oficial de Gemma 4; no hay verificacion de integridad de los pesos en la model card y el repositorio no tiene descargas ni validacion de la comunidad.
- Ausencia total de documentacion tecnica: no se detallan contexto, idiomas, arquitectura, datos de entrenamiento ni benchmarks.
- Licencia: los tags declaran Apache 2.0, pero la licencia de los modelos base originales (`google/gemma-4-*`) no se indica en esta informacion; conviene verificarla antes de uso comercial.
- Uso previsto limitado: el repositorio esta empaquetado como text encoder para ComfyUI; no se garantiza su uso como modelo conversacional generico.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: no disponibles.
- Tamano del repositorio: 84,7 GB; descargarlo completo implica un consumo considerable de disco y ancho de banda.
- Fecha de creacion muy reciente (29 de diciembre de 2026) y sin actividad: no hay evidencia de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ramziddin54/gemma-4
- Modelo base 12B: https://huggingface.co/google/gemma-4-12B-it
- Modelo base E2B: https://huggingface.co/google/gemma-4-E2B-it
- Modelo base E4B: https://huggingface.co/google/gemma-4-E4B-it
