# ppphhh26/PH-SR-Studio

## Resumen

PH-SR Studio es un modelo de superresolución de vídeo publicado por el usuario ppphhh26 en Hugging Face, orientado a reconstruir bordes y texturas en regiones de bajo detalle de vídeos. El problema que aborda es la pérdida de detalle en zonas de baja resolución dentro de fotogramas de vídeo, típica de material comprimido, escalado o grabado con sensores limitados, y lo hace mediante inferencia por IA integrada en una aplicación de escritorio para Windows y en un flujo de ComfyUI personalizado.

El repositorio tiene un tamaño de 33,1 GB y se distribuye con licencia «ltx-2.x-community» (categoría «other»). La model card describe dos ediciones (Open Source y Latest) que comparten el modelo base y el VAE, con la edición Open Source ejecutable en la aplicación de Windows o en ComfyUI sin activación, y la edición Latest disponible tras activación en la aplicación. La versión actual documentada es la 1.2.3, centrada en reducir parpadeo en escenas con grupos de personas, mejorar la definición del detalle en movimiento rápido y acelerar la reanudación de exportaciones largas.

Es relevante ahora porque propone un flujo completo de superresolución de vídeo en local (cliente ligero de 302,3 MiB con descarga bajo demanda de runtime y modelos), con soporte experimental para GPU AMD Radeon además de NVIDIA CUDA, y con gestión de lotes, estimaciones de espacio en disco y un pipeline propio publicado como librería «ph-sr-studio».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de superresolucion de video; se mencionan modelo base y VAE compartidos entre ediciones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se citan pesos en formato safetensors en el contexto de reutilizacion de modelos) |
| Idiomas soportados | no disponible (la interfaz y la documentacion estan en ingles y chino simplificado) |
| Licencia | ltx-2.x-community (categoria «other») |
| Formato de pesos | no disponible de forma explicita; el procedimiento de actualizacion menciona `Free.safetensors` |

Datos adicionales del repositorio: tamano del repo 33,1 GB; libreria `ph-sr-studio`; tags `video-super-resolution`, `video-enhancement`; descargas 0; likes 2; creado el 2026-12-19 y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna (tipo de red, numero de parametros ni composicion del entrenamiento). La model card indica unicamente que el sistema se compone de un modelo base y un VAE compartidos entre las ediciones Open Source y Latest, y que ambos reciben la misma entrada de baja resolucion. El objetivo funcional declarado es reconstruir bordes y texturas para aumentar la resolucion de regiones con poco detalle en videos, incluyendo regiones pequenas, medianas y grandes de baja resolucion.

Tampoco se documentan el numero de tokens o fotogramas de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO (en un modelo de restauracion de video estos terminos no serian directamente aplicables, pero no hay informacion al respecto). Si se describen mejoras de comportamiento entre versiones: la 1.2.3 reduce el parpadeo y los cambios bruscos al acercarse, cruzarse o separarse personas en escenas de grupo, mantiene el detalle fino durante el movimiento rapido con menos aparicion subita de zonas borrosas y permite reanudar exportaciones largas con seguimiento de progreso durante verificacion, preprocesado e inferencia. Los ajustes de calidad por defecto son «Max» con limite de procesamiento de 768 px y un preset «Balanced» con limite de 512 px; las nuevas exportaciones usan el preset «Smaller file».

## Capacidades

- Superresolucion de video: reconstruccion de bordes y texturas en regiones de bajo detalle, con ejemplos publicados sobre manos y pies y cinco tipos de perdida de detalle.
- Mejora de coherencia temporal: menor parpadeo y menos cambios subitos en escenas de grupo con movimiento de personas.
- Definicion en movimiento rapido: preservacion de detalle fino con menos zonas borrosas repentinas.
- Procesamiento por lotes: encolar videos o carpetas, definir carpeta de salida, pausar y reanudar, omitir videos fallidos y reintentar solo los fallidos.
- Reanudacion de exportaciones largas con verificacion, preprocesado e inferencia monitorizados.
- Estimacion de recursos: tamano esperado de salida, pico de uso de disco y espacio disponible antes de exportar.
- Integracion con ComfyUI mediante un flujo personalizado (`ComfyUI/PH-SR-Hand-ComfyUI`).
- Ejecucion en aplicacion de escritorio para Windows x64 con descarga automatica del runtime segun la GPU detectada (CUDA de 2,14 GiB; AMD de 1,40-1,57 GiB).
- Soporte experimental para GPU AMD Radeon (perfiles AMD A y AMD B mediante `Runtime.cmd`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: el modelo es especifico de restauracion de video.

## Casos de uso

- Restauracion de material de archivo: aplicar el modelo a grabaciones antiguas o comprimidas para recuperar detalle en zonas como rostros, manos o texturas, procesando por lotes carpetas completas y usando el preset de calidad Max con limite de 768 px.
- Postproduccion en ComfyUI: incorporar el flujo `PH-SR-Hand-ComfyUI` en un pipeline de nodos existente para superresolver planos concretos antes de la entrega final, sin activacion en la edicion Open Source.
- Limpieza de material generado o escalado previamente: recuperar definicion en zonas afectadas por compresion o reescalado, con la opcion de reanudar exportaciones largas si el proyecto se interrumpe.
- Procesamiento en lote de bibliotecas de video: encolar videos o directorios, omitir los fallidos y reintentar solo esos archivos, con estimacion previa de espacio en disco para planificar el almacenamiento.
- Flujos accesibles en GPU de consumo: ejecutar la aplicacion de escritorio en equipos Windows con al menos 16 GB de RAM y descarga bajo demanda de un runtime CUDA o AMD relativamente pequeno, evitando configuraciones manuales de entorno.
- Evaluacion de calidad antes de exportar: usar la vista previa de cinco segundos en la aplicacion para comparar la entrada de baja resolucion con el resultado y decidir el preset (Max frente a Balanced).
- Despliegue en entornos con GPU AMD: usar el soporte experimental Radeon (por ejemplo RX 7600, RX 7700 XT, RX 7800) probando el perfil AMD A y cambiando a AMD B si aparecen errores de renderizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo ofrece comparativas visuales (videos de ejemplo de manos y pies, y clips de prueba de 8,45 MiB con cinco tipos de perdida de detalle y regiones pequenas, medianas y grandes) entre original, entrada de baja resolucion, Open Source y Latest, sin metricas numericas (PSNR, SSIM, VMAF u otras).

## Requisitos de hardware

- Sistema operativo: Windows x64 en la aplicacion de escritorio; ComfyUI como via alternativa.
- RAM de sistema: al menos 16 GB.
- Espacio en disco: aproximadamente 24 GiB para instalacion y modelos, mas espacio para los videos; la aplicacion estima tamano de salida y pico de uso de disco.
- Runtime por GPU: 2,14 GiB para NVIDIA CUDA; 1,40-1,57 GiB para una arquitectura AMD soportada.
- GPU: NVIDIA CUDA y AMD Radeon en modo experimental; se mencionan como modelos Radeon a probar RX 7600 series, RX 7700 XT y RX 7800 (la lista queda truncada en la informacion disponible).
- Cliente: ZIP de 302,3 MiB con instalacion bajo demanda del runtime y de los modelos.
- VRAM estimada: no disponible.
- GPU recomendadas de gama alta (A100, H100): no disponibles en la documentacion.
- Opciones de despliegue: aplicacion de escritorio PH-SR Studio y flujo de ComfyUI; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles, aunque se menciona un limite de procesamiento configurable (768 px en Max, 512 px en Balanced) y la posibilidad de vista previa de cinco segundos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparativa interna documentada es entre las dos ediciones del propio modelo: Open Source frente a Latest, donde Latest separa mejor contornos muy proximos y reproduce con mayor fidelidad el sombreado sutil alrededor de puntas de dedos y articulaciones, con resultados mas consistentes en distintos niveles de perdida de detalle y tamanos de region.

| Criterio | PH-SR Studio Open Source | PH-SR Studio Latest |
|---|---|---|
| Acceso | Gratuito en la app de Windows y en ComfyUI, sin activacion | Requiere activacion en la app de Windows |
| Modelo base y VAE | Compartidos | Compartidos |
| Detalle fino | Base | Mayor separacion de contornos y mejor sombreado |
| Consistencia entre entradas | Base | Mayor consistencia en distintos niveles de detalle perdido |
| Licencia | ltx-2.x-community | ltx-2.x-community |

## Limitaciones y advertencias

- La licencia es «ltx-2.x-community» dentro de la categoria «other»; no se detallan en la informacion disponible los terminos concretos de uso comercial, redistribucion ni atribucion, por lo que hay que revisar el archivo LICENSE antes de usarlo en produccion.
- La edicion Latest exige activacion en la aplicacion de Windows; solo Open Source funciona sin activacion, lo que condiciona el uso automatizado.
- El soporte para GPU AMD es experimental: pueden aparecer errores de renderizado y hay que alternar manualmente entre los perfiles AMD A y AMD B.
- Los detalles generados por IA pueden diferir del original; la model card lo advierte explicitamente.
- La aplicacion de escritorio esta limitada a Windows x64; no se documentan clientes para Linux ni macOS.
- El requisito minimo de 16 GB de RAM y unos 24 GiB de disco puede excluir equipos modestos.
- No hay informacion sobre sesgos, idiomas soportados, calidad en escenas nocturnas, videos a color frente a escala de grises, ni sobre el comportamiento con resoluciones de entrada muy bajas fuera de los ejemplos publicados.
- No se publican metricas objetivas de rendimiento, por lo que la evaluacion de calidad debe hacerse con los clips de prueba y la vista previa.
- El repositorio registra 0 descargas en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ppphhh26/PH-SR-Studio
- README en chino simplificado: https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.zh.md
- Cliente para Windows (v1.2.3, ZIP 302,3 MiB): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.2.3
- Flujo de ComfyUI: https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main/ComfyUI/PH-SR-Hand-ComfyUI
- Videos de prueba de entrada (ZIP, 8,45 MiB): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/samples/PH-SR-test-inputs.zip?download=true
- Ejemplo de manos (video): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/web/examples/hand.mp4?v=3426ca69a0
- Ejemplo de manos (resolucion completa): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/examples/hand.mp4?v=497ffb73b5
- Ejemplo de pies (video): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/web/examples/testcase.mp4?v=fe293f1a58
- Ejemplo de pies (resolucion completa): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/examples/testcase.mp4?v=bf7dabc9fc
- Tutorial en ingles 1080p (2 min 23 s): https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/tutorial/PH-SR-Studio-EN.mp4?v=040b45b12b
- Espejo para China: https://hf-mirror.com/ppphhh26/PH-SR-Studio
