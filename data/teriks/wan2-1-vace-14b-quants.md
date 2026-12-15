# Teriks/Wan2.1-VACE-14B-quants

## Resumen

Teriks/Wan2.1-VACE-14B-quants es un repositorio de cuantizaciones del modelo Wan-AI/Wan2.1-VACE-14B-diffusers, un modelo de generacion de video con capacidades de edicion y control (VACE, Video All-in-one Creation and Editing) de 14.000 millones de parametros. El repositorio lo mantiene el usuario Teriks y contiene pesos cuantizados en formato ComfyUI safetensors, generados con la herramienta dgenerate 6.0.0, pensados para reducir el consumo de memoria del transformer original durante la inferencia en flujos de trabajo de ComfyUI.

El modelo base pertenece a la familia Wan 2.1, desarrollada por Wan-AI (Alibaba), orientada a generacion y edicion de video a partir de texto, imagenes y condiciones de control. Esta variante concreta no es un modelo nuevo, sino un empaquetado de cuantizaciones (float8_e4m3fn e int8_tensorwise) del transformer de 14B, que permite ejecutar el pipeline WanVACEPipeline en GPUs con menos VRAM que la version en precision completa.

Es relevante ahora porque la generacion de video de alta calidad con modelos de 14B exige recursos significativos; disponer de cuantizaciones en int8 y fp8 compatibles con ComfyUI y ComfyUI-GGUF facilita el despliegue en hardware de consumo y en entornos de produccion con restricciones de memoria. El repositorio ocupa 34,7 GB y contiene dos ficheros de 16,2 GB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer 3D (WanVACETransformer3DModel) para generacion y edicion de video |
| Parametros totales | 14.000 millones (modelo base Wan2.1-VACE-14B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float8_e4m3fn, int8_tensorwise (formato ComfyUI safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; se indica que aplica la licencia del modelo base |
| Formato de pesos | safetensors con layout ComfyUI (`transformer-float8_e4m3fn-comfy.safetensors`, `transformer-int8_tensorwise-comfy.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Wan2.1-VACE-14B, un transformer de difusion 3D de 14.000 millones de parametros disenado para generacion y edicion de video. La arquitectura concreta del componente cuantizado es `WanVACETransformer3DModel`, integrado en el pipeline `WanVACEPipeline` de la libreria diffusers. VACE (Video All-in-one Creation and Editing) anade capacidades de control sobre la generacion de video, permitiendo tareas como referencia de imagen, transferencia de movimiento, inpainting de video y composicion condicionada.

Este repositorio no incluye entrenamiento nuevo: es un proceso de cuantizacion post-entrenamiento aplicado al transformer del modelo base mediante dgenerate 6.0.0. Se generan dos variantes: float8_e4m3fn (punto flotante de 8 bits) e int8_tensorwise (entero de 8 bits con escala por tensor). Los nombres de los tensores siguen el layout de ComfyUI (`--comfy`) y requieren un key map para la arquitectura en ComfyUI o ComfyUI-GGUF. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video) usando el modelo base Wan2.1-VACE-14B.
- Edicion y control de video (VACE): composicion condicionada, referencia de imagen, transferencia de movimiento e inpainting de video.
- Integracion con ComfyUI y ComfyUI-GGUF para flujos de trabajo visuales de generacion de video.
- Inferencia con pesos cuantizados en float8_e4m3fn e int8_tensorwise para reducir huella de memoria.
- Compatibilidad con el pipeline WanVACEPipeline de diffusers (los ficheros cuantizados se cargan como componente `transformer`).
- No disponible: soporte de tool calling, agentes, capacidades multilingues o modos de razonamiento (no aplica a un modelo de difusion de video).

## Casos de uso

- Generacion de video en ComfyUI en equipos con VRAM limitada: al cargar el transformer cuantizado en int8 o fp8 se reduce el consumo de memoria respecto a la version en precision completa, permitiendo ejecutar el pipeline WanVACEPipeline en GPUs de consumo de gama alta.
- Edicion de video con control de movimiento: usar la variante VACE para transferir movimiento de un video de referencia a una imagen o video generado, util en produccion de contenido audiovisual.
- Inpainting de video: eliminar o reemplazar objetos en secuencias existentes aprovechando las capacidades de edicion condicionada de VACE.
- Composicion de escenas condicionadas por imagen: generar videos cuyo primer fotograma o referencia visual se controla mediante una imagen de entrada, adecuado para storyboards y previsualizacion.
- Prototipado rapido de pipelines de video en entornos de investigacion: la cuantizacion permite iterar sobre prompts y condiciones con menor coste de memoria que el modelo original.
- Despliegue en pipelines de produccion con restricciones de VRAM: los ficheros safetensors con layout ComfyUI se integran directamente en servidores de generacion de video basados en ComfyUI.
- Evaluacion comparativa de cuantizaciones: disponer de fp8 e int8 del mismo transformer facilita medir el impacto de la cuantizacion en calidad y velocidad de generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: cada fichero cuantizado ocupa 16,2 GB en disco; en inferencia, el transformer cuantizado en 8 bits requiere aproximadamente 16-18 GB de VRAM solo para los pesos, mas memoria para activaciones, latentes y el resto de componentes del pipeline (VAE, text encoder), por lo que se recomienda un minimo de 24 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para las variantes cuantizadas; el modelo base en precision completa requiere mas memoria.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 24 GB o superiores con las variantes int8/fp8, siempre que el resto del pipeline quepa en memoria.
- Opciones de despliegue: ComfyUI, ComfyUI-GGUF (para ficheros con key map), pipeline WanVACEPipeline de diffusers cargando el fichero cuantizado como componente transformer. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion de video).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Teriks/Wan2.1-VACE-14B-quants | 14B (cuantizado 8 bits) | no disponible | no disponible | no disponible (aplica la del base) | Hugging Face, 0 descargas |
| Wan-AI/Wan2.1-VACE-14B-diffusers | 14B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras cuantizaciones de Wan2.1-VACE-14B | 14B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a este repositorio de cuantizaciones; no se dispone de datos de benchmarks ni de otros repositorios comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no declara licencia propia; el autor indica que aplica la licencia del modelo base Wan-AI/Wan2.1-VACE-14B-diffusers, que debe consultarse antes de uso comercial.
- Los ficheros cuantizados requieren un key map de arquitectura en ComfyUI o ComfyUI-GGUF; un componente sin key map provoca error de carga.
- La cuantizacion a 8 bits puede introducir degradacion en la calidad de generacion respecto a la version en precision completa; no se han publicado metricas que cuantifiquen esta perdida.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de validacion ni de estabilidad en produccion.
- No se dispone de informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base.
- Es un modelo de difusion de video, no un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- El uso en produccion exige verificar la compatibilidad de versiones de dgenerate, ComfyUI y diffusers, ya que los ficheros se generaron con dgenerate 6.0.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Teriks/Wan2.1-VACE-14B-quants
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-VACE-14B-diffusers
- Herramienta dgenerate: https://github.com/Teriks/dgenerate
