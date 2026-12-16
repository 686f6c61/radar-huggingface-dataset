# puretensor/puretensor

## Resumen

La ficha solicitada corresponde al perfil de Hugging Face `puretensor/puretensor`, un repositorio de tipo perfil (tag `profile`) y no un modelo de inteligencia artificial. El autor, puretensor, lo utiliza como escaparate de su infraestructura de computo y de su actividad profesional: construir y operar el hardware que hay detras de PureTensor, empresa dedicada a cuantizar modelos abiertos y servirlos.

El contenido del repositorio describe un cluster de seis GPU NVIDIA RTX PRO 6000 Blackwell (96 GB de VRAM cada una, 576 GB en total) repartidas entre dos hosts, con almacenamiento Ceph de aproximadamente 173 TiB brutos y un cluster K3s de 17 nodos. No contiene pesos, arquitectura ni datos de entrenamiento de ningun modelo.

Por tanto, esta ficha documenta lo que el repositorio realmente es: un perfil tecnico de infraestructura. Cualquier lector que busque un modelo para descargar o evaluar debe acudir a la organizacion PureTensorAI, donde el autor publica sus builds cuantizados en NVFP4 de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un perfil, no un modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor publica builds NVFP4 de terceros en otra organizacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

No aplica: el repositorio `puretensor/puretensor` no contiene un modelo entrenado. La model card describe la infraestructura de computo del autor, no un proceso de entrenamiento. No hay informacion sobre arquitectura de red, volumen de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

La unica informacion tecnica relevante del perfil es la descripcion del cluster:

- TensorCore: CPU AMD Ryzen Threadripper PRO 9975WX de 32 nucleos, 512 GB de RAM, 4 GPU RTX PRO 6000 Blackwell Max-Q Workstation Edition (384 GB de VRAM).
- fox0: CPU AMD Ryzen Threadripper 7970X de 32 nucleos, 256 GB de RAM, 2 GPU RTX PRO 6000 Blackwell Workstation Edition (192 GB de VRAM).
- fox1: CPU AMD EPYC 7713 de 64 nucleos, 512 GB de RAM, nodo de CPU para trabajos de Ray y cargas de K3s.
- Interconexion: enlace de 400 GbE entre TensorCore y fox0.
- Almacenamiento: Ceph sobre cuatro hosts con 20 OSD y unos 173 TiB brutos; CephFS para ficheros compartidos y RBD para volumenes de bloque.
- Orquestacion: K3s con 17 nodos (3 de plano de control y 14 trabajadores, incluidos los hosts de computo, los cuatro de Ceph y seis workers X11). Ray distribuye los trabajos y vLLM sirve los modelos.

## Capacidades

- El repositorio no expone ninguna capacidad de modelo: no genera texto, no razona, no ejecuta codigo ni soporta tool calling.
- Funciona como perfil publico del autor en Hugging Face, con imagenes de la flota de computo en tema claro y oscuro.
- Sirve como punto de entrada informativo hacia la organizacion PureTensorAI, donde se publican builds cuantizados en 4 bits NVFP4 de modelos abiertos.
- No dispone de modo de razonamiento, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Descubrir la infraestructura del autor: un desarrollador interesado en PureTensor puede consultar este perfil para conocer el hardware disponible (576 GB de VRAM Blackwell, 173 TiB de Ceph) antes de contactar o evaluar sus builds.
- Localizar los modelos publicados: el perfil enlaza a la organizacion PureTensorAI, que es donde residen los pesos cuantizados en NVFP4 que si son utilizables en inferencia.
- Evaluar la viabilidad de despliegues propios: las especificaciones del cluster (vLLM, Ray, K3s, enlace 400 GbE) sirven como referencia de arquitectura para quien disene un entorno de servicio de modelos a escala media.
- Seguimiento de actividad tecnica: el enlace a la cuenta de X del autor permite seguir novedades sobre cuantizacion NVFP4 y despliegue de modelos abiertos.
- Referencia para investigacion sobre cuantizacion: conocer que el autor parte de pesos BF16 oficiales y compara contra BF16 orienta sobre la metodologia de sus builds.
- Documentacion de contacto: el perfil identifica al responsable del proyecto y sus canales publicos, util para colaboraciones o soporte.
- No es adecuado para ningun caso de uso de inferencia directa: no hay pesos, tokenizador ni configuracion que cargar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio no requiere GPU: su tamano es de 0.0 GB y solo contiene imagenes y texto.
- Para ejecutar los modelos que el autor si publica (builds NVFP4 de terceros en PureTensorAI), los requisitos dependen del modelo base, no de este perfil; no se dispone de datos concretos en la informacion proporcionada.
- El cluster descrito (6 GPU RTX PRO 6000 Blackwell de 96 GB, 576 GB totales) indica que el autor esta orientado a servir modelos de gran tamano, pero no se especifica que modelos ni con que latencia o throughput.
- Opciones de despliegue mencionadas en el perfil: vLLM para servir modelos y Ray para distribuir trabajos, sobre K3s.
- No hay datos de VRAM estimada, GPU recomendadas por modelo ni metricas de rendimiento para este repositorio.

## Comparativa con modelos similares

No disponible. El repositorio es un perfil de usuario y no existe una categoria de "modelos similares" con la que compararlo. Como referencia de la actividad del autor, los builds cuantizados que publica viven en la organizacion PureTensorAI, pero no se dispone en la informacion proporcionada de nombres, tamanos ni resultados de esos modelos.

## Limitaciones y advertencias

- No es un modelo: no debe descargarse esperando pesos, tokenizador o configuracion de inferencia.
- La licencia no esta declarada en la informacion disponible, por lo que no puede asumirse ningun permiso de uso, redistribucion ni uso comercial del contenido del repositorio.
- El perfil no especifica idiomas ni ambito geografico; la model card esta redactada en ingles.
- Las imagenes enlazadas (`fleet-light.png`, `fleet-dark.png`) son la unica carga del repositorio; si se eliminan, el perfil queda sin contenido visual.
- Los datos de infraestructura (hardware, almacenamiento, nodos) son afirmaciones del autor y no se han verificado de forma independiente.
- Para cualquier evaluacion tecnica de modelos, hay que dirigirse a la organizacion PureTensorAI y comprobar alli la licencia y los resultados de cada build concreto.

## Enlaces

- Repositorio de perfil en Hugging Face: https://huggingface.co/puretensor/puretensor
- Organizacion con los builds NVFP4: https://huggingface.co/PureTensorAI
- Imagen de la flota (tema claro): https://huggingface.co/puretensor/puretensor/resolve/main/fleet-light.png
- Imagen de la flota (tema oscuro): https://huggingface.co/puretensor/puretensor/resolve/main/fleet-dark.png
- Cuenta del autor en X: https://x.com/dataphil3
