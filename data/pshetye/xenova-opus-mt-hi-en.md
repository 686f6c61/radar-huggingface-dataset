# pshetye/Xenova-opus-mt-hi-en

## Resumen

`pshetye/Xenova-opus-mt-hi-en` es una copia sin modificaciones del modelo `Xenova/opus-mt-hi-en`, un modelo de traduccion automatica hindi-ingles derivado de la familia OPUS-MT de Helsinki-NLP y convertido a formato ONNX por Xenova (Joshua Lochner) para su uso con Transformers.js. El repositorio lo mantiene el usuario `pshetye` como espejo para que la plataforma TinyBench.Tools pueda descargar los ficheros de forma fiable, verificandolos con SHA-256.

El modelo original pertenece a la familia MarianMT, una arquitectura transformer encoder-decoder entrenada especificamente para traduccion. Este checkpoint concreto cubre la direccion hindi a ingles y se distribuye unicamente en formato ONNX cuantizado, lo que lo hace apto para inferencia en navegador o en entornos con recursos limitados.

Es relevante porque ejemplifica el ecosistema de modelos de traduccion ligeros y desplegables en el cliente (edge), con licencia Apache-2.0 y un tamano de repositorio de aproximadamente 0,1 GB. No obstante, al tratarse de un espejo de un modelo ya existente, no aporta mejoras tecnicas respecto al original y su interes es fundamentalmente operativo (reproducibilidad y disponibilidad).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (encoder y decoder merged) |
| Idiomas soportados | hindi (origen), ingles (destino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo es un MarianMT, la arquitectura de traduccion neuronal desarrollada por el grupo de investigacion de la Universidad de Helsinki (Helsinki-NLP) y adoptada ampliamente en la libreria Transformers. Se compone de un encoder y un decoder transformer con atencion multi-cabeza, disenados especificamente para tareas de traduccion automatica. La variante aqui distribuida esta exportada a ONNX y cuantizada, con dos ficheros separados: el encoder (50,9 MB) y el decoder con atencion fusionada (58,2 MB).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo original de Helsinki-NLP se entrena habitualmente sobre corpus paralelos de OPUS, pero este dato no se confirma en la documentacion disponible. La innovacion tecnica destacable es la conversion a ONNX cuantizado para permitir inferencia en navegador mediante Transformers.js, con verificacion de integridad por SHA-256 en cada fichero.

## Capacidades

- Traduccion automatica de hindi a ingles, en una unica direccion.
- Generacion de texto condicionada a la tarea de traduccion (seq2seq).
- Ejecucion en navegador o en entornos JavaScript mediante Transformers.js y ONNX Runtime Web.
- Inferencia ligera gracias a la cuantizacion de los pesos ONNX.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del par hindi-ingles.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Traduccion de contenido hindi a ingles en aplicaciones web: el modelo puede integrarse en el navegador con Transformers.js para traducir articulos, comentarios o mensajes sin enviar datos a un servidor, gracias a su formato ONNX cuantizado.
- Localizacion de interfaces de usuario: traduccion de cadenas y textos cortos de hindi a ingles en pipelines de build o en el propio cliente, aprovechando el reducido tamano del repositorio (0,1 GB).
- Preprocesamiento de datos para NLP: conversion de corpus hindi a ingles antes de alimentar modelos de analisis de sentimiento, clasificacion o busqueda, en entornos con recursos limitados.
- Traduccion en dispositivos edge: despliegue en navegadores, extensiones o aplicaciones Electron donde no es viable ejecutar un modelo grande, gracias a la cuantizacion ONNX.
- Moderacion de contenido multilingue: traduccion de mensajes en hindi a ingles para aplicar clasificadores de toxicidad entrenados en ingles.
- Prototipado rapido de sistemas de traduccion: uso como linea base en experimentos academicos o demos, con la ventaja de una licencia Apache-2.0 permisiva para uso comercial.
- Verificacion de integridad en pipelines de datos: el repositorio incluye hashes SHA-256 de cada fichero, lo que facilita su uso en entornos que requieren reproducibilidad estricta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en formato ONNX cuantizado (los pesos suman aproximadamente 109 MB entre encoder y decoder).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En caso de usar GPU, cualquier tarjeta con al menos 2 GB de memoria es suficiente (GTX 1050, RTX 3050, etc.).
- Cabe en cualquier GPU de consumo e incluso en navegadores y dispositivos moviles.
- Opciones de despliegue: Transformers.js (navegador/Node.js), ONNX Runtime (Web, CPU, CUDA), y potencialmente servidores de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo cuantizado de ~109 MB, se espera una latencia baja en CPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| pshetye/Xenova-opus-mt-hi-en | no disponible | no disponible | hi-en | Apache-2.0 | ONNX cuantizado |
| Helsinki-NLP/opus-mt-hi-en | no disponible | no disponible | hi-en | Apache-2.0 (habitual en OPUS-MT) | PyTorch/safetensors |
| Xenova/opus-mt-hi-en (original) | no disponible | no disponible | hi-en | Apache-2.0 | ONNX cuantizado |
| Otros modelos de traduccion hi-en (p. ej. IndicTrans2) | no disponible | no disponible | multi (incluye hi-en) | variable | variable |

La comparativa se limita a variantes del mismo modelo o familia, ya que no se dispone de datos de rendimiento para establecer comparaciones cuantitativas con alternativas. La diferencia principal entre este repositorio y el original de Xenova es unicamente la ubicacion y el proposito de espejo; los ficheros son identicos byte a byte.

## Limitaciones y advertencias

- Es una copia sin modificaciones: no incorpora mejoras, correcciones ni actualizaciones respecto al modelo original.
- Solo traduce en la direccion hindi a ingles; no soporta la direccion inversa.
- Al estar cuantizado, puede presentar una ligera perdida de calidad frente a la version en precision completa, aunque no se documenta su magnitud.
- Riesgo de alucinacion y de traducciones inexactas en textos especializados, dominios tecnicos o lenguaje coloquial, comun en modelos de traduccion de este tamano.
- No se documentan sesgos especificos, pero los modelos de traduccion entrenados en corpus web pueden reflejar sesgos de genero, culturales o dialectales.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda conservar los avisos de licencia y atribucion del modelo original.
- No se dispone de informacion sobre la longitud maxima de contexto ni sobre el comportamiento con secuencias largas.
- El modelo esta pensado para inferencia en navegador; su integracion en servidores de produccion a gran escala requeriria evaluacion adicional de latencia y throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pshetye/Xenova-opus-mt-hi-en
- Modelo original (Xenova): https://huggingface.co/Xenova/opus-mt-hi-en/tree/99853100ed9d932987a6816e8cf7b1b6742a6116
- Plataforma TinyBench.Tools: https://tinybench.tools
- Familia OPUS-MT (Helsinki-NLP): no disponible en la informacion proporcionada
- Documentacion de Transformers.js: no disponible en la informacion proporcionada
