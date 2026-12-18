# Younicorn/d1-omni-600M-ONNX

## Resumen

d1-omni-600M-ONNX es la distribucion en formato ONNX del modelo multimodal LiquidAI/d1-omni-600M, publicada por el usuario Younicorn. El repositorio agrupa en un unico lugar todas las precisiones del modelo (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`), de modo que cualquier programa ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. El modelo base pertenece a la familia LiquidAI d1-omni, orientada a extraccion de caracteristicas, decision y clasificacion en el borde ("edge"), con arquitectura de la familia LFM 2.5 y capacidad multimodal imagen-texto.

Con 600 millones de parametros, el modelo esta pensado para despliegue en dispositivos con recursos limitados: GPU de consumo, CPU, NPU y navegador mediante WebGPU o WASM. La relevancia actual del repositorio radica en que ofrece variantes cuantizadas (fp16, fp8, int16 y una cuantizacion dinamica de 4,5 bits denominada yd-q4sf16) con metricas de fidelidad y rendimiento medidas, lo que facilita elegir el equilibrio entre calidad, memoria y velocidad sin reexportar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia LFM 2.5 (liquid), multimodal imagen-texto; detalles internos no disponibles |
| Parametros totales | 600M |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh |
| Licencia | LFM Open License v1.0 (etiqueta `license: other`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 5,2 GB |
| Pipeline | image-text-to-text |
| Libreria | onnx |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base LiquidAI/d1-omni-600M: los tags indican la familia LFM 2.5, el caracter "liquid" y el enfoque "system-one", pero no se especifican capas, mecanismos de atencion ni si emplea componentes hibridos. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si se documenta es el proceso de exportacion y cuantizacion: los grafos float32 son la referencia a partir de la cual se generan las demas precisiones (y no se publican). Se eliminaron las variantes que perdian calidad o no aportaban ganancia. La variante `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits de media con computo en float16. La variante `fp8` no incluye el componente de vision, por lo que para tareas de imagen hay que usar la variante `fp16`.

## Capacidades

- Clasificacion de texto: sentimiento, toxicidad, prioridad y equipo de tickets, y clasificacion zero-shot, con metricas publicadas en varios idiomas (en, fr, de).
- Clasificacion zero-shot de imagenes (CIFAR-10, STL-10) mediante el pipeline imagen-texto.
- Extraccion de caracteristicas (feature extraction) para representaciones de texto e imagen.
- Procesamiento multimodal imagen-texto (componente de vision disponible solo en `fp16`).
- Soporte multilingue en 15 idiomas: en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi y zh.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o posterior (WebGPU y WASM); las capas de 8 bits (`yd-q4sf16`) requieren la importacion `onnxruntime-web/webgpu`.
- No se documentan capacidades de generacion abierta, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Moderacion de contenido en el borde: el modelo clasifica toxicidad con una puntuacion del 94,00 % en ingles y del 74,67 % en frances (fp16), lo que permite filtrar comentarios en el propio dispositivo sin enviar datos a la nube.
- Triaje de tickets de soporte: la clasificacion de prioridad y de equipo asignado (puntuaciones entre el 33,33 % y el 51,33 % segun variante e idioma) sirve como primera capa de enrutamiento automatico en sistemas de helpdesk.
- Analisis de sentimiento multilingue: con soporte para 15 idiomas y una puntuacion del 65,33 % en sentimiento en frances, es adecuado para monitorizacion de opiniones en varios mercados.
- Clasificacion zero-shot de imagenes: con top-1 del 82,00 % en CIFAR-10 y del 95,20 % en STL-10, puede etiquetar imagenes en categorias definidas en tiempo de ejecucion sin reentrenamiento.
- Aplicaciones web sin servidor: las variantes fp16 e yd-q4sf16 funcionan en WebGPU y WASM con onnxruntime-web 1.30+, lo que permite inferencia local en el navegador para clasificacion de texto o imagen.
- Despliegue en dispositivos de borde con NPU: la variante int16 (A16W8, 1.264 MB) esta orientada a NPU, CPU, WebNN y WASM, util en equipos sin GPU dedicada.
- Extraccion de caracteristicas para busqueda semantica: el pipeline de feature-extraction permite generar embeddings de texto e imagen para sistemas de recuperacion en entornos con poca memoria.

## Benchmarks y rendimiento

Metricas publicadas por el autor del repositorio (fidelidad = similitud coseno frente al grafo float32; velocidad medida en una RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad (seleccion) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 1.712 MB | Sentimiento fr 65,33 %; toxicidad en 94,00 %; toxicidad fr 74,67 %; tickets prioridad en 43,33 %; zero-shot CIFAR-10 top-1 82,00 %; STL-10 top-1 95,20 % | 422,1 textos/s (GPU) | 2.497 MB |
| fp8 | 779 MB | Fidelidad a float32: 1,000 | 480,6 textos/s | 1.693 MB |
| int16 | 1.264 MB | Sentimiento fr 65,33 %; toxicidad en 94,33 %; toxicidad fr 75,00 %; tickets prioridad en 45,00 %; CIFAR-10 82,00 %; STL-10 95,20 % | No disponible | No disponible |
| yd-q4sf16 | 720 MB | Sentimiento fr 61,67 %; toxicidad en 95,33 %; toxicidad fr 78,00 %; tickets prioridad en 43,33 %; CIFAR-10 82,00 %; STL-10 95,20 % | 411,1 textos/s (GPU) | 1.531 MB |

Notas del autor: la velocidad y memoria de `fp8` son la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la memoria corresponde a carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: entre 1.531 MB (yd-q4sf16) y 2.497 MB (fp16) de memoria de proceso en carga ligera; fp8 requiere 1.693 MB.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); fp8 requiere TensorRT o CUDA; fp16 funciona en GPU, CPU, WebGPU y WASM.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna con al menos 4 GB de VRAM en las variantes cuantizadas.
- CPU y NPU: int16 esta orientado a NPU, CPU, WebNN y WASM; fp16 tambien se ejecuta en CPU.
- Navegador: WebGPU y WASM con onnxruntime-web 1.30 o posterior; las capas de 8 bits necesitan la importacion `onnxruntime-web/webgpu`.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; TensorRT para fp8.
- Rendimiento medido: 422,1 textos/s (fp16 en GPU), 411,1 textos/s (yd-q4sf16 en GPU) y 480,6 textos/s (fp8 en TensorRT); no hay datos de latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/d1-omni-600M-ONNX | 600M | No disponible | LFM Open License v1.0 | ONNX (fp16, fp8, int16, yd-q4sf16) | Distribucion cuantizada del modelo base; metricas de clasificacion publicadas |
| LiquidAI/d1-omni-600M | 600M | No disponible | LFM Open License v1.0 | No disponible | Modelo base original del que deriva este repositorio |
| Otros modelos de 600M para el borde | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La variante fp8 no incluye el componente de vision; para tareas de imagen es obligatorio usar fp16.
- Las precisiones int16 e yd-q4sf16 muestran perdidas de calidad frente a fp16 en algunas tareas de clasificacion (por ejemplo, sentimiento en frances baja de 65,33 % a 61,67 % en yd-q4sf16).
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin el modelo base.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto; al ser un modelo de clasificacion y extraccion de caracteristicas, el riesgo de generacion abierta es limitado, pero no se confirma.
- La licencia LFM Open License v1.0 es una licencia "other": deben revisarse sus terminos antes de uso comercial.
- En navegador, la importacion generica `onnxruntime-web` usa un proveedor WebGPU antiguo en el que las capas de 8 bits no cargan y algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o posterior con `onnxruntime-web/webgpu`.
- La memoria declarada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio ocupa 5,2 GB, aunque cada programa carga solo una precision.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/d1-omni-600M-ONNX
- Modelo base: https://huggingface.co/LiquidAI/d1-omni-600M
- Licencia: https://huggingface.co/LiquidAI/d1-omni-600M
