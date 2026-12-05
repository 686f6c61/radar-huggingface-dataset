# OptimaMT/de-es

## Resumen

OptimaMT/de-es es una reexportacion optimizada del modelo de traduccion automatica aleman-espanol de OPUS-MT (Universidad de Helsinki), distribuida como copia directa de Xenova/opus-mt-de-es en la revision `d339419ee3bd`. El autor, OptimaMT, ha regenerado unicamente el fichero `onnx/decoder_model_merged_quantized.onnx` aplicando el modo rapido de ONNX Runtime (`disable_quant_qdq = 1`) y desplazando la proyeccion de salida del decodificador fuera de sus dos ramas. El resto de ficheros son identicos byte a byte al original.

El modelo es un MarianMT encoder-decoder clasico para traduccion de texto, empaquetado en formato ONNX para su uso con transformers.js y con ONNX Runtime. No incorpora cambios en los pesos ni en el vocabulario: genera exactamente los mismos tokens que el modelo base, segun declara el autor, verificado sobre FLORES-200 devtest.

La relevancia practica esta en el ahorro de memoria y el aumento de velocidad en inferencia sobre CPU: tras la carga, el consumo pasa de 516 a 278 MiB en Linux (-46 %) y de 493 a 254 MiB en Windows (-48 %), con una mejora de velocidad declarada de 2,3-2,5x en modo rapido. Esta pensado para despliegues ligeros en navegador, escritorio y entornos sin GPU, como el traductor de pantalla OpenCircle, que lo distribuye desde su version v0.1.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (q8 en el ejemplo de uso); fichero `decoder_model_merged_quantized.onnx` |
| Idiomas soportados | aleman (de), espanol (es) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (transformers.js / ONNX Runtime) |
| Vocabulario | 61.301 tokens |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Xenova/opus-mt-de-es (rev. `d339419ee3bd`) |
| Version de ONNX Runtime probada | 1.31.1, CPU, 4 hilos |

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder de tipo MarianMT, la arquitectura empleada por la familia OPUS-MT de la Universidad de Helsinki para traduccion automatica neuronal. El modelo original fue entrenado por Helsinki-NLP sobre datos paralelos de OPUS; esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La innovacion de esta distribucion no afecta al entrenamiento sino al grafo de inferencia. Concretamente, se ha reconstruido el decodificador fusionado cuantizado aplicando `disable_quant_qdq = 1` en ONNX Runtime, que activa el modo rapido de ejecucion, y se ha movido la proyeccion de salida del decodificador fuera de sus dos ramas (cambio solo de grafo, sin tocar pesos). El resultado son los mismos tokens que el modelo de referencia con menor huella de memoria y mayor velocidad. El resto de artefactos del repositorio son copia byte a byte del export de Xenova.

## Capacidades

- Traduccion de texto aleman a espanol, unica tarea del modelo (pipeline `translation`).
- Generacion determinista en modo greedy, con salida equivalente al modelo base.
- Ejecucion en navegador y en Node.js mediante transformers.js.
- Ejecucion en Python mediante ONNX Runtime, sentencepiece y numpy (script `translate.py` incluido en el repositorio del proyecto).
- Inferencia en CPU sin necesidad de GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada estrictamente al par de-de es; no traduce otros idiomas.

## Casos de uso

- Traduccion de pantalla en escritorio: integrado en OpenCircle para Windows y Linux, traduce texto aleman visible en pantalla al espanol en tiempo real; el bajo consumo tras la carga (254-278 MiB) permite mantenerlo residente junto a otras aplicaciones.
- Traduccion en el navegador sin backend: al ejecutarse con transformers.js y ONNX, puede desplegarse como parte de una extension o web app que traduzca contenido aleman localmente, sin enviar texto a un servidor.
- Traduccion de documentacion tecnica alemana: adecuado para procesar manuales, README y notas de version en lotes sobre CPU, con throughput suficiente para volumenes moderados.
- Preprocesado en pipelines de NLP: traduccion previa al espanol de corpus alemanes antes de aplicar analisis de sentimiento, clasificacion o extraccion de entidades en espanol.
- Atencion al cliente en soporte bilingue: traduccion de tickets o correos en aleman a espanol para agentes que solo trabajan en castellano, con despliegue local por motivos de privacidad.
- Traduccion de subtitulos y transcripciones: conversion de subtitulos SRT o transcripciones alemanas a espanol en herramientas de escritorio, aprovechando la inferencia en CPU y el bajo uso de memoria.
- Prototipado y evaluacion de traduccion: base ligera para comparar calidad de traduccion en experimentos academicos o pruebas A/B sin coste de GPU.

## Benchmarks y rendimiento

Evaluacion declarada por el autor sobre FLORES-200 devtest (1.012 frases), decodificacion greedy, ONNX Runtime 1.31.1 en CPU con 4 hilos:

| Metrica | Valor |
|---|---|
| BLEU | 20,88 |
| chrF | 49,83 |
| Tokens identicos al modelo base | si |

Consumo de memoria tras la carga:

| Configuracion | Linux | Windows |
|---|---:|---:|
| `disable_quant_qdq = 1` | 516 → 278 MiB (-46 %) | 493 → 254 MiB (-48 %) |
| Valores por defecto de ONNX Runtime | 277 → 217 MiB (-22 %) | 193 → 165 MiB (-14 %) |

El autor declara una mejora de velocidad de 2,3-2,5x en modo rapido. No se han publicado resultados comparativos con otros modelos de traduccion en la informacion disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia esta pensada para CPU.
- Memoria RAM estimada tras la carga: 254-278 MiB en modo rapido; 165-217 MiB con los valores por defecto de ONNX Runtime.
- GPU recomendadas: no aplica; el modelo esta optimizado para CPU. Cualquier GPU compatible con ONNX Runtime podria ejecutarlo, pero no es el escenario objetivo.
- Cabe en cualquier equipo de consumo, incluidos portatiles modestos y navegadores, dado el reducido tamano del repositorio (0,1 GB).
- Opciones de despliegue: transformers.js (`@huggingface/transformers`), ONNX Runtime en Python (script `translate.py`), y en general cualquier runtime compatible con ONNX.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o tokens por segundo; solo la mejora relativa de 2,3-2,5x frente al export original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| OptimaMT/de-es | no disponible | no disponible | de, es | CC BY 4.0 | ONNX | Decodificador optimizado, -46/-48 % memoria, 2,3-2,5x mas rapido |
| Xenova/opus-mt-de-es | no disponible | no disponible | de, es | CC BY 4.0 | ONNX | Export de referencia; mismos tokens, mayor consumo |
| Helsinki-NLP/opus-mt-de-es | no disponible | no disponible | de, es | CC BY 4.0 | safetensors/PyTorch | Modelo original de OPUS-MT en PyTorch |

Los tres modelos comparten pesos y calidad de traduccion; las diferencias estan en el formato de distribucion y en las optimizaciones de inferencia. No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un unico par de idiomas (de-es); no traduce otras combinaciones.
- No dispone de datos publicados sobre sesgos; al ser un modelo de traduccion entrenado sobre corpus OPUS, puede heredar sesgos presentes en esos datos.
- Riesgo de alucinacion o traduccion infiel en textos muy especializados, jerga tecnica, nombres propios o frases fuera de dominio.
- Longitud de contexto no documentada; las frases largas pueden requerir segmentacion previa.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar a OPUS-MT (Universidad de Helsinki), el export de Xenova y la modificacion de OptimaMT.
- Solo se ha regenerado el decodificador fusionado cuantizado; cualquier otra variante de cuantizacion o precision usa los ficheros originales sin las optimizaciones descritas.
- La equivalencia de tokens se ha verificado sobre FLORES-200 en modo greedy; no se garantiza en otros modos de decodificacion (por ejemplo, beam search) ni en otros conjuntos de datos.
- Las cifras de velocidad y memoria proceden de pruebas del autor en CPU con 4 hilos; pueden variar segun hardware y configuracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OptimaMT/de-es
- Coleccion con los 51 pares de OptimaMT: https://huggingface.co/collections/OptimaMT/optimamt-lighter-opus-mt-onnx-models-6af228dc9cd91f015e56e869
- Repositorio del proyecto OptimaMT: https://github.com/AmerAlreyahi/OptimaMT
- Informe metodologico (REPORT.md): https://github.com/AmerAlreyahi/OptimaMT/blob/main/REPORT.md
- Script de traduccion en Python: https://github.com/AmerAlreyahi/OptimaMT/blob/main/scripts/translate.py
- Resultados interactivos: https://huggingface.co/spaces/OptimaMT/results
- OpenCircle (aplicacion que lo usa en produccion): https://github.com/AmerAlreyahi/OpenCircle
- Modelo base ONNX: https://huggingface.co/Xenova/opus-mt-de-es
- Modelo original OPUS-MT: https://huggingface.co/Helsinki-NLP/opus-mt-de-es
