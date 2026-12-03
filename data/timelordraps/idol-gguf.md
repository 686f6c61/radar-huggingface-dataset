# TimeLordRaps/Idol-GGUF

## Resumen

Idol-GGUF es una compilación cuantizada en formato GGUF del modelo Idol, desarrollado originalmente por SperiD Labs. Idol resuelve la tarea de reconstrucción 3D a partir de una única imagen de entrada: dado un archivo de imagen, genera una nube de puntos gaussianos tridimensional (Gaussian splatting) que representa la geometría y apariencia del objeto. Este repositorio, mantenido por TimeLordRaps, empaqueta los cuatro componentes del modelo original (denoiser, decodificador de octree, decodificador gaussiano y eliminador de fondo) en un único archivo de 967 MB con cuantización mixta de 8 bits.

La relevancia de esta versión radica en su eficiencia: reduce el modelo a menos de 1 GB manteniendo una fidelidad geométrica muy alta respecto al original (diferencia mediana de malla del 0,089% de la diagonal del bounding box en una cohorte de 32 objetos). Además, se acompaña de un runtime propio, idol.cpp, que permite ejecución local con servidor HTTP, interfaz web y extracción de malla, así como integración con ComfyUI mediante un puente dedicado.

El modelo base cuenta con 879.302.053 parámetros y está publicado bajo licencia Apache 2.0. Es importante señalar que los dos codificadores de imagen necesarios (DINOv3 y el autoencoder de FLUX.2-dev) no están incluidos en este repositorio y deben descargarse por separado, aceptando sus respectivas condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-componente: denoiser, decodificador de octree, decodificador gaussiano y eliminador de fondo; reconstruccion via Gaussian splatting |
| Parametros totales | 879.302.053 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo image-to-3D, no textual) |
| Tipos de cuantizacion | Q8_0 mixta (422 tensores Q8_0, 125 float16, 1.076 float32, 67 int64) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 (pesos del GGUF); los codificadores DINOv3 y FLUX.2-dev tienen licencias separadas y acceso restringido |
| Formato de pesos | GGUF (archivo unico `Idol-Q8_0.gguf`, 967.253.440 bytes) |

## Arquitectura y entrenamiento

Idol es un pipeline de reconstruccion 3D por Gaussian splatting compuesto por cuatro modulos especializados que trabajan en cadena: un denoiser que opera sobre las representaciones de imagen, un decodificador de octree que estructura la geometria, un decodificador gaussiano que genera la nube de puntos y un eliminador de fondo que aísla el objeto de interes. La imagen de entrada se codifica mediante DINOv3 (ViT-H/16+) y el autoencoder de FLUX.2-dev, ambos de precision original y distribuidos por separado con acceso restringido.

La cuantizacion de este repositorio es mixta: las matrices elegibles del denoiser emplean codigos calibrados por covarianza, mientras que el resto de matrices elegibles usan redondeo Q8_0 estandar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que no esta establecido si Idol fue entrenado con imagenes generadas por Iris, aunque la pagina del proyecto muestra imagenes de Iris como entradas.

## Capacidades

- Reconstruccion 3D a partir de una unica imagen (image-to-3D): genera una nube de puntos gaussianos tridimensional.
- Extraccion de malla sin textura (OBJ) a partir de la reconstruccion.
- Eliminacion de fondo integrada para aislar el objeto de interes.
- Generacion de Gaussian splats visualizables (formato compatible con visores de splatting).
- Ejecucion local mediante servidor HTTP (puerto 8127 por defecto), interfaz web e interfaz de linea de comandos.
- Integracion con ComfyUI mediante el puente Idol.cpp Bridge (requiere ComfyUI 0.42.0 o superior).
- No procesa texto: acepta exclusivamente imagenes. Un generador de imagenes externo (por ejemplo, Iris-3B con Qwen3-VL-4B) puede suministrar la entrada.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Digitalizacion de productos para comercio electronico: a partir de una foto de catalogo, generar una malla 3D y una nube de puntos para visores web interactivos, aprovechando la ventana de inferencia reducida (menos de 2 GB de VRAM en modo por etapas).
- Prototipado rapido en diseno industrial: convertir bocetos o fotos de objetos fisicos en mallas OBJ para su importacion en herramientas CAD, con una fidelidad geometrica mediana por debajo del 0,1% de la diagonal del objeto.
- Creacion de assets para videojuegos y realidad aumentada: generar splats gaussianos a partir de fotografias de objetos cotidianos para poblar escenas 3D, integrándose en pipelines de ComfyUI mediante el puente dedicado.
- Escaneo 3D domestico de bajo coste: ejecutar el modelo en una GPU de consumo (por ejemplo, RTX 4090) con el runtime idol.cpp en modo lean, que mantiene los modelos en disco y permite funcionar en contenedores con 4 GB de memoria.
- Investigacion en vision 3D: servir como referencia cuantizada para reproducir experimentos de image-to-3D con un archivo unico de menos de 1 GB, comparando resultados frente al modelo original en precision completa.
- Automatizacion de catalogos de inventario: procesar lotes de imagenes de objetos mediante la CLI (`tools/idol_generate.py`) y el servidor HTTP para generar reconstrucciones 3D de forma desatendida.
- Integracion en flujos de trabajo creativos: conectar el nodo Idol.cpp Reconstruct dentro de ComfyUI para encadenar generacion de imagen (Iris-3B) y reconstruccion 3D en un mismo grafo.

## Benchmarks y rendimiento

La model card proporciona una comparacion de fidelidad frente al Idol original en una cohorte fija de 32 objetos domesticos con tres semillas emparejadas (96 comparaciones), usando codificadores en precision original, 50 pasos y 262.144 gaussianos:

| Medicion | Media | Mediana | Peor observado |
|---|---:|---:|---:|
| Distancia media de malla / diagonal del bounding box original | 0,124% | 0,089% | 1,715% |
| F1 de malla dentro del 0,1% de la diagonal | 68,49% | 71,51% | 5,24% |
| F1 de malla dentro del 0,5% de la diagonal | 96,74% | 98,92% | 24,78% |
| Error de color de primer plano en vista aproximada | 2,22% | 1,68% | 28,59% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: en modo por etapas, el paso de Idol alcanzo un pico de 1.955 MiB de memoria grafica asignada por PyTorch (2.754 MiB para el proceso completo con un limite de asignador de 2,5 GiB). Mantenido residente, asigna entre 4,4 y 4,9 GB.
- idol.cpp mide la memoria grafica libre y elige automaticamente entre el modo por etapas y el modo residente.
- Modo lean: mantiene los modelos en espera en disco en lugar de memoria host; en un contenedor limitado a 4 GB de memoria completo dos generaciones donde el modo por etapas fue terminado por el sistema.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; los requisitos de VRAM (menos de 2 GB en modo por etapas) sugieren compatibilidad con GPUs de consumo actuales, pero no se confirma ningun modelo especifico.
- Despliegue: runtime idol.cpp (Apache 2.0) con servidor HTTP, interfaz web y CLI; integracion con ComfyUI mediante Idol.cpp Bridge. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Idol-GGUF (este) | 879.302.053 | Image-to-3D (Gaussian splatting) | Apache 2.0 | GGUF Q8_0 mixta | Requiere codificadores externos DINOv3 y FLUX.2-dev |
| Idol (original, speridlabs/idol) | 879.302.053 | Image-to-3D (Gaussian splatting) | no disponible en la informacion | safetensors (presumible, no confirmado) | Precision original; referencia de fidelidad |
| Iris-3B (speridlabs/iris-3b) | no disponible | Generacion de imagenes | Apache 2.0 | GGUF (Q4_K_M) | Generador de imagenes complementario, no sustituto |

No se dispone de informacion sobre otros modelos comparables de image-to-3D en la documentacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye los dos codificadores de imagen necesarios (DINOv3 y el autoencoder de FLUX.2-dev); deben descargarse por separado y su acceso esta restringido, requiriendo aceptar terminos adicionales con licencias distintas de Apache 2.0.
- El modelo acepta exclusivamente imagenes; no procesa texto ni instrucciones en lenguaje natural.
- La integracion con ComfyUI mediante el puente no ha sido verificada con una ejecucion de inferencia completa usando este GGUF publicado; solo se ha probado el nodo Save Splat con un servidor de prueba.
- Riesgo de degradacion en objetos fuera de la distribucion de entrenamiento: el peor caso observado en la cohorte de prueba alcanza un 1,715% de distancia de malla y un 24,78% de F1 dentro del 0,5%, muy por encima de la mediana.
- El error de color de primer plano en el peor caso llega al 28,59%, lo que puede afectar a la apariencia del splat en vistas no observadas.
- No se dispone de informacion sobre sesgos del modelo ni sobre limitaciones por tipo de objeto, iluminacion o fondo.
- La licencia Apache 2.0 cubre unicamente los pesos de este GGUF; el uso de los codificadores externos esta sujeto a sus propias condiciones.
- No esta establecido si Idol fue entrenado con imagenes generadas por Iris, lo que puede afectar a la generalizacion con entradas sinteticas.
- El modo lean, aunque permite ejecucion con poca memoria, implica latencia adicional al cargar modelos desde disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TimeLordRaps/Idol-GGUF
- Modelo base: https://huggingface.co/speridlabs/idol
- Runtime idol.cpp: https://github.com/TimeLordRaps/idol.cpp
- Puente para ComfyUI: https://github.com/TimeLordRaps/ComfyUI-IdolCPP
- Flujo de trabajo de inicio (ComfyUI): https://github.com/TimeLordRaps/ComfyUI-IdolCPP/blob/main/workflows/idol-splat.json
- Codificador DINOv3: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Autoencoder FLUX.2-dev: https://huggingface.co/black-forest-labs/FLUX.2-dev
- Generador Iris-3B: https://huggingface.co/speridlabs/iris-3b
- Codificador de texto Qwen3-VL-4B: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Pagina del proyecto Idol: https://speridlabs.com/research/idol
- Flujo de trabajo oficial de Comfy-Org para Idol: https://huggingface.co/Comfy-Org/Idol#workflows
- Especificacion del formato GGUF: https://github.com/ggml-org/ggml/blob/master/docs/gguf.md
