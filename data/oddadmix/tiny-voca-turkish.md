# oddadmix/tiny-voca-turkish

## Resumen

tiny-voca-turkish es un modelo de síntesis de voz (text-to-speech) en turco desarrollado por el usuario oddadmix. Se trata de un modelo extremadamente compacto, con solo 4,53 millones de parámetros, entrenado desde cero sin pesos preentrenados sobre el conjunto de datos oddadmix/tiny-voca-turkish-dataset, que contiene 138 horas de audio sintético tras los controles de alineamiento. Está construido sobre la arquitectura y el código de entrenamiento de tiny-voca, de Muhammed Nazeem, publicado bajo licencia Apache-2.0.

El modelo ofrece dos voces, una masculina (tr_male) y otra femenina (tr_female), y genera audio a 24 kHz directamente en CPU, a una velocidad aproximada de 90 veces el tiempo real. Su relevancia radica en que demuestra que es posible obtener una calidad de síntesis competitiva en turco con un presupuesto de parámetros mínimo, lo que lo hace adecuado para despliegues en entornos con recursos muy limitados.

La versión v2, publicada el 4 de diciembre de 2026, incorpora un front end mejorado (tr-2) que corrige diversos problemas de normalización textual y pronunciación. El modelo se distribuye en formatos PyTorch (checkpoint y safetensors) y ONNX, con código de inferencia incluido en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en tiny-voca (arquitectura de TTS neuronal, detalles específicos no disponibles) |
| Parámetros totales | 4.532.491 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa texto frase a frase, sin límite de contexto definido) |
| Tipos de cuantización | No disponible (se distribuyen pesos en safetensors, PyTorch y ONNX sin cuantización declarada) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, PyTorch (.pt), ONNX (.onnx) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura y el código de entrenamiento de tiny-voca, un proyecto de TTS neuronal de Muhammed Nazeem. Se entrenó desde cero, sin pesos preentrenados, sobre el conjunto oddadmix/tiny-voca-turkish-dataset, compuesto por 138 horas de audio sintético tras los controles de alineamiento. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su naturaleza sintética.

El front end textual es un componente destacable: normaliza números, ordinales, fechas, horas, decimales, porcentajes, abreviaturas, nombres con sufijos y acrónimos, con gestión del casing turco de i con y sin punto. La pronunciación y el acento léxico provienen de la voz turca de eSpeak NG (GPL-3.0, cargada mediante el paquete espeakng-loader), mapeada a un inventario de 39 fonemas. El modelo genera audio a 24 kHz. La versión v2 mejoró el front end (tr-2) corrigiendo la fusión de ü átona en ö, la lectura de ı-ğ-ı como una ı larga y ampliando la normalización de horas, divisas con sufijos, rangos, números negativos, teléfonos, fracciones, numerales romanos y abreviaturas.

## Capacidades

- Síntesis de voz en turco a partir de texto plano, con dos voces seleccionables (tr_male y tr_female).
- Generación de audio a 24 kHz en CPU a aproximadamente 90 veces el tiempo real.
- Normalización textual avanzada: números, ordinales, fechas, horas, decimales, porcentajes, abreviaturas, acrónimos y nombres con sufijos.
- Control de velocidad (speed), desplazamiento de tono (pitch_shift) y semilla (seed) en la inferencia.
- Procesamiento de texto de cualquier longitud, frase a frase.
- Exportación y ejecución mediante ONNX Runtime (el front end textual permanece en Python).
- No se declaran capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sistemas de megafonía y anuncios automatizados en turco: el modelo puede generar avisos de voz para transporte público, aeropuertos o comercios, ejecutándose en CPU a 90 veces el tiempo real, lo que permite generar anuncios bajo demanda sin GPU.
- Asistentes de voz embebidos en dispositivos de bajo consumo: con 4,53 millones de parámetros y soporte ONNX, puede integrarse en raspberry pi o dispositivos IoT para interacción por voz en turco.
- Lectura de notificaciones y accesibilidad: conversión de texto a voz para aplicaciones móviles o de escritorio dirigidas a usuarios turcos con discapacidad visual, con normalización de fechas, horas y cantidades.
- Generación de audiolibros y contenido educativo: el modelo procesa texto de cualquier longitud frase a frase, lo que permite narrar documentos extensos con una de las dos voces disponibles.
- Prototipado rápido de interfaces de voz: los desarrolladores pueden integrar el modelo en pipelines de CI/CD o demos interactivas gracias a su reducido tamaño (0,1 GB de repositorio) y a la disponibilidad de código de inferencia.
- Localización de contenido para el mercado turco: generación de pistas de voz para vídeos, tutoriales o presentaciones sin necesidad de estudios de grabación, con control de velocidad y tono.
- Investigación en TTS de bajos recursos: el modelo sirve como referencia para estudiar el rendimiento de arquitecturas compactas en lenguas con morfología aglutinante como el turco.

## Benchmarks y rendimiento

Los resultados de evaluación publicados por el autor comparan la transcripción del audio generado (con Whisper large-v3 en turco) con el texto original. Los textos de evaluación no se vieron durante el entrenamiento.

| Conjunto | Voz | Error de palabra | Error de carácter | Error de palabra (grabaciones) | Error de carácter (grabaciones) | Duración vs grabaciones |
|---|---|---|---|---|---|---|
| test (50 por voz) | male | 3,4 % | 0,6 % | 5,1 % | 0,9 % | 0,98 |
| test (50 por voz) | female | 3,2 % | 0,5 % | 3,7 % | 0,6 % | 0,97 |
| validation (50 por voz) | male | 3,9 % | 0,8 % | 4,3 % | 0,8 % | 0,98 |
| validation (50 por voz) | female | 5,9 % | 0,8 % | 8,4 % | 1,4 % | 0,96 |

En 8 frases nuevas escritas para la evaluación, el error de palabra fue del 1,8 % tanto para la voz masculina como para la femenina.

El autor también publica una comparación local con los conjuntos turcos del Open TTS Leaderboard (media de los conjuntos MiniMax y ZTTS2-Mini-clean, error de palabra en %, menor es mejor). No se trata de una entrada oficial del leaderboard y la columna de velocidad (RTFx) no es comparable porque la del modelo se midió en CPU y la de los demás en GPU del leaderboard.

| Puesto | Modelo | Variante | Media | MiniMax | ZTTS2 | RTFx |
|---|---|---|---|---|---|---|
| 1 | oddadmix/tiny-voca-turkish | female (por defecto) | 3,32 | 1,64 | 5,00 | 84,4 |
| 2 | Supertone/supertonic-3 | - | 3,38 | 1,72 | 5,05 | 59,4 |
| 3 | openbmb/VoxCPM2 | - | 4,19 | 2,50 | 5,87 | 1,9 |
| 4 | wite/tech-clarvia-tts-tiny | - | 4,24 | 1,98 | 6,49 | 54,7 |
| 5 | oddadmix/tiny-voca-turkish | male | 4,38 | 1,81 | 6,94 | 86,5 |
| 6 | bosonai/higgs-tts-3-4b | - | 4,93 | 2,15 | 7,71 | 70,4 |
| 7 | k2/fsa-OmniVoice | - | 4,95 | 2,58 | 7,31 | 37,3 |
| 8 | LiquidAI/LFM3-Audio-2B | - | 7,12 | 3,53 | 10,71 | 14,9 |
| 9 | Edge0/Audio8-TTS-Realistic-0.6b | - | 7,18 | 3,96 | 10,40 | 11,3 |
| 10 | facebook/seamless-m4t-v2-large | - | 7,57 | 4,31 | 10,84 | 168,8 |
| 11 | OpenMOSS/Team-MOSS-TTS | - | 7,62 | 4,73 | 10,52 | 24,9 |
| 12 | ResembleAI/chatterbox | _multilingual | 9,20 | 5,17 | 13,22 | 1,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el modelo tiene 4,53 millones de parámetros y el repositorio completo ocupa 0,1 GB. Cabe holgadamente en cualquier GPU consumer e incluso en memoria de sistema.
- GPU recomendadas: no requiere GPU; el autor declara ejecución en CPU a unas 90 veces el tiempo real. Cualquier GPU moderna (RTX 4090, A100, H100) puede ejecutarlo, pero no es necesario para obtener buen rendimiento.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: PyTorch (checkpoint .pt o safetensors), ONNX Runtime (grafo ONNX con el front end textual en Python), y el código de inferencia incluido en code/tiny_voca/. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de TTS de este tipo.
- Latencia y throughput estimados: aproximadamente 90 veces el tiempo real en CPU (RTFx de 84,4 para la voz femenina y 86,5 para la masculina, medido en CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Error de palabra (media Open TTS Leaderboard, turco) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oddadmix/tiny-voca-turkish | 4,53 M | No disponible | 3,32 (female) / 4,38 (male) | Apache-2.0 | Hugging Face, ONNX, PyTorch |
| Supertone/supertonic-3 | No disponible | No disponible | 3,38 | No disponible | Hugging Face |
| wite/tech-clarvia-tts-tiny | No disponible | No disponible | 4,24 | No disponible | Hugging Face |
| bosonai/higgs-tts-3-4b | 4 B (según nombre) | No disponible | 4,93 | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta turco; no se declaran capacidades multilingües.
- El entrenamiento se realizó sobre audio sintético, lo que puede introducir artefactos o sesgos acústicos propios de la voz sintética de origen.
- El error de palabra en validación para la voz femenina es del 5,9 %, superior al de la voz masculina (3,9 %), lo que indica un rendimiento desigual entre voces.
- La evaluación se basa en la transcripción con Whisper large-v3, que puede no capturar todos los errores de pronunciación o prosodia.
- El front end depende de eSpeak NG (GPL-3.0) a través de espeakng-loader; es necesario usar la versión 0.2.4 para que las pronunciaciones coincidan con el entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia de eSpeak NG (GPL-3.0) debe evaluarse por separado en el contexto de distribución.
- No se han publicado datos sobre sesgos demográficos, de género o de otro tipo.
- El modelo no dispone de mecanismos de tool calling, agentes ni razonamiento multi-paso; es exclusivamente un sintetizador de voz.
- La comparación con el Open TTS Leaderboard es una ejecución local no oficial, por lo que los resultados deben tomarse como orientativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oddadmix/tiny-voca-turkish
- Dataset de entrenamiento: https://huggingface.co/datasets/oddadmix/tiny-voca-turkish-dataset
- Modelo base tiny-voca: https://huggingface.co/n4ze3m/tiny-voca
- Demo en Spaces: https://huggingface.co/spaces/oddadmix/tiny-voca-turkish
- eSpeak NG: https://github.com/espeak-ng/espeak-ng
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard
