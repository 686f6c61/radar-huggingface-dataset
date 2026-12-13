# Suarify/kucing-tts-seri-expression-0.2

## Resumen

Kucing TTS: Seri Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, publicado bajo licencia Apache-2.0. Forma parte de la familia Kucing TTS y se distribuye como un grafo ONNX cuantizado de 8,46 MB (8.462.021 bytes), lo que lo convierte en un modelo extremadamente ligero orientado a inferencia en navegador o en dispositivos con recursos limitados. La innovacion principal de esta variante es la incorporacion de etiquetas de expresion en malayo que modifican tono, volumen y velocidad del habla antes del vocoder, junto con etiquetas de eventos que insertan clips cortos con la voz de Seri.

El modelo resuelve el problema de generar habla expresiva en malayo sin necesidad de un pipeline pesado: el usuario intercala etiquetas como `[sedih]` o `[ketawa]` en el texto y el modelo ajusta la prosodia o inserta el evento correspondiente. Es relevante ahora porque los modelos TTS pequenos y desplegables en WebGPU son escasos para idiomas de bajos recursos como el malayo, y porque la version 0.2 introduce compatibilidad con WebGPU manteniendo los pesos de la version 0.1.

La informacion disponible no detalla la arquitectura interna, el numero de parametros ni los datos de entrenamiento; unicamente se especifica el tamano del artefacto ONNX, el idioma (ms) y la licencia. La model card advierte que no se han publicado puntuaciones CER ni resultados de pruebas de escucha para las variantes con expresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con vocoder; grafo ONNX cuantizado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo cuantizado en ONNX (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo. La model card indica que se trata de un modelo de texto a voz con un componente vocoder, y que las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad antes de dicho vocoder; no son emociones actuadas de forma generativa, sino transformaciones de prosodia predefinidas. Las etiquetas de evento insertan clips cortos pregrabados o sintetizados con la voz de Seri.

No se han publicado datos sobre el corpus de entrenamiento, el numero de tokens o horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La version 0.2 mantiene los pesos de la 0.1 y solo cambia el grafo para ser compatible con WebGPU, segun la propia model card.

## Capacidades

- Sintesis de voz en malayo (ms) a partir de texto.
- Etiquetas de estilo que modifican tono, volumen y velocidad: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Etiquetas de evento que insertan clips de voz cortos: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Inferencia mediante ONNX Runtime, con grafo compatible con WebGPU en la version 0.2.
- Uso a traves de la libreria `kucing` de Python.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente TTS.

## Casos de uso

- Narracion de contenido en malayo para audiolibros o articulos: el modelo permite intercalar etiquetas de estilo para dar variedad prosodica a parrafos largos sin cambiar de modelo ni de pipeline.
- Generacion de voces para asistentes conversacionales en malayo: al ser un ONNX de 8,46 MB, puede ejecutarse en el navegador o en el dispositivo del usuario, reduciendo la latencia y la dependencia de servidores.
- Prototipado rapido de interfaces de voz: la API de una linea (`Kucing('onnx/model_quantized.onnx')`) permite integrar TTS en demos y pruebas de concepto con muy poco codigo.
- Accesibilidad: lectura en voz alta de contenido web o aplicaciones para usuarios con discapacidad visual en malayo, con posibilidad de marcar estados de animo en el texto.
- Contenido para redes sociales y videojuegos: las etiquetas de evento (`[ketawa]`, `[nangis]`, `[tercungap]`) permiten generar reacciones vocales cortas en dialogos de personajes sin grabar actores.
- Educacion de idiomas: generacion de frases de ejemplo con distintos estados emocionales para practicar la entonacion del malayo.
- Despliegue en entornos con recursos limitados: al ser un artefacto de menos de 9 MB, es viable en dispositivos embebidos o en aplicaciones web que no pueden cargar modelos de cientos de megabytes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha publicado ninguna puntuacion CER ni prueba de escucha para las variantes con expresion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el artefacto ONNX pesa 8,46 MB y no se documentan requisitos adicionales.
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; la version 0.2 esta disenada para ser compatible con WebGPU, por lo que puede ejecutarse en GPUs integradas y en navegadores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo o integrada, dado el tamano del modelo.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU), libreria `kucing` de Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparaciones con otras alternativas TTS en malayo ni con variantes de la propia familia Kucing TTS.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Seri Expression 0.2 | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado puntuaciones CER ni pruebas de escucha para las variantes con expresion; la calidad percibida no esta validada de forma objetiva.
- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad; no son emociones generadas de forma realista, por lo que el resultado puede sonar mecanico.
- Las etiquetas de evento insertan clips cortos, lo que puede producir discontinuidades o cambios de timbre en la voz.
- El modelo solo soporta malayo (ms); no se documenta soporte multilingue.
- Riesgo de alucinacion o pronunciacion incorrecta en palabras fuera del vocabulario o en prestamos linguisticos no vistos durante el entrenamiento.
- No se documentan sesgos conocidos, pero al ser un modelo de voz puede reflejar sesgos de los datos de entrenamiento no publicados.
- La licencia Apache-2.0 permite uso comercial, pero la model card solicita indicar explicitamente cuando se utilice voz sintetica.
- La model card advierte que es un modelo independiente de Suarify y que la version 0.2 solo cambia el grafo respecto a 0.1, sin actualizar pesos.
- No hay informacion sobre el proceso de entrenamiento ni sobre la procedencia de los datos, lo que dificulta evaluar riesgos de contaminacion o de derechos de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
