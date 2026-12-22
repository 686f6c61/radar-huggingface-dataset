# NTRanch/FLiTo

## Resumen
FLiTo es un modelo de generacion 3D a partir de una sola imagen (image-to-3D) desarrollado por Apple Machine Learning Research, presentado en ICLR 2027. Genera en un unico paso los tokens latentes del tokenizador de LiTo, que se decodifican en gaussianas 3D con apariencia dependiente de la vista y en mallas. Su propuesta principal es la destilacion de un modelo teacher de flow-matching (LiTo) manteniendo la calidad de la tokenizacion de campos de luz de superficie mediante perdidas disenadas especificamente para la destilacion.

El modelo es relevante por su velocidad: 0,2 s en una B200 y 3,2 s en un MacBook con M5 Max desde imagen de entrada (518 x 518) hasta gaussianas 3D, lo que lo situa en el regimen de generacion 3D casi en tiempo real. La libreria de ejecucion es `ml-flito` (entorno MLX de Apple), y el repositorio es un espejo verificado byte a byte del repositorio original `apple/FLiTo`.

No es un modelo de lenguaje: no tiene parametros de texto, contexto ni capacidades linguisticas. Las filas de la tabla de especificaciones que no aplican se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador de tokens latentes de LiTo (destilado de un teacher flow-matching) con tokenizador de Surface Light Field Tokenization y decodificador a gaussianas 3D / mallas |
| Parametros totales | No disponible (los checkpoints pesan entre 0,33 GB y 8,6 GB segun el fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo image-to-3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de vision/3D) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License) |
| Formato de pesos | Checkpoints `.ckpt` (9 ficheros; repo de 33,5 GB) |

Checkpoints incluidos:

| Fichero | Descripcion | Tamano | Runtime B200 | Runtime H100 | Runtime M5 Max |
|---|---|---|---|---|---|
| `flito_1step.ckpt` | Generador FLiTo 1 paso ("ours" en el paper) | 4,1 GB | 0,2 s | 0,2 s | 3,2 s |
| `flito_4step_dmdinit.ckpt` | Generador 4 pasos, init DMD | 3,6 GB | 0,3 s | 0,4 s | 8,5 s |
| `flito_4step_mfinit.ckpt` | Generador 4 pasos, init MF | 4,1 GB | 0,4 s | 0,5 s | 9 s |
| `flito_teacher_fm.ckpt` | Teacher LiTo flow-matching (25 pasos Heun, CFG 3,0) | 3,6 GB | 5,1 s | 6,5 s | 188 s |
| `lito_new_ft_voxel.ckpt` | Tokenizador LiTo con decodificador voxel afinado en ocupacion de malla | 1,1 GB | no disponible | no disponible | no disponible |
| `lito_ovoxel_head.ckpt` | Cabeza O-Voxel de LiTo (en desarrollo) | 0,33 GB | no disponible | no disponible | no disponible |
| `flito_teacher_meanflow.ckpt` | Teacher MeanFlow LiTo | 7,0 GB | no disponible | no disponible | no disponible |
| `flito_4step_dmdinit_stage1.ckpt` | Etapa 1 de la receta DMD-init | 8,6 GB | no disponible | no disponible | no disponible |
| `lito_new.ckpt` | Tokenizador LiTo de `ml-lito` (sin perdida LPIPS) | 1,1 GB | no disponible | no disponible | no disponible |

## Arquitectura y entrenamiento
FLiTo destila un teacher de flow-matching basado en LiTo (Surface Light Field Tokenization, ICLR 2026) en un generador de uno o cuatro pasos. El generador produce los tokens latentes del tokenizador de LiTo; el tokenizador los decodifica en gaussianas 3D con apariencia dependiente de la vista y tambien en mallas. La innovacion clave son perdidas disenadas para retener la calidad de LiTo durante la destilacion, evitando la degradacion tipica de los metodos de destilacion de un paso.

El pipeline de entrenamiento incluye un teacher flow-matching (`flito_teacher_fm.ckpt`, 25 pasos Heun con CFG 3,0) y un teacher MeanFlow (`flito_teacher_meanflow.ckpt`), del que parten las recetas de entrenamiento de 1 paso y de inicializacion MF. La receta DMD-init tiene dos etapas (`flito_4step_dmdinit_stage1.ckpt` como punto de partida de la etapa 2). Los datos de entrenamiento proceden de los datasets `allenai/objaverse` y `allenai/objaverse-xl`. El encoder de imagen de los generadores es DINOv2 de Meta, descargado en tiempo de ejecucion via torch.hub y no incluido en los checkpoints. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades
- Generacion image-to-3D en un solo paso a partir de una imagen de 518 x 518.
- Salida de gaussianas 3D con apariencia dependiente de la vista.
- Salida de mallas (SDF y PBR; la malla PBR esta en desarrollo mediante `lito_ovoxel_head.ckpt`).
- Generacion rapida: 0,2 s en B200/H100 y 3,2 s en MacBook con M5 Max para el modelo de 1 paso.
- Ejecucion en macOS via MLX y en Linux con GPU NVIDIA.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Prototipado rapido de assets 3D: a partir de una foto o render se obtienen gaussianas 3D en menos de un segundo en GPU, adecuado para iterar sobre diseno de producto o personajes antes de modelado manual.
- Generacion de activos para videojuegos y simulacion: el modelo produce mallas directamente utilizables como base para LODs o colisiones, reduciendo el tiempo de creacion de props en pipelines de contenido.
- Realidad aumentada en dispositivo: con 3,2 s en un MacBook M5 Max y soporte MLX, es viable generar objetos 3D en equipos Apple sin depender de la nube.
- Catalogos de comercio electronico: convertir fotos de producto en modelos 3D con apariencia dependiente de la vista para visores interactivos, aprovechando la entrada de una sola imagen.
- Captura y reconstruccion de objetos: generar una representacion 3D inicial desde una unica foto cuando no hay multi-view disponible, como paso previo a refinamiento con fotogrametria.
- Investigacion en generacion 3D: los checkpoints de teacher y las recetas de destilacion permiten reproducir y extender el metodo (DMD-init, MeanFlow) sobre Objaverse.
- Demostracion interactiva: el repositorio incluye un demo FastAPI (`fastapi_flito_demo.py`) para servir el modelo con seleccion de checkpoint por URL o ruta local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos proporcionados son los tiempos de ejecucion por checkpoint (ver tabla de especificaciones), medidos desde la imagen de entrada hasta las gaussianas 3D, promediados sobre 50 objetos de Objaverse, excluyendo la eliminacion de fondo y el guardado del resultado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints del generador pesan entre 3,6 GB y 4,1 GB, por lo que se requiere al menos esa cantidad de memoria mas el overhead del encoder DINOv2 y del decodificador.
- GPU recomendadas: NVIDIA B200 y H100 (0,2 s con el modelo de 1 paso); Apple Silicon M5 Max (3,2 s).
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: libreria `ml-flito` con entorno `pixi`; demo FastAPI (`demos/flito/fastapi_flito_demo.py`) con `--checkpoint_url`; ejecucion en macOS (MLX) y Linux con GPU NVIDIA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,2 s (B200/H100) y 3,2 s (M5 Max) para el generador de 1 paso; 0,3-0,5 s en B200/H100 y 8,5-9 s en M5 Max para los de 4 pasos; 5,1-6,5 s en GPU y 188 s en M5 Max para el teacher flow-matching. No se indica throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Runtime (H100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLiTo 1-step | Image-to-3D (gaussianas + malla) | 1 | 0,2 s | apple-amlr | Hugging Face (`apple/FLiTo`, espejo `NTRanch/FLiTo`) |
| FLiTo 4-step (DMD/MF init) | Image-to-3D | 4 | 0,4-0,5 s | apple-amlr | Hugging Face |
| LiTo flow-matching (teacher) | Image-to-3D | 25 (Heun, CFG 3,0) | 6,5 s | apple-amlr | Hugging Face |
| LiTo (`ml-lito`) | Tokenizador 3D | no aplica | no disponible | apple-amlr | GitHub `apple/ml-lito` |

No se dispone de datos de otros modelos comparables (parametros, contexto o benchmarks) en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo especializado en image-to-3D: no sirve para tareas de texto, razonamiento o codigo.
- La malla PBR esta marcada como trabajo en progreso (`lito_ovoxel_head.ckpt`).
- Los tiempos reportados excluyen la eliminacion de fondo y el guardado del resultado; el pipeline real es mas lento.
- El demo descarga en tiempo de ejecucion DINOv2 (Apache-2.0) y, por defecto, BRIA RMBG-2.0 como eliminador de fondo, cuya licencia es solo para uso no comercial; esto condiciona el uso comercial del demo.
- La licencia apple-amlr es la de Apple y el espejo no relicencia el contenido; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- Los checkpoints no incluyen el encoder de imagen ni la perdida LPIPS del tokenizador, que deben obtenerse por separado.
- No se han publicado benchmarks de calidad en la informacion disponible, por lo que no se puede verificar el rendimiento frente a alternativas.
- El repositorio es un espejo de terceros (`NTRanch/FLiTo`) con 21 descargas y 0 likes; para produccion conviene referenciar el repositorio original `apple/FLiTo`.

## Enlaces
- Repositorio Hugging Face (espejo): https://huggingface.co/NTRanch/FLiTo
- Repositorio original: https://huggingface.co/apple/FLiTo
- Paper: https://arxiv.org/abs/2612.29504
- Pagina del proyecto: https://apple-aiml-research.github.io/ml-flito/
- Codigo: https://github.com/apple-aiml-research/ml-flito
- Codigo de LiTo: https://github.com/apple/ml-lito
- Agradecimientos y licencias de dependencias: https://github.com/apple-aiml-research/ml-flito/blob/main/ACKNOWLEDGEMENTS
- Dataset Objaverse: https://huggingface.co/datasets/allenai/objaverse
- Dataset Objaverse-XL: https://huggingface.co/datasets/allenai/objaverse-xl
