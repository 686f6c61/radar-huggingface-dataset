# Suarify/kucing-tts-danial-expression-0.2

## Resumen

Kucing TTS Danial Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo (codigo `ms`) publicado por Suarify el 29 de noviembre de 2026. Es una variante del modelo Kucing TTS con la voz "Danial", ampliada con etiquetas de estilo y de eventos que modifican la prosodia de la locucion. El modelo se distribuye como un unico grafo ONNX cuantizado de 8.462.021 bytes (8,46 MB), lo que lo hace apto para inferencia en navegador (WebGPU) y en entornos con recursos muy limitados.

La caracteristica diferencial de esta version es el control expresivo mediante etiquetas entre corchetes: diez etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`) y cuatro de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`). Segun la model card, los estilos aplican multiplicadores fijos de tono, volumen y velocidad antes del vocoder, no una emocion actuada; los eventos insertan clips cortos con la voz de Danial.

La version 0.2 se centra en compatibilidad WebGPU con pesos identicos a la 0.1. El modelo se publica bajo licencia Apache-2.0 y no tiene benchmarks de CER ni puntuaciones de escucha publicadas para las variantes expresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX cuantizado con vocoder; se infiere una tuberia TTS de dos etapas segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo TTS por frase, no de contexto extendido) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: la model card solo indica que es una variante TTS con voz "Danial" dentro del proyecto Kucing TTS, distribuida como un grafo ONNX cuantizado que aplica etiquetas de estilo y eventos. No se han publicado datos sobre tipo de red (transformer, difusion, VITS u otra), numero de parametros, tokens de entrenamiento, composicion del dataset ni si hubo etapas de ajuste tipo RLHF o DPO.

La innovacion tecnica documentada es el mecanismo de control expresivo: las etiquetas de estilo modifican el tono, la intensidad y la velocidad del habla mediante multiplicadores fijos aplicados antes del vocoder, y las etiquetas de evento insertan clips cortos generados con la voz de Danial. La version 0.2 introduce un grafo compatible con WebGPU manteniendo los pesos de la version 0.1.

## Capacidades

- Sintesis de voz en malayo con la voz "Danial".
- Uso mediante la libreria `kucing` (clase `Kucing`), cargando el archivo `onnx/model_quantized.onnx`.
- Control de estilo mediante etiquetas: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Insercion de eventos vocales: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Ejecucion en navegador con WebGPU gracias al grafo compatible de la version 0.2.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Narracion divulgativa en malayo con cambios de tono: se alternan etiquetas como `[tenang]` y `[gembira]` entre frases para marcar transiciones de registro sin grabar locuciones adicionales.
- Prototipado de asistentes de voz en web: el grafo ONNX compatible con WebGPU permite probar sintesis en el propio navegador, sin infraestructura de servidor, con un modelo de 8,46 MB.
- Audiolibros y contenido educativo: el control de velocidad y volumen mediante estilos permite adaptar la locucion a secciones explicativas o dramaticas dentro de un mismo texto en malayo.
- Anuncios y avisos con enfasis emocional: etiquetas como `[terkejut]` o `[marah]` permiten generar avisos con carga expresiva para demos, podcasts o material de formacion.
- Accesibilidad y lectura de contenido: conversion de texto en malayo a voz para lectores de pantalla o articulos en entornos con pocos recursos, dado el reducido tamano del artefacto.
- Generacion de clips de reaccion: las etiquetas de evento (`[ketawa]`, `[nangis]`, `[tercungap]`) permiten insertar breves vocalizaciones con la misma voz dentro de una locucion continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una puntuacion de CER ni una evaluacion de escucha publicada para las variantes expresivas.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que el consumo de memoria esperado es muy bajo.
- GPU recomendadas: no disponible. El modelo esta pensado para ejecucion compatible con WebGPU, lo que abarca tarjetas de gama media y alta en navegador; no se publican modelos especificos.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; por el tamano del grafo cuantizado es razonable esperar ejecucion en CPU y en GPU de consumo, aunque el fabricante no lo confirma.
- Opciones de despliegue: libreria `kucing` (Python) y ejecucion ONNX/WebGPU en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo TTS de este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de TTS en malayo ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El control expresivo se basa en multiplicadores fijos de tono, volumen y velocidad, no en emocion actuada; el resultado puede sonar mecanico en estilos extremos.
- No hay puntuaciones objetivas de calidad (CER) ni evaluacion de escucha para las variantes expresivas, por lo que la calidad percibida no esta cuantificada.
- El modelo solo cubre malayo (`ms`); no se documenta soporte de otros idiomas.
- Riesgo de alucinacion no aplica en sentido estricto al ser TTS, pero la pronunciacion de texto fuera del dominio de entrenamiento puede degradarse.
- Se trata de voz sintetica: la model card pide indicar explicitamente su uso como tal al emplear los audios.
- Licencia Apache-2.0 sin garantia: el modelo y sus salidas se entregan "AS IS", sin garantia expresa ni implicita ni cobertura de responsabilidad por parte de Suarify.
- No se documentan sesgos conocidos, pero al derivar de un unico hablante la variedad vocal es limitada.
- Repositorio con 93 descargas y 0 likes en el momento de la consulta; sin pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-danial-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
