# raj9rthakur/AT-TTS-1.1v

## Resumen

AT-TTS 1.1v (también denominado 60db-piko V1.1) es un modelo de síntesis de voz (text-to-speech) de tamano muy reducido desarrollado por el usuario raj9rthakur y publicado en Hugging Face bajo licencia CC BY 4.0. Resuelve el problema de generar voz en hindi, inglés y hinglish (código mezclado) con un consumo de recursos mínimo: el modelo completo ocupa 5,2 MB en formato ONNX FP16 y ejecuta inferencia en CPU a través de ONNX Runtime, sin necesidad de GPU. Está pensado como una alternativa ligera para despliegues en entornos con recursos limitados, aplicaciones de escritorio o servicios embebidos.

La arquitectura sigue el paradigma FastSpeech2 con bloques ConvNeXt para el modelo acústico (1,36 M de parámetros) y un vocoder estilo Vocos (1,19 M de parámetros), sumando 2,55 M de parámetros totales y operando a 24 kHz. El sistema se completa con datos G2P de eSpeak-NG (0,9 MB) para la conversión de grafemas a fonemas. Dispone de dos voces, femenina y masculina, y se distribuye junto con un script de inferencia autónomo y una interfaz web local para Windows.

El modelo es relevante por su extrema eficiencia: un factor de tiempo real (RTF) de 0,008 en un solo hilo de CPU lo hace viable para síntesis en tiempo real en hardware modesto. No obstante, el propio autor lo describe como una vista previa de investigación, con prosodia plana y sin pruebas de escucha formales (MOS), por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 con bloques ConvNeXt (modelo acústico) + vocoder estilo Vocos |
| Parametros totales | 2,55 M (1,36 M acústico + 1,19 M vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no procesa contexto de texto largo) |
| Tipos de cuantizacion | FP16 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | Hindi (hi), inglés (en), hinglish (código mezclado) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (FP16) |
| Frecuencia de muestreo | 24 kHz |
| Voces | Femenina y masculina |
| Tamano del modelo | 5,2 MB (ONNX FP16) + 0,9 MB datos G2P eSpeak-NG |
| Runtime | ONNX Runtime (CPU) |

## Arquitectura y entrenamiento

El modelo acústico es un FastSpeech2 con bloques ConvNeXt que predice duraciones, pitch y energía a partir de la secuencia de fonemas; el vocoder, de estilo Vocos, transforma los fotogramas acústicos en espectro de audio y reconstruye la onda mediante ISTFT. La conversión texto-fonema se delega a eSpeak-NG, cuyos datos G2P (0,9 MB) se incluyen en el repositorio. El pipeline se distribuye en dos grafos ONNX separados: `piko_text.onnx` (texto a duraciones/pitch/energía) y `piko_frame.onnx` (fotogramas a espectro).

El entrenamiento se realizó en una GPU T4 gratuita de Kaggle. La versión V1 constó de cuatro etapas: alineador (5.000 pasos), modelo acústico (80.000 pasos), vocoder con GAN (250.000 pasos) y ajuste fino (20.000 pasos). La versión V1.1 añade 30.000 pasos de entrenamiento GAN conjunto extremo a extremo del modelo acústico y el vocoder. Los datos de entrenamiento provienen de Rasa (AI4Bharat, voces hindi femenina y masculina) y Hi-Fi TTS (hablantes 92 y 9017, inglés), ambos bajo CC BY 4.0. No se menciona uso de RLHF ni DPO; el entrenamiento es puramente supervisado y adversarial para el vocoder.

## Capacidades

- Síntesis de voz en hindi, inglés y hinglish con dos voces seleccionables (femenina y masculina).
- Verbalización de números y fechas en el texto de entrada, gestionada por el script de inferencia.
- Conversión G2P mediante eSpeak-NG para hindi e inglés.
- Manejo de hinglish: las palabras hindi se escriben en devanagari y las inglesas en alfabeto latino; el hindi en alfabeto romano se lee como inglés.
- Inferencia en CPU con ONNX Runtime, sin dependencia de GPU.
- Interfaz web local para Windows (`server.py`, `index.html`, scripts `.bat`).
- Script de inferencia autónomo (`piko_infer.py`) que incluye G2P, verbalización e ISTFT.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz en dispositivos embebidos: con 5,2 MB y RTF de 0,008 en un hilo de CPU, el modelo puede ejecutarse en Raspberry Pi o routers para asistentes de voz locales sin conexión a la nube.
- Aplicaciones de accesibilidad: lectura de texto en pantalla para usuarios con discapacidad visual en hindi e inglés, aprovechando la inferencia en CPU y la baja latencia.
- Asistentes de voz para atención al cliente en hindi: generación de respuestas habladas en centros de contacto automatizados, con la voz femenina o masculina según el caso, sin coste de GPU.
- Sistemas de anuncios y megafonía: verbalización de números y fechas para avisos en estaciones, aeropuertos o comercios, donde el script de inferencia ya gestiona la lectura de cifras y fechas.
- Prototipado rápido de interfaces de voz: la UI web local para Windows permite evaluar la calidad de síntesis y ajustar textos sin escribir código.
- Generación de audio para contenido educativo bilingüe: creación de material de aprendizaje en hindi e inglés con una única herramienta ligera, adecuada para entornos con recursos limitados.
- Pruebas de concepto de hinglish: aunque no hay audio de entrenamiento en hinglish, el modelo comparte fonemas entre ambos idiomas, lo que permite experimentar con código mezclado en prototipos.

## Benchmarks y rendimiento

Datos medidos por el autor sobre 120 clips reservados (Kaggle):

| Metrica | V1 | V1.1 (este modelo) |
|---|---|---|
| CER con Whisper-small sobre voz sintetizada (suelo de audio real) | 10,1% (9,9%) | 12,8% (7,8%)* |
| MCD de copia-síntesis (relativo) | 10,57 | 11,43 |
| MCD con teacher forcing (relativo) | 26,4 | 27,4 |
| Factor de tiempo real, 1 hilo de CPU (Kaggle x86) | 0,007 | 0,008 |

\* Un clip en hindi produjo una alucinación de Whisper; sin él, el CER es aproximadamente igual al de V1. El autor indica que V1.1 prioriza la naturalidad, que estas métricas no miden, y que no se ha realizado ninguna prueba de escucha (MOS).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en cualquier CPU x86 con ONNX Runtime.
- Cabe en cualquier GPU consumer, aunque no es necesario su uso.
- Opciones de despliegue: ONNX Runtime (principal), script `piko_infer.py`, interfaz web local para Windows (`start_ui.bat` en http://127.0.0.1:7861).
- Latencia y throughput: RTF de 0,008 en un solo hilo de CPU (Kaggle x86), lo que equivale a sintetizar 1 segundo de audio en aproximadamente 8 milisegundos de cómputo.
- Dependencias: numpy, onnxruntime, soundfile, phonemizer, espeakng-loader.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| AT-TTS 1.1v | 2,55 M | No aplica | hi, en, hinglish | CC BY 4.0 | ONNX FP16 | CPU, 24 kHz, 2 voces, RTF 0,008 |
| Piper TTS | Variable (por voz) | No aplica | Múltiples | MIT / varias | ONNX | CPU, voces por idioma, ecosistema amplio |
| Coqui TTS (XTTS) | ~450 M | No aplica | Multilingüe | Coqui CPML | Varios | GPU recomendada, clonación de voz |
| VITS | Variable | No aplica | Múltiples | MIT / varias | Varios | Calidad alta, mayor coste computacional |

La comparación con Piper TTS es la más directa por tamano y enfoque CPU, pero no se dispone de datos de benchmarks comparativos en la información proporcionada. No se han publicado comparaciones formales con estos modelos en la documentación disponible.

## Limitaciones y advertencias

- Vista previa de investigación: la prosodia es bastante plana (pitch a nivel de fonema) y la voz puede sonar sintética.
- No se ha realizado ninguna prueba de escucha formal (MOS); las métricas de CER y MCD no miden naturalidad.
- No hay audio de entrenamiento en hinglish; el soporte de código mezclado depende de fonemas compartidos y puede degradarse.
- La redacción en hindi de números y fechas no ha sido revisada por un hablante nativo.
- Riesgo de alucinación en la transcripción de evaluación (un clip en hindi produjo una alucinación de Whisper), lo que sugiere posibles artefactos en la síntesis.
- El CER de V1.1 (12,8%) es superior al de V1 (10,1%) en la métrica global, aunque el autor atribuye parte de la diferencia a un clip problemático.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a creditar los datasets Rasa (AI4Bharat) y Hi-Fi TTS.
- El modelo no procesa contexto largo ni entrada de audio; es exclusivamente texto a voz.
- La interfaz web está limitada a Windows.
- No hay garantías de calidad para producción sin validación adicional y pruebas de escucha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raj9rthakur/AT-TTS-1.1v
- Dataset Rasa (AI4Bharat): no disponible en la información proporcionada
- Dataset Hi-Fi TTS: no disponible en la información proporcionada
- Repositorio de eSpeak-NG: no disponible en la información proporcionada
- Documentación de ONNX Runtime: no disponible en la información proporcionada
