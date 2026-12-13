# Suarify/kucing-tts-elena-expression-0.2

## Resumen

Kucing TTS: Elena Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido como un grafo ONNX cuantizado de 8,46 MB. Forma parte de la familia Kucing TTS y se apoya en la arquitectura StyleTTS 2 (etiqueta `style_text_to_speech_2`), incorporando un sistema de etiquetas de estilo y de eventos que modifican la prosodia de la voz "Elena" antes del vocoder.

El modelo resuelve un problema concreto: dotar a una voz TTS en malayo de variacion expresiva controlable mediante marcadores textuales, sin necesidad de un modelo de emociones aprendido de extremo a extremo. Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad de habla antes del vocoder, mientras que las etiquetas de evento insertan fragmentos cortos pregrabados con la propia voz Elena.

Es relevante por su tamano reducido (8,46 MB), su licencia permisiva Apache-2.0 y su orientacion a despliegue ligero, incluido el navegador mediante WebGPU. La version 0.2 mantiene los pesos de la 0.1 y solo introduce un grafo compatible con WebGPU. No se ha publicado ninguna puntuacion CER ni evaluacion por escucha para las variantes expresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (etiqueta `style_text_to_speech_2`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo cuantizado incluido (`onnx/model_quantized.onnx`); no se detallan otros formatos |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo sigue la familia StyleTTS 2, un enfoque de sintesis neuronal que separa el modelado de estilo del de contenido y aplica el estilo antes del vocoder. En esta variante, el control expresivo no proviene de un modelo de emociones aprendido, sino de multiplicadores fijos de tono, volumen y velocidad de habla que se aplican a la salida antes de la sintesis final. Las etiquetas de evento, por su parte, insertan clips cortos ya sintetizados con la voz Elena en lugar de generar la expresion de forma dinamica.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO. El autor indica explicitamente que no se ha publicado ninguna puntuacion CER ni evaluacion por escucha para las variantes expresivas. La version 0.2 no modifica los pesos respecto a la 0.1: el cambio consiste unicamente en un grafo ONNX compatible con WebGPU.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo con la voz "Elena".
- Control de estilo mediante etiquetas textuales: `[sedih]` (triste), `[gembira]` (feliz), `[marah]` (enfadado), `[takut]` (miedo), `[terkejut]` (sorpresa), `[tenang]` (calma), `[keliru]`/`[bingung]` (confusion), `[kecewa]` (decepcion), `[penat]` (cansancio).
- Insercion de eventos sonoros con la propia voz: `[ketawa]` (risa), `[hela]` (respiracion), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Modificacion de prosodia (tono, volumen y velocidad) mediante multiplicadores fijos, no mediante emociones actuadas.
- Ejecucion en navegador mediante WebGPU gracias al grafo ONNX de la version 0.2.
- No se documenta soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicaciones web de lectura en voz alta en malayo: el modelo puede cargarse como ONNX de 8,46 MB y ejecutarse en el navegador con WebGPU, lo que permite sintesis local sin enviar texto a un servidor.
- Asistentes conversacionales en malayo con matices emocionales: las etiquetas de estilo permiten ajustar el tono de una respuesta (por ejemplo, `[tenang]` para calmar a un usuario o `[gembira]` para confirmaciones) sin cambiar de voz.
- Generacion de audiolibros y contenido narrado: la combinacion de estilos y eventos como `[hela]` o `[ketawa]` aporta naturalidad a dialogos y narraciones largas.
- Prototipado rapido de interfaces de voz: el tamano reducido y la licencia Apache-2.0 facilitan integrar el modelo en demos y pruebas de concepto sin infraestructura GPU dedicada.
- Contenido educativo o de accesibilidad: lectura de materiales en malayo con enfasis expresivo controlado para senalar sorpresa, decepcion o calma segun el contexto del texto.
- Generacion de dialogos para videojuegos o animaciones: las etiquetas de evento permiten insertar risas, llantos o jadeos con la misma voz del personaje, manteniendo coherencia timbrica.
- Investigacion en TTS expresivo de bajos recursos: al ser un modelo pequeno y con licencia permisiva, sirve como linea base para comparar tecnicas de control prosodico en malayo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe una puntuacion CER ni una evaluacion por escucha publicada para las variantes expresivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el unico artefacto documentado es un ONNX cuantizado de 8,46 MB, lo que sugiere un consumo de memoria muy bajo, pero no se han publicado cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del grafo, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: ONNX Runtime, con soporte de WebGPU en navegador segun la version 0.2; el ejemplo de la model card usa la libreria `kucing` con `Kucing('onnx/model_quantized.onnx')`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos TTS en malayo en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, la familia Kucing TTS de Suarify incluye otras variantes de voz, pero no se detallan sus caracteristicas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Kucing TTS: Elena Expression 0.2 | no disponible (ONNX de 8,46 MB) | no aplica | Apache-2.0 | ms | Estilos y eventos por etiquetas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Solo soporta malayo (ms); no se documenta cobertura multilingue.
- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad, no una emocion actuada; el resultado puede sonar mecanico en estilos extremos.
- Los eventos (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips pregrabados, lo que puede producir discontinuidades timbricas o de ritmo en el flujo de habla.
- No se ha publicado ninguna evaluacion objetiva (CER) ni subjetiva (escucha) para las variantes expresivas, por lo que la calidad real no esta cuantificada.
- Riesgo de alucinacion o de pronunciacion incorrecta en palabras fuera del dominio de entrenamiento: no disponible, aunque es un riesgo habitual en TTS.
- Sesgos conocidos: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor solicita indicar explicitamente que la voz es sintetica cuando se utilice.
- El modelo se distribuye como ONNX cuantizado; no se documentan otros formatos ni pesos completos en precision original.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-expression-0.2
