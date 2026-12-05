# not-lain/idol

## Resumen

Idol es un modelo de reconstruccion 3D a partir de una unica imagen (image-to-3D) que genera representaciones mediante gaussian splatting. Lo desarrolla Sperid Labs y se distribuye a traves del SDK `idol-sdk`, integrado con el ecosistema de Hugging Face mediante `PyTorchModelHubMixin`. El modelo resuelve el problema de obtener una nube de Gaussianos 3D texturizada a partir de una sola fotografia, sin necesidad de multiples vistas ni de un proceso de fotogrametria.

Con 879.302.009 parametros (unos 879 millones) y un repositorio de 2,3 GB en formato safetensors, Idol se situa en la categoria de modelos generativos 3D de tamano medio, ligeramente por encima de los 800 millones de parametros. Su pipeline declarado es `image-to-3d` y la salida se exporta como fichero PLY con los Gaussianos generados.

Es relevante ahora porque el gaussian splatting se ha consolidado como una alternativa practica a las mallas o a los campos de radiancia neuronal (NeRF) para representar escenas 3D de forma compacta y renderizable en tiempo real. Idol ofrece una via de un solo paso imagen-a-Gaussianos con licencia Apache 2.0, lo que facilita su integracion en pipelines de contenido 3D, comercio electronico o herramientas de creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconstruccion 3D con salida en gaussian splatting; no se detalla la topologia interna) |
| Parametros totales | 879.302.009 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: entrada de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,3 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se sabe que la salida es una representacion de Gaussianos 3D (gaussian splatting) y que el modelo se consume a traves de `IdolPipeline`, con un modo de inferencia denominado `real` en el ejemplo de la model card. El repositorio se distribuye con `PyTorchModelHubMixin`, lo que implica pesos en PyTorch y carga directa desde el Hub.

No se dispone de datos sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables en un modelo generativo 3D de este tipo). Tampoco se documentan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal, que no corresponden a este dominio. El paper de referencia esta en el sitio de Sperid Labs, pero su contenido no se ha proporcionado.

## Capacidades

- Generacion de representaciones 3D en forma de Gaussianos a partir de una unica imagen de entrada.
- Exportacion de la salida a formato PLY mediante `output.gaussian.save_ply(...)`, compatible con visores y herramientas de gaussian splatting.
- Modo de inferencia `real` declarado en la model card (no se documentan otros modos).
- Integracion nativa con Hugging Face Hub mediante `from_pretrained`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues (la entrada es una imagen).
- No se documentan modos especiales como thinking, vision adicional o audio.

## Casos de uso

- Digitalizacion de producto para comercio electronico: a partir de una foto de catalogo se genera un PLY de Gaussianos que puede incrustarse en un visor web 3D, evitando sesiones de fotogrametria con multiples vistas.
- Creacion de assets para videojuegos y realidad aumentada: el modelo produce representaciones 3D ligeras que se importan en motores como Unity o Unreal mediante plugins de gaussian splatting.
- Reconstruccion de patrimonio y objetos fisicos: con una sola imagen de archivo se obtiene una aproximacion 3D util para catalogacion o divulgacion, sin requerir el objeto original.
- Prototipado rapido en herramientas de diseno 3D: el pipeline permite convertir bocetos o renders en Gaussianos para iterar sobre la forma antes de modelar una malla definitiva.
- Generacion de contenido para visores web y experiencias inmersivas: el PLY resultante se sirve en visores de splatting ligeros, adecuados para demos interactivas en navegador.
- Investigacion en vision 3D: sirve como linea base reproducible (licencia Apache 2.0, pesos abiertos) para comparar metodos de image-to-3D y de gaussian splatting en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 879 millones de parametros en precision fp32 ocupa en torno a 3,5 GB solo en pesos; en fp16, unos 1,8 GB, a lo que hay que sumar el coste de activaciones y del proceso de generacion de Gaussianos.
- GPU recomendadas: no disponible. Por tamano, es plausible su ejecucion en GPU consumer con suficiente VRAM, pero el fabricante no lo confirma.
- Cabe en GPU consumer: no confirmado; el tamano de pesos lo hace viable en teoria, pero la VRAM total depende de la implementacion del pipeline.
- Opciones de despliegue: SDK oficial `idol-sdk` (instalacion via `pip install git+https://github.com/speridlabs/idol-sdk`) y carga con `IdolPipeline.from_pretrained`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Idol (not-lain/idol) | 879 M | Gaussianos 3D (PLY) | no aplica | Apache 2.0 | Hugging Face + SDK |
| Alternativas image-to-3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, por lo que no se pueden establecer comparaciones cuantitativas fiables.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo de reconstruccion 3D, los sesgos relevantes serian de dominio (tipos de objetos o iluminaciones sobrerrepresentados en el entrenamiento), pero no hay datos al respecto.
- Riesgo de alucinacion geometrica: al inferir 3D desde una sola vista, las partes no visibles del objeto se generan por inferencia y pueden no corresponder a la realidad.
- Limitaciones de contexto e idioma: no aplican en el sentido de LLM, pero la calidad depende de la imagen de entrada (resolucion, oclusiones, iluminacion); no se documentan umbrales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y sin garantias; conviene revisar los terminos del SDK y del paper por si imponen condiciones adicionales.
- Caveat para produccion: el modelo tiene 141 descargas y 1 like en el momento de la ficha, lo que indica adopcion muy temprana y poca validacion externa; la documentacion publica es minima.
- No se especifican requisitos de VRAM, latencia ni precision de reconstruccion, lo que dificulta dimensionar un despliegue en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/not-lain/idol
- Repositorio del SDK: https://github.com/speridlabs/idol-sdk
- Paper: https://speridlabs.com/research/idol
- Documentacion de PyTorchModelHubMixin: https://huggingface.co/docs/huggingface_hub/package_reference/mixins#huggingface_hub.PyTorchModelHubMixin
