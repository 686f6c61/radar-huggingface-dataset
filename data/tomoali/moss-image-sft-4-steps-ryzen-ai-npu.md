# Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu

## Resumen

Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu es una conversion a ONNX Runtime del modelo de generacion de imagenes MOSS-Image-SFT-4-steps (base: akhaliq/MOSS-Image-SFT-4-steps), empaquetada especificamente para ejecutarse sobre la NPU (unidad de procesamiento neuronal) de los procesadores AMD Ryzen AI. El objetivo es permitir la inferencia local de un modelo de difusion text-to-image e image-to-image en hardware de consumo AMD, sin necesidad de GPU dedicada, integrándose en flujos de trabajo con ComfyUI.

El repositorio, de 12,9 GB y publicado bajo licencia Apache-2.0, se actualizo por ultima vez el 27 de diciembre de 2026. Es importante senalar que la propia model card lo marca como obsoleto: el autor recomienda migrar a Artlite, una implementacion alternativa que, segun sus mediciones en un Ryzen AI 7 PRO 350 a 1024x1024 y 4 pasos, reduce el tiempo total (carga, codificacion del prompt y generacion) de 144 s a 48 s, y con prompt cacheado de 99 s a 26 s (aceleracion de 3,00x y 3,81x respectivamente).

Con cero descargas y un solo "like" en el momento de la consulta, el modelo tiene un uso practico marginal y debe considerarse principalmente como referencia tecnica o punto de partida historico para despliegues NPU de modelos de imagen sobre Ryzen AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (MOSS-Image) exportado a ONNX; plataforma NPU Ryzen AI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; admite prompts de texto sin longitud documentada) |
| Tipos de cuantizacion | no disponible (el repo se describe como version cuantizada del modelo base, sin indicar el esquema) |
| Idiomas soportados | no disponible (los prompts dependen del enconder de texto original de MOSS-Image, sin detalle en la card) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo es una exportacion a formato ONNX del modelo de difusion MOSS-Image-SFT-4-steps, un modelo ajustado (SFT) con un LoRA de 4 pasos segun la propia model card, orientado a generar imagenes en muy pocos pasos de denoising. La particularidad de esta version es su compilacion y empaquetado para ejecutarse en la NPU integrada de las APU AMD Ryzen AI mediante el software Ryzen AI de AMD, que se instala bajo su propia licencia separada de la Apache-2.0 del modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset o si se emplearon tecnicas de RLHF/DPO, ya que la model card no documenta el proceso de entrenamiento del modelo base. La card se centra exclusivamente en el rendimiento comparado de la implementacion NPU frente a Artlite, no en detalles arquitectonicos internos.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), segun el pipeline declarado.
- Image-to-image, segun los tags del repositorio.
- Generacion rapida en 4 pasos de denoising, gracias al ajuste SFT/LoRA del 4-step.
- Ejecucion en NPU de Ryzen AI, sin requerir GPU dedicada.
- Integracion con ComfyUI como flujo de trabajo previsto.
- Ejecucion via ONNX Runtime (libreria declarada).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-step, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Prototipado local de generacion de imagenes en portatiles con Ryzen AI: permite probar MOSS-Image sin GPU dedicada ejecutando el grafo ONNX sobre la NPU, util para desarrolladores que quieren validar un pipeline text-to-image en el portatil de pruebas.
- Integracion en ComfyUI para flujos de image-to-image: el tag de ComfyUI indica que esta pensado como nodo dentro de un grafo de generacion, por ejemplo para edicion de imagenes o variaciones de estilo.
- Benchmarking de inferencia en NPU: el repositorio incluye metricas comparadas (144 s frente a 48 s), lo que lo convierte en referencia para medir mejoras de implementaciones alternativas sobre Ryzen AI.
- Educacion y estudio de exportacion ONNX para NPU: sirve como ejemplo practico de como convertir un modelo de difusion a ONNX y desplegarlo en Ryzen AI.
- Demostraciones en hardware AMD sin GPU: para escenarios de presentacion o pruebas de concepto en equipos con APU Ryzen AI 7 PRO 350.
- Evaluacion comparativa de frameworks: util para comparar ONNX Runtime frente a soluciones alternativas como Artlite en el mismo hardware.

## Benchmarks y rendimiento

La model card aporta tiempos de inferencia comparados frente a Artlite, no benchmarks de calidad de imagen. No se han publicado resultados de benchmarks estandar (como FID, CLIP score, MMLU u otros) en la informacion disponible.

| Escenario (1024x1024, 4 pasos, Ryzen AI 7 PRO 350) | Esta release | Artlite | Ahorro | Aceleracion |
|---|---:|---:|---:|---:|
| Carga del modelo, codificacion de prompt y generacion | 144 s | 48 s | 96 s | 3,00x |
| Carga y generacion con prompt cacheado | 99 s | 26 s | 73 s | 3,81x |

## Requisitos de hardware

- Hardware objetivo: NPU integrada en procesadores AMD Ryzen AI; la medicion de la card corresponde a un Ryzen AI 7 PRO 350.
- VRAM: no disponible; al ejecutarse en NPU no se documenta consumo de memoria ni de VRAM.
- GPU recomendadas: no aplica para esta version; esta orientada a NPU Ryzen AI, no a GPU dedicadas.
- Cabe en GPU de consumo: no aplica; la version esta empaquetada para NPU. No se documenta una ruta GPU de este mismo repo.
- Opciones de despliegue: ONNX Runtime con el Ryzen AI Software de AMD (licencia propia de AMD) e integracion con ComfyUI.
- Latencia y throughput: 144 s por imagen completa (carga, prompt y generacion) y 99 s con prompt cacheado a 1024x1024 y 4 pasos, segun la medicion del autor. No se documenta throughput en imagenes por segundo.
- Tamano del repositorio: 12,9 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento (1024x1024, 4 pasos, Ryzen AI 7 PRO 350) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu | ONNX para NPU Ryzen AI (obsoleto) | no disponible | 144 s totales / 99 s con prompt cacheado | Apache-2.0 | Hugging Face (0 descargas); repo GitHub archivado |
| Artlite (moss-image) | Implementacion alternativa en NPU | no disponible | 48 s totales / 26 s con prompt cacheado | Apache-2.0 | GitHub artlite-project (recomendado por el autor) |
| akhaliq/MOSS-Image-SFT-4-steps | Modelo base de difusion | no disponible | no disponible | Apache-2.0 (segun la card) | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado explicitamente como OBSOLETO por su propio autor: recomienda Artlite como reemplazo "mejor en todos los aspectos". No deberia adoptarse para nuevos proyectos.
- El repositorio de GitHub asociado esta archivado: no se esperan mantenimiento ni correcciones.
- Uso practico marginal: 0 descargas y 1 "like" en el momento de la consulta.
- La version esta acotada al ecosistema Ryzen AI y requiere el Ryzen AI Software de AMD, con licencia propia distinta de la Apache-2.0 del modelo.
- No se documentan el esquema de cuantizacion, los parametros, la longitud de prompt soportada ni los idiomas; esto dificulta estimar calidad o compatibilidad.
- Riesgo de sesgo y de alucinacion visual propio de los modelos de difusion: la card no incluye analisis de sesgos ni de calidad de imagen.
- No hay benchmarks de calidad (FID, CLIP, etc.), solo tiempos de ejecucion.
- Verificar la licencia Apache-2.0 del modelo base y del LoRA de 4 pasos antes de uso comercial en produccion; la card afirma que coincide con MOSS-Image-SFT y con la release de AMD FLUX.2-klein para NPU.

## Enlaces

- Hugging Face: https://huggingface.co/Tomoali/MOSS-Image-SFT-4-steps-ryzen-ai-npu
- Modelo base: https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps
- Artlite (alternativa recomendada): https://github.com/artlite-project/artlite/blob/main/docs/models/moss-image.md
- Repositorio GitHub archivado: https://github.com/tomhda/moss-image-ryzen-ai-npu
