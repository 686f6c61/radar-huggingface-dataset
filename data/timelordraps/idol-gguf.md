# TimeLordRaps/Idol-GGUF

## Resumen

Idol-GGUF es una compilación cuantizada en formato GGUF del modelo Idol, desarrollado por el laboratorio SperiD Labs. Idol resuelve una tarea de reconstrucción tridimensional: a partir de una única imagen de entrada, genera una nube de puntos gaussianos en 3D (Gaussian splatting) que representa el objeto fotografiado. Este repositorio, mantenido por TimeLordRaps, empaqueta los cuatro componentes principales del modelo original en un único fichero de 967 MB con cuantización mixta de 8 bits.

El modelo base cuenta con 879.302.053 parámetros y sigue un pipeline de image-to-3D. La compilación GGUF incluye el denoiser, el decodificador de octree, el decodificador gaussiano y el eliminador de fondo, pero excluye los dos codificadores de imagen (DINOv3 y el autoencoder de FLUX.2), que deben descargarse por separado y requieren aceptar sus términos de acceso. El runtime asociado es idol.cpp, una implementación en C++ con servidor local, interfaz de navegador y extractor de mallas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de reconstrucción 3D en hardware de consumo, con un consumo de memoria gráfica que en modo escalonado se mantiene por debajo de los 2 GB, y con una fidelidad geométrica respecto al modelo original cuya distancia mediana de malla es del 0,089% de la diagonal del bounding-box.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de reconstruccion 3D con denoiser, decodificador de octree y decodificador gaussiano (Gaussian splatting); codificadores de imagen DINOv3 y autoencoder FLUX.2 externos |
| Parametros totales | 879.302.053 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D, no textual) |
| Tipos de cuantizacion | Q8_0 mixta (422 tensores Q8_0, 125 float16, 1.076 float32, 67 int64) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero Idol-Q8_0.gguf, 967.253.440 bytes) |

## Arquitectura y entrenamiento

Idol no es un transformer de lenguaje, sino un pipeline de reconstruccion 3D por etapas. El fichero GGUF contiene cuatro componentes: un denoiser que opera sobre representaciones latentes, un decodificador de octree que estructura la geometria en una jerarquia espacial, un decodificador gaussiano que genera la nube de puntos 3D y un eliminador de fondo que aísla el objeto de la imagen de entrada. La entrada visual se procesa mediante dos codificadores externos de precisión original: DINOv3 (facebook/dinov3-vith16plus-pretrain-lvd1689m) y el autoencoder de FLUX.2-dev. Ambos estan sujetos a sus propias licencias y requieren aceptar terminos de acceso en Hugging Face.

La cuantizacion es mixta: las matrices elegibles del denoiser usan codigos calibrados por covarianza, mientras que el resto de matrices elegibles emplean redondeo Q8_0 estandar. El resto de tensores se mantienen en float16, float32 o int64 segun su funcion. El modelo se distribuye a traves del runtime idol.cpp (Apache-2.0), que mide la memoria gráfica libre y decide entre ejecucion escalonada o residente. En modo escalonado, el paso de Idol alcanzo un pico de 1.955 MiB de memoria gráfica asignada por PyTorch (2.754 MiB para el proceso completo con un limite de asignador de 2,5 GiB); en modo residente, la asignacion se situa entre 4,4 y 4,9 GB. Existe ademas un modo "lean" que mantiene los modelos en disco en lugar de en memoria host, permitiendo completar dos generaciones en un contenedor limitado a 4 GB de RAM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que el modelo no es de lenguaje y la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Reconstruccion 3D a partir de una unica imagen: genera una nube de puntos gaussianos que representa el objeto fotografiado.
- Extraccion de malla sin texturas: el runtime idol.cpp incluye un extractor de mallas que convierte la nube de puntos en un OBJ sin textura.
- Eliminacion de fondo: el componente background remover aísla el objeto de interes antes de la reconstruccion.
- Integracion con ComfyUI: mediante el puente Idol.cpp Bridge for ComfyUI (requiere ComfyUI 0.42.0 o superior), con nodos para reconstruccion, previsualizacion y guardado de splats.
- Servidor HTTP local: idol.cpp expone una interfaz HTTP en el puerto 8127 por defecto, con interfaz de navegador para subir imagenes e inspeccionar resultados.
- Generacion de imagenes de entrada opcional: se puede configurar un generador separado (Iris-3B con Qwen3-VL-4B para codificacion de texto) para producir la imagen que alimenta a Idol.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje.
- No procesa texto: la entrada es exclusivamente visual.

## Casos de uso

- Digitalizacion de objetos para catalogos de e-commerce: a partir de una foto de producto, generar una nube de puntos 3D que permita vistas interactivas o renderizado en web, aprovechando que el modelo cabe en GPU de consumo y no requiere escaneo fisico.
- Prototipado rapido en diseno industrial: convertir bocetos o fotos de maquetas en mallas 3D para iterar sobre formas antes de pasar a modelado CAD, usando la extraccion de malla integrada en idol.cpp.
- Creacion de assets para videojuegos y realidad aumentada: generar splats gaussianos de objetos cotidianos a partir de una sola imagen y exportarlos como OBJ para su uso en motores como Unity o Unreal, con la ventaja de que el pipeline completo se ejecuta en local.
- Investigacion en vision por computador: servir como baseline reproducible para experimentos de image-to-3D, dado que el fichero GGUF es un unico artefacto verificable con SHA-256 y el runtime es de codigo abierto.
- Automatizacion de pipelines en ComfyUI: integrar la reconstruccion 3D en flujos de trabajo existentes de generacion de imagen, encadenando un generador de imagenes (Iris-3B) con Idol para producir objetos 3D sinteticos de forma automatizada.
- Educacion y demostraciones tecnicas: ejecutar reconstruccion 3D en un portatil con GPU de consumo gracias al modo escalonado (pico de 1.955 MiB) o al modo lean para entornos con poca RAM.
- Archivo y patrimonio: digitalizar objetos fisicos con una sola fotografia para documentacion o divulgacion, aceptando la limitacion de que la malla extraida no tiene textura.

## Benchmarks y rendimiento

La model card proporciona una comparacion de fidelidad geometrica frente al Idol original, basada en una cohorte fija de 32 objetos domesticos con tres semillas emparejadas (96 comparaciones), usando codificadores de precision original, 50 pasos y 262.144 gaussianas.

| Medicion | Media | Mediana | Peor observado |
|---|---:|---:|---:|
| Distancia media de malla / diagonal del bounding-box original | 0,124% | 0,089% | 1,715% |
| F1 de malla dentro del 0,1% de la diagonal | 68,49% | 71,51% | 5,24% |
| F1 de malla dentro del 0,5% de la diagonal | 96,74% | 98,92% | 24,78% |
| Error de color de primer plano en vista aproximada | 2,22% | 1,68% | 28,59% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada en modo escalonado: pico de 1.955 MiB de memoria gráfica asignada por PyTorch para el paso de Idol; 2.754 MiB para el proceso completo con un limite de asignador de 2,5 GiB.
- VRAM estimada en modo residente: entre 4,4 y 4,9 GB de memoria gráfica asignada.
- RAM: el modo lean permite completar generaciones en un contenedor limitado a 4 GB de memoria, manteniendo los modelos en disco.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por los requisitos de VRAM, cabe en GPU de consumo con al menos 3 GB libres en modo escalonado y 5 GB en modo residente.
- Cabe en GPU de consumo: si, segun los picos de memoria reportados.
- Opciones de despliegue: idol.cpp (servidor local en puerto 8127, interfaz de navegador, CLI mediante tools/idol_generate.py) y ComfyUI mediante el puente Idol.cpp Bridge for ComfyUI. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Idol-GGUF (este) | 879 M | no aplica | Image-to-3D, Gaussian splatting, 8-bit | Apache-2.0 | GGUF |
| Idol (original, speridlabs/idol) | no disponible | no aplica | Image-to-3D, Gaussian splatting, precision original | no disponible | safetensors |
| Comfy-Org Idol workflow | no disponible | no aplica | Image-to-3D, Gaussian splatting, via safetensors | no disponible | safetensors |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye otros modelos de image-to-3D comparables. El Idol original sirve como referencia de fidelidad (distancias de malla del orden del 0,089% de la diagonal) y el workflow de Comfy-Org emplea safetensors en lugar de GGUF.

## Limitaciones y advertencias

- El fichero GGUF no incluye los codificadores de imagen (DINOv3 y autoencoder de FLUX.2); deben descargarse por separado y requieren aceptar terminos de acceso, con licencias independientes de la Apache-2.0 del repositorio.
- La integracion con ComfyUI a traves del puente no ha sido verificada con una ejecucion de inferencia completa usando este GGUF publicado; solo se ha probado el nodo Save Splat con un servidor de prueba.
- El modelo acepta imagenes, no texto; no dispone de capacidades de razonamiento, codigo, matematicas ni tool calling.
- La malla extraida no tiene textura; el error de color de primer plano en vista aproximada tiene una media del 2,22% y un peor caso del 28,59%, lo que indica degradacion en algunos objetos.
- La fidelidad geometrica tiene una cola de error: el peor caso de distancia de malla alcanza el 1,715% de la diagonal y el F1 dentro del 0,5% cae al 24,78% en el peor objeto.
- No se ha establecido si Idol fue entrenado con imagenes generadas por Iris; la pagina del proyecto muestra imagenes de Iris como entradas, pero no confirma la composicion del dataset.
- Los nombres de fichero que muestra la interfaz son etiquetas y no verifican de forma independiente los pesos cargados.
- No hay informacion sobre sesgos, ya que el modelo no procesa lenguaje ni datos textuales.
- El riesgo de alucinacion geometrica existe en forma de reconstrucciones plausibles pero incorrectas en objetos con oclusiones severas o iluminacion atipica, aunque no se cuantifica en la informacion disponible.
- La licencia Apache-2.0 del repositorio no cubre los pesos de los codificadores externos, que tienen sus propias condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TimeLordRaps/Idol-GGUF
- Modelo base: https://huggingface.co/speridlabs/idol
- Runtime idol.cpp: https://github.com/TimeLordRaps/idol.cpp
- Puente para ComfyUI: https://github.com/TimeLordRaps/ComfyUI-IdolCPP
- Workflow de inicio para ComfyUI: https://github.com/TimeLordRaps/ComfyUI-IdolCPP/blob/main/workflows/idol-splat.json
- Workflow de Comfy-Org: https://huggingface.co/Comfy-Org/Idol#workflows
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Autoencoder FLUX.2-dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Generador Iris-3B: https://huggingface.co/speridlabs/iris-3b
- Codificador de texto Qwen3-VL-4B: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Pagina del proyecto Idol: https://speridlabs.com/research/idol
- Especificacion GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
