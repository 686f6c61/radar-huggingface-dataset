# Suarify/kucing-tts-eda-expression-0.2

## Resumen

Kucing TTS: Eda Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, orientado especificamente al idioma malayo (codigo `ms`). Se trata de la version 0.2 de una variante expresiva del sistema Kucing TTS, en la que el texto de entrada puede ir anotado con etiquetas de estilo y de evento que modifican la prosodia de la voz generada. El modelo emplea el pipeline `style_text_to_speech_2` y se distribuye como un unico grafo ONNX cuantizado de 8,46 MB (8.462.021 bytes), lo que lo situa en la categoria de modelos ligeros aptos para inferencia en navegador o en dispositivos con recursos limitados.

La innovacion principal no reside en la arquitectura del sintetizador, sino en la capa de control expresivo: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, entre otras) aplican multiplicadores fijos de tono, volumen y velocidad de habla antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan fragmentos cortos de audio pregrabados con la propia voz Eda. Es relevante ahora porque demuestra un enfoque de control expresivo de bajo coste computacional sobre un TTS compacto, sin necesidad de un modelo de emociones dedicado ni de un segundo pase de difusion.

El modelo es independiente dentro del ecosistema Suarify, se publica bajo licencia Apache-2.0 y la version 0.2 mantiene los pesos de la 0.1, limitandose a corregir el grafo para que sea seguro en WebGPU. No se ha publicado ninguna metrica de calidad (CER ni puntuacion de escucha) especifica para las variantes expresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS estilo (style_text_to_speech_2) con vocoder; grafo ONNX |
| Parametros totales | no disponible (pesos empaquetados en 8.462.021 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo cuantizado (`model_quantized.onnx`); no se detallan los esquemas |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del sintetizador mas alla de su clasificacion como `style_text_to_speech_2` y de la presencia de un vocoder al que se aplican los ajustes de prosodia. El control expresivo se implementa en dos capas: las etiquetas de estilo actuan como multiplicadores fijos de tono, sonoridad y velocidad de habla antes del vocoder, de modo que no constituyen emociones actuadas sino transformaciones deterministas de la senal; las etiquetas de evento insertan clips cortos locutados por la propia voz Eda. El modelo se distribuye como un grafo ONNX cuantizado de 8,46 MB, lo que sugiere una red de dimensiones reducidas optimizada para inferencia ligera.

No se han publicado datos sobre el corpus de entrenamiento (numero de horas, composicion del dataset, hablantes), ni sobre si se aplicaron tecnicas de ajuste como RLHF, DPO o fine-tuning expresivo supervisado. La version 0.2 no modifica los pesos respecto a la 0.1: el cambio declarado es la conversion a un grafo seguro para WebGPU, lo que habilita la ejecucion en navegadores con aceleracion por GPU. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en malayo, con salida de audio generada por el vocoder.
- Control de estilo mediante etiquetas inline: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]` y `[penat]`.
- Insercion de eventos sonoros con la propia voz del personaje: `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]`.
- Modificacion determinista de tono, volumen y velocidad de habla por etiqueta de estilo.
- Ejecucion en navegador mediante WebGPU, gracias al grafo ONNX compatible.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada al malayo (`ms`).

## Casos de uso

- **Prototipado de asistentes de voz en malayo**: el modelo permite generar respuestas habladas con entonacion controlada mediante etiquetas de estilo, adecuado para validar flujos conversacionales antes de invertir en un TTS de mayor tamano.
- **Contenido educativo y de aprendizaje de idiomas**: las frases de ejemplo de la model card muestran como ilustrar estados de animo con la misma voz, util para materiales de comprension auditiva o para ensenar matices prosodicos del malayo.
- **Interfaces web con voz integrada**: al ser un ONNX de 8,46 MB seguro para WebGPU, puede desplegarse del lado del cliente en el navegador sin enviar texto a un servidor, lo que reduce latencia y coste de infraestructura.
- **Prototipos de personajes virtuales y videojuegos**: las etiquetas de evento (`[ketawa]`, `[nangis]`, `[hela]`) permiten enriquecer dialogos con reacciones vocales sin grabar clips adicionales por personaje.
- **Accesibilidad y lectura en voz alta**: sintesis local de textos en malayo con control de velocidad y tono, util para aplicaciones de lectura asistida en dispositivos modestos.
- **Generacion de borradores de audio para doblaje o podcast**: produccion rapida de locuciones de referencia con distintas emociones para revision editorial antes de una grabacion profesional.
- **Pruebas automatizadas de pipelines de audio**: su tamano reducido y su formato ONNX facilitan incluirlo en tests de integracion de sistemas de voz sin consumir GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe una puntuacion CER ni una puntuacion de escucha separada para las variantes expresivas.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el grafo ONNX ocupa 8,46 MB y el modelo esta cuantizado, por lo que cabe en cualquier GPU consumer actual e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte WebGPU (navegadores Chromium recientes) o con runtime ONNX deberia ser suficiente.
- Cabe en GPU consumer: si, practicamente en todas las tarjetas graficas modernas, y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), WebGPU en navegador y el paquete Python `kucing` mostrado en la model card (`from kucing import Kucing`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kucing TTS: Eda Expression 0.2 | no disponible (8,46 MB ONNX) | no disponible | malayo | Apache-2.0 | ONNX |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El soporte linguistico se limita al malayo (`ms`); no se documentan otras lenguas.
- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad, no emociones actuadas; el resultado puede sonar mecanico en comparacion con un TTS expresivo basado en modelos de emociones.
- No se han publicado metricas objetivas (CER) ni subjetivas (puntuacion de escucha) para esta variante, por lo que la calidad percibida no esta cuantificada.
- Riesgo de alucinacion acustica o artefactos en entradas fuera de distribucion o con etiquetas mal formadas; no se documenta el comportamiento ante texto no malayo.
- La model card solicita declarar explicitamente el uso de voz sintetica cuando se utilice el audio generado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre derechos de la voz del personaje Eda.
- Al ser un modelo de 8,46 MB, es probable que la calidad y la naturalidad queden por debajo de sistemas TTS de mayor tamano; no se aportan datos que permitan confirmarlo.
- La version 0.2 no cambia los pesos respecto a la 0.1, de modo que las limitaciones de calidad de la version anterior se mantienen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-eda-expression-0.2
