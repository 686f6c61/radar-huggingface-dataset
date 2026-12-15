# Younicorn/z-image-turbo-ONNX

## Resumen

Z-Image-Turbo-ONNX es un repositorio de grafos ONNX derivados de cretz/Z-Image-Turbo-ONNX-sharded, publicado por el usuario Younicorn. Se trata de una distribucion cuantizada y en formato ONNX de un modelo de generacion de imagenes (texto a imagen) de la familia Z-Image-Turbo, orientada a su ejecucion directa con ONNX Runtime en Python, C++, C# o transformers.js sin necesidad de convertir pesos.

El repositorio empaqueta varias precisiones en un mismo espacio (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`), incluyendo una variante `fp16` de 20.264 MB para GPU y una variante `q4f16` de 6.338 MB que cabe en una GPU de consumo de 12 GB. La relevancia actual reside en que ofrece un pipeline de difusion ejecutable fuera de PyTorch, con cuantizacion de 4 bits y un coste de memoria medido de unos 8,3 GB en una RTX 4070 Ti.

La informacion disponible es limitada: la model card solo detalla precisiones, tamanos, velocidad y calidad de las variantes publicadas, sin describir arquitectura interna, datos de entrenamiento ni benchmarks estandar. Los datos no disponibles se indican explicitamente en cada seccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de imagenes texto a imagen, exportado a ONNX; arquitectura interna no descrita) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos y computo float16), q4f16 (pesos de 4 bits, computo float16) |
| Idiomas soportados | no disponible (prompts de evaluacion en ingles, "prompts-en") |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la documentacion disponible. El repositorio contiene grafos ONNX exportados desde `cretz/Z-Image-Turbo-ONNX-sharded`, con componentes separados (se mencionan un decodificador fusionado o su par dividido, y componentes auxiliares como `scheduler_step` y `vae_pre_process` que en `q4f16` deben tomarse de la variante `fp16`). Los grafos float32 son la referencia a partir de la cual se construyen las variantes publicadas y no se distribuyen.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La model card indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (texto a imagen).
- Ejecucion en ONNX Runtime desde multiples lenguajes: Python, C++, C# y transformers.js.
- Dos precisiones publicadas: `fp16` para maxima fidelidad y `q4f16` para reduccion de memoria y ejecucion en GPU de consumo.
- Componentes separados por modulo (`scheduler_step`, `vae_pre_process`, decodificador fusionado o dividido), lo que permite orquestar el pipeline manualmente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de imagenes en local en GPU de consumo: la variante `q4f16` ocupa 6.338 MB de pesos y unos 8.275 MB de memoria de proceso, por lo que cabe en tarjetas de 12 GB como la RTX 4070 Ti usada en las mediciones.
- Integracion en aplicaciones .NET o C++: al distribuirse como grafos ONNX con pesos externos, puede cargarse directamente desde ONNX Runtime en C# o C++ sin dependencia de PyTorch.
- Ejecucion en navegador o entornos JavaScript: los grafos son compatibles con transformers.js, lo que permite prototipos de generacion de imagenes en cliente.
- Servicios de generacion de imagenes con requisitos de licencia permisiva: la licencia Apache-2.0 facilita el uso comercial y la redistribucion dentro de productos propietarios.
- Prototipado rapido de pipelines de difusion: la separacion en componentes (`scheduler_step`, `vae_pre_process`, decodificador) permite sustituir o instrumentar etapas concretas del proceso.
- Evaluacion comparativa de precisiones: el repositorio incluye metricas de fidelidad (similitud coseno frente al grafo float32) y velocidad, utiles para decidir entre `fp16` y `q4f16` segun el presupuesto de memoria.
- Despliegue en entornos con GPU limitada o compartida: la reduccion de 20.264 MB a 6.338 MB de pesos permite coexistir con otros procesos en la misma GPU.

## Benchmarks y rendimiento

La model card publica metricas propias medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La calidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico), con prompts de generacion de imagenes en ingles.

| Precision | Tamano | Ejecucion | Calidad (similitud coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 20.264 MB | GPU | 80,07 | no medido | no medido |
| q4f16 | 6.338 MB | GPU | 79,57 | 0,24 imagenes/s | 8.275 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 8.275 MB de memoria de proceso en `q4f16` en carga ligera; `fp16` requiere cargar 20.264 MB de pesos, por lo que no cabe en GPU de 12 GB en esa precision.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia de las mediciones para `q4f16`. Para `fp16` se necesitaria una GPU con al menos 24 GB (A100, H100, RTX 4090) segun el tamano de pesos, aunque no hay mediciones publicadas.
- Cabe en GPU de consumo: si, en `q4f16` en tarjetas de 12 GB o superiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,24 imagenes/s en `q4f16` sobre RTX 4070 Ti con ONNX Runtime 1.29. No hay datos de latencia por imagen ni de throughput en `fp16`.
- Nota: un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo respecto a las cifras indicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El unico punto de comparacion interno es el modelo base `cretz/Z-Image-Turbo-ONNX-sharded`, del que este repositorio es una redistribucion con precisiones cuantizadas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/z-image-turbo-ONNX | no disponible | no disponible | 0,24 img/s en q4f16 (RTX 4070 Ti) | Apache-2.0 | Hugging Face, ONNX |
| cretz/Z-Image-Turbo-ONNX-sharded (base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face, ONNX |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al ser un generador de imagenes, son aplicables los riesgos habituales de sesgo y contenido inapropiado en modelos texto a imagen, pero no hay analisis publicado.
- No hay informacion sobre tasas de alucinacion ni sobre fidelidad de los prompts; la unica metrica es la similitud coseno frente al grafo float32, que mide fidelidad numerica de la cuantizacion, no calidad artistica ni semantica.
- En `q4f16` no existen los componentes `scheduler_step` ni `vae_pre_process`; deben tomarse de la variante `fp16`, lo que obliga a mezclar ficheros de ambas precisiones.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la metrica de similitud coseno localmente a partir del repositorio.
- El idioma de evaluacion es el ingles ("prompts-en"); no hay datos sobre el comportamiento con prompts en castellano u otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base `cretz/Z-Image-Turbo-ONNX-sharded`; conviene verificar las condiciones de dicho modelo base antes de produccion.
- El repositorio tiene 37,8 GB y 33 descargas en el momento de la consulta, con 0 likes; es un artefacto reciente y poco validado por la comunidad.
- Las mediciones de velocidad y memoria corresponden a un unico entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; no deben extrapolarse sin verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/z-image-turbo-ONNX
- Modelo base: https://huggingface.co/cretz/Z-Image-Turbo-ONNX-sharded
