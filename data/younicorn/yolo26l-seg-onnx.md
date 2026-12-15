# Younicorn/yolo26l-seg-ONNX

## Resumen

yolo26l-seg-ONNX es un paquete de grafos ONNX derivados del modelo de segmentacion de instancias yolo26l-seg de Ultralytics, distribuido por el usuario Younicorn. No se trata de un modelo de lenguaje, sino de un modelo de vision por computador orientado a deteccion y segmentacion de objetos, exportado a formato ONNX para su uso en cualquier runtime compatible (ONNX Runtime, transformers.js, C++, C#, WebGPU, WASM).

El repositorio agrupa en un unico lugar todas las precisiones utiles del modelo original (`onnx/{component}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`), lo que simplifica el despliegue en entornos heterogeneos. Incluye las variantes fp16 y fp32, con el grafo fp32 como referencia de fidelidad y el fp16 como opcion optimizada para GPU y entornos web.

Su relevancia radica en que permite ejecutar un modelo de segmentacion de Ultralytics sin depender del stack de PyTorch, con tamanos de 57 MB (fp16) y 113 MB (fp32), y con fidelidad medida del 99,84 % respecto al grafo fp32 en el caso fp16. El repositorio ocupa 0,2 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de instancias derivado de yolo26l-seg de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento del modelo original. Se indica unicamente que los grafos ONNX se generan a partir de `yolo26l-seg.pt`, publicado en los assets de Ultralytics, y que el grafo fp32 actua como referencia a partir de la cual se construyen las demas precisiones.

Las variantes que perdian calidad o no aportaban ventaja fueron eliminadas y no se listan; el repositorio conserva el grafo fp32 de referencia junto con el fp16. La fidelidad se mide como similitud coseno de las salidas respecto al grafo fp32 sobre entradas reales (1 = identico), con un valor de 99,84 % para fp16 en la metrica `vision coco-seg`.

## Capacidades

- Segmentacion de instancias y deteccion de objetos sobre imagenes, heredadas del modelo yolo26l-seg de Ultralytics.
- Ejecucion en multiples runtimes ONNX: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de precision fp16 (pesos y computo en float16) y fp32 (pesos y computo en float32).
- Carga directa de los grafos ONNX con pesos externos adyacentes (`*.onnx_data`).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision-lenguaje ni multilingues.

## Casos de uso

- Segmentacion de objetos en pipelines de vision industrial: el grafo fp16 de 57 MB puede cargarse en ONNX Runtime con CUDA para procesar imagenes a 26,5 imagenes/s en una RTX 4070 Ti, adecuado para inspeccion en linea.
- Despliegue en navegador: la variante fp16 es compatible con WebGPU y WASM, lo que permite ejecutar segmentacion en cliente sin backend, con un consumo de memoria de 445 MB en el proceso de referencia.
- Integracion en aplicaciones de escritorio en C# o C++: al ser grafos ONNX estandar, pueden cargarse con las APIs nativas de ONNX Runtime sin dependencias de PyTorch.
- Servicio de segmentacion en CPU: la variante fp32 (113 MB) y la fp16 estan pensadas tambien para CPU, lo que facilita despliegues sin GPU en entornos con cargas ligeras.
- Prototipado y validacion de fidelidad: el grafo fp32 publicado como referencia permite comparar salidas de otras precisiones o de otros runtimes mediante similitud coseno.
- Uso en entornos con requisitos de licencia AGPL-3.0: proyectos que ya aceptan esa licencia pueden reutilizar el paquete sin cambiar el marco legal respecto al modelo original de Ultralytics.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 57 MB | GPU, CPU, WebGPU, WASM | vision coco-seg: fidelidad 99,84 % | 26,5 imagenes/s (GPU) | 445 MB |
| fp32 | 113 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 26,2 imagenes/s (GPU) | 623 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida es de 445 MB (fp16) y 623 MB (fp32) en carga ligera, con CUDA en GPU.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4070 Ti; no se detallan modelos inferiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM.
- Latencia y throughput: 26,5 imagenes/s (fp16, GPU) y 26,2 imagenes/s (fp32, GPU) en RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de otros paquetes ONNX de la misma familia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que lo integre; debe revisarse antes de uso comercial propietario.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes.
- La model card no documenta sesgos, tasa de alucinacion ni limitaciones de idioma; al ser un modelo de vision, estos conceptos no aplican de forma directa.
- La fidelidad fp16 es del 99,84 % respecto al grafo fp32, no identica; en aplicaciones sensibles a pequenas diferencias numericas conviene validar con el grafo fp32.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan requisitos minimos de GPU ni comportamiento en hardware distinto al medido (RTX 4070 Ti e i7-8700K).
- El pipeline de la ficha de Hugging Face figura como no disponible, por lo que la integracion automatica con la libreria `transformers` no esta garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26l-seg-ONNX
- Modelo original yolo26l-seg (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-seg.pt
