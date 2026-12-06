# yunjinli/artreveal-rest-state-model

## Resumen

ArtReveal rest-state model es un modelo de generacion de objetos 3D articulados desarrollado por Jim Yun-Jin Li en el Learning Systems and Robotics Lab (LSY) de la Universidad Tecnica de Munich. A partir de una unica fotografia de un objeto con todas sus partes cerradas y una mascara por cada parte movil, el modelo genera un activo 3D completo: mallas texturizadas por parte y una articulacion por parte (tipo, eje y rango de movimiento), exportado como ficheros GLB y un URDF listo para usar en simuladores de robotica.

Tecnicamente se apoya en TRELLIS: combina un modelo de flujo de estructura dispersa (sparse-structure flow) afinado desde microsoft/TRELLIS-image-large, un modelo de flujo de latentes estructurados (structured-latent flow) con LoRA sobre omnipart/OmniPart, y una cabeza de articulacion que predice las juntas. El checkpoint publicado es el "rest-state", es decir, la primera fase del sistema completo; la version que actualiza el activo a partir de fotos del objeto abierto esta anunciada pero no incluida en este repositorio.

Es relevante para investigacion en robotica y percepcion 3D porque aborda un problema practico: reconstruir la estructura interna oculta de muebles y electrodomesticos (armarios, cajones, hornos, lavadoras) que solo se revela al abrirlos. El modelo esta liberado bajo licencia MIT, con un repositorio de 3,5 GB y un demo publico en Hugging Face Spaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de flujo parte-conscientes (sparse-structure flow + structured-latent flow con LoRA) con cabeza de articulacion, construidos sobre TRELLIS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo imagen-a-3D, no linguistico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt): `ss_flow.pt`, `slat_flow.pt`, `articulation_head.pt`; salidas en GLB y URDF |

## Arquitectura y entrenamiento

El sistema se compone de tres modulos. El primero es un modelo de flujo de estructura dispersa afinado desde microsoft/TRELLIS-image-large, que genera la geometria de las partes. El segundo es un modelo de flujo de latentes estructurados implementado como LoRA sobre omnipart/OmniPart, que produce las representaciones latentes texturizadas de cada parte. El tercero es una cabeza de articulacion que predice, para cada parte movil, el tipo de junta (revoluta o prismatica), su eje y su rango de movimiento. Los VAE y decodificadores se cargan directamente desde el repositorio de TRELLIS. Las mascaras de partes se generan automaticamente con un modelo vision-lenguaje y SAM3, aunque el usuario puede aportar las suyas mediante un fichero `cond.npz`.

El entrenamiento utiliza renders en estado de reposo de objetos de PartNet-Mobility (muebles de almacenamiento, mesas, frigorificos, lavavajillas, hornos, lavadoras, microondas) y de objetos de RevealTrain (muebles y unidades de cocina). No se especifica en la informacion disponible el numero de tokens, el tamano exacto del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables habitualmente en generacion 3D). La innovacion principal es la prediccion conjunta de geometria por partes y articulaciones a partir de una sola vista, incluyendo la estructura interior oculta.

## Capacidades

- Generacion de activos 3D articulados a partir de una unica imagen en estado cerrado.
- Segmentacion y generacion de mallas texturizadas independientes por cada parte movil.
- Prediccion de juntas: tipo (revoluta o prismatica), eje y rango de movimiento.
- Exportacion a GLB por parte y a URDF con mallas, listo para simuladores de robotica.
- Segmentacion automatica de partes mediante modelo vision-lenguaje y SAM3.
- Soporte para mascaras de parte aportadas por el usuario via `cond.npz`.
- Demo interactivo en navegador a traves de Hugging Face Spaces.
- No soporta tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Robotica de manipulacion: generar modelos URDF de armarios, cajones y electrodomesticos a partir de fotos para entrenar politicas de apertura y cierre en simulacion, gracias a la prediccion de ejes y rangos de junta.
- Simulacion y gemelos digitales: reconstruir activos articulados de un entorno domestico o de cocina para poblar escenas en simuladores fisicos con mallas y juntas coherentes.
- Generacion de contenido 3D para videojuegos y VR: crear muebles y electrodomesticos con partes moviles a partir de una sola referencia fotografica, reduciendo el trabajo manual de modelado y rigging.
- Datos sinteticos para percepcion: producir variaciones de objetos articulados texturizados para aumentar datasets de deteccion de partes y estimacion de articulaciones.
- Planificacion de tareas de interaccion: usar el URDF generado para calcular trayectorias de agarre y apertura en robots de servicio domestico.
- Investigacion en reconstruccion 3D: servir de base para estudiar la inferencia de estructura oculta a partir de vistas unicas, con la version completa de ArtReveal que actualiza el activo con fotos del objeto abierto.
- Prototipado rapido de muebles a medida: generar un modelo articulado inicial a partir de una foto de catalogo para revision de diseno antes de modelado CAD detallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 3,5 GB y los VAE y decodificadores se cargan adicionalmente desde TRELLIS, por lo que se recomienda una GPU con al menos 16-24 GB de VRAM como estimacion conservadora para modelos de difusion 3D de este tipo.
- GPU recomendadas: no especificadas por el autor; por la categoria del modelo (difusion 3D basada en TRELLIS) son razonables A100, H100, L40S o RTX 4090.
- GPU consumer: probablemente viable en RTX 4090 y GPUs de gama alta con suficiente VRAM; no confirmado por el autor.
- Opciones de despliegue: ejecucion mediante el codigo oficial con el gestor de entornos pixi (`pixi run artreveal photo.jpg --out out/`); demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArtReveal rest-state | Difusion 3D parte-consciente sobre TRELLIS | Imagen + mascaras de partes | Mallas por parte + URDF | MIT | Hugging Face, codigo en GitHub |
| microsoft/TRELLIS-image-large | Difusion 3D generativa | Imagen | Malla 3D (sin articulaciones) | MIT | Hugging Face |
| omnipart/OmniPart | Difusion 3D parte-consciente | Imagen | Mallas por parte (sin articulaciones) | no disponible en la informacion | Hugging Face |

La diferencia clave frente a TRELLIS y OmniPart es que ArtReveal anade la prediccion de articulaciones (tipo, eje y rango) y la exportacion a URDF, ademas de orientarse a la inferencia de estructura interior oculta. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo estado de reposo: este checkpoint no actualiza el activo a partir de fotos posteriores del objeto abierto; esa funcionalidad corresponde al checkpoint completo, aun no publicado.
- La foto debe mostrar un unico objeto con todas sus partes cerradas.
- Solo soporta las categorias entrenadas: muebles de almacenamiento, mesas, frigorificos, lavavajillas, hornos, lavadoras, microondas y unidades de cocina.
- No soporta cadenas cinematicas (una parte montada sobre otra parte movil).
- Los ejes, rangos de junta y el interior oculto se predicen desde una sola vista y pueden ser incorrectos en mecanismos poco habituales.
- La calidad depende de las mascaras de partes; el autor recomienda revisar `out/masks/overview.png` antes de confiar en el resultado.
- Riesgo de geometria o texturas incorrectas en objetos fuera de distribucion o con oclusiones severas; no se documentan sesgos especificos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias; conviene validar los activos generados antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjinli/artreveal-rest-state-model
- Pagina del proyecto: https://learnsyslab.github.io/artreveal/
- Paper (arXiv): https://arxiv.org/abs/2611.36394
- Codigo en GitHub: https://github.com/learnsyslab/artreveal
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yunjinli/artreveal
- Modelo base TRELLIS: https://huggingface.co/microsoft/TRELLIS-image-large
- Modelo base OmniPart: https://huggingface.co/omnipart/OmniPart
