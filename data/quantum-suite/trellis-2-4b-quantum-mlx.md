# quantum-suite/TRELLIS.2-4B-Quantum-MLX

## Resumen

TRELLIS.2-4B-Quantum-MLX es una conversión cuantizada a 8 bits del modelo de generación 3D a partir de imagen microsoft/TRELLIS.2-4B, publicada por el usuario quantum-suite para su uso en Apple Silicon mediante MLX. Transforma una imagen de un objeto en una malla 3D con textura, exportable como ficheros OBJ, MTL y PNG con información de color, metalizado y rugosidad, y tambien puede texturizar una malla preexistente a partir de una imagen de referencia.

No se trata de un lanzamiento oficial de Microsoft: es un paquete de pesos cuantizados pensado para descargarse desde la ventana Models de Quantum Mesh Studio, una aplicacion gratuita de Mac. El repositorio ocupa 10,9 GB e incluye los flow models en 8 bits junto con los coders de forma, textura y estructura sin cuantizar, mas el encoder de imagen DINOv3 ViT-L/16.

Es relevante porque permite ejecutar un pipeline de image-to-3D de 4B de parametros en un Mac con GPU Apple Silicon, un escenario historicamente limitado a descargas de pesos en PyTorch y ejecucion en GPU dedicadas. La ventana de contexto, los idiomas o cualquier parametro propio de modelos de lenguaje no son aplicables a este modelo: es un generador multimodal imagen-malla, no un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | modelo generativo difusivo/flow-based para 3D (TRELLIS.2); pipeline image-to-3D con encoder DINOv3 ViT-L/16 |
| Parametros totales | 4B (denominacion del modelo base; desglose detallado no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible |
| Tipos de cuantizacion | 8 bits (pesos cuantizados a 8 bits para Apple Silicon via MLX); coders y encoder DINOv3 en precision original |
| Idiomas soportados | no disponible |
| Licencia | other, nombre `mit-and-dinov3` (MIT para TRELLIS.2/TRELLIS, Copyright Microsoft; DINOv3 License de Meta para el encoder) |
| Formato de pesos | safetensors con runtime MLX; layout `q8/ckpts` y `q8/dinov3` |
| Tamano del repo | 10,9 GB |
| Resoluciones de salida | Preview (512) y Standard (1024) |
| Exportacion | OBJ, MTL y PNG |
| Libreria | MLX |
| Pipeline | image-to-3d |

## Arquitectura y entrenamiento

El modelo base, microsoft/TRELLIS.2-4B, es un modelo de generacion 3D a partir de imagen que emplea flow models (modelos de flujo generativos) para producir representaciones de forma y textura, junto con un encoder de imagen DINOv3 ViT-L/16 que condiciona la generacion en la imagen de entrada. El paquete incluye coders de forma, textura y estructura que se mantienen en la precision original publicada por Microsoft, y cuantiza a 8 bits los flow models.

Esta version no ha sido reentrenada: es una cuantizacion post-entrenamiento. El autor advierte de que los pesos no son un reemplazo directo para PyTorch; para ese flujo hay que usar el modelo original. No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens u objetos, composicion, ni sobre procesos de RLHF/DPO, que por otra parte no son habituales en modelos de generacion 3D de este tipo.

Segun la medicion del autor, la cuantizacion a 8 bits apenas degrada el resultado: sobre tres objetos con dos semillas cada uno y comparando con la precision original, la vista frontal del resultado 8 bits se acerco mas a la imagen de entrada que la original en 4 de 6 pares. La variabilidad entre semillas es mayor que la diferencia entre precisiones, pero se trata de una muestra pequena.

## Capacidades

- Generacion de mallas 3D texturizadas a partir de una sola imagen de un objeto.
- Exportacion completa a OBJ, MTL y PNG, incluyendo color, metalizado y rugosidad.
- Texturizacion de formas existentes sin textura a partir de una imagen del objeto.
- Dos niveles de calidad: Preview (resolucion 512) y Standard (resolucion 1024).
- Condicionamiento por imagen mediante DINOv3 ViT-L/16, sin necesidad de texto.
- Ejecucion local en Apple Silicon con MLX, sin dependencias de CUDA.
- Integracion prevista con la app Quantum Mesh Studio, que descarga los pesos desde su ventana Models.
- No soporta generation de texto, razonamiento, tool calling, codigo ni capacidades conversacionales: no es un LLM.

## Casos de uso

- Prototipado de assets 3D en Mac: un artista introduce una foto de un objeto, escoge Preview (512) para iterar rapido en unos 2 minutos y, cuando la forma le convence, lanza Standard (1024) para obtener la malla final exportable a OBJ/MTL/PNG para Blender, Unreal o Unity.
- Ecommerce y catalogos: a partir de una foto de producto sobre fondo liso se genera una malla texturizada con color, metalizado y rugosidad, util para visores web interactivos o anuncios rotatorios sin contratar modelado manual.
- Videojuegos y mods: generacion de props unicos (cofres, armas, mobiliario) para prototipos jugables; la limitacion de caras ocultas inventadas es aceptable en objetos que el jugador rara vez ve por detras.
- Texturizacion retroactiva: modelos 3D sin UV ni texturas obtenidos de escaneos o retopologias reciben color y materiales a partir de una foto de referencia en 1 a 4 minutos.
- Impresion 3D y visualizacion de producto: la exportacion OBJ permite preparar la malla para slice posterior, aunque el autor advierte que detalles finos como bordados o letras pequenas se suavizan.
- Educacion y divulgacion: generar rapido visualizaciones rotables de objetos para clases, articulos o presentaciones interactivas a partir de fotografias.
- Exploracion de IA 3D en local: desarrolladores con Mac que quieran probar generacion 3D sin depender de APIs en la nube ni de GPU redes, aprovechando que el peso total es de 10,9 GB y la memoria pico se mantiene por debajo de 11 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (FID, Chamfer, PSNR, LPIPS, etc.) en la informacion disponible. El autor solo aporta mediciones de tiempo y memoria en un Apple M3 Ultra:

| Tarea | Tiempo | Memoria GPU pico |
|---|---|---|
| Preview (512) | ~2 min | 4 GB |
| Standard (1024) | 4 a 15 min segun objeto | 7 GB |
| Texturas sobre forma existente | 1 a 4 min | hasta 11 GB (proceso) |

Evaluacion cualitativa declarada: sobre 3 objetos y 2 semillas, la precision 8 bits produjo tonos mas cercanos a la imagen de entrada en 4 de 6 pares frente a la precision original.

## Requisitos de hardware

- VRAM/GPU memory estimada para inferencia: 4 GB en Preview, 7 GB en Standard, hasta 11 GB pico para texturizacion.
- Hardware objetivo: Apple Silicon (M-series), con M3 Ultra como referencia declarada. No hay soporte oficial para CUDA, AMD ni CPU por parte de este paquete, que depende de MLX.
- En Mac de gama consumer: modelos con 16 GB unificados podrian ejecutar Preview y, con margen, Standard; el autor no publica pruebas en M1/M2/M4, por lo que no se confirma.
- Despliegue: pensado para la app Quantum Mesh Studio. Para PyTorch/CUDA o servidores hay que usar microsoft/TRELLIS.2-4B original. No se menciona soporte vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo image-to-3D.
- Throughput: 1 objeto en 2 minutos (512) o de 4 a 15 minutos (1024) en M3 Ultra; es un modelo de generacion, no de chat con solicitudes cortas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Salida | Licencia | Plataforma |
|---|---|---|---|---|---|
| TRELLIS.2-4B-Quantum-MLX | image-to-3D cuantizado | 4B (8 bits) | malla + textura, OBJ/MTL/PNG | MIT + DINOv3 License | Apple Silicon / MLX |
| microsoft/TRELLIS.2-4B | image-to-3D original | 4B | malla + textura | MIT + DINOv3 License | PyTorch, GPU |
| microsoft/TRELLIS-image-large | image-to-3D (generacion previa) | no disponible | malla + textura | MIT | PyTorch, GPU |

El resto de alternativas comparables (modelos como TripoSR, InstantMesh o Hunyuan3D) no aparecen en la informacion proporcionada, por lo que no se incluyen con datos verificables.

## Limitaciones y advertencias

- Las caras ocultas del objeto no visibles en la imagen se inventan; no hay garantia geometrica de consistencia fuera del punto de vista de entrada.
- Los detalles finos, como bordados o tipografia pequena, se suavizan.
- El color cambia ligeramente entre semillas: la semilla afecta mas al resultado que la propia cuantizacion a 8 bits.
- El modelo esta afinado para objetos unicos sobre fondo liso o transparente; escenas complejas, varios objetos o fondos cargados no son su caso de uso declarado.
- Los pesos no son compatibles directamente con PyTorch; el repo no sirve como sustituto del original en entornos CUDA.
- Licencia dual: MIT para TRELLIS.2/TRELLIS, pero el encoder DINOv3 esta bajo DINOv3 License de Meta, que excluye usos militares, nucleares y de armas. Cualquier uso comercial o distribuido debe cumplir ambos textos.
- La evaluacion de calidad 8 bits frente a la original es de muestra muy reducida (3 objetos, 2 semillas) y el propio autor la califica como pequena.
- Modelo nuevo en el repositorio (0 descargas y 0 likes en el momento de la consulta): sin validacion de la comunidad ni soporte oficial de Microsoft.
- Aunque la ficha base declara "no disponible" en idiomas y contexto, no es una carencia tecnica: el modelo no es linguistico y esas filas no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quantum-suite/TRELLIS.2-4B-Quantum-MLX
- Modelo base: https://huggingface.co/microsoft/TRELLIS.2-4B
- Snapshot del base usado por el autor: https://huggingface.co/microsoft/TRELLIS.2-4B/tree/af44b45f2e35a493886929c6d786e563ec68364d
- TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large
- Snapshot de TRELLIS-image-large: https://huggingface.co/microsoft/TRELLIS-image-large/tree/25e0d31ffbebe4b5a97464dd851910efc3002d96
- Encoder DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Snapshot de DINOv3: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m/tree/ea8dc2863c51be0a264bab82070e3e8836b02d51
