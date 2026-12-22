# SONATSUKI/parakeet-ctc-0.6b-ja-far-field

## Resumen

parakeet-ctc-0.6b-ja-far-field es un modelo de reconocimiento automático del habla (ASR) en japonés desarrollado por SONATSUKI Inc. a partir del modelo base nvidia/parakeet-tdt_ctc-0.6b-ja de NVIDIA. Se trata de un ajuste fino orientado a condiciones acústicas adversas: salas con reverberación, ruido ambiental y sonido apagado o amortiguado. El modelo se distribuye en formato ONNX cuantizado a int8 (656 MB), con arquitectura CTC y entrada de audio a 16 kHz mono, pensado para ejecutarse íntegramente en dispositivos móviles mediante sherpa-onnx.

Su relevancia radica en que ocupa un nicho poco cubierto: ASR japonés de pequeño tamaño, con licencia permisiva (CC BY 4.0) y ejecución on-device en escenarios de campo lejano (far-field), donde los modelos generalistas degradan notablemente su precisión. El autor publica además una evaluación propia detallada frente a modelos comparables (NVIDIA original, DeNA y Haas-ja-v1.0) junto con el conjunto de evaluación japanese-daily-scenes-asr-eval.

El entrenamiento se realizó sobre aproximadamente 46,6 horas de audio japonés (Common Voice 27.0 y FLEURS), con aumento de datos sintético y real de reverberación, ruido y filtrado, hasta un máximo de 20 horas efectivas utilizadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CTC (rama CTC de parakeet-tdt_ctc-0.6b-ja, exportada a ONNX) |
| Parámetros totales | 0,6 B (según nomenclatura del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; entrenado con audio de hasta 20 s, recomendado segmentar por encima de 30 s |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (model.int8.onnx) + tokens.txt |
| Frecuencia de muestreo | 16 kHz, mono |
| Librería de inferencia | sherpa-onnx (from_nemo_ctc) |
| Tamaño del repositorio | 0,7 GB |
| SHA-256 de model.int8.onnx | 0d950b6253263b592f59a8d664c4477f5ce7ba0746732b63995d5509836ab5b1 |

## Arquitectura y entrenamiento

El modelo deriva de nvidia/parakeet-tdt_ctc-0.6b-ja, un modelo híbrido TDT/CTC de NVIDIA. En esta versión solo se exporta y ajusta la rama CTC, lo que simplifica la decodificación y permite una integración ligera en sherpa-onnx. La salida es una secuencia de tokens CTC con vocabulario japonés (tokens.txt incluido), sin mecanismo de atención autoregresiva ni decodificación especulativa.

El ajuste fino empleó 36.298 clips (50,1 horas) de Mozilla Common Voice Scripted Speech 27.0 (85%, CC0) y FLEURS japonés de entrenamiento (15%, CC BY 4.0), filtrados a 34.822 clips (46,6 horas) y limitados a un máximo de 20 horas de audio efectivo. Durante el entrenamiento se aplicó aumento de datos: reverberación al 60% de las muestras (30% salas sintéticas propias, 30% BUT Speech@FIT Reverb Database con 7 salas, 40% reverberación sintética de OpenSLR 26), ruido al 40% (MUSAN, subconjunto Freesound, CC BY 4.0) y filtrado/amortiguación al 15%. No se menciona RLHF ni DPO, al tratarse de una tarea de ASR supervisada.

## Capacidades

- Reconocimiento automático del habla en japonés con salida CTC (caracteres kanji/kana).
- Robustez específica ante reverberación de sala, ruido ambiental (ventilador, cocina, objetos) y sonido amortiguado.
- Ejecución on-device en dispositivos móviles gracias al formato ONNX int8 de 656 MB.
- Integración directa con sherpa-onnx mediante `from_nemo_ctc`.
- Procesamiento de audio a 16 kHz mono, con segmentos recomendados de hasta 20-30 s.
- No soporta tool calling, agentes, visión, audio de salida ni modo de razonamiento (es un modelo puramente ASR).
- Capacidad multilingüe limitada exclusivamente al japonés.

## Casos de uso

- Subtitulado en aplicaciones móviles: el modelo está diseñado para ejecutarse en el propio teléfono (656 MB, int8, sherpa-onnx) y generar subtítulos en japonés sin conexión, con robustez ante salas reverberantes.
- Transcripción de reuniones en salas con eco: su ajuste con reverberación sintética y real (BUT ReverbDB) reduce el error frente al modelo original de NVIDIA en condiciones de campo lejano.
- Asistentes de voz en entornos domésticos ruidosos: el aumento con ruido de MUSAN (ventilador, cocina) permite transcribir comandos en cocinas o habitaciones con electrodomésticos, siempre acompañado de VAD.
- Dictado en dispositivos sin conectividad: al ser un modelo pequeño y cuantizado, encaja en flujos de dictado offline en portátiles o móviles con CPU.
- Anotación y transcripción de corpus japoneses: utilizable como primer paso en pipelines de etiquetado de audio en condiciones de grabación no controladas.
- Sistemas de accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones cercanas en japonés con latencia baja al ejecutarse localmente.
- Evaluación comparativa de ASR en condiciones adversas: el autor publica el conjunto japanese-daily-scenes-asr-eval para reproducir las métricas.

## Benchmarks y rendimiento

Resultados propios del autor (tasa de error de carácter, CER, menor es mejor; 2026-12-22). Las cifras entre paréntesis indican la diferencia respecto al modelo SONATSUKI (positivo = peor).

| Escenario | SONATSUKI | NVIDIA original (TDT) | DeNA (TDT) | Haas (int8) |
|---|---:|---:|---:|---:|
| Voz sin alterar (100 clips) | 5,3% | 8,2% (+3,0) | 5,2% (−0,1) | 4,9% (−0,4) |
| Sala reverberante a distancia (100) | 6,1% | 8,9% (+2,8) | 6,3% (+0,2) | 7,3% (+1,2) |
| Distancia + ventilador y cocina (100) | 22,1% | 25,4% (+3,2) | 27,0% (+4,9) | 30,8% (+8,7) |
| Dos hablantes solapados (60) | 23,0% | 28,3% (+5,3) | 24,0% (+1,1) | 26,2% (+3,2) |
| Distancia + televisión (100) | 63,9% | 59,8% (−4,0) | 52,2% (−11,7) | 64,7% (+0,9) |
| Voz larga 30-45 s (30) | 8,9% | 25,6% (+16,8) | 7,4% (−1,5) | 3,6% (−5,3) |
| Voz larga 45-60 s (30) | 7,9% | 35,0% (+27,1) | 6,2% (−1,7) | 4,6% (−3,3) |
| Voz larga 60-90 s (30) | 5,9% | 45,7% (+39,8) | 7,7% (+1,9) | 4,1% (−1,7) |
| Ruido sin voz con caracteres emitidos (de 100) | 21 | 100 | 0 | 0 |

Comparación en la misma forma int8 + CTC (ambos int8 no son distribuidos oficialmente por sus autores):

| Escenario | SONATSUKI | NVIDIA (int8 CTC) | DeNA (int8 CTC) |
|---|---:|---:|---:|
| Voz sin alterar (100) | 5,3% | 8,3% (+3,0) | 5,2% (−0,1) |
| Sala reverberante (100) | 6,1% | 9,7% (+3,6) | 6,4% (+0,3) |
| Distancia + ventilador y cocina (100) | 22,1% | 26,9% (+4,8) | 27,8% (+5,7) |
| Dos hablantes solapados (60) | 23,0% | 30,1% (+7,1) | 24,9% (+1,9) |
| Distancia + televisión (100) | 63,9% | 55,3% (−8,6) | 49,8% (−14,1) |
| Voz larga 30-45 s (30) | 8,9% | 25,8% (+16,9) | 8,3% (−0,6) |
| Voz larga 45-60 s (30) | 7,9% | 34,5% (+26,6) | 9,2% (+1,3) |
| Voz larga 60-90 s (30) | 5,9% | 43,4% (+37,6) | 9,1% (+3,2) |
| Ruido sin voz con caracteres emitidos (de 100) | 21 | 83 | 0 |

Prueba adicional con reverberaciones reales no vistas (BUT ReverbDB, dos salas, audio Common Voice 8.0 test, 272 de 275 emisiones evaluadas, forma NeMo CTC sin cuantizar): la tasa de error de lectura baja de 7,19% a 6,24% (≈13% menos errores) y la CER de 12,45% a 10,96%. Comparando la forma int8 distribuida con el original sin cuantizar: CER 12,7% → 11,2%, lectura 7,2% → 6,6% (diferencia no concluyente en lectura).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo ONNX int8 ocupa 656 MB, por lo que el pico de memoria ronda ese orden de magnitud más los buffers de audio.
- GPU recomendadas: no se especifican; al ser un modelo on-device, está pensado para CPU (móvil o portátil). En GPU, cualquier tarjeta consumer reciente (RTX 3060 o superior) sería sobrada.
- Cabe en GPU consumer: sí, ampliamente; también en CPU de móvil (caso de uso declarado por el autor).
- Opciones de despliegue: sherpa-onnx (librería oficial indicada, con `from_nemo_ctc`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / duración | CER far-field (sala) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SONATSUKI parakeet-ctc-0.6b-ja-far-field | 0,6 B | Hasta 20 s entrenamiento; segmentar >30 s | 6,1% | CC BY 4.0 | Hugging Face (ONNX int8) |
| NVIDIA parakeet-tdt_ctc-0.6b-ja | 0,6 B | No disponible | 8,9% (TDT) / 9,7% (int8 CTC) | No disponible en la información | Modelo base en NVIDIA/HF |
| DeNA (TDT japonés) | No disponible | No disponible | 6,3% (TDT) / 6,4% (int8 CTC) | No disponible | No disponible |
| Haas-ja-v1.0 | No disponible | Mejor en >30 s | 7,3% (int8) | No disponible | sherpa-onnx (int8) |

Notas: DeNA obtiene mejor tasa de lectura en sala reverberante (4,3% frente a 5,0%); Haas-ja-v1.0 es claramente mejor en audio de más de 30 s; DeNA es mejor con voz de televisión de fondo (52,2% frente a 63,9%).

## Limitaciones y advertencias

- Emite caracteres sobre ruido sin voz: 21 de 100 clips con 1-2 caracteres (9/20 en ruido de cocina, 12/20 en ruido de choque). El autor recomienda usar siempre con VAD.
- Peor rendimiento que DeNA en tasa de lectura en sala reverberante (5,0% frente a 4,3%) y en presencia de voz de televisión (63,9% frente a 52,2%).
- Peor rendimiento que Haas-ja-v1.0 en audio de más de 30 s (entrenado solo hasta 20 s); se recomienda segmentar.
- En Common Voice con reverberación y ruido añadidos (28 frases), Haas obtiene 4,1% frente a 11,3% de este modelo; con otro ruido de cocina, Haas 0,6% frente a 7,0%. Posible solapamiento de datos de entrenamiento de Haas no verificable.
- El modelo original de NVIDIA presenta omisiones de caracteres en audio largo, pero en televisión de fondo este modelo empeora respecto al original.
- Licencia CC BY 4.0: permite uso comercial con atribución; no hay restricciones adicionales indicadas.
- Solo japonés; no multilingüe.
- No se publica el audio de evaluación de BUT ReverbDB ni de Common Voice, por lo que esas cifras no son reproducibles externamente.
- Riesgo de alucinación en el sentido de transcripciones espurias sobre ruido; no aplica alucinación de contenido semántico por ser ASR puro.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SONATSUKI/parakeet-ctc-0.6b-ja-far-field
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Conjunto de evaluación: https://huggingface.co/datasets/SONATSUKI/japanese-daily-scenes-asr-eval
- sherpa-onnx (librería de inferencia): no se proporciona URL en la información disponible
- BUT Speech@FIT Reverb Database: no se proporciona URL en la información disponible
- Mozilla Common Voice: no se proporciona URL en la información disponible
- FLEURS (google/fleurs): no se proporciona URL en la información disponible
