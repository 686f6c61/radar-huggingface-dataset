# NikitHamal/sakhiya-2

## Resumen

Sakhiya 2 es un modelo de sintesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, disenado como un grafo unico de extremo a extremo con 9,7 millones de parametros que genera audio mono a 24 kHz con ritmo natural y consonantes claras. El modelo se distribuye en tres formatos de inferencia (ONNX FP16, ONNX INT8 y GGUF Q8_0) para cubrir desde despliegues en servidor con GPU hasta ejecucion en navegador y dispositivos de borde.

Su relevancia radica en que ocupa un nicho poco cubierto: TTS de calidad para nepalí con un tamano muy reducido (10-20 MB por artefacto) y un factor de tiempo real de 0,020x en CPU, lo que permite sintesis mas rapida que el tiempo real en hardware modesto. Incluye un SDK web (`sakhiya.js`) y una guia de integracion para ONNX Runtime en Python, C++ y Node.js.

El modelo se publica bajo la Sakhiya Preview Model License v1.0, que permite uso personal, educativo, de investigacion y comercial con atribucion, pero prohibe la redistribucion de pesos modificados y el entrenamiento de otros modelos de voz con sus salidas o pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal de extremo a extremo en grafo unico |
| Parametros totales | 9,7 M (9.710.987 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (ONNX), INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX y GGUF |

Especificaciones adicionales declaradas en la model card:

| Propiedad | Valor |
|---|---|
| Frecuencia de muestreo | 24.000 Hz (mono) |
| WER / CER en bucle cerrado | 12,89 % / 2,73 % (benchmark de 32 prompts en nepalí) |
| Factor de tiempo real en CPU (ONNX) | 0,020x |
| Tamano de `model.fp16.onnx` | 19,90 MB |
| Tamano de `model.int8.onnx` | 10,11 MB |
| Tamano de `model.q8_0.gguf` | 10,52 MB |

## Arquitectura y entrenamiento

La model card describe el modelo como un sistema TTS neuronal de extremo a extremo en un unico grafo, con 9,7 millones de parametros y salida de audio mono a 24 kHz. No se detalla la topologia interna (tipo de encoder de texto, decoder acustico, vocoder o si emplea representaciones fonemicas intermedias), aunque la presencia de un `config.json` con mapeos de simbolos fonemicos y configuracion de hablante y audio sugiere una etapa de conversion texto a fonemas antes de la sintesis.

No se dispone de informacion sobre el numero de tokens o horas de audio empleados en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La metrica de calidad reportada es un WER/CER en bucle cerrado de 12,89 % / 2,73 % sobre un benchmark de 32 prompts en nepalí, lo que indica una evaluacion mediante reconocimiento automatico del audio sintetizado.

## Capacidades

- Sintesis de voz en nepalí a partir de texto, con salida mono a 24 kHz.
- Ritmo natural y consonantes claras segun la model card.
- Ejecucion en navegador mediante el SDK `sakhiya.js` y ONNX Runtime Web.
- Ejecucion en servidor con ONNX Runtime (Python, C++, Node.js) usando pesos FP16 o INT8.
- Ejecucion nativa en C++ y WebAssembly SIMD mediante el artefacto GGUF Q8_0.
- Configuracion de hablante y ajustes de sintesis a traves de `config.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento, al tratarse de un modelo exclusivamente TTS.

## Casos de uso

- Lectura de noticias y contenido web en nepalí: el modelo puede convertir articulos o paginas en audio a 24 kHz para consumo en movilidad, con latencia muy baja gracias a un factor de tiempo real de 0,020x en CPU.
- Asistentes de voz en navegador: el SDK `sakhiya.js` permite integrar sintesis en aplicaciones web sin backend, usando el artefacto INT8 de 10,11 MB.
- Accesibilidad para personas con discapacidad visual: lectura de interfaces y documentos en nepalí en aplicaciones de escritorio o moviles con el GGUF Q8_0 y WebAssembly SIMD.
- Aprendizaje de idiomas: generacion de audio de referencia en nepalí para ejercicios de pronunciacion y dictado, dado el enfasis en consonantes claras.
- Sistemas de atencion al cliente por voz: sintesis de respuestas pregrabadas dinamicas en telefonos o IVR, donde el bajo coste computacional permite ejecutar en hardware modesto.
- Generacion de audiolibros y podcast automatizados: sintesis por lotes de textos largos en servidor con `model.fp16.onnx` y ONNX Runtime, aprovechando el rendimiento en CPU.
- Integracion en aplicaciones de borde: dispositivos con recursos limitados pueden usar el GGUF Q8_0 de 10,52 MB para sintesis local sin conexion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER en bucle cerrado | 12,89 % (benchmark de 32 prompts en nepalí) |
| CER en bucle cerrado | 2,73 % (benchmark de 32 prompts en nepalí) |
| Factor de tiempo real en CPU (ONNX) | 0,020x |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible. Las metricas anteriores son las unicas reportadas por el autor y no incluyen comparacion con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto FP16 ocupa 19,90 MB y el INT8 10,11 MB, por lo que el consumo de memoria es muy reducido.
- GPU recomendadas: no se especifican; la model card indica FP16 ONNX para servidor/GPU y INT8 ONNX para CPU.
- Cabe en cualquier GPU consumer y en CPU: el factor de tiempo real de 0,020x en CPU indica sintesis unas 50 veces mas rapida que el tiempo real.
- Opciones de despliegue: ONNX Runtime (Python, C++, Node.js), ONNX Runtime Web en navegador, SDK `sakhiya.js`, y ejecucion nativa en C++ o WebAssembly SIMD con el GGUF Q8_0.
- Latencia y throughput estimados: no disponibles mas alla del factor de tiempo real de 0,020x en CPU con ONNX.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Sakhiya 2 es un TTS de 9,7 M de parametros especifico para nepalí; no se han encontrado en la informacion disponible alternativas de la misma categoria con datos verificables para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: al ser un modelo TTS, el riesgo se traduce en errores de pronunciacion o prosodia; el WER en bucle cerrado del 12,89 % indica que aproximadamente una de cada ocho palabras sintetizadas puede no reconocerse correctamente en la evaluacion del autor.
- Limitaciones de idioma: el modelo solo soporta nepalí (`ne`); no se documenta soporte multilingue.
- Limitaciones de contexto: no disponible; al ser TTS, la longitud de texto por sintesis depende de la implementacion y no se especifica.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, investigacion y comercial con atribucion obligatoria ("Voice by Sakhiya" mas enlace al repositorio). Prohibe la redistribucion de pesos modificados, el entrenamiento de otros modelos de voz con sus salidas o pesos, y la suplantacion de identidad.
- Caveats para produccion: el modelo se publica con 0 descargas y 0 likes en el Hub, y el repositorio figura con 0,0 GB de tamano, lo que sugiere una publicacion muy reciente o incompleta; conviene verificar la integridad de los artefactos con `SHA256SUMS.txt` antes de desplegar. La evaluacion se basa en solo 32 prompts, una muestra pequena para validar calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guia de integracion: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- SDK web: https://nikithamal.github.io/Sakhiya/sakhiya.js
