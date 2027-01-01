# Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1

## Resumen

`kuih-tts-yvonne-cantonese-9mb-v0.1` es un modelo text-to-speech (TTS) en formato ONNX de tan solo 9 MB en cuantizacion int8, desarrollado por Suarify. Genera voz femenina (denominada Yvonne) hablando exclusivamente en cantonés (codigo de idioma `yue`), aceptando como entrada texto en hanzi tradicional o simplificado. No habla ingles, malayo ni mandarin.

El modelo resuelve el problema de sintetizar voz cantonesa de calidad razonable en un paquete extremadamente ligero, apto para despliegue en entornos con recursos limitados (aplicaciones moviles, edge, navegador). Es relevante porque el cantonés cuenta con pocos recursos TTS abiertos y este modelo ofrece una licencia permisiva (CC-BY-4.0) con un pipeline reproducible y documentado.

La arquitectura subyacente es de tipo Kokoro (etapa de texto y etapa de sonido) destilada mediante un esquema teacher-student: OmniVoice como teacher clonando la voz de Yvonne sobre 2.000 frases cantonesas, filtrado con SenseVoice y ajuste fino del estudiante. La salida es audio mono a 24 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas (texto y sonido) estilo Kokoro, exportado a ONNX |
| Parametros totales | no disponible (peso del fichero: 9 MB int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada es texto; sin ventana de contexto especificada) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Cantonés (`yue`) unicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura TTS en dos etapas (front-end de texto y etapa acustica de sonido) basada en Kokoro v1.1, exportada a ONNX y cuantizada a int8. El front-end (`frontend/cantonese_layer.py`) convierte hanzi (tradicional o simplificado, con conversion previa via OpenCC s2hk) a jyutping mediante ToJyutping y de ahi a IPA dentro del vocabulario del modelo. Los tonos cantoneses 1, 2 y 4 reutilizan las marcas de tono del mandarines con forma de tono similar (55, 25, 21); los tonos 3, 5 y 6 usan tres marcas nuevas (₃, ₅, ₆; ids 26-28).

El proceso de construccion fue teacher-student: OmniVoice (`k2-fsa/OmniVoice`, idioma `yue`) clono la voz de referencia de Yvonne sobre 2.000 frases cantonesas cotidianas del corpus `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). Cada clip se transcribio con SenseVoice (`iic/SenseVoiceSmall`) y se conservaron 1.837 con tasa de error de caracteres (CER) igual o inferior a 0,35 (mediana 0,10). Finalmente se ajustaron las etapas de texto y de sonido del modelo estudiante sobre esos clips. No se documenta el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Sintesis de voz femenina en cantonés (ajena al contenido en ingles, malayo o mandarin).
- Entrada de texto en hanzi tradicional o simplificado, con conversion automatica a jyutping e IPA.
- Control de velocidad de habla (`speed`) y control de tono (`pitch` en semitonos, `range` para mayor o menor movimiento tonal).
- Salida de audio mono a 24 kHz, con refuerzo de volumen del 25 % dentro del modelo.
- Ejecucion mediante ONNX Runtime (inferencia ligera, sin GPU obligatoria).
- No dispone de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo puramente TTS).

## Casos de uso

- Sintesis de voz en aplicaciones moviles o embebidas: con 9 MB int8 y ONNX Runtime, el modelo cabe en dispositivos con pocos recursos y permite generar avisos hablados en cantonés sin conexion.
- Lectura de texto para accesibilidad: conversion de hanzi tradicional o simplificado a voz cantonesa para usuarios con discapacidad visual o lectores de pantalla regionalizados.
- Asistentes de voz y IVR localizados: generacion de respuestas habladas en cantonés para atencion telefonica o chatbots, uniendolo a un motor de dialogo que produzca texto en hanzi.
- Contenido educativo y aprendizaje de idiomas: produccion de grabaciones de frases cotonesas con pronunciacion controlada (`pitch`, `speed`) para ejercicios de escucha o practica de tonos.
- Generacion de contenido audiovisual: locuciones automatizadas de guiones breves (anuncios, menus, notificaciones) en cantonés con una unica voz femenina.
- Prototipado rapido de TTS cantones: el pipeline reproducible con `synth.py` y los scripts de front-end permiten integrar y validar el modelo en pocas lineas de codigo para investigacion.

## Benchmarks y rendimiento

Los unicos datos publicados son el error de caracteres (CER) medido por SenseVoice sobre 125 lineas cantonesas reservadas (no vistas en entrenamiento), antes del refuerzo de volumen:

| Conjunto | Metrica | Valor |
|---|---|---|
| 125 lineas reservadas | CER mediana | 0,14 |
| 125 lineas reservadas | CER media | 0,19 |
| 125 lineas reservadas | Lineas con CER <= 0,35 | 110 / 125 |

El autor advierte explicitamente de que es una puntuacion de transcripcion automatica, no una prueba subjetiva de escucha. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks, dado que es un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de MB en CPU (peso del fichero 9 MB int8 en ONNX); no requiere GPU.
- GPU recomendadas: ninguna en concreto; funciona en CPU. En caso de usar GPU, cualquier NVIDIA consumer (por ejemplo, RTX 3090 o RTX 4090) acelera la inferencia; no se publican mediciones.
- Cabe en cualquier consumer GPU y en hardware embebido o movil con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (libreria `onnxruntime`), con dependencias `soundfile`, `numpy`, `opencc-python-reimplemented` y `ToJyutping`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

No se proporcionan datos suficientes ni modelos comparables documentados en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: habla exclusivamente cantonés; no pronuncia ingles, malayo ni mandarin.
- Una unica voz femenina (Yvonne); no hay seleccion de voces.
- Calidad variable: los modismos breves y palabras poco frecuentes pueden sonar poco claros (CER mediana 0,14, pero con lineas por encima de 0,35).
- Riesgo de errores de pronunciacion por dependencia del front-end automatico (OpenCC, ToJyutping) en casos ambiguos de hanzi.
- La puntuacion de calidad es automatica (SenseVoice); no se ha reportado una prueba de escucha humana.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor declara la salida "AS IS" sin garantia ni responsabilidad.
- No es un modelo de lenguaje: carece de capacidades de razonamiento, tool calling o contexto conversacional.
- Sin cifras publicadas de latencia ni throughput; conviene medirlas en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1
- Corpus de entrenamiento: https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- Teacher (OmniVoice): https://huggingface.co/k2-fsa/OmniVoice
- Check de transcripcion (SenseVoiceSmall): https://huggingface.co/iic/SenseVoiceSmall
- Resultados por linea: https://huggingface.co/Suarify/kuih-tts-yvonne-cantonese-9mb-v0.1/resolve/main/samples/bench_qc.json
