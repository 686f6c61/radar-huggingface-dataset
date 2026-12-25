# onetime93/TRELLIS.2-4B

## Resumen

TRELLIS.2-4B es un modelo generativo 3D de 4.000 millones de parametros desarrollado por un equipo de investigacion vinculado a Microsoft (repositorio `microsoft/TRELLIS.2`), disenado para generacion de imagen a 3D de alta fidelidad. Su aportacion principal es una representacion de voxeles dispersos denominada O-Voxel, que codifica geometria y apariencia de forma conjunta y sin campos de isosuperficie (SDF o Flexicubes), lo que permite reconstruir topologias arbitrarias, superficies abiertas y geometria no manifold.

El modelo combina un transformer de flow-matching de 4.000 millones de parametros con un VAE 3D disperso que aplica un submuestreo espacial de 16x, comprimiendo un activo de 1024^3 en unos 9.600 tokens latentes con degradacion perceptual minima. Genera mallas con materiales PBR (incluida opacidad para superficies translucidas) a resoluciones de vóxel de 512^3 hasta 1536^3.

Es relevante ahora porque ofrece tiempos de inferencia muy reducidos (unos 3 segundos a 512^3 y unos 60 segundos a 1536^3 en una H100) y una licencia MIT permisiva, lo que lo hace apto para pipelines de produccion de contenido 3D. Esta publicado el 25 de diciembre de 2026 por el usuario `onetime93` en Hugging Face, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow-matching con VAE 3D disperso basado en O-Voxel |
| Parametros totales | 4.000 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | no disponible (libreria `trellis2`; exportacion a GLB mediante `o_voxel`) |

## Arquitectura y entrenamiento

TRELLIS.2-4B utiliza una arquitectura de flow-matching transformer de 4.000 millones de parametros acoplada a un VAE 3D disperso. La innovacion central es el O-Voxel, una estructura de voxeles dispersos "field-free" que sustituye a las representaciones basadas en campos de isosuperficie. El O-Voxel codifica simultaneamente geometria y apariencia, admite topologias arbitrarias (superficies abiertas, geometria no manifold, estructuras completamente cerradas) y permite conversion bidireccional entre malla y O-Voxel sin optimizacion, en milisegundos o segundos.

El VAE aplica un submuestreo espacial de 16x, de modo que un activo de 1024^3 se comprime en aproximadamente 9.600 tokens latentes. El modelo genera activos texturizados a resoluciones de voxel de hasta 1536^3. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; de hecho, indica explicitamente que el modelo no ha sido alineado con preferencias humanas ni ajustado a estandares esteticos concretos.

## Capacidades

- Generacion de imagen a 3D a partir de una unica imagen de entrada, con salida de malla y materiales PBR.
- Reconstruccion de topologias arbitrarias: superficies abiertas, geometria no manifold y estructuras cerradas.
- Captura de atributos PBR, incluida opacidad para superficies translucidas o transparentes.
- Generacion de texturas condicionada por la forma, para mallas 3D de entrada con imagenes de referencia.
- Resoluciones de voxel de 512^3 a 1536^3.
- Renderizado de video PBR con mapas de entorno (HDR/EXR) y exportacion a GLB con texturas de hasta 4096 px.
- Simplificacion y decimacion de malla (por ejemplo, objetivo de 1.000.000 de caras) y remallado.
- No dispone de tool calling, soporte de agentes, modo de razonamiento ni capacidades de audio o vision general; su unica tarea es imagen a 3D.

## Casos de uso

- Produccion de activos para videojuegos y realidad aumentada: convertir una fotografia o un concepto 2D en una malla GLB texturizada con materiales PBR en menos de un minuto a 1536^3, lista para importar en motores como Unreal o Unity.
- Diseno de producto y comercio electronico: generar modelos 3D de productos a partir de imagenes de catalogo para visores web o configuradores de producto, aprovechando la exportacion a GLB con extension WebP.
- Prototipado rapido en impresion 3D: usar el script de posprocesado incluido (relleno de agujeros) para obtener geometria estanca a partir de la malla generada antes de laminar.
- Generacion de texturas sobre mallas existentes: aplicar la generacion de texturas condicionada por forma a mallas 3D previas con una imagen de referencia, evitando modelar de nuevo la geometria.
- Creacion de contenido para escenas y mundos virtuales: poblar escenas con activos generados a 512^3 en unos 3 segundos por activo, adecuado para generacion por lotes en pipelines de contenido.
- Renderizado y visualizacion de materiales translucidos: generar activos con opacidad para aplicaciones de joyeria, cristaleria o iluminacion, donde otros metodos basados en isosuperficie fallan.
- Investigacion en generacion 3D: reproducir los resultados del paper arXiv:2512.14692 con un modelo de pesos abiertos y licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la velocidad de inferencia en una NVIDIA H100:

| Resolucion | Tiempo de inferencia (H100) |
|---|---|
| 512^3 | ~3 segundos |
| 1024^3 | ~17 segundos |
| 1536^3 | ~60 segundos |

## Requisitos de hardware

- VRAM: se requiere una GPU NVIDIA con al menos 24 GB de memoria. No se especifica la VRAM exacta para cada resolucion; el codigo recomienda `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` para ahorrar memoria.
- GPUs recomendadas: NVIDIA A100 y H100 (verificadas por los autores). Una RTX 4090 (24 GB) cumple el minimo de memoria, aunque no aparece verificada en la model card.
- Sistemas operativos: solo Linux (probado).
- Software: CUDA Toolkit 12.4 recomendado, Python 3.8 o superior, Conda para gestionar dependencias. La libreria `trellis2` y el paquete `o_voxel` para exportacion.
- Opciones de despliegue: pipeline oficial `Trellis2ImageTo3DPipeline` de la libreria `trellis2`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Tamano del repositorio: 16,2 GB.
- Throughput y latencia: segun la tabla anterior (3 s a 512^3, 17 s a 1024^3, 60 s a 1536^3 en H100).

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. A modo de referencia estructural, los enfoques previos citados en la model card (metodos basados en campos de isosuperficie como SDF o Flexicubes) presentan limitaciones con superficies abiertas y geometria no manifold, que TRELLIS.2-4B resuelve mediante O-Voxel; sin embargo, no hay cifras de parametros, contexto ni benchmarks de esos metodos en la informacion disponible.

| Criterio | TRELLIS.2-4B | Metodos con SDF/Flexicubes |
|---|---|---|
| Parametros | 4.000 millones | no disponible |
| Topologia arbitraria | Si (O-Voxel) | Limitada segun la model card |
| Materiales PBR con opacidad | Si | no disponible |
| Licencia | MIT | no disponible |
| Resolucion maxima | 1536^3 | no disponible |

## Limitaciones y advertencias

- Artefactos geometricos: las mallas crudas generadas pueden contener pequenos agujeros o discontinuidades topologicas menores. Para aplicaciones que exijan geometria estanca (impresion 3D) hay que aplicar los scripts de posprocesado incluidos, como los algoritmos de relleno de agujeros.
- Modelo base sin alineacion: no ha sido alineado con preferencias humanas (RLHF) ni ajustado a estandares esteticos; las salidas reflejan la distribucion de los datos de entrenamiento y el estilo puede variar, por lo que puede requerir experimentar con las entradas.
- Idioma: la model card declara unicamente ingles (`en`); no se documenta soporte multilingue.
- Plataforma: solo probado en Linux; no hay certificacion para Windows ni macOS.
- Memoria: minimo 24 GB de VRAM, lo que excluye GPU de consumo con menos memoria.
- Licencia MIT: permisiva para uso comercial, sin restricciones documentadas, pero conviene verificar las condiciones de los datos de entrenamiento y de las dependencias (CUDA, nvdiffrast) en un despliegue real.
- Repositorio recien publicado (25 de diciembre de 2026) con 0 descargas y 0 likes: no hay validacion comunitaria ni reportes de terceros.
- Riesgo de alucinacion geometrica: al ser un modelo generativo sin alineacion, puede producir formas plausibles pero incorrectas respecto a la imagen de entrada; no se documentan metricas de fidelidad.

## Enlaces

- Hugging Face: https://huggingface.co/onetime93/TRELLIS.2-4B
- Paper: https://arxiv.org/abs/2512.14692
- Repositorio GitHub: https://github.com/microsoft/TRELLIS.2
- Pagina del proyecto: https://microsoft.github.io/TRELLIS.2
- CUDA Toolkit: https://developer.nvidia.com/cuda-toolkit-archive
- Miniconda: https://docs.anaconda.com/miniconda/install/#quick-command-line-install
