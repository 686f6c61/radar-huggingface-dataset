# radius5inc/layer-model-misc

## Resumen

layer-model-misc es un repositorio de artefactos de despliegue publicado por radius5inc para un worker de descomposición por capas (layer decomposition) basado en Ming-Image-0.2-Design-Layer, el modelo de generación de imagen condicionada por texto de inclusionAI. No es un modelo nuevo: empaqueta en un único repositorio público el checkpoint cuantizado, el entorno de ejecución Python troceado en shards y cachés precompiladas de TorchInductor, de modo que un endpoint de RunPod pueda arrancar con todos los ficheros ya presentes en el host.

El checkpoint es una copia cuantizada del modelo base (revisión 8cee63bf56703672f8a3a3b0a92fb34b9424d1ec, licencia MIT) con 6.156.257.856 parámetros y 17,2 GiB de pesos, dimensionada para que el codificador MLLM y el DiT quepan juntos en una única GPU de 24 GB. Los expertos enrutados del MoE del MLLM se almacenan en int4 simétrico con una escala bf16 por cada 64 entradas, mientras que el resto de lineales grandes (atención, expertos compartidos, torre de visión, conector y DiT) usan FP8 e4m3 con una escala bf16 por fila de salida.

Su relevancia es operativa más que algorítmica: documenta con precisión el formato de cuantización, las licencias de cada componente redistribuido (incluidas las bibliotecas propietarias de NVIDIA) y las métricas de fidelidad frente al original en bf16. La model card declara explícitamente `inference: false`, por lo que no es un reemplazo directo del checkpoint upstream: requiere un cargador que entienda el esquema descrito en quantization.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificador MLLM basado en MoE; descomposición por capas RGBA |
| Parametros totales | 6.156.257.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 simétrico (expertos enrutados del MoE, escala bf16 por 64 entradas); FP8 e4m3 (resto de lineales grandes, escala bf16 por fila de salida) |
| Idiomas soportados | no disponible |
| Licencia | MIT (modelo base y checkpoint); los shards de runtime incluyen paquetes con sus propias licencias, entre ellas NVIDIA propietaria y LGPL-2.1 |
| Formato de pesos | safetensors (librería diffusers); runtime en tar.zst troceado; caché en tar.gz |

## Arquitectura y entrenamiento

El modelo subyacente es Ming-Image-0.2-Design-Layer, un pipeline image-text-to-image de inclusionAI que combina un codificador multimodal (MLLM) con mezcla de expertos y un backbone de difusión tipo DiT, junto con un VAE y un MLP de condicionamiento. La tarea concreta es la descomposición de una imagen en capas RGBA: el modelo produce mapas alfa por capa a partir de una imagen y una instrucción textual. El repositorio solo redistribuye una versión cuantizada de ese modelo; no documenta el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

La innovación técnica del repositorio es el esquema de cuantización mixta orientado a reducir el peso a 17,2 GiB para caber en 24 GB de VRAM. Los expertos enrutados se almacenan como `weight_int4` (uint8 de forma [out, in/2]) más `weight_scale` bf16 de forma [out, in/64]; el resto de lineales grandes se guardan como `weight` float8_e4m3fn con `weight_scale` bf16 de forma [out, 1]. La cabeza `lm_head` se omite porque la descomposición por capas solo lee estados ocultos. El fichero quantization.json detalla los patrones exactos y los errores de peso medidos, y la model card advierte que se necesita un cargador específico para este formato.

## Capacidades

- Generación de imágenes condicionada por texto e imagen de entrada (pipeline image-text-to-image).
- Descomposición de imágenes en capas RGBA con mapas alfa por capa.
- Codificación multimodal mediante MLLM con mezcla de expertos para interpretar la instrucción.
- Difusión controlada por un DiT con atención y expertos compartidos.
- Extracción de estados ocultos para tareas de descomposición (sin generación de texto, al omitirse `lm_head`).
- No se documentan capacidades de tool calling, agentes, modo thinking, audio ni multilingüismo explícito.

## Casos de uso

- Descomposición de assets de diseño: un estudio introduce una ilustración y una instrucción textual y obtiene capas RGBA separadas para editar fondo, sujeto y elementos gráficos por separado en su herramienta de diseño.
- Preparación de material para animación: separar personajes y fondos en capas permite animarlos de forma independiente sin recortes manuales, aprovechando la salida alfa por capa del modelo.
- Automatización de flujos de producción gráfica: el worker puede procesar lotes de imágenes en un endpoint de RunPod con el checkpoint ya cacheado en el host, evitando descargas repetidas de 17,2 GiB por arranque.
- Prototipado de herramientas de edición por capas: desarrolladores que construyen un editor tipo Photoshop pueden integrar el modelo para generar capas iniciales a partir de una imagen plana y una descripción.
- Investigación en descomposición de imágenes: el repositorio facilita reproducir experimentos comparando la fidelidad int4/FP8 frente al bf16 original con las métricas de IoU alfa ya publicadas.
- Despliegue en hardware de gama alta para consumidores: al caber en una GPU de 24 GB junto con el codificador, permite ejecutar el pipeline completo en una única RTX 4090 en lugar de requerir un nodo multi-GPU.
- Reempaquetado de entornos para inferencia reproducible: los shards de runtime con versiones fijas (torch 2.8.0+cu128, transformers 4.57.1, diffusers 0.36.0) sirven como base para imágenes de contenedor mínimas y deterministas.

## Benchmarks y rendimiento

La model card reporta una única métrica de fidelidad de cuantización, medida frente al original en bf16 sobre 10 trabajos de descomposición (resoluciones 512 y 1024, 6 y 11 capas):

| Metrica | int4/FP8 (este repo) | Copia todo-FP8 |
|---|---|---|
| IoU alfa medio por capa | 0,966-0,997 | 0,967-0,997 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 17,2 GiB de pesos; el diseño apunta a que MLLM y DiT quepan juntos en una GPU de 24 GB, dejando margen para activaciones y VAE.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo declarado; A100 y H100 son válidas pero sobredimensionadas para el tamaño del checkpoint.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB; no se documenta viabilidad en 16 GB o menos.
- Opciones de despliegue: el repositorio está orientado a un worker propio sobre RunPod con entorno virtual preempaquetado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y la model card marca `inference: false` para carga directa con diffusers.
- Latencia y throughput: no disponibles. Se incluyen cachés de TorchInductor por modelo de GPU y versión de torch para reducir el tiempo de compilación de los bloques DiT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| layer-model-misc (este repo) | 6.156.257.856 | no disponible | int4 + FP8 | MIT (con componentes NVIDIA aparte) | Hugging Face, 0 descargas |
| inclusionAI/Ming-Image-0.2-Design-Layer | no disponible | no disponible | bf16 | MIT | Hugging Face (upstream) |
| WilliamDavis/ming-image-0.2-design-layer-int4e | no disponible | no disponible | int4 | no disponible | Hugging Face (checkpoint byte-idéntico según el autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la fidelidad de cuantización citada.

## Limitaciones y advertencias

- No es un reemplazo directo del modelo upstream: los lineales cuantizados exigen un cargador que entienda el formato int4/FP8 descrito; la carga estándar con diffusers no funcionará.
- La model card declara `inference: false`; el repositorio está pensado para un worker concreto, no para uso general.
- `lm_head` no está incluido, por lo que no puede usarse para generación de texto.
- La cuantización introduce degradación medible: el IoU alfa baja hasta 0,966 en el peor caso frente al bf16 original.
- Los shards de runtime incluyen 3,68 GiB de bibliotecas propietarias de NVIDIA (cuDNN, cuBLAS, cuSPARSELt, entre otras) no cubiertas por la licencia MIT del repositorio; su uso queda sujeto a los términos de NVIDIA.
- Se incluye paramiko bajo LGPL-2.1, lo que impone obligaciones de licencia si se redistribuye.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni validación externa.
- El tamaño del repo (21,9 GB) incluye runtime y cachés además de los pesos, lo que complica su descarga y almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/radius5inc/layer-model-misc
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Checkpoint int4 de referencia citado: https://huggingface.co/WilliamDavis/ming-image-0.2-design-layer-int4e
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
