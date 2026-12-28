# rusting-studio/Kaze-3D-v0.1

## Resumen

Kaze-3D-v0.1 (denominado Spark3D-v0.1 en su model card) es un modelo de imagen a malla 3D developed by rusting-studio, escrito íntegramente en Rust sobre el framework RustingBrain. Convierte una única imagen de entrada en una malla 3D mediante un pipeline de flow matching guiado por tokens de imagen extraídos con CLIP ViT-B/16 congelado, seguido de un VAE de forma que produce un campo de distancia con signo (SDF) y extrae la malla con marching tetrahedra.

Su relevancia radica en que demuestra que un pipeline completo de generación 3D —entrenamiento e inferencia— puede construirse sin Python, entrenarse en una única GPU de consumo (RTX 3060 12 GB) y generar una malla en aproximadamente 4 segundos con unos 2,1 GiB de VRAM. Es una versión temprana (v0.1) con métricas aún lejos del objetivo del autor: F@0.02 de 0,215 frente a una meta de 0,55 en el conjunto de evaluación.

El modelo consta de dos componentes desplegados: un transformer de flujo de 103.219.968 parámetros y un VAE de forma de 31.448.065 parámetros. El codificador de imagen CLIP ViT-B/16 (197 tokens) no se redistribuye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow transformer (flow matching) sobre tokens de imagen CLIP + Shape VAE con SDF y marching tetrahedra |
| Parametros totales | 134.668.033 (103.219.968 flow transformer + 31.448.065 shape VAE) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 197 tokens de imagen CLIP ViT-B/16 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; inferencia en FP nativo, sin cuantizaciones documentadas) |
| Idiomas soportados | No disponible (modelo de imagen a 3D, sin componente textual) |
| Licencia | Apache-2.0 (pesos); CLIP mantiene licencia MIT y no se redistribuye |
| Formato de pesos | Safetensors (salida de malla en GLB/glTF) |

## Arquitectura y entrenamiento

El pipeline tiene tres etapas. Primero, un codificador CLIP ViT-B/16 congelado convierte la imagen de entrada en 197 tokens. Después, un flow transformer de 103.219.968 parámetros transforma ruido en un latente de forma condicionado por esos tokens de imagen. Por último, un VAE de forma de 31.448.065 parámetros convierte el latente en un campo de distancia con signo, del que se extrae la malla mediante marching tetrahedra.

El entrenamiento se realizó íntegramente con Rust sobre RustingBrain, en una única RTX 3060 de 12 GB. El VAE de forma se entrenó 225.000 pasos con batch 16 y tasa de aprendizaje de 2e-4 con decaimiento a 2e-5, sobre un corte previo de 53.688 objetos. El flow transformer se entrenó 127.500 pasos con batch 32, tasa de 1e-4 con decaimiento coseno hacia 1e-5, unos 490 ms por paso, y se detuvo antes de los 200.000 pasos planificados; el archivo publicado es la copia promediada con EMA 0,9999.

Los datos de entrenamiento son 112.364 objetos renderizados desde 8 vistas: 1.031 escaneos de Google Scanned Objects (CC-BY 4.0) y 111.333 objetos de Objaverse, restringidos a los de licencia CC-BY 4.0 (110.699) o CC0 1.0 (634). El archivo `ATTRIBUTION.csv` lista cada objeto de Objaverse utilizado con id, título, autor, licencia y página de origen.

## Capacidades

- Generación de malla 3D a partir de una única imagen (image-to-3D), con salida en formato GLB/glTF.
- Generación solo de geometría: sin textura ni color.
- Inferencia en GPU CUDA y también en CPU.
- Control de generación mediante parámetros de muestreo: `--seed`, `--steps`, `--guidance` y `--faces`.
- Funciona mejor con objetos únicos, centrados, sobre fondo liso o transparente y vistos ligeramente desde arriba; 512×512 es el tamaño ideal (otros tamaños se redimensionan).
- No es un modelo de lenguaje: no tiene capacidades textuales, de tool calling, de agentes ni multilingües.

## Casos de uso

- Prototipado rápido de activos 3D: con 4 segundos por malla en una RTX 3060, un artista o desarrollador puede convertir fotos de producto en mallas preliminares para iterar sobre la forma antes de un modelado detallado.
- Generación de assets de baja fidelidad para videojuegos o escenas de previsualización: el modelo produce silueta y proporción aproximadas, suficientes para bloques de colisión o maquetas de escenario que después se sustituyen por assets finales.
- Automatización de catálogos de e-commerce: a partir de la foto de un artículo (zapato, caja, objeto plano), generar una malla orientativa para visores 3D o configuradores web sin coste de escaneo.
- Edición y retopología asistida en Blender: la malla GLB sirve como base para retopología y texturización manual, aprovechando las herramientas de importación de glTF del propio Blender.
- Investigación en generación 3D reproducible: el pipeline es 100% Rust, capacitivo en una GPU de consumo, con pesos Apache-2.0 y datos exclusivamente CC-BY/CC0, lo que facilita reproducir y auditar el entrenamiento.
- Docencia y demostración de flow matching en 3D: el repositorio incluye métricas, script de evaluación (`held-out-ids.txt`) y arquitectura separada en transformer y VAE, útil para estudiar el funcionamiento interno del modelo.
- Despliegue en entornos sin Python: al no requerir Python ni en entrenamiento ni en uso, se puede integrar en binarios Rust dentro de servidores o pipelines de build existentes.

## Benchmarks y rendimiento

Evaluación sobre Google Scanned Objects excluido del entrenamiento. La forma verdadera se escala para que su lado más largo ocupe [-1, 1]; la salida se puntúa tal cual, sin alinear con la referencia. F@0.02 es el F-score a una distancia del 1 % del lado más largo sobre 50.000 puntos por superficie (más alto es mejor; 1,0 es coincidencia perfecta).

| Tarea | Objetos | F@0.02 | IoU | Objetivo (F@0.02) |
|---|---|---|---|---|
| Reconstrucción con shape VAE | 32 | 0,923 | 0,868 | 0,90, alcanzado |
| Imagen a forma, 28 pasos, guidance 4 | 64 | 0,215 | 0,344 | 0,55, no alcanzado |

De los 64 objetos evaluados, 6 alcanzan por sí solos 0,55. Una generación tarda 4 segundos en una RTX 3060, incluyendo la carga de pesos (tres ejecuciones entre 3,9 y 4,1 s).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,1 GiB de memoria de tarjeta en GPU, según la model card, con un repositorio de 1,6 GB de pesos.
- GPU recomendadas: NVIDIA con CUDA (se necesita el toolkit de CUDA para la compilación GPU). El autor la entrenó y evaluó en una RTX 3060 12 GB; tarjetas inferiores con suficiente VRAM (~3 GB disponibles) deberían poder ejecutarla.
- Cabe en GPU de consumo: sí, está entrenada y probada en una RTX 3060 12 GB.
- Opciones de despliegue: RustingRunner (compilación `cargo build --release --features cuda` o sin `--features cuda` para CPU), con etiquetas `--weights`, `--image`, `--out`, `--cuda`, `--seed`, `--steps`, `--guidance` y `--faces`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 4 segundos por malla en RTX 3060 (3,9–4,1 s en tres ejecuciones, carga de pesos incluida); unos 490 ms por paso de entrenamiento del flow transformer en la misma tarjeta. No hay cifras de throughput publicadas.

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con modelos de image-to-3D como Shap-E, TripoSR o InstantMesh. La tabla recoge solo lo verificable en la documentación del modelo:

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kaze-3D-v0.1 | 134,7 M (103,2 M transformer + 31,4 M VAE) + CLIP ViT-B/16 congelado | 1 imagen (197 tokens CLIP) | F@0.02 0,215 / IoU 0,344 en GSO (64 objetos) | Apache-2.0 (pesos); CLIP MIT | Hugging Face y repositorios GitHub de rusting-studio |
| Shap-E, TripoSR, InstantMesh | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Lanzamiento temprano (v0.1): el propio autor advierte de que la forma y el tamaño generales suelen ser correctos, pero las proporciones fallan a menudo un pequeño porcentaje y los objetos alargados a veces salen girados alrededor del eje vertical.
- Piezas delgadas, marcos, objetos redondos y objetos formados por varias piezas son los peores casos; zapatos, cajas y objetos planos funcionan mejor.
- Solo genera geometría: la malla no tiene textura ni color.
- Dominio restringido: se entrenó con renders de un único objeto; las fotos de escenas reales y las imágenes con varios objetos quedan fuera de lo visto en entrenamiento.
- Riesgo de alucinación geométrica y de artefactos: el F@0.02 de 0,215 indica que la fidelidad geométrica es baja en promedio; no apto para producción que requiera precisión de forma.
- Sesgos de datos: entrenado solo con Objaverse (CC-BY/CC0) y Google Scanned Objects (CC-BY), lo que sesga la distribución de objetos hacia ese corpus y deja fuera categorías no representadas.
- Licencia: pesos Apache-2.0 y uso comercial permitido, pero el CLIP ViT-B/16 no se redistribuye y mantiene su propia licencia MIT; hay que descargarlo aparte (con `--revision refs/pr/17` para el archivo safetensors).
- Reproducibilidad: el flow transformer se detuvo en 127.500 de 200.000 pasos planificados.
- Dependencia de toolchain Rust y, para GPU, del toolkit CUDA; no hay integración documentada con frameworks de inferencia estándar.
- Riesgo de precisión numérica en CPU: no hay cifras publicadas de latencia en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rusting-studio/Kaze-3D-v0.1
- RustingBrain: https://github.com/RustingStudio/RustingBrain
- RustingRunner: https://github.com/RustingStudio/RustingRunner
- CLIP ViT-B/16 (encoder de imagen): https://huggingface.co/openai/clip-vit-base-patch16 (revisión `refs/pr/17`)
- Referencia Objaverse: Deitke et al., "Objaverse: A Universe of Annotated 3D Objects", CVPR 2023 (enlace no disponible)
- Referencia Google Scanned Objects: Downs et al., ICRA 2022 (enlace no disponible)
