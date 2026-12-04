# strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode

## Resumen

OmniShotCut v1.5 Core ML W8 for verifier mode es una conversion a pesos de 8 bits del detector de cortes de plano (shot boundary detection) OmniShotCut v1.5, empaquetada en formato Core ML para su ejecucion en Apple Silicon. Lo publica el usuario strangelab como derivado cuantizado del modelo FP16 de starkdmi, que a su vez parte del OmniShotCut original desarrollado por el grupo uva-cv-lab. No es un modelo generativo de lenguaje: es un modelo de vision por computador especializado en segmentar video en planos.

El modelo resuelve un problema concreto de postproduccion y pipeline de video: detectar de forma automatica las fronteras entre planos (cortes duros y transiciones) sin intervencion manual. La particularidad de esta variante es que esta disenada para funcionar como modelo primario dentro de un esquema de dos etapas, emparejado con un verificador FP32 separado que corrige los cortes. Segun la model card, el uso aislado de los pesos W8 altera los cortes detectados en la pelicula de referencia, por lo que la pareja primario W8 + verificador FP32 es obligatoria para reproducir los resultados.

La relevancia practica esta en el despliegue: el primario W8 ocupa 54,3 MB frente a los 107,7 MB del FP16, y la instalacion completa de los dos modelos suma 261,8 MB, lo que permite ejecutar la deteccion en el Neural Engine de equipos Apple sin depender de GPU dedicadas. El par reproduce los 219 cortes de referencia sobre tres clips de Blender Foundation verificados por checksum.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision para deteccion de cortes de plano, empaquetado Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de video, no texto) |
| Tipos de cuantizacion | pesos INT8 (W8) en el primario; verificador FP32 separado |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodel para Neural Engine) |

Datos adicionales: tamano del primario 54,3 MB; FP16 equivalente 107,7 MB; instalacion completa (primario + verificador) 261,8 MB; tamano del repo 0,1 GB.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de la red (tipo de backbone, capas, mecanismo de atencion). Lo que si se documenta es el esquema de despliegue: un modelo primario que propone cortes de plano y un verificador FP32 independiente que valida o corrige esas propuestas. Esta variante W8 es una conversion weight-only del primario FP16, es decir, solo se cuantizan los pesos a INT8 sin reentrenamiento ni ajuste fino posterior.

No se especifican en la informacion proporcionada los datos de entrenamiento del modelo original (numero de clips, composicion del dataset, si hubo etapas de ajuste). La validacion reportada se hizo sobre tres clips de Blender Foundation con checksums coincidentes, que son CC BY 3.0 y no se incluyen en el repositorio. La aplicacion de referencia esta fijada al commit bda248c03b5daa0deb9310f1d277b8e2eca02a06 del paquete Swift OmniShotCutCoreML.

## Capacidades

- Deteccion de fronteras de plano en video (cortes duros y transiciones) sobre secuencias de video de entrada.
- Funcionamiento en modo verificador: el primario W8 genera propuestas y el verificador FP32 las refina, reproduciendo los 219 cortes de referencia en los fixtures de prueba.
- Ejecucion en el Neural Engine de Apple Silicon mediante Core ML, con seleccion de unidades de computo (ANE) en la CLI.
- Integracion con el paquete Swift OmniShotCutCoreML y su CLI `omnishotcut`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision aplicada a video.

## Casos de uso

- Segmentacion automatica de material rodado en postproduccion: el modelo detecta los puntos de corte de un clip para generar una lista de planos que alimente el editor o el sistema de gestion de medios, evitando el marcado manual.
- Indexacion y catalogacion de archivos de video: al conocer las fronteras de plano se pueden generar miniaturas y metadatos por plano para busquedas y archivado en bibliotecas de contenido.
- Preprocesado para pipelines de analisis de video: la deteccion de cortes sirve como etapa previa a deteccion de objetos, reconocimiento de escenas o subtitulado, delimitando unidades de analisis coherentes.
- Construccion de resumenes y trailers automatizados: los limites de plano permiten seleccionar segmentos completos sin cortar a mitad de una toma, base para montajes automaticos.
- Herramientas de control de calidad en emision: verificacion de que los cortes de un master coinciden con la escaleta o el EDL esperado, comparando la salida del modelo con la referencia.
- Aplicaciones de escritorio o moviles en macOS/iOS: al pesar 54,3 MB el primario y ejecutarse en el Neural Engine, puede integrarse en apps nativas de edicion sin servidor ni GPU dedicada.
- Deteccion de cortes en ingesta de video a gran escala en equipos Apple: el bajo consumo de memoria permite procesar lotes de clips en un Mac sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (tipo F1 de deteccion de cortes, precision/recall sobre datasets publicos) en la informacion disponible. La unica metrica reportada es de validacion funcional:

| Prueba | Resultado |
|---|---|
| Cortes de referencia reproducidos (3 clips Blender, checksums coincidentes) | 219 de 219 |
| Tamano del primario W8 | 54,3 MB |
| Tamano del primario FP16 | 107,7 MB |
| Instalacion completa (primario + verificador) | 261,8 MB |
| Tiempo de pelicula completa | medido con tres repeticiones locales en Apple Silicon (valor no publicado) |

## Requisitos de hardware

- Ejecucion prevista en Apple Silicon con Neural Engine; el primario W8 esta pensado para `--compute-units ane`.
- Memoria: el primario ocupa 54,3 MB y el verificador FP32 completa la instalacion hasta 261,8 MB, por lo que cabe holgadamente en cualquier Mac con Apple Silicon (incluso configuraciones de 8 GB de memoria unificada).
- GPU dedicadas (A100, H100, RTX 4090): no aplica; el modelo esta empaquetado en Core ML y no se distribuye en formato para CUDA.
- Opciones de despliegue: Core ML a traves del paquete Swift OmniShotCutCoreML y su CLI `omnishotcut`; descarga de pesos con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: la model card menciona mediciones de tiempo de pelicula completa con tres repeticiones locales en Apple Silicon, pero no publica las cifras concretas.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Esquema | Licencia | Notas |
|---|---|---|---|---|---|
| OmniShotCut v1.5 Core ML W8 (este) | Core ML INT8 | 54,3 MB primario | Primario W8 + verificador FP32 | MIT | Requiere el verificador para reproducir cortes |
| OmniShotCut v1.5 Core ML FP16 (starkdmi) | Core ML FP16 | 107,7 MB primario | Primario FP16 + verificador FP32 | no disponible | Version de referencia sin cuantizar |
| OmniShotCut v1.5 original (uva-cv-lab) | no disponible | no disponible | no disponible | no disponible | Modelo base del que derivan las conversiones Core ML |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la validacion funcional de los 219 cortes.

## Limitaciones y advertencias

- El uso aislado del primario W8 altera los cortes detectados en la pelicula de referencia; es obligatorio emparejarlo con el verificador FP32 para obtener resultados correctos.
- La validacion se limita a tres clips de Blender Foundation; no hay evidencia publicada sobre su comportamiento en otros tipos de contenido (deportes, animacion, material con transiciones suaves, etc.).
- Es un modelo de vision especializado: no procesa texto, no admite prompts y no tiene capacidades generativas ni de razonamiento.
- No se documentan sesgos especificos, pero al ser un detector entrenado sobre un dataset no descrito, puede tener un rendimiento desigual segun el tipo de plano, la iluminacion o el ritmo de montaje.
- Riesgo de falsos positivos y negativos en transiciones graduales (fundidos, encadenados) no cuantificado en la informacion disponible.
- Dependencia de la plataforma: requiere Apple Silicon y Core ML; no es portable a entornos CUDA sin reconversion.
- La licencia MIT permite uso comercial, pero el modelo base original y el verificador tienen sus propias condiciones que conviene revisar antes de desplegar en produccion.
- El repositorio tiene muy pocas descargas (9) y ningun like, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode
- Modelo base FP16: https://huggingface.co/starkdmi/OmniShotCut-v1.5-coreml-fp16
- Verificador FP32: https://huggingface.co/starkdmi/OmniShotCut-v1.5-coreml-fp32
- Modelo original: https://huggingface.co/uva-cv-lab/OmniShotCut_v1.5
- Repositorio Swift / CLI: https://github.com/starkdmi/OmniShotCutCoreML
- Definicion de referencia (commit fijado): https://github.com/starkdmi/OmniShotCutCoreML/tree/bda248c03b5daa0deb9310f1d277b8e2eca02a06
