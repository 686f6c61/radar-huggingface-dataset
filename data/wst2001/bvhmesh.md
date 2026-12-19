# wst2001/BvhMesh

## Resumen

BvhMesh es un conjunto de pesos preentrenados para la generación de mallas 3D a partir de una imagen o de una nube de puntos, presentado en el artículo "BvhMesh: Face-First Mesh Generation on a Bounding Volume Hierarchy" (ICLR 2027) por el grupo sig-pku. El modelo propone un enfoque "face-first": en lugar de predecir vértices y caras de forma independiente, genera primero las caras sobre una jerarquía de volúmenes de contorno (BVH) derivada de una estructura de octree, y después reconstruye la topología mediante costura de medias aristas (EdgeMatch).

Técnicamente combina dos autoencoders (un VAE de estructura dispersa, SS VAE, y un VAE OctBVH) con modelos de flujo (flow matching) condicionados por imagen o por nube de puntos, que operan sobre la estructura dispersa (SS Flow) y sobre las características latentes (SLat Flow). El repositorio ocupa 23,7 GB e incluye checkpoints separados para cada etapa del pipeline, tanto para la variante image-to-mesh como para point-to-mesh.

Es relevante porque la generación de mallas con topología limpia y cerrada sigue siendo un cuello de botella en pipelines de contenido 3D, y este trabajo ataca explícitamente el problema de la coherencia de caras mediante una representación jerárquica BVH en lugar de campos de distancia o representaciones volumétricas densas. La licencia MIT facilita su uso comercial y su integración en herramientas de autoría 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline generativo con dos VAE (SS VAE y OctBVH VAE), modelos de flow matching (SS Flow y SLat Flow) y modulo de costura EdgeMatch sobre estructura BVH/octree |
| Parametros totales | No disponible (solo se publican tamanos de checkpoint: 237 MB, 295 MB, 1,07 GB, 513 MB, 5,17 GB x4, 454 MB x2) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de generacion 3D, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo multimodal imagen/punto a malla 3D) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt y .pth) |

## Arquitectura y entrenamiento

BvhMesh descompone la generacion de mallas en cuatro bloques encadenados. Primero, un VAE de estructura dispersa (SS VAE, encoder de 237 MB y decoder de 295 MB) codifica la ocupacion volumetrica en una representacion dispersa. Segundo, un VAE OctBVH (1,07 GB) modela la jerarquia de volumenes de contorno que organiza las caras. Tercero, dos modelos de flow matching condicionados (SS Flow y SLat Flow, 5,17 GB cada uno) generan la estructura dispersa y las caracteristicas latentes a partir de la condicion de entrada, que puede ser una imagen o una nube de puntos (en cuyo caso se anaden encoders de puntos de 454 MB para cada flujo). Finalmente, EdgeMatch (513 MB) realiza la costura de medias aristas para producir una malla con topologia coherente.

El enfoque "face-first" sobre BVH es la innovacion principal: al predecir primero las caras dentro de una jerarquia de volumentes de contorno y resolver despues la conectividad con un modulo dedicado, se evita el problema habitual de mallas con caras abiertas, intersecciones o topologia inconsistente que aparece en metodos basados en vertices o en campos implicitos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo generativo 3D).

## Capacidades

- Generacion de mallas 3D a partir de una imagen (image-to-mesh) mediante SS Flow y SLat Flow condicionados por imagen.
- Generacion de mallas 3D a partir de una nube de puntos (point-to-mesh) mediante flujos condicionados con encoders de puntos dedicados.
- Representacion jerarquica de la geometria mediante octree y BVH (Bounding Volume Hierarchy).
- Generacion face-first: las caras se predicen antes que la conectividad, lo que favorece topologias cerradas.
- Costura de medias aristas (EdgeMatch) para reconstruir una malla consistente a partir de las caras generadas.
- Modelado generativo mediante flow matching, no basado en difusion clasica.
- No dispone de capacidades de texto, codigo, razonamiento, tool calling, agentes ni multilingues, al ser un modelo puramente 3D.

## Casos de uso

- Prototipado rapido de assets 3D a partir de una sola imagen: un artista sube una foto o un render y obtiene una malla cerrada que puede retocar en Blender, gracias al pipeline image-to-mesh con SS Flow y SLat Flow.
- Reconstruccion de mallas a partir de escaneos o nubes de puntos: la variante point-to-mesh con encoders de puntos dedicados permite convertir capturas LiDAR o fotogrametricas en mallas listas para visualizacion.
- Generacion de activos para videojuegos y realidad aumentada: la topologia limpia que produce EdgeMatch reduce el trabajo de limpieza manual de mallas antes de exportar a motores como Unity o Unreal.
- Filling de huecos en pipelines de fotogrametria: el modelo puede generar la parte faltante de un objeto escaneado parcialmente usando la nube de puntos como condicion.
- Generacion de contenido 3D para comercio electronico: a partir de una foto de producto se obtiene una malla para visores 3D web, con la ventaja de la licencia MIT para uso comercial.
- Investigacion en generacion 3D: el codigo y los checkpoints separados por etapa permiten reproducir el pipeline, hacer ablaciones sobre SS VAE, OctBVH VAE, flow matching o EdgeMatch, y comparar con metodos basados en campos implicitos.
- Integracion en herramientas de autoría 3D como plugin: al ser pesos PyTorch con licencia MIT, se pueden empaquetar en un servicio o plugin que reciba imagen o nube de puntos y devuelva un archivo de malla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el checkpoint mas grande (SLat Flow, 5,17 GB en precision de entrenamiento) sugiere que la inferencia completa del pipeline image-to-mesh o point-to-mesh requiere cargar varios modelos en secuencia, por lo que se recomienda al menos 16-24 GB de VRAM si se ejecutan por etapas en una sola GPU.
- GPU recomendadas: no disponible en la documentacion. Por el tamano de los checkpoints, una GPU de datacenter como A100 (40/80 GB) o H100 permite cargar todas las etapas con holgura; una RTX 4090 (24 GB) deberia ser suficiente ejecutando el pipeline por etapas.
- Cabe en GPU consumer: previsiblemente si en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 3090) si se ejecutan los modelos de forma secuencial y se descargan los que no se usan; no hay confirmacion oficial.
- Opciones de despliegue: no disponible. Al ser pesos PyTorch (.pt/.pth), el despliegue se realiza mediante el codigo del repositorio de GitHub (sig-pku/BvhMesh), no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo 3D).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, BvhMesh se situa en la categoria de generacion de mallas 3D condicionada por imagen o nube de puntos, donde compiten enfoques basados en campos implicitos (SDF/NeRF), representaciones de octree y modelos de difusion 3D; sin embargo, no se dispone de cifras de parametros, contexto ni rendimiento de esas alternativas en la informacion proporcionada para establecer una comparativa numerica.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo; al ser un generador 3D, los sesgos se manifestarian en la distribucion de formas y categorias de los datos de entrenamiento, que no se documenta.
- Riesgo de alucinacion geometrica: como todo modelo generativo, puede producir geometria plausible pero incorrecta respecto a la imagen o nube de puntos de entrada; no se documentan metricas de fidelidad.
- No hay informacion sobre limites de resolucion de malla, numero maximo de caras o tamano de nube de puntos soportado.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; el codigo de inferencia vive en un repositorio externo de GitHub y no se detalla su mantenimiento.
- El pipeline requiere cargar varios checkpoints (hasta 23,7 GB en total), lo que implica una gestion de memoria cuidadosa en produccion.
- No se dispone de informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de categorias de objetos ni la generalizacion fuera de dominio.
- El articulo se presenta como aceptado en ICLR 2027; conviene verificar la disponibilidad del paper y del codigo antes de depender del modelo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/wst2001/BvhMesh
- Codigo (GitHub): https://github.com/sig-pku/BvhMesh
- Project page: https://bvhmesh.pages.dev/
