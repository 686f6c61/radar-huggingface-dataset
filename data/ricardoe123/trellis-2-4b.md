# ricardoe123/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo de imagen a 3D desarrollado por un equipo de investigadores vinculado a Microsoft (Jianfeng Xiang, Xiaoxue Chen, Sicheng Xu y colaboradores), distribuido en Hugging Face bajo el identificador `ricardoe123/TRELLIS.2-4B`. Resuelve el problema de reconstruir activos 3D de alta fidelidad a partir de una única imagen de entrada, incluyendo geometrías de topología arbitraria (superficies abiertas, geometría no manifold) y materiales PBR con transparencia, algo que los métodos basados en campos de isosuperficie (SDF, Flexicubes) no logran sin conversiones con pérdida.

El modelo emplea una arquitectura de flow-matching transformer con 4.000 millones de parámetros combinada con un VAE 3D disperso que aplica un downsampling espacial de 16x, comprimiendo un activo de 1024³ en unos 9.600 tokens latentes. La representación central es el llamado O-Voxel, una estructura de vóxeles dispersos "field-free" que codifica geometría y apariencia de forma conjunta. Genera mallas texturizadas a resoluciones de vóxel de 512³ hasta 1536³.

Es relevante ahora porque ofrece tiempos de inferencia muy competitivos (unos 3 segundos para 512³ y 60 segundos para 1536³ en una H100) manteniendo una calidad de material PBR completa, y porque su licencia MIT facilita la adopción comercial. No obstante, se trata de un modelo base preentrenado sin alineamiento con preferencias humanas (sin RLHF), por lo que el estilo de salida depende de la distribución de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching transformer con VAE 3D disperso (representacion O-Voxel) |
| Parametros totales | 4 mil millones (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo imagen-a-3D, entrada de imagen unica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 16,2 GB; exportacion de salida a GLB) |

## Arquitectura y entrenamiento

TRELLIS.2 combina dos componentes: un VAE 3D disperso que comprime la representacion volumetrica con un factor de downsampling espacial de 16x (un activo de 1024³ pasa a aproximadamente 9.600 tokens latentes con degradacion perceptiva despreciable) y un flow-matching transformer de 4B parámetros que genera en el espacio latente. La representacion emplea O-Voxel, una estructura de vóxeles dispersos que codifica de forma conjunta geometría y apariencia, incluyendo atributos PBR y opacidad para superficies translúcidas. A diferencia de los enfoques basados en campos de isosuperficie, esta representacion soporta topologías arbitrarias y permite conversión bidireccional entre malla y O-Voxel sin optimización, en milisegundos o segundos.

El modelo se entrena para generar activos texturizados a resoluciones de hasta 1536³ y también soporta generación de textura condicionada por forma (a partir de una malla y una imagen de referencia). La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. El modelo es un foundation model preentrenado que no ha pasado por RLHF ni por un ajuste fino orientado a estándares estéticos concretos.

## Capacidades

- Generación de imagen a 3D: produce una malla texturizada con materiales PBR a partir de una única imagen de entrada.
- Soporte de topología arbitraria: superficies abiertas, geometría no manifold y estructuras completamente cerradas.
- Captura de apariencia rica: atributos PBR alineados con la geometría, incluida opacidad para superficies translúcidas.
- Generación de textura condicionada por forma: texturiza una malla 3D existente usando una imagen de referencia.
- Salida a alta resolución: hasta 1536³ de resolución de rejilla de vóxeles.
- Exportación a GLB con texturas de hasta 4096 y decimación configurable.
- Conversión bidireccional malla-O-Voxel sin optimización.
- Capacidades multilingües: no disponibles; el modelo está etiquetado solo para inglés.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Visión, audio: no disponible más allá de la imagen de entrada.

## Casos de uso

- Prototipado rápido de activos 3D para videojuegos: a partir de un concept art o una foto, el modelo genera una malla texturizada con materiales PBR en segundos (3 s a 512³), lo que permite iterar sobre variantes de un activo antes de modelarlo en detalle.
- Comercio electrónico y visualización de producto: convertir una fotografía de producto en un modelo 3D texturizado para visores web (GLB), aprovechando la captura de opacidad para materiales translúcidos como vidrio o plásticos.
- Creación de contenido para AR/VR: generar activos 3D ligeros y texturizados exportables a GLB para entornos inmersivos, con decimación configurable para ajustar el presupuesto de polígonos.
- Texturizado de mallas existentes: usar la generación de textura condicionada por forma para aplicar apariencia PBR realista a mallas ya modeladas a partir de una imagen de referencia.
- Reconstrucción de escaneos y activos con topología compleja: manejar superficies abiertas y geometría no manifold que los métodos basados en SDF rechazan, útil en patrimonio, arquitectura o escaneo de objetos.
- Investigación en generación 3D: servir como modelo base (licencia MIT) para experimentación, fine-tuning o evaluación de métodos de flow-matching en espacio latente 3D.
- Previsualización en pipelines de impresión 3D: generar mallas y aplicar los scripts de post-proceso incluidos (relleno de agujeros) para obtener geometría más cerrada antes de imprimir.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un modelo imagen-a-3D. El único dato de rendimiento proporcionado es la velocidad de inferencia en una NVIDIA H100:

| Resolucion | Tiempo de inferencia (H100) |
|---|---|
| 512³ | ~3 segundos |
| 1024³ | ~17 segundos |
| 1536³ | ~60 segundos |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM: se requiere una GPU NVIDIA con al menos 24 GB de memoria.
- GPU verificadas: NVIDIA A100 y H100 (probadas oficialmente).
- GPU de consumo: cabe en tarjetas con 24 GB o más, como la RTX 4090; no se garantiza en GPUs con menos VRAM.
- Sistema operativo: solo probado en Linux.
- Software: CUDA Toolkit (versión recomendada 12.4), Conda recomendado, Python 3.8 o superior; la variable `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` puede reducir el uso de memoria GPU.
- Despliegue: pipeline propio `Trellis2ImageTo3DPipeline` de la librería `trellis2`; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: ver tabla de velocidad de inferencia (3 s / 17 s / 60 s según resolución en H100).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia) para establecer una comparativa rigurosa. No disponible.

## Limitaciones y advertencias

- Artefactos geométricos: las mallas crudas generadas pueden contener pequeños agujeros o discontinuidades topológicas menores; para aplicaciones que exigen geometría estanca (por ejemplo, impresión 3D) se incluyen scripts de post-proceso como relleno de agujeros.
- Sin alineamiento con preferencias humanas: es un modelo base preentrenado, no ajustado con RLHF ni a estándares estéticos; las salidas reflejan la distribución de los datos de entrenamiento y pueden variar de estilo, requiriendo experimentación con las entradas.
- Idioma: etiquetado únicamente para inglés; no se documenta soporte multilingüe.
- Plataforma: solo probado en Linux; no se garantiza funcionamiento en otros sistemas.
- Hardware: requiere al menos 24 GB de VRAM; no apto para GPUs de consumo con menos memoria.
- Licencia: MIT, permisiva para uso comercial, pero conviene revisar las dependencias y assets de terceros del repositorio.
- Riesgo de alucinación: no documentado explícitamente, pero al ser un modelo generativo puede producir geometría o texturas inconsistentes con la imagen de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/ricardoe123/TRELLIS.2-4B
- Paper (arXiv): https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Página del proyecto: https://microsoft.github.io/TRELLIS.2
