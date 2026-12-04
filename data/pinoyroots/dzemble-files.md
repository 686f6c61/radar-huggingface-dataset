# PinoyRoots/dzemble-files

## Resumen

`PinoyRoots/dzemble-files` es un repositorio de artefactos auxiliares, no un modelo de lenguaje. Contiene dos ficheros en formato ONNX que la aplicacion de escritorio Dzemble descarga en su primer arranque para ejecutarlos localmente mediante ONNX Runtime. El autor declara explicitamente que no ha entrenado ningun modelo: cada fichero es una conversion de un modelo publicado por terceros, con su atribucion y licencia correspondientes.

El primer artefacto, `aesthetic-siglip/`, incluye `aesthetic.onnx` en fp16 y una tabla de posiciones separada (`pos.npy`). Deriva de AestheticSigLIP, un cabezal de puntuacion estetica construido sobre el vision transformer SigLIP 2 So400m de Google, y se distribuye bajo Apache 2.0. El segundo, `realesrgan/`, contiene `realesr-general-x4v3.onnx`, una exportacion directa de los pesos de Real-ESRGAN `realesr-general-x4v3.pth` (release v0.2.5.0), un modelo de superresolucion que multiplica por cuatro las dimensiones de una imagen, bajo licencia BSD 3-Clause.

La relevancia de este repositorio es acotada y practica: sirve como canal de distribucion de pesos para una aplicacion de clasificacion y mejora de fotografias que prioriza el procesamiento en el equipo del usuario. No aporta pesos novedosos, no documenta entrenamiento propio y no publica evaluacion alguna. El tamano total del repositorio es de 0,9 GB y las etiquetas del autor lo clasifican como `onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos independientes: cabezal de puntuacion estetica sobre SigLIP 2 So400m (vision transformer) y red de superresolucion Real-ESRGAN (RRDB) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, sin contexto textual) |
| Tipos de cuantizacion | fp16 para `aesthetic.onnx`; pesos originales exportados sin cuantizar para `realesr-general-x4v3.onnx` |
| Idiomas soportados | no aplica (sin capacidades linguisticas) |
| Licencia | Apache 2.0 (aesthetic-siglip) y BSD 3-Clause (realesrgan); el campo `license` del repo figura como `other` con nombre `apache-2.0-and-bsd-3-clause` |
| Formato de pesos | ONNX; tabla de posiciones en `.npy` |
| Tamano del repositorio | 0,9 GB |
| Verificacion de integridad | SHA-256 comprobado por Dzemble antes de usar cada fichero |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio. El componente `aesthetic-siglip` es una exportacion a ONNX en media precision del checkpoint AestheticSigLIP, que a su vez se apoya en el backbone SigLIP 2 So400m de Google; la conversion separa la tabla de posiciones en un fichero aparte, documentado en el `NOTICE` de la carpeta. El componente `realesrgan` es una exportacion directa de los pesos `realesr-general-x4v3.pth` de Real-ESRGAN v0.2.5.0, sin modificacion de los pesos, orientada a reescalado x4 de imagenes pequenas.

No se documentan en la informacion disponible ni el numero de tokens o imagenes de entrenamiento, ni la composicion del dataset, ni procesos de RLHF/DPO, ni innovaciones tecnicas propias. La unica intervencion del autor es la conversion de formato y la verificacion de integridad por hash.

## Capacidades

- Puntuacion estetica de fotografias: el cabezal sobre SigLIP 2 So400m produce una puntuacion de calidad visual percibida, usada por Dzemble para ordenar o filtrar imagenes.
- Extraccion de caracteristicas visuales del backbone SigLIP 2 So400m, implicitamente disponible al ejecutar el modelo.
- Superresolucion x4 de imagenes pequenas mediante Real-ESRGAN `realesr-general-x4v3`.
- Ejecucion local en el equipo del usuario con ONNX Runtime, sin dependencia de servicios en la nube.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad conversacional.

## Casos de uso

- Clasificacion y ordenacion de fotos por calidad estetica: la aplicacion puede puntuar cada imagen de una biblioteca personal y priorizar las mejores tomas en la vista principal, usando `aesthetic.onnx` en local.
- Filtrado automatico de descartes: descartar capturas borrosas o mal encuadradas comparando la puntuacion estetica frente a un umbral configurable, sin enviar imagenes a terceros.
- Mejora de miniaturas y fotos de baja resolucion: aplicar `realesr-general-x4v3.onnx` para cuadruplicar las dimensiones de imagenes pequenas antes de mostrarlas o exportarlas.
- Preprocesado para impresion o publicacion: reescalar recortes de baja resolucion a un tamano utilizable en documentos o redes sociales.
- Curaduria de colecciones fotograficas: combinar puntuacion estetica y reescalado para preparar selecciones de viajes o eventos con calidad homogenea.
- Procesamiento offline con garantias de privacidad: fotografias personales que no deben salir del dispositivo se procesan integramente con ONNX Runtime, sin llamadas de red mas alla de la descarga inicial de los pesos.
- Integracion en pipelines de escritorio: al ser ONNX, los dos modelos pueden encadenarse en un flujo de preprocesado (puntuar, filtrar, reescalar) dentro de la propia aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision estetica, PSNR, SSIM ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,9 GB en total, por lo que la huella en memoria es moderada, pero no se documenta el consumo exacto en ejecucion.
- GPU recomendadas: no disponibles. Al ejecutarse con ONNX Runtime, puede usar CPU o aceleracion por GPU (CUDA, DirectML, CoreML) segun la compilacion del runtime que integre Dzemble.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `PinoyRoots/dzemble-files` | Artefactos ONNX (estetica + superresolucion) | no disponible | no aplica | Apache 2.0 + BSD 3-Clause | Hugging Face |
| AestheticSigLIP | Cabezal de puntuacion estetica sobre SigLIP 2 So400m | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Real-ESRGAN `realesr-general-x4v3` | Superresolucion x4 | no disponible | no aplica | BSD 3-Clause | GitHub y Hugging Face |
| SigLIP 2 So400m | Vision transformer | no disponible | no aplica | no disponible | Hugging Face |

La comparativa directa carece de sentido estricto: este repositorio no compite con modelos generativos, sino que empaqueta dos modelos de vision ya publicados para su uso dentro de una aplicacion concreta.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no responde a prompts y no debe evaluarse como tal.
- La puntuacion estetica es subjetiva y refleja los sesgos del dataset con el que se entreno AestheticSigLIP; puede penalizar estilos fotograficos minoritarios o determinadas culturas visuales.
- El reescalado de Real-ESRGAN puede introducir artefactos y detalles inventados en imagenes con mucho ruido o rostros pequenos.
- No se documentan idiomas ni cobertura geografica, porque no aplica.
- La licencia del repositorio combina Apache 2.0 y BSD 3-Clause; el uso comercial exige respetar ambas licencias y las atribuciones incluidas en `NOTICE` y `LICENSE.txt`.
- La verificacion por SHA-256 protege frente a corrupcion o sustitucion de ficheros, pero no sustituye una auditoria de los pesos originales.
- No hay evaluacion publicada de calidad ni de sesgos en la informacion disponible; cualquier uso en produccion requiere validacion propia.
- El repositorio depende de la aplicacion Dzemble para tener sentido practico; no se ofrece documentacion de API ni de integracion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PinoyRoots/dzemble-files
- AestheticSigLIP: https://huggingface.co/somepago/AestheticSigLIP
- Real-ESRGAN (repositorio oficial): https://github.com/xinntao/Real-ESRGAN
