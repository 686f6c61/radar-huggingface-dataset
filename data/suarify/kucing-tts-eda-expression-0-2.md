# Suarify/kucing-tts-eda-expression-0.2

## Resumen

Kucing TTS: Eda Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, disenado para generar audio hablado con etiquetas de expresion y eventos integradas en el texto. El modelo anade etiquetas de estilo como `[sedih]`, `[gembira]` o `[marah]` que modifican tono, volumen y velocidad de habla mediante multiplicadores fijos antes del vocoder, y etiquetas de evento como `[ketawa]` o `[nangis]` que insertan clips cortos con la voz de Eda. No se trata de emociones actuadas, sino de ajustes deterministas de prosodia.

El modelo se distribuye en formato ONNX cuantizado con un peso de 8,46 MB, lo que lo hace extremadamente ligero para despliegue en navegador (WebGPU-safe) o en entornos con recursos limitados. La version 0.2 mantiene los pesos de la version 0.1 y solo cambia el grafo para hacerlo compatible con WebGPU. El modelo esta bajo licencia Apache-2.0 y soporta unicamente el idioma malayo (codigo `ms`).

Su relevancia radica en que ofrece un pipeline TTS de pequeno tamano con control expresivo mediante etiquetas textuales, algo poco comun en modelos de menos de 10 MB. Sin embargo, no se han publicado metricas objetivas (CER) ni evaluaciones de escucha para las variantes expresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con vocoder, empaquetado en ONNX) |
| Parametros totales | no disponible (peso ONNX cuantizado de 8,46 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado (fichero `onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna (tipo de red, numero de capas, dimensiones, mecanismo de atencion ni diseno del vocoder). La model card solo indica que las etiquetas de estilo modifican tono, volumen y velocidad de habla mediante multiplicadores fijos aplicados antes del vocoder, y que las etiquetas de evento insertan clips cortos con la voz de Eda. Esto sugiere un pipeline de dos etapas (modelo acustico o de prosodia seguido de vocoder), pero no se especifica su naturaleza.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens, horas de audio, composicion del dataset ni si se emplearon tecnicas como RLHF o DPO. La model card indica explicitamente que no se han publicado resultados de CER ni puntuaciones de escucha para las variantes expresivas. La version 0.2 no modifica los pesos respecto a 0.1; unicamente actualiza el grafo ONNX para garantizar compatibilidad con WebGPU.

## Capacidades

- Sintesis de voz en malayo a partir de texto con etiquetas de estilo en linea.
- Etiquetas de estilo disponibles: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Etiquetas de evento disponibles: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`, que insertan clips cortos con la voz de Eda.
- Control de prosodia mediante multiplicadores fijos de tono, volumen y velocidad (no es actuacion emocional real).
- Ejecucion en ONNX, con grafo compatible con WebGPU.
- No dispone de soporte documentado de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sintesis de voz en navegador: el modelo ONNX de 8,46 MB y su grafo WebGPU-safe permiten ejecutar TTS en el cliente sin servidor, util para interfaces web en malayo.
- Aplicaciones de lectura en voz alta: integracion en lectores de noticias o articulos en malayo con cambios de estilo puntuales para enfatizar secciones.
- Asistentes conversacionales ligeros: generar respuestas habladas con tono neutro (`[tenang]`) o alegre (`[gembira]`) segun el contexto de la conversacion.
- Contenido educativo o infantil: usar etiquetas de evento (`[ketawa]`, `[terkejut]`) para dar naturalidad a dialogos y narraciones breves.
- Prototipado de interfaces de voz: validar flujos de interaccion por voz en malayo antes de invertir en modelos TTS de mayor tamano.
- Generacion de clips de audio sintetico para pruebas: crear muestras de voz con distintas expresiones para testear sistemas de reconocimiento de voz o pipelines de audio.
- Dispositivos con recursos limitados: al ocupar menos de 10 MB, es adecuado para entornos embebidos o moviles donde no caben modelos TTS de cientos de MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe puntuacion de CER ni evaluacion de escucha publicada para las variantes expresivas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 250 MB (peso ONNX cuantizado de 8,46 MB, mas buffers de ejecucion y vocoder no especificados).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con soporte ONNX Runtime es suficiente, incluidas iGPU y GPU integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, etc.) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, WebGPU); el paquete `kucing` del ejemplo de la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Eda Expression 0.2 | ONNX cuantizado de 8,46 MB | no disponible | malayo (`ms`) | Apache-2.0 | Hugging Face (77 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la misma categoria (TTS en malayo de tamano reducido con control expresivo) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad; no representan emociones actuadas ni modelado prosodico aprendido.
- No se han publicado metricas objetivas (CER) ni evaluaciones subjetivas de escucha, por lo que la calidad percibida no esta cuantificada.
- El modelo solo soporta malayo (`ms`); no hay soporte documentado para otros idiomas.
- Al ser un modelo pequeno (8,46 MB cuantizado), la fidelidad y naturalidad de la voz pueden ser limitadas frente a modelos TTS de mayor tamano.
- La model card advierte de que la salida es voz sintetica y solicita indicarlo cuando se utilice.
- Licencia Apache-2.0: permite uso comercial, pero el autor declara que el modelo y sus salidas se proporcionan "AS IS", sin garantia de ningun tipo ni cobertura de responsabilidad.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion acustica o comportamiento fuera del dominio de entrenamiento.
- El repositorio tiene un tamano de 0,0 GB y 77 descargas, lo que indica un proyecto con poca traccion y validacion externa limitada.

## Enlaces

- [Hugging Face: Suarify/kucing-tts-eda-expression-0.2](https://huggingface.co/Suarify/kucing-tts-eda-expression-0.2)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
