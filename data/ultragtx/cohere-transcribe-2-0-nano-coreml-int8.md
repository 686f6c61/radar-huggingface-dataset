# ultragtx/cohere-transcribe-2.0-nano-coreml-int8

## Resumen

Cohere Transcribe 2.0 Nano (Core ML, int8) es una conversión del modelo de reconocimiento automático del habla CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs y compilado por el usuario ultragtx para ejecutarse sobre el Apple Neural Engine mediante Core ML. El objetivo es permitir la transcripción en tiempo real en Macs con Apple Silicon sin necesidad de compilar el modelo localmente ni de recurrir a GPUs dedicadas. El paquete incluye un encoder para ventanas de 12 segundos y dos decoders (de 16 y de 1 token) sobre una caché KV de 128 posiciones gestionada por el host.

La relevancia de esta variante reside en su enfoque de inferencia de baja latencia: en cada refresco se vuelve a reconocer la frase abierta (hasta 12 s) y se reutilizan los tokens del refresco anterior en bloques de 16 en lugar de decodificarlos de nuevo. Esto encaja con casos de subtitulado en directo y captions incrementales, donde la latencia percibida importa más que la transcripción definitiva por segmentos.

El modelo cubre 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye con licencia Apache-2.0. El repositorio ocupa 0,4 GB en formato `.mlmodelc`, con pesos en int8 por canal de salida y cómputo en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (encoder de ventana de 12 s + decoders de 16 y 1 token sobre caché KV de 128 posiciones) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 12 s por refresco; caché KV de 128 posiciones |
| Tipos de cuantizacion | int8 por canal de salida (pesos), cómputo fp16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML compilado (`.mlmodelc`); también disponible como `.mlpackage` en ultragtx/cohere-transcribe-coreml-ane |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0-nano ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la topología de despliegue: un encoder que procesa ventanas de 12 segundos de audio, y dos decoders especializados (uno de 16 tokens y otro de 1 token) que operan sobre una caché KV de 128 posiciones mantenida por el host. Los pesos se cuantizan a int8 por canal de salida y el cómputo se realiza en fp16, con deployment target macOS 14 sobre Apple Silicon.

La innovación técnica destacable es el esquema de reconocimiento incremental: en cada refresco se re-reconoce la frase abierta y se verifican los tokens del refresco anterior en bloques de 16 en lugar de decodificarlos desde cero. Esto reduce el coste de decodificación en escenarios de captions en tiempo real. El primer cargado del modelo en un Mac especializa los artefactos para su Neural Engine (unos 30 s en un M1 Max); las cargas posteriores tardan menos de un segundo.

## Capacidades

- Reconocimiento automático del habla (ASR) sobre audio en ventanas de hasta 12 segundos.
- Transcripción incremental en tiempo real, con re-reconocimiento de la frase abierta en cada refresco.
- Verificación de tokens del refresco anterior en bloques de 16 para evitar decodificación redundante.
- Soporte multilingüe en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Ejecución sobre el Apple Neural Engine sin compilación local del modelo en el Mac.
- Dos modos de decodificación: llamada de 16 tokens (unos 6 ms) y llamada de 1 token (unos 5 ms).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en directo de reuniones: el modelo puede mantener dos pistas de audio de una reunión subtituladas en tiempo real, con el Neural Engine ocupado solo entre el 10 % y el 13 % del tiempo por pista en un M1 Max, lo que deja margen para otras tareas en la misma máquina.
- Captions incrementales en aplicaciones de videollamada: el esquema de re-reconocimiento de la frase abierta permite mostrar texto que se corrige a medida que avanza la frase, adecuado para interfaces donde la latencia percibida es crítica.
- Transcripción local en herramientas de productividad para macOS: al ejecutarse sobre el Neural Engine y no requerir GPU dedicada, encaja en apps de notas o dictado que priorizan privacidad y bajo consumo.
- Accesibilidad en tiempo real: subtitulado de conversaciones presenciales o contenido audiovisual en el propio Mac, con soporte para 14 idiomas y sin enviar audio a servicios externos.
- Procesamiento por lotes de audio corto: las ventanas de 12 s y la llamada de decoder de 16 tokens permiten transcribir clips cortos con latencia de milisegundos, útil en pipelines de indexación de audio.
- Prototipado de ASR en investigación sobre Apple Silicon: la disponibilidad del paquete `.mlpackage` y del código de exportación en el repositorio de GitHub facilita experimentar con variantes de cuantización y decodificación sin reentrenar el modelo base.
- Integración en aplicaciones de grabación de voz para macOS: la carga rápida tras la primera especialización (menos de un segundo) permite inicializar el modelo al arrancar la app sin penalización perceptible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU u otros) en la información disponible. Los únicos datos de rendimiento son medidas de latencia y ocupación del Neural Engine en un M1 Max:

| Medición | Valor |
|---|---|
| Encoder (ventana de 12 s) | 26–28 ms |
| Llamada al decoder de 16 tokens | ~6 ms |
| Llamada al decoder de 1 token | ~5 ms |
| Ocupación del Neural Engine (dos pistas de reunión en tiempo real) | 10–13 % por pista |
| Primera carga (especialización para el Neural Engine, M1 Max) | ~30 s |
| Cargas posteriores | <1 s |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con Neural Engine (el autor reporta medidas en un M1 Max).
- Sistema operativo: macOS 14 como deployment target.
- VRAM: no aplica en el sentido de GPU dedicada; el modelo se ejecuta sobre el Neural Engine y la memoria unificada del SoC. El repositorio ocupa 0,4 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el artefacto es específico de Core ML y Apple Silicon.
- Cabe en equipos de consumo: sí, en Macs con Apple Silicon (M1 y posteriores según el deployment target indicado).
- Opciones de despliegue: Core ML (`.mlmodelc`) sobre el Neural Engine; el paquete `.mlpackage` está disponible en ultragtx/cohere-transcribe-coreml-ane para recompilación. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: encoder de 12 s en 26–28 ms; decoder de 16 tokens en ~6 ms; decoder de 1 token en ~5 ms; ocupación del 10–13 % del Neural Engine por pista en subtitulado en tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparación cuantitativa rigurosa con alternativas. A continuación se indican las alternativas identificables por categoría, con los datos disponibles:

| Modelo | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| ultragtx/cohere-transcribe-2.0-nano-coreml-int8 | ASR Core ML int8 para Apple Neural Engine | Ventana de audio de 12 s; caché KV de 128 | Apache-2.0 | Hugging Face (`.mlmodelc`) |
| CohereLabs/cohere-transcribe-2.0-nano | ASR modelo base (formato original) | no disponible | Apache-2.0 | Hugging Face |
| ultragtx/cohere-transcribe-coreml-ane | ASR Core ML en `.mlpackage` | Ventana de audio de 12 s; caché KV de 128 | Apache-2.0 | Hugging Face |

No se dispone de datos sobre otros modelos ASR comparables (parámetros, contexto, rendimiento) en la información proporcionada.

## Limitaciones y advertencias

- Específico de Apple Silicon y macOS 14: el artefacto `.mlmodelc` no es portable a otras plataformas ni a GPUs dedicadas.
- La primera carga requiere especialización para el Neural Engine del equipo (unos 30 s en un M1 Max), lo que puede afectar al arranque en frío de aplicaciones.
- Ventana de audio limitada a 12 s por refresco; audios más largos deben segmentarse y gestionarse con la caché KV del host.
- No se documentan métricas de calidad (WER) ni evaluación de sesgos; el riesgo de alucinación en ASR (texto inventado en audio ruidoso o silencios) no está cuantificado en la información disponible.
- El modelo cubre 14 idiomas; no se documenta el rendimiento por idioma ni el soporte de code-switching.
- La licencia Apache-2.0 permite uso comercial, pero el autor aclara que el proyecto no está afiliado a Cohere; conviene revisar la licencia del modelo base y las condiciones de uso de Core ML y del Neural Engine.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del artefacto.
- No se documentan capacidades de tool calling, agentes ni procesamiento multimodal más allá del ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultragtx/cohere-transcribe-2.0-nano-coreml-int8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Versión `.mlpackage`: https://huggingface.co/ultragtx/cohere-transcribe-coreml-ane
- Código de exportación, interfaces y medidas: https://github.com/ultragtx/cohere-transcribe-coreml-ane
