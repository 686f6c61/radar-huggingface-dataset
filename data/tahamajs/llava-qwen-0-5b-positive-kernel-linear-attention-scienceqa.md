# tahamajs/llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa

## Resumen

`llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa` es un checkpoint experimental de vision-language publicado por el usuario tahamajs dentro del proyecto NeuralOps. No es un modelo entrenado desde cero: parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas y 0,5 B de parametros) y aplica una "cirugia de atencion" que sustituye la atencion cuadratica por una atencion lineal basada en kernel positivo ELU+1 en 18 de las 24 capas.

El objetivo es reducir la complejidad de la atencion de O(N²) a O(N) manteniendo seis capas de atencion cuadratica como anclas (indices 3, 7, 11, 15, 19 y 23) y recuperar calidad mediante destilacion de representaciones offline sobre ScienceQA. Es relevante ahora porque documenta con detalle el proceso quirurgico y de compresion: el artefacto en disco ocupa 484,14 MB frente a los 1,66 GB del base FP16 (un 71,5 % menos), y se publican las metricas y la telemetria de entrenamiento, aunque el resultado final de precision (31,25 %) queda muy por debajo del profesor (63,75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: decodificador Qwen2 (24 capas, D=1024, 16 cabezas, head_dim=64) con 18 capas de atencion lineal por kernel positivo y 6 capas cuadraticas ancla; torre visual SigLIP congelada + proyector MLP de 2 capas |
| Parametros totales | Aproximadamente 0,5 B (modelo base llava-interleave-qwen-0.5b-hf); se guardan 678 tensores del artefacto quirurgico |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (repositorio NeuralOps) |
| Formato de pesos | safetensors FP16 (`attention_weights.safetensors`, solo deltas de atencion y layernorms del decodificador) + configuracion, manifiesto y tokenizador |

## Arquitectura y entrenamiento

La innovacion principal es `PositiveKernelLinearAttention`: las matrices Q y K se proyectan a un espacio estrictamente positivo mediante la funcion ELU(x)+1, lo que permite reordenar la atencion como Q(KᵀV) en lugar de (QKᵀ)V y bajar la complejidad a O(N). La eleccion del kernel positivo evita inestabilidades numericas (NaNs por colapso del denominador). Este operador se instala en 18 de las 24 capas del decodificador Qwen2 con patron `hybrid_3_1`, dejando las seis capas ancla sin modificar; la torre de vision SigLIP (27 capas), el proyector multimodal, los MLP y los embeddings permanecen congelados y excluidos del artefacto guardado.

El ajuste se ha realizado mediante destilacion de conocimiento con una arquitectura de cacheo offline de representaciones. Segun la model card, el entrenamiento se ejecuto en una NVIDIA GeForce RTX 3090 de 24 GB, con 163 pasos de optimizacion (51 en la etapa 1 y 112 en la etapa 2), en 120 segundos y con un pico de VRAM de 14 338 MB. No se especifican el volumen de tokens ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional para preguntas sobre imagenes.
- Razonamiento visual-elemental orientado a contenidos STEM (ciencia, tecnologia, ingenieria y matematicas) segun el dataset de evaluacion.
- Conversacion multiturno a traves del chat template incluido.
- Procesamiento de imagenes mediante el preprocesador SigLIP y el proyector multimodal.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de modo pensamiento, audio ni razonamiento agente multipaso.
- Solo ingles.

## Casos de uso

- Investigacion de mecanismos de atencion: banco de pruebas para comparar atencion cuadratica y atencion lineal por kernel positivo en un VLM pequeno, reutilizando el manifiesto `surgical_manifest.json` para reproducir la cirugia.
- Destilacion y compresion de VLMs: ejemplo reproducible de reduccion del artefacto de 1,66 GB a 484,14 MB (-71,5 %) manteniendo solo los deltas necesarios, aplicable como plantilla para otros modelos pequenos.
- Evaluacion academica en ScienceQA: dataset de validacion del subconjunto STEM con imagenes para medir el impacto de sustituir capas de atencion.
- Prototipado educativo en entornos con poca VRAM: el presupuesto de memoria de FP16 (~1 GB) permite experimentar en GPUs de consumo.
- Laboratorio de disturbios numericos: comparar estabilidad del kernel ELU+1 frente a kernels lineales alternativos.
- Docencia en arquitecturas hibridas: material didactico sobre patrones 3:1 de capas lineales y ancla, y sobre el coste O(N) frente a O(N²).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Profesor | Zero-shot previo a KD | Final tras KD | Delta |
|---|---|---|---|---|
| Precision ScienceQA (subconjunto con imagenes, validacion) | 63,75 % | 31,25 % | 31,25 % | +0,00 % |
| Perplejidad | 2,45 | No disponible | No disponible | No disponible |

La destilacion no recuperó precision: el modelo tras el ajuste iguala la linea base zero-shot y la mitad del profesor.

## Requisitos de hardware

- VRAM estimada en FP16: ~1 GB para pesos efectivos (0,5 B), mas la activacion de la torre visual; el entrenamiento pico uso 14 338 MB en una RTX 3090.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090); para entrenamiento, RTX 3090 o superior.
- Cabe en GPUs consumer sin cuantizacion adicional.
- Opciones de despliegue: la libreria propia `neuralops` (API `load_surgeried_model`); no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint | ~0,5 B | No disponible | 31,25 % en ScienceQA validacion | MIT | Atencion lineal kernel positivo, 6 capas ancla |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5 B | No disponible | 63,75 % (profesor) | MIT | Atencion cuadratica completa, Sin cirugia |
| Modelos VLM 0,5 B con atencion cuadratica completos | ~0,5 B | No disponible | No disponible | No disponible | No se dispone de datos especificos para esta comparativa |

## Limitaciones y advertencias

- La precision (31,25 %) es la mitad que el profesor; el modelo no es apto para tareas de razonamiento visual en produccion.
- La destilacion tras la cirugia no reporta mejora (delta 0,00 %).
- Solo ingles y sin datos de cuantizacion.
- Riesgo elevado de alucinacion dada la perdida de calidad.
- El artefacto solo contiene deltas de atencion y layernorms: requiere cargar el modelo base original (`llava-hf/llava-interleave-qwen-0.5b-hf`) para reconstruir el checkpoint completo.
- La licencia MIT aplica al proyecto NeuralOps; conviene verificar compatibilidad con las licencias de los componentes base y dataset.
- Modelo experimental no verificado, creado 2026-11-11 y actualizado 2026-12-19, con 44 descargas y 0 likes.
- No se documenta compatibilidad con ecosistemas estandar de inferencia, lo que complica el despliegue productivo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-positive-kernel-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/positive_kernel_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
