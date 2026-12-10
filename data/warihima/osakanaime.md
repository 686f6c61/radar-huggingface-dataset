# WariHima/OsakanaIME

## Resumen

OsakanaIME es un sistema de conversion de entrada (IME, *Input Method Editor*) para japones desarrollado por WariHima. No se trata de un modelo de lenguaje generativo al uso, sino de un componente de conversion de kana a kanji que combina un modelo ModernBERT entrenado para clasificacion con un diccionario en formato MeCab derivado de Mozc y la libreria de busqueda Vibrato. El objetivo es transformar cadenas de hiragana en candidatos de conversion (kanji, texto mixto o la propia entrada) dentro de un flujo de escritura interactivo.

El modelo de clasificacion se entrena sustituyendo los kanjis del corpus japones de Wikipedia por sus lecturas en kana, de modo que aprende a predecir que tipo de conversion corresponde a una secuencia de hiragana dada. El sistema completo se integra en fcitx5 como motor de entrada, y el autor indica que lo usa de forma personal. Es relevante por su enfoque hibrido: un clasificador neuronal ligero combinado con un diccionario lexical clasico, en lugar de un unico modelo generativo.

La ficha se basa exclusivamente en la model card publicada, que es muy escueta en cuanto a especificaciones numericas. El repositorio ocupa 1,2 GB y contiene pesos en ONNX y safetensors, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (clasificacion de secuencias) combinado con diccionario MeCab y Vibrato |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (unico idioma descrito en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El nucleo es un modelo ModernBERT configurado para una tarea de clasificacion: dada una cadena de entrada en hiragana, decide a que categoria de conversion pertenece (kanji, texto mixto con kanji o la propia entrada sin cambios). Este clasificador se combina con un diccionario en formato MeCab generado a partir del diccionario de sistema de Mozc y de los diccionarios mozcdic-ut, y con la libreria Vibrato (con bindings de Python) para la busqueda de candidatos.

El entrenamiento del clasificador se realizo sobre el dataset OmniAICreator/Japanese-Wikipedia-202506. El procedimiento descrito consiste en unir el diccionario UT, recopilar las lecturas con multiples candidatos, y sustituir los kanjis del corpus de Wikipedia por sus lecturas en kana para generar los pares de entrenamiento. No se detallan el numero de tokens, la composicion exacta del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO. Tampoco se especifican hiperparametros ni el tamano concreto del modelo ModernBERT empleado.

## Capacidades

- Conversion de hiragana a kanji y a texto mixto con kanji dentro de un flujo de escritura.
- Clasificacion de la intencion de conversion (kanji, mixto o sin cambios) mediante ModernBERT.
- Busqueda de candidatos de conversion en diccionarios derivados de Mozc y mozcdic-ut.
- Integracion como motor de entrada en fcitx5.
- Uso local en Python, con pesos disponibles en ONNX y safetensors.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Escritura diaria en japones en Linux: el motor se integra en fcitx5 y permite convertir hiragana a kanji mientras se escribe, sustituyendo o complementando a Mozc en el escritorio.
- Entrada de texto en aplicaciones de escritorio: al funcionar como IME del sistema, sirve para cualquier aplicacion que reciba entrada de teclado (editores, navegadores, terminales).
- Procesamiento por lotes de texto en kana: el clasificador puede ejecutarse en Python para decidir la conversion de cadenas de hiragana en pipelines de normalizacion o preprocesado de corpus japoneses.
- Prototipado de motores de entrada: el codigo del nucleo esta escrito en Python, lo que facilita experimentar con variantes del clasificador o del diccionario antes de portar a C.
- Investigacion sobre conversion kana-kanji: la combinacion de un clasificador neuronal con un diccionario lexical sirve como base para comparar enfoques hibridos frente a modelos puramente generativos.
- Despliegue en entornos con recursos limitados: al tratarse de un clasificador ModernBERT y no de un modelo generativo grande, el coste de inferencia es bajo comparado con un LLM, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un clasificador ModernBERT, la huella deberia ser muy inferior a la de un modelo generativo, pero el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el tamano del clasificador sugiere que podria ejecutarse en CPU, pero no hay datos oficiales.
- Opciones de despliegue: Python con Vibrato, pesos ONNX y safetensors, integracion con fcitx5. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OsakanaIME | Clasificador ModernBERT + diccionario MeCab/Vibrato | no disponible | Apache 2.0 | Hugging Face (ONNX, safetensors) |
| Mozc | Motor de conversion basado en reglas y diccionario | no aplica | BSD (proyecto de Google) | Codigo abierto |
| Anthy | Motor de conversion kana-kanji | no aplica | GPL/LGPL | Codigo abierto |

No se dispone de datos de rendimiento comparativo entre OsakanaIME y estos sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al entrenarse sobre Wikipedia en japones, puede heredar los sesgos de ese corpus.
- Riesgo de conversion incorrecta o de candidatos ausentes cuando la entrada no aparece en los diccionarios utilizados.
- El sistema esta disenado unicamente para japones; no se documenta soporte multilingue.
- La licencia del codigo es Apache 2.0, pero los diccionarios incorporados tienen licencias diversas (CC BY-SA, GPL v2 o posterior, dominio publico, Apache 2.0). El uso comercial debe revisar la compatibilidad de cada diccionario, en particular los sujetos a GPL y CC BY-SA.
- El proyecto esta en fase temprana (el autor menciona que el nucleo esta en Python y que pretende portarlo a C), por lo que la estabilidad y el rendimiento en produccion no estan garantizados.
- No se publican metricas de calidad de conversion ni de latencia, lo que dificulta evaluar su idoneidad frente a Mozc en entornos productivos.
- El numero de descargas (19) y de likes (0) es muy bajo, lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WariHima/OsakanaIME
- python-vibrato: https://github.com/daac-tools/python-vibrato
- mozcpy: https://github.com/ikegami-yukino/mozcpy
- mecab-as-kkc: https://github.com/ikegami-yukino/mecab-as-kkc
- Diccionario de sistema de Mozc: https://github.com/google/mozc/tree/master/src/data/dictionary_oss
- mozcdic-ut-jawiki: https://github.com/utuhiro78/mozcdic-ut-jawiki
- mozcdic-ut-edict2: https://github.com/utuhiro78/mozcdic-ut-edict2
- mozcdic-ut-personal-names: https://github.com/utuhiro78/mozcdic-ut-personal-names
- mozcdic-ut-sudachidict: https://github.com/utuhiro78/mozcdic-ut-sudachidict
- mozcdic-ut-place-names: https://github.com/utuhiro78/mozcdic-ut-place-names
- mozcdic-ut-neologd: https://github.com/utuhiro78/mozcdic-ut-neologd
- mozcdic-ut-skk-jisyo: https://github.com/utuhiro78/mozcdic-ut-skk-jisyo
