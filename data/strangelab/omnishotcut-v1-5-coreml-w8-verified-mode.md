# strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode

## Resumen

OmniShotCut-v1.5-coreml-w8-verified-mode es una conversión a pesos INT8 (weight-only) del modelo OmniShotCut v1.5 en formato Core ML, orientada a la detección de cambios de plano (shot boundary detection) en vídeo sobre Apple Silicon. Lo publica el usuario strangelab y deriva del modelo base starkdmi/OmniShotCut-v1.5-coreml-fp16, que a su vez adapta el OmniShotCut_v1.5 original del grupo uva-cv-lab. No se trata de un modelo generativo de lenguaje, sino de un modelo de visión por computador especializado en segmentar vídeo por cortes de plano.

La relevancia de esta variante es puramente de eficiencia y despliegue: reduce el modelo primario de 107,7 MB (FP16) a 54,3 MB (W8), lo que permite ejecutarlo en la Neural Engine de los chips Apple (ANE) mediante el paquete Swift OmniShotCutCoreML. El autor advierte de que la conversión W8 en solitario modifica los cortes detectados respecto a la referencia, por lo que exige emparejarla con un verificador FP32 separado que restituye la precisión. Con ese par primario+verificador, el autor reporta 219/219 cortes y etiquetas de referencia reproducidos sobre tres clips de prueba de la Blender Foundation.

El repositorio ocupa 0,1 GB y la instalación completa de los dos modelos suma 261,8 MB. La licencia es MIT. No hay información sobre arquitectura interna, número de parámetros ni contexto, ya que la model card se centra exclusivamente en el proceso de cuantización y en las instrucciones de uso del CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión para detección de cortes de plano; red interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesa vídeo, no texto) |
| Tipos de cuantizacion | INT8 weight-only (W8); modelo base en FP16; verificador en FP32 |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete .mlpackage/.mlmodelc para Apple Silicon) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo original OmniShotCut_v1.5 ni sobre su proceso de entrenamiento (dataset, número de muestras, función de pérdida o técnicas de aumento de datos). La model card de esta variante solo documenta el proceso de conversión: una cuantización weight-only a INT8 del modelo primario FP16, manteniendo intacto el verificador FP32 original. No se menciona ningún reentrenamiento ni ajuste fino tras la cuantización.

La innovación técnica documentada es el esquema de dos etapas: un modelo primario ligero (W8, 54,3 MB) propone los cortes y un verificador FP32 separado valida y corrige las detecciones. El autor indica explícitamente que el W8 en solitario altera los cortes sobre la película de referencia, y que es el par primario+verificador el que alcanza la paridad con la referencia (219/219). La ejecución se delega a la Neural Engine mediante el flag `--compute-units ane` del CLI Swift.

## Capacidades

- Detección de cambios de plano (shot boundary detection) en vídeo: identifica cortes duros y asigna etiquetas a los planos detectados.
- Funcionamiento sobre Apple Silicon con aceleración por Neural Engine (ANE).
- Modo verificado: combinación de primario W8 con verificador FP32 para recuperar la precisión de referencia.
- Procesamiento de vídeo completo (la model card menciona mediciones de tiempo sobre película completa con tres repeticiones locales).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües; su alcance es exclusivamente la segmentación de vídeo.

## Casos de uso

- Indexación y segmentación de archivos audiovisuales: el modelo permite dividir una película o grabación larga en planos para generar índices navegables o capítulos, usando el par W8+FP32 para mantener la fidelidad de los cortes.
- Preprocesado para pipelines de edición automática: los cortes detectados sirven como entrada para herramientas de montaje, subtitulado o análisis escena a escena en flujos de postproducción.
- Detección de cortes en dispositivos Apple locales: al ejecutarse en la Neural Engine con un paquete de 54,3 MB, es viable integrarlo en aplicaciones macOS/iOS que procesen vídeo sin enviar material a la nube.
- Análisis de contenido para moderación o catalogación: la segmentación por planos facilita muestrear fotogramas clave y clasificar escenas en plataformas de vídeo.
- Herramientas de investigación en visión por computador: sirve como referencia reproducible (219 cortes y etiquetas sobre fixtures de Blender) para comparar detectores de shot boundaries.
- Automatización de control de calidad en archivos: verificar que una digitalización conserva la estructura de planos esperada comparando los cortes detectados con una referencia conocida.
- Extracción de keyframes para resúmenes o miniaturas: a partir de los límites de plano se seleccionan fotogramas representativos para generar previews.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de tamaño y una prueba de paridad sobre un conjunto de referencia, no benchmarks estándar de shot boundary detection (como F1 sobre ClipShots o RAI):

| Metrica | Resultado reportado |
|---|---|
| Tamano del modelo primario FP16 | 107,7 MB |
| Tamano del modelo primario W8 | 54,3 MB |
| Instalacion completa (W8 + verificador FP32) | 261,8 MB |
| Cortes y etiquetas de referencia reproducidos (con verificador) | 219/219 sobre tres fixtures de Blender |
| Cortes con W8 en solitario | alterados respecto a la referencia (sin cifra) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede aplicarlos a un modelo de este tipo.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine (ANE); el CLI se invoca con `--compute-units ane`.
- Huella en disco: 54,3 MB para el primario W8 y 261,8 MB para la instalación completa con verificador FP32.
- VRAM/memoria unificada: no se especifica cifra; por tamaño, el par completo cabe holgadamente en la memoria unificada de cualquier Mac con Apple Silicon.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este formato; el modelo es Core ML y está pensado para el stack de Apple.
- Despliegue: paquete Swift OmniShotCutCoreML (CLI `omnishotcut`) con los flags `--model` y `--verifier`; descarga vía `hf download`.
- Latencia y throughput: la model card menciona mediciones de tiempo sobre película completa con tres repeticiones locales, pero no publica las cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Verificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniShotCut-v1.5-coreml-w8-verified-mode (este) | Core ML INT8 W8 | 54,3 MB (primario) | Requiere FP32 aparte | MIT | Hugging Face (10 descargas) |
| starkdmi/OmniShotCut-v1.5-coreml-fp16 | Core ML FP16 | 107,7 MB | No indicado | no disponible | Hugging Face |
| starkdmi/OmniShotCut-v1.5-coreml-fp32 | Core ML FP32 | no disponible | Actúa como verificador | no disponible | Hugging Face |
| uva-cv-lab/OmniShotCut_v1.5 | Formato original (no Core ML) | no disponible | No aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá del recuento 219/219 y los tamaños indicados.

## Limitaciones y advertencias

- El W8 en solitario no reproduce los cortes de referencia; es obligatorio emparejarlo con el verificador FP32 para obtener resultados fiables.
- La validación se limita a tres fixtures de la Blender Foundation (CC BY 3.0); no hay evidencia publicada sobre otros dominios de vídeo (deportes, vigilancia, animación no Blender, etc.).
- No hay información sobre sesgos, tasa de alucinación (no aplica en sentido generativo) ni comportamiento en vídeos con transiciones graduales, fundidos o movimiento rápido de cámara.
- El modelo está atado al ecosistema Core ML y Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 sin reconversión.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo original uva-cv-lab/OmniShotCut_v1.5 y de los pesos FP16 de los que deriva, no documentada aquí.
- El repositorio tiene muy poca tracción (10 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantía de mantenimiento.
- No se documentan requisitos de versión mínima de macOS/iOS ni de Core ML para el paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/OmniShotCut-v1.5-coreml-w8-verified-mode
- Modelo base FP16: https://huggingface.co/starkdmi/OmniShotCut-v1.5-coreml-fp16
- Verificador FP32: https://huggingface.co/starkdmi/OmniShotCut-v1.5-coreml-fp32
- Modelo original: https://huggingface.co/uva-cv-lab/OmniShotCut_v1.5
- Repositorio del CLI Swift: https://github.com/starkdmi/OmniShotCutCoreML
- Definición de referencia (commit fijado): https://github.com/starkdmi/OmniShotCutCoreML/tree/bda248c03b5daa0deb9310f1d277b8e2eca02a06
