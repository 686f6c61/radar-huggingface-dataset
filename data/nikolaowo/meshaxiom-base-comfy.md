# Nikolaowo/MeshAxiom-Base-Comfy

## Resumen

MeshAxiom-Base-Comfy es un paquete de pesos convertidos para ComfyUI del modelo MeshAxiom-Base, desarrollado por AlayaLab. La conversion la publica el usuario Nikolaowo bajo el identificador `Nikolaowo/MeshAxiom-Base-Comfy`. El modelo resuelve la tarea de image-to-3D: reconstruye geometria 3D (malla) a partir de una imagen de entrada. Es relevante ahora porque permite usar un modelo de generacion 3D dentro de flujos de trabajo de ComfyUI mediante un nodo personalizado, sin necesidad de ejecutar codigo de inferencia fuera del ecosistema de nodos.

El repositorio no contiene un modelo unico, sino cinco ficheros safetensors: dos checkpoints de difusion (`vertex` y `topology`), sus dos variantes cuantizadas a int8 (`int8_convrot`) y un VAE. Los pesos se derivan de los checkpoints `AlayaLab/MeshAxiom-Base` y cada checkpoint de difusion embebe 415 tensores congelados de un backbone DINOv3.

La arquitectura concreta, el numero de parametros, la longitud de contexto y los idiomas no estan disponibles en la informacion proporcionada. La ficha refleja exclusivamente los datos publicados en el repositorio y en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para generacion 3D con checkpoints separados de vertex y topology; embebe 415 tensores congelados de DINOv3) |
| Parametros totales | No disponible (tamano del repo: 19,8 GB) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 e int8 (`convrot`) |
| Idiomas soportados | No disponible |
| Licencia | `other` (conversion derivada sin licencia publica de los parametros originales; incluye la licencia DINOv3 para los tensores embebidos; el codigo de MeshAxiom es Apache-2.0) |
| Formato de pesos | safetensors |

Tabla de ficheros incluidos en el repositorio:

| Fichero | Tamano | SHA256 |
|---|---:|---|
| `diffusion_models/meshaxiom_vertex_bf16.safetensors` | 7,15 GB | `bf133a715a7f518e9fc907febd3fbed3f3560cecf08fe884a1f43c7928b2b301` |
| `diffusion_models/meshaxiom_topology_bf16.safetensors` | 4,72 GB | `ee23605503549ed6f420907c66f920d320c514fdde956b95b66d5fc2d22059b2` |
| `diffusion_models/meshaxiom_vertex_int8_convrot.safetensors` | 5,11 GB | `36ec211860174aaff3169297d0e3a440ad71ffffbd54668a4965f456934ed7dd` |
| `diffusion_models/meshaxiom_topology_int8_convrot.safetensors` | 2,37 GB | `18d19641d770891cffdb79647ee6edbd26a298fda9fe3bb387927f56f6128611` |
| `vae/meshaxiom_vae.safetensors` | 0,45 GB | `106bd02fda5f62c216788c72c73e4ef56954c10666adf103410cc125c754dbda` |

## Arquitectura y entrenamiento

Los ficheros corresponden a checkpoints de difusion separados para las componentes de vertex (vertices de la malla) y topology (conectividad/topologia), acompanados de un VAE que actua como codificador/decodificador hacia el espacio latente. Cada checkpoint de difusion embebe 415 tensores congelados de un backbone DINOv3, lo que sugiere el uso de caracteristicas visuales preentrenadas para condicionar la generacion. La definicion exacta de la arquitetura, el numero de parametros, la composicion del dataset de entrenamiento, el numero de tokens o pasos de difusion y si hubo etapas de ajuste como RLHF o DPO no estan disponibles en la informacion proporcionada.

Las variantes `int8_convrot` reducen el peso de los checkpoints de difusion (vertex pasa de 7,15 GB a 5,11 GB; topology de 4,72 GB a 2,37 GB) manteniendo el formato safetensors. La conversion es un derivado de los checkpoints `AlayaLab/MeshAxiom-Base` y no anade innovaciones tecnicas propias del publicador de esta version para ComfyUI.

## Capacidades

- Generacion de mallas 3D a partir de una imagen de entrada (pipeline `image-to-3d`).
- Generacion de geometria 3D mediante dos subcomponentes: prediccion de vertices y prediccion de topologia, ejecutables con checkpoints separados.
- Integracion como nodo personalizado en ComfyUI (nodo ComfyUI-MeshAxiom-Base) con flujos de trabajo de ejemplo.
- Variantes bf16 e int8 para ajustar el uso de memoria frente a la precision.
- Codificacion/decodificacion latente mediante un VAE dedicado (`meshaxiom_vae.safetensors`).
- No se documentan capacidades de texto, vision general, audio, tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Prototipado rapido de assets 3D a partir de una foto o render: el nodo de ComfyUI permite convertir una imagen de entrada en una malla inicial que se puede exportar o retocar en software 3D, adecuado para fases de concepto donde se prioriza velocidad de iteracion.
- Integracion en pipelines de arte procedimental dentro de ComfyUI: al ejecutarse como nodo, el modelo se encadena con otros nodos de imagen (edicion, upscaling) para producir variantes de mallas 3D sin salir del grafo.
- Evaluacion de investigacion en image-to-3D: el repositorio separa checkpoint de vertex y de topology, lo que permite analizar el comportamiento de cada componente por separado y comparar con el upstream.
- Conversion de catalogo de imagenes a mallas de referencia: para equipos con imagenes de producto, el modelo puede generar mallas iniciales que se revisan manualmente antes de un modelado final.
- Benchmarking de despliegue cuantizado: la pareja bf16/int8 permite medir el impacto en memoria y calidad de la cuantizacion `convrot` en un entorno real de ComfyUI.
- Generacion de contenido para escenas 3D de baja exigencia: para prototipos de juegos, visualizacion arquitectonica o escenas, las mallas generadas sirven como base bloqueable o como referencia volumetrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. Como referencia orientativa por tamano de los pesos, el conjunto bf16 completo (vertex + topology + VAE) ocupa aproximadamente 12,3 GB en disco; el conjunto int8 completo (vertex + topology + VAE) ocupa aproximadamente 7,9 GB en disco. El pico de memoria en ejecucion depende de la resolucion de entrada y del batch, extremo no documentado.
- GPU recomendadas: no hay recomendaciones publicadas. Por capacidad de memoria, las variantes int8 encajan en GPUs consumer con 12-16 GB de VRAM (por ejemplo, series RTX 4070/4080/4090) siempre que el pico de inferencia no supere el espacio libre; las variantes bf16 requieren previsiblemente GPUs con 16 GB o mas y, con mayor holgura, GPUs de datacenter como A100 o H100.
- Si cabe en consumer GPU: las variantes `int8_convrot` son las candidatas razonables para tarjetas consumer de 12 GB o mas; no se dispone de mediciones publicadas que lo confirmen.
- Opciones de despliegue: ComfyUI mediante el nodo personalizado ComfyUI-MeshAxiom-Base (metodo documentado en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un modelo de difusion 3D.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No hay datos de benchmarks ni comparativas oficiales en la informacion proporcionada. Se comparan a continuacion las versiones disponibles de la misma familia, que es lo unico con informacion verificable en el repositorio.

| Version | Formato/precision | Peso en disco (vertex + topology + VAE) | Licencia | Notas |
|---|---|---:|---|---|
| MeshAxiom-Base-Comfy bf16 | safetensors bf16 | 12,32 GB | other (derivada; tensores DINOv3 bajo licencia DINOv3) | Maxima precision, mayor huella de memoria |
| MeshAxiom-Base-Comfy int8 convrot | safetensors int8 | 7,93 GB | other (derivada; tensores DINOv3 bajo licencia DINOv3) | Menor huella, posible perdida de calidad no cuantificada |
| AlayaLab/MeshAxiom-Base | no disponible | no disponible | terminos upstream sin licencia publica | Repositorio original de pesos |

Otros modelos comparables de image-to-3D: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia: los pesos son conversiones derivadas cuyos autores originales no han emitido una licencia publica para sus parametros. El uso previsto es evaluacion personal y de investigacion segun los terminos upstream; nada en este repositorio concede derechos adicionales. El uso comercial no esta garantizado y debe consultarse con el titular upstream.
- Tensores DINOv3: los checkpoints de vertex y topology embeben 415 tensores congelados de DINOv3; su redistribucion queda sujeta a la DINOv3 License, incluida la obligacion de proporcionar una copia del acuerdo al distribuir materiales o derivados (la copia esta en `external/dinov3/LICENSE.md`).
- Modelo de difusion 3D sin benchmarks publicados: no hay evidencia documentada de la fidelidad geometrica ni de la calidad topologica de las mallas generadas.
- No se documenta el numero de parametros, el contexto, los idiomas ni limites tecnicos del modelo; cualquier afirmacion al respecto seria una suposicion.
- Uso en produccion: la dependencia de un nodo personalizado de ComfyUI y el estado de la licencia hacen que este paquete no sea un candidato directo para despliegues productivos sin verificacion legal y tecnica previa.
- La cuantizacion `int8_convrot` reduce el tamano de los pesos, pero no se documenta la perdida de calidad asociada.
- El modelo no incorpora capacidades de texto, razonamiento ni tool calling; no debe plantearse como sustituto de un LLM en flujos de trabajo conversacionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nikolaowo/MeshAxiom-Base-Comfy
- Pesos upstream: https://huggingface.co/AlayaLab/MeshAxiom-Base
- Terminos upstream de pesos: https://huggingface.co/AlayaLab/MeshAxiom-Base/blob/main/LICENSE.md
- Paper: https://arxiv.org/abs/2611.36484
- Codigo: https://github.com/AlayaLab/MeshAxiom
- Licencia del codigo (Apache-2.0): https://github.com/AlayaLab/MeshAxiom/blob/main/LICENSE.md
- Licencia DINOv3: https://huggingface.co/AlayaLab/MeshAxiom-Base/blob/main/external/dinov3/LICENSE.md
