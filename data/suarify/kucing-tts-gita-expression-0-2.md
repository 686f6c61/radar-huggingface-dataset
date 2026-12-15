# Suarify/kucing-tts-gita-expression-0.2

## Resumen

Kucing TTS: Gita Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido en formato ONNX con un tamano de 8,46 MB (8.462.021 bytes). El modelo implementa la arquitectura StyleTTS 2, segun la etiqueta `style_text_to_speech_2` del repositorio, y anade etiquetas de expresion en malayo que modifican tono, volumen y velocidad de habla antes del vocoder mediante multiplicadores fijos, junto con etiquetas de evento que insertan clips cortos con la voz de Gita.

La version 0.2 introduce un grafo seguro para WebGPU manteniendo los pesos sin cambios respecto a la version 0.1. Su relevancia radica en que ofrece TTS expresivo en malayo con un modelo extremadamente ligero (menos de 9 MB), lo que facilita su despliegue en navegador, dispositivos de borde o entornos con recursos muy limitados. La licencia es Apache-2.0 y el modelo es independiente de Suarify.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (text-to-speech, segun etiqueta `style_text_to_speech_2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo sigue la familia StyleTTS 2, un sistema de sintesis de voz que separa la generacion de caracteristicas acusticas del vocoder y permite control estilistico mediante etiquetas. En esta variante, las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`) aplican multiplicadores fijos de tono, volumen y velocidad antes del vocoder; no se trata de emociones actuadas de forma generativa, sino de ajustes deterministas. Las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos grabados o generados con la voz de Gita.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La version 0.2 unicamente modifica el grafo para hacerlo compatible con WebGPU, sin cambios en los pesos respecto a 0.1. El modelo se carga mediante la libreria `kucing` y se invoca pasando texto con etiquetas entre corchetes.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo a partir de texto plano.
- Control expresivo mediante etiquetas de estilo que ajustan tono, volumen y velocidad: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Insercion de eventos sonoros con la voz del modelo: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Ejecucion en ONNX, con grafo compatible con WebGPU en la version 0.2.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Audiolibros y narracion en malayo: el modelo permite insertar etiquetas de estilo para modular la entonacion en pasajes concretos y etiquetas de evento para interjecciones, con un peso de 8,46 MB que facilita el procesado por lotes en servidor.
- Asistentes de voz en el navegador: al ser ONNX con grafo compatible con WebGPU, puede ejecutarse en cliente sin enviar texto a servidores externos, reduciendo latencia y coste de infraestructura.
- Aplicaciones moviles y de borde: el tamano inferior a 9 MB permite incrustar el modelo en apps Android o iOS para lectura de notificaciones, mensajes o contenido dinamico en malayo.
- Prototipado de interfaces conversacionales: desarrolladores que necesitan voz sintetica en malayo para pruebas de UX pueden integrar el modelo via la libreria `kucing` en pocas lineas de codigo.
- Generacion de avisos y locuciones dinamicas: sistemas de megafonia, transporte publico o alertas que requieren vocalizar mensajes variables con un tono neutro (`[tenang]`) o urgente (`[marah]`, `[terkejut]`).
- Contenido educativo y accesibilidad: lectura en voz alta de materiales didacticos en malayo con marcas expresivas para enfatizar ejemplos o dialogos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha publicado ninguna puntuacion CER ni valoracion de escucha para las variantes de expresion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el archivo ONNX cuantizado ocupa 8,46 MB, por lo que el modelo cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier GPU integrada o discreta con soporte ONNX Runtime. En navegador, requiere WebGPU.
- Cabe en GPU consumer: si, en cualquier modelo (incluidas GPU integradas).
- Opciones de despliegue: ONNX Runtime (Python, C++, JS/Web), libreria `kucing`, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia cualitativa de la categoria TTS ligero multilingue:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kucing TTS Gita Expression 0.2 | no disponible (8,46 MB en ONNX) | no disponible | Apache-2.0 | ONNX | Malayo, etiquetas de estilo y evento |
| Alternativas TTS ligeras | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos |

## Limitaciones y advertencias

- El modelo solo soporta malayo (`ms`); no se ha verificado soporte para otros idiomas.
- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad, no emociones generativas; el resultado puede sonar mecanico en comparacion con TTS expresivo neuronal.
- No se han publicado puntuaciones CER ni evaluaciones de escucha para las variantes de expresion, por lo que la calidad percibida no esta cuantificada.
- Al ser voz sintetica, la model card solicita indicar explicitamente que el audio es generado cuando se utilice.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de licencia.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (en TTS, pronunciacion incorrecta o artefactos) ni limitaciones de longitud de texto de entrada.
- La version 0.2 solo cambia el grafo para WebGPU; los pesos son identicos a 0.1, por lo que no hay mejoras de calidad respecto a la version anterior.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-expression-0.2
