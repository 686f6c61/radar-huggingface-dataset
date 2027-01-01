# Younicorn/d1-3B-ONNX

## Resumen

d1-3B-ONNX es la distribucion en formato ONNX del modelo multimodal LiquidAI/d1-3B, un modelo de decision y clasificacion de 3.000 millones de parametros desarrollado por LiquidAI sobre arquitectura LFM2-VL (familia LFM2.5, de tipo Liquid/edge). El repositorio, publicado por el usuario Younicorn, reune en un unico paquete los grafos ONNX en cuatro precisiones (`fp16`, `q4f16`, `q4` y `mxfp4`), con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La propuesta del modelo es actuar como "modelo de decision" (System-1): tareas de clasificacion zero-shot sobre texto e imagen, calibracion y etiquetado, tal y como reflejan los benchmarks de la model card sobre sentimiento, prioridad y equipo de tickets, toxicidad y zero-shot sobre CIFAR-10 y STL-10. Es relevante porque ofrece un modelo multimodal cuantizado a 4 bits (desde 424 MB en MXFP4 hasta 2,7 GB en `q4`) ejecutable en GPU de consumo, CPU y navegador via WebGPU/WASM, lo que lo hace apto para despliegues en el borde.

La licencia es la LFM Open License v1.0 heredada del modelo base LiquidAI/d1-3B; la model card declara soporte para 16 idiomas (entre ellos espanol, ingles, frances, aleman, chino, japones, coreano, arabe, hindi, ruso y portugues).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2-VL (familia LFM2.5, "liquid"/edge), multimodal image-text-to-text; el detalle interno (transformer, hybrid, etc.) no disponible |
| Parametros totales | 3B (3.000 millones, segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4f16 (4-bit pesos + compute fp16), q4 (4-bit pesos + compute fp32), mxfp4 (pesos FP4 en bloques de 32, OCP Microscaling) |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas declarados) |
| Licencia | lfm-open-license-v1.0 (otros terminos, heredada de LiquidAI/d1-3B) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repo | 19.5 GB |
| Pipeline | image-text-to-text |
| Modelo base | LiquidAI/d1-3B |
| Descargas | 95 |
| Creado | 2026-12-12 |
| Actualizado | 2026-12-31 |

## Arquitectura y entrenamiento

El modelo base LiquidAI/d1-3B pertenece a la familia LFM2-VL / LFM2.5 de LiquidAI, orientada a inferencia en el borde ("edge") y con capacidad multimodal (entrada de imagen y texto, salida de texto). Los grafos publicados en este repositorio mantienen la estructura por componentes: la model card indica que para cada precision se publican ficheros `onnx/{component}_{precision}.onnx` acompanados de sus pesos externos (`*.onnx_data`), de modo que el decodificador puede cargarse fusionado o como par separado, pero no ambos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion. Parte del ajuste del modelo (si lo hubo) esta orientado a tareas de clasificacion y calibracion: los benchmarks publicados en la model card se centran precisamente en tareas de clasificacion de texto (sentimiento, prioridad y equipo de tickets, toxicidad, zero-shot) y de imagen (CIFAR-10 y STL-10). Una innovacion destacable en este repositorio es el soporte de MXFP4 (pesos de 4 bits en coma flotante por bloques de 32 con una escala compartida), pensado para GPUs con calculo FP4, aunque ONNX Runtime 1.29 no dispone de kernel para ello y la calidad se midio decodificando los pesos a fp16.

## Capacidades

- Generacion de texto e image-text-to-text (entrada de imagen y texto, salida de texto).
- Clasificacion zero-shot, calibracion y etiquetado en tareas de texto e imagen.
- Razonamiento en modo "decision" (modelo System-1, orientado a decisiones rapidas).
- Multilingue: 16 idiomas declarados, incluyendo espanol.
- Ejecucion en el borde: GPU de consumo, CPU y navegador via WebGPU (onnxruntime-web 1.30 o superior) y WASM.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes o reasoning multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento ("thinking") o audio: no disponible en la informacion proporcionada.
- Vision: si, integrada en el pipeline image-text-to-text.

## Casos de uso

- Clasificacion de tickets de soporte: usando las precisiones `q4f16` o `q4`, el modelo puede priorizar y asignar a equipos tickets de soporte en ingles y aleman (la model card reporta metricas de exactitud para tickets-priority y tickets-team en dichos idiomas), con despliegue en CPU o GPU de consumo.
- Moderacion de contenido: clasificacion de toxicidad en texto (ingles y frances) con una exactitud reportada del 97-98 % en ingles y del 89-90 % en frances segun precision, apta para filtros previos en plataformas.
- Analisis de sentimiento en frances: tarea de clasificacion de sentimiento con exactitud reportada del 73-74 % (`fp16` y `q4f16`), utilizable como senal auxiliar en sistemas de opinion o atencion al cliente.
- Clasificacion de imagenes zero-shot: con top-1 de 98-99 % en CIFAR-10 y STL-10 segun la model card, aplicable a etiquetado rapidode imagenes en pipelines de moderacion o triaje visual sin reentrenamiento.
- Inferencia en el navegador: mediante `onnxruntime-web` 1.30+ con WebGPU o WASM, los grafos `q4f16` pueden cargarse y ejecutarse en cliente para tareas de clasificacion sensibles a la privacidad sin enviar datos a servidores.
- Despliegue en el borde (edge): con el grafo `mxfp4` (424 MB) o `q4` (2,7 GB) es posible ejecutar clasificacion multimodal en dispositivos con recursos limitados, usando TensorRT en GPUs con calculo FP4 o CPU respectivamente.
- Triaje de prioridad en sistemas de soporte en aleman: la model card reporta metricas de prioridad y equipo para tickets en aleman (40-41 % y 31-34 % respectivamente), utiles como punto de partida en un sistema complementado por un modelo de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas propias de exactitud en tareas de clasificacion y fidelidad frente al grafo float32 (coseno de similitud), que se reproducen a continuacion:

| Metrica | fp16 | q4f16 | q4 |
|---|---|---|---|
| Clasificacion sentiment-fr | 73,67 % | 74,33 % | 74,33 % |
| Clasificacion tickets-priority-de | 42,00 % | 40,00 % | 41,00 % |
| Clasificacion tickets-priority-en | 47,00 % | 47,33 % | 47,00 % |
| Clasificacion tickets-team-de | 31,00 % | 34,33 % | 32,67 % |
| Clasificacion tickets-team-en | 37,67 % | 40,00 % | 38,67 % |
| Clasificacion toxicity-en | 97,67 % | 97,67 % | 98,33 % |
| Clasificacion toxicity-fr | 89,00 % | 90,00 % | 89,67 % |
| Clasificacion zeroshot-fr | 78,00 % | 76,00 % | 78,33 % |
| Zero-shot CIFAR-10 (top-1) | 98,40 % | 98,00 % | 98,00 % |
| Zero-shot STL-10 (top-1) | 99,00 % | 99,00 % | 99,00 % |
| Fidelidad frente a float32 | 1.000 | 0.979 | 0.966 |

Para `mxfp4` solo se reporta fidelidad de 0.985 frente a float32; no se aportan metricas de calidad, velocidad ni memoria. Las metricas se midieron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA para GPU y en un Intel i7-8700K para CPU, con ONNX Runtime 1.29; la fidelidad es la similitud coseno frente a los grafos float32 (no publicados).

## Requisitos de hardware

- VRAM estimada (memoria reportada por la model card en carga ligera): `fp16` 7.197 MB; `q4f16` 2.947 MB; `q4` 1.789 MB; `mxfp4` no disponible.
- GPU recomendadas: la model card proporciona medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Para `mxfp4` se sugiere GPU con kernel FP4 (TensorRT). El detalle de otras GPU (A100, H100, RTX 4090) no disponible.
- Cabe en GPU de consumo: si, las cuatro precisiones caben en una RTX 4070 Ti de 12 GB segun las medidas reportadas; no se confirma para otras GPU de consumo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), ONNX Runtime con proveedor CUDA, ONNX Runtime WebGPU o WASM (onnxruntime-web 1.30+) y TensorRT (`mxfp4`). vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia / throughput: `fp16` 13,4 runs/s en GPU; `q4f16` 11,9 runs/s en GPU; `q4` 0,025 runs/s en CPU; `mxfp4` sin datos. El resto de combinaciones GPU/CPU no se midio o no se reporta. Un "run" es una llamada de cada componente sobre entradas registradas.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| d1-3B-ONNX | 3B | no disponible | lfm-open-license-v1.0 | ONNX cuantizado (fp16, q4f16, q4, mxfp4); multimodal image-text-to-text |
| LiquidAI/d1-3B (base) | 3B | no disponible | lfm-open-license-v1.0 | Modelo base no cuantizado del que derivan estos grafos |
| Otros modelos de 3B multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es LFM Open License v1.0 (campo `other`); es necesario revisar los terminos de uso comercial en el enlace de licencia antes de desplegar. No se detalla en la informacion disponible si hay restricciones de ingresos o de atribucion.
- El grafo `mxfp4` no dispone de kernel en ONNX Runtime 1.29 en el equipo de medida; su calidad se evaluo decodificando a fp16, por lo que la latencia real en GPU con soporte FP4 no esta caracterizada.
- El modelo no incluye el componente `decide` en `mxfp4`; la model card indica que para ese componente debe usarse el grafo `fp16`.
- Las metricas reportadas para tareas de tickets (prioridad y equipo) son bajas (31-47 %), por lo que el modelo no es fiable por si solo en esas tareas.
- La fidelidad de las cuantizaciones `q4f16` (0.979) y `q4` (0.966) frente a float32 implica perdida numerica apreciable; se recomienda validar la precision en cada caso de uso.
- Riesgo de sesgos y alucinacion no documentado en la informacion disponible; al tratarse de un modelo de clasificacion, las etiquetas incorrectas pueden propagarse a sistemas posteriores.
- La longitud de contexto no esta disponible, lo que limita la planificacion de casos con entradas largas.
- La memoria reportada corresponde a "carga ligera"; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- El tamano del repo (19.5 GB) incluye todas las precisiones y sus pesos externos; la descarga completa puede ser innecesaria si solo se usa una.
- Los grafos float32 de referencia no se publican, por lo que la comparacion con ellos no es reproducible por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/d1-3B-ONNX
- Modelo base LiquidAI/d1-3B: https://huggingface.co/LiquidAI/d1-3B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/d1-3B (enlace indicado en la model card como `license_link`)
