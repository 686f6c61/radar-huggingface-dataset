# signalNotNoise/flito-mlx

## Resumen

flito-mlx es una conversión independiente a MLX del modelo FLiTo de Apple, un generador de un solo paso (*one-step*) para reconstrucción 3D a partir de una imagen que produce Gaussian splats. El repositorio lo publica el usuario signalNotNoise y no implica entrenamiento adicional: se trata de un reempaquetado de los pesos del generador, el condicionador y el decodificador en safetensors compatibles con MLX, acompañados de un fichero JSON de configuración para el runtime Swift FLiToRuntime.

El pipeline asociado es `image-to-3d` y el modelo base es `apple/FLiTo`, que combina el generador one-step de Apple con el tokenizador LiTo, un codificador DINOv2 ViT-L/14 con registros y el decodificador de estructura dispersa de Microsoft TRELLIS. El objetivo es permitir la inferencia en Apple Silicon mediante MLX sin necesidad de reentrenar, partiendo de una imagen con transparencia y un único objeto en primer plano.

Es relevante porque demuestra la portabilidad de un pipeline de generación 3D basado en Gaussian splatting a hardware de consumo de Apple, aunque su licencia restringe el uso a investigación científica no comercial y desarrollo académico, lo que limita su aplicación en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de generacion 3D: generador one-step FLiTo + tokenizador LiTo, condicionador DINOv2 ViT-L/14 con registers y decodificador de estructura dispersa TRELLIS, convertidos a MLX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | bfloat16 (precision soportada por el runtime); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | apple-machine-learning-research-model (uso solo para investigacion cientifica no comercial y desarrollo academico) |
| Formato de pesos | safetensors MLX (5 ficheros) + configuracion JSON + checksums.sha256 |

## Arquitectura y entrenamiento

La arquitectura combina varios componentes preentrenados: el generador one-step FLiTo y el tokenizador LiTo de Apple, un codificador DINOv2 ViT-L/14 con registers (modificado para la conversion, bajo Apache 2.0) y el decodificador de estructura dispersa de Microsoft TRELLIS-image-large (convertido a MLX, bajo MIT). La salida son Gaussian splats 3D inferidos a partir de una imagen de entrada.

No se realizo entrenamiento adicional durante la conversion: el proceso consistio en renombrar tensores, reorganizar layouts y serializar los pesos en safetensors compatibles con MLX. El runtime convierte el generador a bfloat16 cuando se solicita. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO.

## Capacidades

- Generacion de reconstruccion 3D (Gaussian splats) a partir de una unica imagen RGB con transparencia y un objeto en primer plano.
- Inferencia en un solo paso (*one-step*) gracias al generador FLiTo.
- Ejecucion nativa en Apple Silicon mediante MLX y el runtime Swift FLiToRuntime.
- Exportacion del resultado a formato PLY.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de vision 3D, no de lenguaje.
- No dispone de modo de vision adicional, audio ni thinking mode.

## Casos de uso

- Prototipado academico de reconstruccion 3D: investigadores pueden convertir una imagen de un objeto aislado en un Gaussian splat para estudiar metodos de generacion 3D one-step en Apple Silicon sin depender de GPUs NVIDIA.
- Validacion de pipelines de vision 3D en macOS: el runtime Swift permite integrar la inferencia en herramientas de escritorio para experimentos de investigacion con objetos recortados sobre fondo transparente.
- Docencia y formacion: sirve para ilustrar el funcionamiento de Gaussian splatting y de pipelines de image-to-3D en un entorno local de bajo coste.
- Comparacion de metodos de conversion: el repositorio sirve como referencia para evaluar la fidelidad de la conversion de pesos de PyTorch a MLX (safetensors + JSON) frente al modelo original de Apple.
- Generacion de activos 3D no comerciales: creacion de mallas o splats para proyectos de investigacion, siempre que se respete la licencia no comercial.
- Reproducibilidad cientifica: los checksums SHA-256 permiten verificar la integridad de los pesos antes de cargarlos, algo util en entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 5,0 GB en disco, lo que da una cota inferior del espacio necesario para los pesos en bfloat16.
- El runtime esta disenado para Apple Silicon (macOS), segun las instrucciones de compilacion con xcodebuild y MLX.
- No se especifica VRAM ni memoria unificada minima; no disponible.
- No se documentan GPUs NVIDIA recomendadas ni compatibilidad con CUDA.
- Opciones de despliegue: runtime Swift FLiToRuntime (FLiToCLI) sobre MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| signalNotNoise/flito-mlx | Reconstruccion 3D one-step (MLX) | no disponible | no aplica | Apple ML Research Model (no comercial) | Hugging Face, runtime Swift |
| apple/FLiTo | Reconstruccion 3D one-step (original) | no disponible | no aplica | Apple ML Research Model | Hugging Face |
| microsoft/TRELLIS-image-large | Generacion 3D image-to-3D | no disponible | no aplica | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: solo permite investigacion cientifica no comercial y desarrollo academico; excluye explicitamente el desarrollo de productos y el uso comercial.
- Requiere una imagen con transparencia y un unico objeto en primer plano; no se documenta comportamiento con escenas complejas o multiples objetos.
- Las superficies ocultas y la escala de los Gaussian splats generados son inciertas, segun la propia model card.
- Es una conversion independiente sin respaldo de los autores originales de Apple.
- No se documentan sesgos, pero al ser un modelo de vision 3D no se aplican consideraciones de sesgo linguistico.
- Riesgo de alucinacion geometrica: las partes no visibles del objeto se infieren, por lo que la fidelidad 3D no esta garantizada.
- Dependencia de un runtime Swift especifico (FLiToRuntime) y de macOS con Apple Silicon; no hay soporte documentado para otras plataformas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/signalNotNoise/flito-mlx
- Modelo base Apple FLiTo: https://huggingface.co/apple/FLiTo
- Runtime Swift FLiToRuntime: https://github.com/signalnotnoise/flito-mlx-swift
- Release del runtime: https://github.com/signalnotnoise/flito-mlx-swift/releases/tag/v0.1.0
- DINOv2: https://github.com/facebookresearch/dinov2
- Microsoft TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
