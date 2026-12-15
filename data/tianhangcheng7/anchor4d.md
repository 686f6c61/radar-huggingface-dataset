# TianhangCheng7/Anchor4D

## Resumen

Anchor4D es un modelo de generación 4D (animación de mallas triangulares a partir de vídeo) desarrollado por TianhangCheng7. No es un modelo de lenguaje: es un sistema de visión por computador que, dado un vídeo de referencia y una malla triangular en reposo, produce una secuencia de mallas animadas (4D: geometría 3D a lo largo del tiempo). El repositorio de Hugging Face contiene los checkpoints, no el código de inferencia, que reside en un repositorio de GitHub separado.

El sistema se compone de un VAE de anclas (que codifica ventanas de secuencias de malla en latentes de 512 x 32), un generador de anclas condicionado por vídeo y un codificador de características de seguimiento de puntos basado en AllTracker. El generador utiliza la arquitectura DiT de R-DMesh, inicializada desde los pesos publicados de R-DMesh (Tencent Hunyuan), y se apoya en el backbone de vídeo Wan2.2-TI2V-5B, que no se incluye en el repositorio y debe descargarse por separado.

Es relevante porque publica no solo los pesos del modelo del artículo, sino también dos reproducciones completas entrenadas con el código público y un baseline R-DMesh ajustado con los datos de entrenamiento de Anchor4D, lo que facilita la verificación independiente. El tamaño total del repositorio es de 4,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de anclas + generador DiT (arquitectura R-DMesh) condicionado por vídeo, con backbone Wan2.2-TI2V-5B |
| Parametros totales | no disponible (tamaños de checkpoint: VAE 147 MB, generador 635 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (ventana de secuencia de malla en latentes de 512 x 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | anchor4d-mixed (licencia compuesta; ver sección de limitaciones) |
| Formato de pesos | PyTorch (.pt, .pth) |

## Arquitectura y entrenamiento

Anchor4D anima una malla triangular a partir de un vídeo. El pipeline consta de tres piezas: un VAE de anclas (`anchor4d_vae.pt`, 147 MB) que mapea ventanas de secuencias de malla a latentes de anclas de 512 x 32; un generador de anclas condicionado por vídeo (`anchor4d_generator.pt`, 635 MB) que incluye estadísticas latentes y un codificador de características de seguimiento de puntos; y `wan_context_null.pt` (10 KB), que almacena la codificación de texto del prompt vacío de Wan2.2 para evitar cargar el codificador de texto de 11 GB. El backbone de vídeo Wan2.2-TI2V-5B no está incluido y se descarga mediante `scripts/download_wan.py` desde Wan-AI/Wan2.2-TI2V-5B.

El generador emplea la arquitectura DiT de R-DMesh y se inicializó desde los pesos publicados de R-DMesh. El VAE adapta bloques de construcción de AnimateAnyMesh (Apache 2.0) y se entrenó desde cero. El codificador de características de seguimiento de puntos procede de AllTracker (MIT). Se publican dos reproducciones entrenadas con el código público: `reproduced/generator_only/` (VAE publicado + generador entrenado sobre sus latentes, con 110k pasos de flujo y 5k de correlación) y `reproduced/vae_and_generator/` (VAE entrenado desde inicialización aleatoria + el mismo calendario de generador). También se publica un R-DMesh ajustado con los datos de Anchor4D (`rdmesh_finetuned/`, 20K pasos de generador), que corresponde al baseline "R-DMesh†" del artículo. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación 4D: animación de una malla triangular a partir de un vídeo de referencia y una cámara.
- Codificación y decodificación de secuencias de malla mediante el VAE de anclas (latentes de 512 x 32).
- Generación de anclas condicionada por vídeo con el generador DiT.
- Seguimiento de puntos mediante el codificador de características de AllTracker integrado en el generador.
- Inferencia sin codificador de texto completo gracias a `wan_context_null.pt`.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni tool calling.
- No dispone de modo de pensamiento, visión general ni audio.

## Casos de uso

- Animación de personajes y objetos 3D a partir de vídeo: se proporciona una malla en reposo y un vídeo de referencia; el modelo genera la secuencia de mallas animadas, adecuado para pipelines de producción de contenido 3D donde se parte de un asset existente.
- Reconstrucción 4D de escenas capturadas: a partir de vídeo monocular y una malla base, obtener geometría animada a lo largo del tiempo para análisis de movimiento o edición posterior.
- Evaluación y comparación de métodos de animación de mallas: el repositorio incluye 4 clips sintéticos de evaluación con ground truth y un benchmark de vídeo-a-4D de 500 clips, útil para reproducir resultados de investigación.
- Investigación en generación 4D: los checkpoints reproducidos (`reproduced/generator_only/` y `reproduced/vae_and_generator/`) permiten verificar el entrenamiento con el código público y comparar variantes del VAE.
- Baseline para experimentos con R-DMesh: `rdmesh_finetuned/` permite sustituir los pesos del R-DMesh oficial y ejecutar su código de inferencia sin cambios en la arquitectura, útil como referencia en estudios comparativos.
- Prototipado de efectos visuales y previsualización: generar animaciones preliminares de una malla antes de un proceso de rigging o simulación más costoso.

## Benchmarks y rendimiento

Se ha publicado un resultado en el benchmark de vídeo-a-4D (500 clips), medido en EPE x1e-2:

| Modelo | EPE x1e-2 (menor es mejor) |
|---|---|
| Anchor4D publicado (`anchor4d/`) | 5,01 |
| `reproduced/generator_only` | 4,94 |
| `reproduced/vae_and_generator` | 4,99 |

No se han publicado en la información disponible resultados de benchmarks estándar de visión (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Los checkpoints suman aproximadamente 782 MB (VAE + generador + contexto nulo), pero el backbone Wan2.2-TI2V-5B (5B parámetros) y el codificador de texto de 11 GB (que puede evitarse con `wan_context_null.pt`) dominan el consumo.
- GPU recomendadas: no disponible en la información proporcionada; el uso de un backbone de 5B parámetros sugiere GPU con VRAM suficiente para un modelo de ese tamaño, pero no se especifica.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia mediante `scripts/infer.py` del repositorio de GitHub, con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anchor4D | Generación 4D (malla + vídeo) | no disponible (checkpoints ~782 MB + backbone 5B) | no disponible | anchor4d-mixed | Hugging Face + GitHub |
| R-DMesh (Tencent Hunyuan) | Generación 4D | no disponible | no disponible | términos de R-DMesh | GitHub oficial |
| AnimateAnyMesh | Animación de mallas | no disponible | no disponible | Apache 2.0 | GitHub |
| Wan2.2-TI2V-5B | Generación de vídeo | 5B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo más allá del benchmark de vídeo-a-4D citado (EPE x1e-2 de 5,01 para Anchor4D publicado).

## Limitaciones y advertencias

- Licencia compuesta (`anchor4d-mixed`): los pesos de `rdmesh_finetuned/` derivan de R-DMesh y están sujetos a los términos de Tencent Hunyuan; el codificador de seguimiento de puntos es de AllTracker (MIT); `wan_context_null.pt` es salida de Wan2.2 (Apache 2.0); el VAE adapta bloques de AnimateAnyMesh (Apache 2.0). Es necesario revisar cada término antes de uso comercial.
- El backbone Wan2.2-TI2V-5B no se incluye en el repositorio y debe descargarse por separado; sin él no es posible la inferencia.
- El código de inferencia no está en Hugging Face, sino en un repositorio de GitHub externo.
- No es un modelo de lenguaje: no aplica sesgo lingüístico ni riesgo de alucinación textual, pero sí puede producir animaciones geométricamente incorrectas o inestables en secuencias largas.
- No se dispone de información sobre sesgos, límites de longitud de secuencia, idiomas ni robustez ante vídeos fuera de distribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- Los resultados de reproducción (4,94 y 4,99) son ligeramente mejores que el modelo publicado (5,01) en el benchmark citado, pero no se dispone de intervalos de confianza ni de evaluación en otros conjuntos.

## Enlaces

- Hugging Face: https://huggingface.co/TianhangCheng7/Anchor4D
- Código: https://github.com/Tianhang-Cheng/Anchor4D
- Dataset de entrenamiento: https://huggingface.co/datasets/TianhangCheng7/Anchor4D-Train
- Dataset de evaluación: https://huggingface.co/datasets/TianhangCheng7/Anchor4D-Eval
- Backbone Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- R-DMesh (Tencent Hunyuan): https://github.com/Tencent-Hunyuan/R-DMesh
- AllTracker: https://github.com/aharley/alltracker
- AnimateAnyMesh: https://github.com/JarrentWu1031/AnimateAnyMesh
