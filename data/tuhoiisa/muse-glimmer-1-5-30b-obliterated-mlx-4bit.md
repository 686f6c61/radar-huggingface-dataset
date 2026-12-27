# tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo multimodal OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED. La conversion la publica el usuario tuhoiisa y esta pensada para ejecutar el modelo en Apple Silicon mediante la libreria `mlx-vlm`. El checkpoint conserva el pipeline image-text-to-text (entrada de imagen y texto, salida de texto) y agrupa en un unico repositorio las cuatro shards de safetensors, con el codificador y el proyector de vision en BF16 completo, sin fichero `mmproj` separado.

El interes practico de esta publicacion es que baja el peso en disco a unos 18,2 GiB, lo que permite ejecutar un modelo de 30.000 millones de parametros aproximados en equipos con 24 GB o mas de memoria unificada (se recomiendan 32 GB para contextos largos). El modelo base ha sido etiquetado por su autor como "uncensored", una categoria de variantes con ajuste de seguridad reducido orientada a roleplay y conversacion abierta.

La ficha corresponde a una conversion de terceros, no a un modelo entrenado de cero: no se publican datos de entrenamiento, contexto ni benchmarks propios de esta version cuantizada, por lo que las especificaciones no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal de lenguaje (image-text-to-text) con codificador de vision y proyector; arquitectura interna del transformer no disponible |
| Parametros totales | No disponible en la model card; el nombre del modelo indica ~30B, el alcance de parametros del repo no esta verificado |
| Parametros activos | No aplica / no disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con cuantizacion afin (`group_size=64`) para el modelo de lenguaje; codificador y proyector de vision en BF16. Existen versiones de 6 bits (~24,7 GiB) y 8 bits (~31,2 GiB) del mismo autor |
| Idiomas soportados | Ingles y multilingue (segun etiquetas de la model card); lista cerrada no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (4 shards), formato MLX, aproximadamente 18,2 GiB; libreria `mlx` |
| Biblioteca de inferencia | mlx-vlm |
| Modo de vision | Codificador y proyector incluidos en el checkpoint (sin `mmproj` externo) |
| Tamano del repo | 19,5 GB |
| Descargas / likes | 104 descargas, 0 likes |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo base OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED es un modelo multimodal que acepta imagen y texto como entrada y produce texto, con etiquetas que declaran capacidades de vision, video, agentes, codigo y roleplay. La conversion aqui descrita no modifica la arquitectura: aplica cuantizacion afin de 4 bits con `group_size=64` sobre los pesos del modelo de lenguaje y deja el codificador de vision y el proyector en BF16 para preservar la calidad de la entrada visual. El proceso se llevo a cabo con `mlx-vlm`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El calificativo "OBLITERATED" y la etiqueta "uncensored" indican que la variante base surge de un ajuste de seguridad reducido (o eliminado) respecto al modelo original, pero el metodo concreto de esa modificacion no esta documentado en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno a partir de entradas de imagen y texto.
- Procesamiento de vision: descripcion y analisis de imagenes (pipeline image-text-to-text).
- Procesamiento de video: la model card incluye la etiqueta `video`.
- Razonamiento agentico: etiquetas `agentic`, orientadas a flujos de varios pasos.
- Generacion de codigo: etiquetas `coding`, aunque no hay benchmarks que lo cuantifiquen.
- Roleplay y conversacion abierta sin las restricciones habituales de los modelos alineados (etiquetas `uncensored` y `rp`).
- Capacidades multilingues: las etiquetas declaran `en` y `multilingual`; la lista de idiomas concrete no esta disponible.
- Inferencia local en Apple Silicon con memoria unificada, mediante `mlx-vlm`, LM Studio (modo MLX) u oMLX.

## Casos de uso

- Asistente visual local en un Mac con 32 GB de memoria unificada: el modelo procesa imagenes junto a texto y genera respuestas sin depender de API, adecuado para describir capturas de pantalla, diagramas o documentos escaneados en local.
- Analisis de imagenes y video en prototipos offline: el codificador de vision en BF16 evita la perdida de calidad que sufren las cuantizaciones conjuntas, util para tareas de inspeccion visual o transcripcion de contenido.
- Roleplay y narrativa interactiva: la variante "uncensored" esta pensada para conversaciones creativas sin filtros restrictivos, un ambito donde el cuantizado de 4 bits permite iterar rapido en portatiles Apple.
- Agentes conversacionales de varios pasos: las etiquetas `agentic` sugieren uso como componente de razonamiento en pipelines con herramientas, siempre que se valide el tool calling en la practica, porque la model card no lo documenta explicitamente.
- Evaluacion de cuantizaciones en Apple Silicon: el repo publica versiones de 4, 6 y 8 bits del mismo modelo, lo que permite comparar fidelidad frente a consumo de memoria en un mismo entorno MLX.
- Apoyo a programacion en local: etiqueta `coding` para asistencia de codigo en un equipo personal, sin coste de API ni envio de codigo a terceros.
- Uso como base para ajuste o experimentacion: la licencia Apache 2.0 permite derivar otros modelos siempre que se respete la atribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni metricas de calidad multimodal para la version cuantizada ni para su modelo base.

## Requisitos de hardware

- Tamano del checkpoint: aproximadamente 18,2 GiB en 4 shards de safetensors.
- Memoria unificada recomendada por el autor: 24 GB como minimo; 32 GB o mas para contextos largos.
- Plataforma objetivo: Apple Silicon (MLX). No hay versiones GGUF ni pesos para CUDA publicadas en esta informacion.
- Consumer GPU: el modelo no esta orientado a GPU con memoria dedicada; en Mac con 24-32 GB de memoria unificada es el escenario previsto. No se indican recomendaciones para A100, H100 ni RTX 4090.
- Opciones de despliegue: `mlx-vlm` (CLI `mlx_vlm.generate`), LM Studio en su modo MLX y oMLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles. La decodificacion en MLX escala con el ancho de banda de memoria unificada del chip, pero no hay cifras publicadas.
- Alternativas del mismo autor para distinta memoria: 6 bits (~24,7 GiB) y 8 bits (~31,2 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Plataforma |
|---|---|---|---|---|---|
| tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit | ~30B (no verificado) | MLX, 4 bits, ~18,2 GiB | No disponible | Apache 2.0 | Apple Silicon (mlx-vlm) |
| OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED | ~30B (no verificado) | Safetensors sin cuantizar | No disponible | Apache 2.0 | General (requiere mas memoria) |
| tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit | ~30B (no verificado) | MLX, 6 bits, ~24,7 GiB | No disponible | Apache 2.0 | Apple Silicon |
| tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit | ~30B (no verificado) | MLX, 8 bits, ~31,2 GiB | No disponible | Apache 2.0 | Apple Silicon |

No se dispone de otros modelos comparables de las mismas caracteristicas en la informacion proporcionada (no disponible).

## Limitaciones y advertencias

- Conversion de terceros: tuhoiisa no es el autor del modelo base. La calidad del cuantizado no ha sido evaluada con benchmarks en la model card.
- Pérdida de calidad por cuantizacion: el modelo de lenguaje esta en 4 bits, lo que puede degradar razonamiento, precision en codigo y fidelidad multilingue respecto al modelo sin cuantizar; la version de 8 bits reduce esta perdida a cambio de ~31,2 GiB.
- Etiqueta `uncensored`: el modelo base ha sido modificado para reducir o eliminar el ajuste de seguridad. Puede producir contenido sensible o inapropiado y no es apto para despliegues orientados a usuario final sin filtros adicionales.
- Riesgo de alucinacion: inherente a modelos de lenguaje de este tamano; no hay datos de evaluacion que lo cuantifiquen.
- Longitud de contexto no disponible: limita el diseño de aplicaciones que dependan de ventanas amplias; conviene verificarla en el modelo base antes de construcciones de contexto largo.
- Lista de idiomas no disponible: solo se declara ingles y multilingue genéricamente; el rendimiento en castellano no esta medido.
- Plataforma restringida: el formato MLX solo es directamente utilizable en Apple Silicon; no es portable a GPU NVIDIA/AMD sin reconvertir.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de atribucion y licencia del modelo base y de la conversion.
- `mlx-vlm` en la inferencia con imagenes y video: requiere version actualizada de la libreria; los ejemplos de la model card son la unica referencia de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-4bit
- Modelo base: https://huggingface.co/OBLITERATUS/Muse-Glimmer-1.5-30B-OBLITERATED
- Version 6 bits: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-6bit
- Version 8 bits: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-OBLITERATED-MLX-8bit
- Soporte del autor: https://buymeacoffee.com/tuhoiisa
