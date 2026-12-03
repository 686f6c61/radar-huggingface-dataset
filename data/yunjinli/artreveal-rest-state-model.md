# yunjinli/artreveal-rest-state-model

## Resumen

ArtReveal rest-state model es un modelo de generacion de objetos 3D articulados a partir de una unica fotografia. Lo desarrolla Jim Yun-Jin Li, del Learning Systems and Robotics Lab (LSY) de la Universidad Tecnica de Munich, y se publica bajo licencia MIT. El modelo toma una imagen de un objeto con todas sus partes moviles cerradas, junto con una mascara por cada parte movil, y produce mallas texturizadas por parte mas una articulacion (tipo, eje y rango) para cada una, exportadas como GLB y URDF.

Tecnicamente no es un modelo de lenguaje, sino un conjunto de modelos de flujo (*flow models*) conscientes de las partes, construidos sobre TRELLIS: un flujo de estructura dispersa afinado desde `microsoft/TRELLIS-image-large`, un flujo de latente estructurado con LoRA sobre `omnipart/OmniPart` y una cabeza de articulacion que predice las juntas. El repositorio ocupa 3,5 GB y el pipeline declarado es `image-to-3d`.

Su relevancia es acotada pero clara: automatiza la creacion de activos 3D articulados listos para simulacion robotica (URDF) en dominios concretos como mobiliario de almacenaje y electrodomesticos. Esta es la version *rest-state* del release inicial; el checkpoint completo, que actualiza el activo a partir de fotos del objeto abierto, se anuncio para mas adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de flujo conscientes de partes (estructura dispersa y latente estructurado) con cabeza de articulacion, sobre TRELLIS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-3D, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch): `ss_flow.pt`, `slat_flow.pt`, `articulation_head.pt`; salidas en GLB y URDF |
| Modelo base | microsoft/TRELLIS-image-large (flujo de estructura dispersa) y omnipart/OmniPart (flujo de latente estructurado, con LoRA) |
| Tamano del repositorio | 3,5 GB |
| Entrada | Una foto del objeto con todas las partes cerradas y una mascara por parte movil |
| Salida | Mallas GLB por parte, `articulation.json` con las juntas y arbol URDF con mallas |

## Arquitectura y entrenamiento

El modelo se compone de tres piezas que se ejecutan en cadena. Primero, un flujo de estructura dispersa (`ss_flow.pt`), afinado desde `microsoft/TRELLIS-image-large`, que genera la estructura geometrica dispersa del objeto. Segundo, un flujo de latente estructurado (`slat_flow.pt`), implementado como LoRA sobre `omnipart/OmniPart`, que produce el latente estructurado por partes. Tercero, una cabeza de articulacion (`articulation_head.pt`) que predice, para cada parte movil, el tipo de junta, su eje y su rango. Los VAE y decodificadores no se incluyen en el repositorio: se cargan desde el repositorio de TRELLIS.

El entrenamiento se realizo con renders en estado de reposo de objetos de PartNet-Mobility (muebles de almacenaje, mesas, frigorificos, lavavajillas, hornos, lavadoras y microondas) y de objetos de RevealTrain (muebles y unidades de cocina). La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles. La generacion de mascaras por parte se automatiza con un modelo vision-lenguaje y SAM3, aunque tambien se pueden aportar mascaras propias mediante un fichero `cond.npz`.

## Capacidades

- Generacion de activos 3D articulados completos a partir de una sola fotografia en estado cerrado.
- Prediccion de juntas por parte: tipo (revoluta o prismatica), eje y rango de movimiento.
- Produccion de mallas texturizadas independientes por parte movil, exportadas en GLB.
- Exportacion a URDF con las mallas asociadas, listo para motores de simulacion robotica.
- Segmentacion automatica de partes mediante modelo vision-lenguaje y SAM3, con opcion de aportar mascaras propias.
- Soporte de objetos de mobiliario de almacenaje (armarios, taquillas, cajoneras, escritorios con cajones) y electrodomesticos (hornos, lavavajillas, frigorificos, microondas, lavadoras).
- No soporta cadenas cinematicas (una parte montada sobre otra parte movil) ni objetos fuera de las categorias indicadas.
- No dispone de tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Generacion de activos para simulacion robotica: convertir una foto de un armario o un horno en un URDF con juntas correctas permite poblar entornos de simulacion (Isaac Sim, MuJoCo, PyBullet) sin modelado manual, gracias a la exportacion directa a URDF con mallas.
- Manipulacion robotica de puertas y cajones: el modelo predice el eje y el rango de la junta, datos necesarios para planificar la apertura de un cajon o una puerta en tareas de manipulacion.
- Digitalizacion de catalogos de mobiliario: a partir de fotos de producto cerradas se pueden generar activos articulados para configuradores 3D o visores web, usando los GLB por parte.
- Prototipado en diseno de interiores: generar variantes articuladas de muebles de cocina y almacenaje para previsualizar aperturas y distribucion interna oculta.
- Creacion de contenido para videojuegos y VR: los GLB con partes separadas y juntas permiten animar aperturas de puertas y cajones en motores como Unity o Unreal sin rigging manual.
- Investigacion en generacion 3D: sirve como punto de partida (rest-state) para experimentar con la actualizacion progresiva del activo a partir de fotos del objeto abierto, que llegara en el checkpoint completo.
- Evaluacion de pipelines de segmentacion: al aceptar mascaras propias via `cond.npz`, permite aislar el rendimiento del generador 3D del de la segmentacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio pesa 3,5 GB en pesos, pero los VAE y decodificadores de TRELLIS se cargan aparte y anaden requisitos no cuantificados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por la base TRELLIS y el tamano del pipeline, se espera necesidad de GPU con memoria dedicada, pero no hay cifras publicadas.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: ejecucion local mediante el codigo del repositorio `learnsyslab/artreveal` con el gestor `pixi` (`pixi run artreveal photo.jpg --out out/`); demo en navegador en el Space de Hugging Face. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Articulaciones | Disponibilidad |
|---|---|---|---|---|---|---|
| ArtReveal rest-state | Flujo sobre TRELLIS | Foto cerrada + mascaras | GLB + URDF | MIT | Si (tipo, eje, rango) | Hugging Face, codigo y demo |
| microsoft/TRELLIS-image-large | Generacion 3D | Imagen | Mallas 3D | no disponible en esta ficha | No (objeto rigido) | Hugging Face |
| omnipart/OmniPart | Generacion 3D por partes | Imagen | Mallas por partes | no disponible en esta ficha | No documentado | Hugging Face |

La comparacion cuantitativa de parametros, contexto y rendimiento no esta disponible en la informacion proporcionada. La diferencia funcional principal de ArtReveal frente a sus bases es la prediccion explicita de juntas y la exportacion a URDF.

## Limitaciones y advertencias

- Solo estado de reposo: este checkpoint no actualiza el activo a partir de fotos posteriores del objeto abierto; esa funcionalidad llegara en el checkpoint completo.
- La foto debe mostrar un unico objeto con todas sus partes cerradas; imagenes con partes abiertas o varios objetos pueden degradar el resultado.
- Solo cubre las categorias entrenadas (mobiliario de almacenaje y electrodomesticos concretos); objetos fuera de ellas no estan soportados.
- No soporta cadenas cinematicas (una parte movil montada sobre otra parte movil).
- Los ejes, rangos e interiores ocultos se predicen desde una sola vista y pueden ser incorrectos en mecanismos poco habituales.
- La calidad depende de las mascaras de parte; la propia model card recomienda revisar `out/masks/overview.png` antes de confiar en el resultado.
- No se documentan sesgos especificos ni tasas de alucinacion; el riesgo principal es la prediccion erronea de juntas y geometria oculta.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los modelos base (TRELLIS y OmniPart) y de los VAE y decodificadores cargados aparte, no detalladas en la informacion disponible.
- Modelo con muy poca traccion (55 descargas, 1 like en el momento de la consulta) y release inicial; no se recomienda para produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjinli/artreveal-rest-state-model
- Pagina del proyecto: https://learnsyslab.github.io/artreveal/
- Paper (arXiv 2611.36394): https://arxiv.org/abs/2611.36394
- Codigo en GitHub: https://github.com/learnsyslab/artreveal
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yunjinli/artreveal
- Modelo base TRELLIS: https://huggingface.co/microsoft/TRELLIS-image-large
- Modelo base OmniPart: https://huggingface.co/omnipart/OmniPart
