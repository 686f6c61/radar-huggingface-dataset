# Nukthean/VoxPocket-v6.3-Vulkan-GGUF

## Resumen
VoxPocket v6.3 Vulkan GGUF es una conversión comunitaria a formato GGUF del modelo de síntesis de voz VoxPocket v6.3, desarrollado originalmente por Ing Muyleang (muyleanging/VoxPocket-v6) y afinado a partir de OpenBMB VoxCPM 1.5. Resuelve la generación de audio de 44,1 kHz en jemer (khmer) e inglés, con clonación de voz sin transcripción previa, mezcla de idiomas (code-mixing) y control de emoción. El modelo original tiene 888.179.137 parámetros según los metadatos del Hub.

La conversión la firma el usuario Nukthean y está pensada específicamente para el runtime VoxCPM.cpp con motor Vulkan en Windows sobre GPU AMD, no siendo compatible con audio.cpp ni con VoxGen. Su relevancia actual radica en que reduce el peso en VRAM a 984 MB en la variante Q8_0 con AudioVAE en F16, frente a los 2,95 GB de VoxCPM2 Q8_0, y acelera la inferencia entre 3,7 y 10,8 veces respecto a CPU o alternativas en el mismo hardware, lo que facilita el despliegue local de TTS en tarjetas gráficas de consumo.

El repositorio ocupa 2,8 GB e incluye dos ficheros GGUF: uno de cuantización mixta Q8_0/F16 de 984 MB y otro de precisión completa F16 de 1,70 GB. La licencia declarada es Apache-2.0, aunque la descarga está sujeta a un formulario de compromiso ético sobre clonación de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VoxCPM (modelo de lenguaje autoregresivo y DiT, más AudioVAE, según la conversión VoxCPM.cpp) |
| Parámetros totales | 888.179.137 (0,89 B) |
| Parámetros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0 (LM/DiT) con AudioVAE en F16; F16 completa |
| Idiomas soportados | Khmer (km) e inglés (en), incluyendo mezcla de ambos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base VoxPocket v6.3 es un TTS derivado de OpenBMB VoxCPM 1.5, con una arquitectura que combina un LM/DiT para la predicción de representaciones de audio y un AudioVAE que codifica y decodifica la referencia de voz y el audio generado a 44,1 kHz. La conversión GGUF separa estas piezas con cuantizaciones distintas: Q8_0 para LM/DiT y F16 para el AudioVAE, de modo que el decodificador de audio mantenga la precisión mientras se reduce el tamaño del modelo principal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card destaca dos capacidades específicas del modelo: la clonación de voz sin transcripción (se aporta un WAV de referencia y el modelo infiere el timbre) y el manejo de mezcla de idiomas jemer-inglés en una misma frase. El código de conversión y el runtime Vulkan están publicados en el repositorio github.com/NukThean/voxpocket-v6-vulkan.

## Capacidades
- Síntesis de voz en jemer e inglés a 44,1 kHz, con soporte de frases que mezclan ambos idiomas.
- Clonación de voz sin transcripción: basta un fichero WAV de referencia para condicionar el timbre.
- Control de emoción en la generación, según las etiquetas declaradas del repositorio.
- Partición automática de textos largos: el CLI divide frases de jemer o inglés de más de 400 caracteres.
- Modo servidor de baja latencia con voz en caché y modo batch que carga el modelo una sola vez en VRAM.
- Aceleración Vulkan para GPU AMD mediante VoxCPM.cpp (Windows).
- No dispone de tool calling, llamadas a funciones ni razonamiento multi-paso: es un modelo exclusivamente de texto a voz.

## Casos de uso
- Narración local en jemer en equipos de consumo: con 984 MB de pesos en VRAM, un RX 6700 XT sintetiza 3,68 s de audio en 3,52 s totales de proceso, un factor adecuado para producción de contenidos en tarjetas de gama media.
- Doblaje y locución con voz propia: la clonación sin transcripción permite grabar una referencia de unos pocos segundos y mantener el mismo timbre en guiones largos, útil para podcasts o vídeos educativos.
- Atención al cliente en jemer e inglés: el soporte de mezcla de idiomas permite frases tipo la del benchmark ("សួស្តីបងប្អូនទាំងអស់គ្នា ថ្ងៃនេះយើងរៀន AI ជាមួយគ្នា។") en avisos y respuestas automatizadas bilingües.
- Servidor TTS en batch: en modo servidor en caliente alcanza RTF de 0,46 a 0,58, por lo que un solo proceso puede generar múltiples cuñas de un guion sin recargar el modelo.
- Prototipado de audio en Windows AMD sin Python de escritorio pesado: el paquete voxpocket-v6-vulkan-win64.zip incluye un CLI en Python que invoca directamente el backend Vulkan.
- Evaluación de Voice Cloning en investigación: la variante F16 (1,70 GB) sirve como línea base de máxima precisión para comparar frente a cuantizaciones Q8_0 en métricas de fidelidad de timbre y RTF.

## Benchmarks y rendimiento

| Métrica (misma frase km+en, Q8_0, cfg=2.0, steps=10) | CPU (i5-13400F, 8 hilos) | AMD RX 6700 XT (Vulkan) | Aceleración |
|---|---:|---:|---:|
| Velocidad de decodificación | 5,40 it/s | 22,43 it/s | 4,2× |
| AudioVAE encode (clip de referencia) | 6,441 s | 1,006 s | 6,4× |
| Inferencia del modelo (prefill + decode) | 13,921 s | 1,961 s | 7,1× |
| AudioVAE decode (44,1 kHz) | 2,790 s | 0,550 s | 5,1× |
| Tiempo total CLI en frío | 23,152 s | 3,517 s | 6,6× |
| RTF del modelo + decode (voz en caché) | 4,974 | 0,682 en frío / 0,46–0,58 en caliente | 7,3–10,8× |

| Lote de 3 cuñas en caliente (RX 6700 XT, Vulkan) | VoxPocket v6.3 | VoxCPM2 (audio.cpp 0.9.1) | Mejora |
|---|---:|---:|---:|
| Cuña 1 (km+en) | 1,93 s / 0,57 RTF | 2,75 s / 0,86 RTF | 33 % |
| Cuña 2 (en) | 1,93 s / 0,46 RTF | 2,70 s / 0,68 RTF | 31 % |
| Cuña 3 (km largo) | 4,64 s / 0,48 RTF | 5,88 s / 0,63 RTF | 24 % |
| Total generación | 8,50 s / 0,50 RTF | 11,33 s / 0,69 RTF | 28 % |
| Tiempo total con carga | 12,22 s / 0,71 RTF | 15,23 s / 0,92 RTF | 23 % |

| Ejecución CLI en frío de una sola cuña | Tamaño | Audio | Tiempo total |
|---|---:|---:|---:|
| VoxPocket v6.3 (voxpocket-v6-vulkan v1.0.1) | 0,89 B / 984 MB | 3,52 s a 44,1 kHz | 6,04 s |
| VoxCPM2 (audio.cpp 0.9.1 Vulkan) | 2,38 B / 2,95 GB | 3,20 s a 48 kHz | 13,13 s |
| VoxCPM2 (VoxGen Vulkan) | 2,38 B / 3,60 GB | 3,36 s a 48 kHz | 22,52 s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la información disponible; al tratarse de un modelo de síntesis de voz no son aplicables.

## Requisitos de hardware
- VRAM estimada: 984 MB con Q8_0 + AudioVAE F16 (uso diario) y aproximadamente 1,70 GB con la variante F16.
- GPU recomendadas: AMD Radeon RX 6700 XT con Vulkan, medida y validada por el autor; el backend solo soporta Vulkan en Windows, por lo que se apunta a GPU AMD con soporte Vulkan maduro.
- Cabe en GPU de consumo: sí, con menos de 1 GB de pesos, encaja en tarjetas de gama media y baja con al menos 2 GB de VRAM libre.
- Opciones de despliegue: exclusivamente VoxCPM.cpp mediante el paquete voxpocket-v6-vulkan-win64.zip y el CLI en Python (modos speak, batch y servidor). No es compatible con audio.cpp, VoxGen, vLLM, llama.cpp estándar, TGI ni Ollama.
- Latencia y throughput medidos (RX 6700 XT, Q8_0): 22,43 it/s en decodificación, RTF de 0,46 a 0,58 en modo servidor caliente, 0,682 en frío con voz en caché, y 3,52 s de audio generados en 3,517 s totales en CLI en frío. En CPU (i5-13400F, 8 hilos) el RTF sube a 4,974, inservible para producción en tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño Q8/F16 en disco | Contexto | Rendimiento en RX 6700 XT Vulkan | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| VoxPocket v6.3 Vulkan GGUF (esta ficha) | 0,89 B | 984 MB / 1,70 GB | No disponible | 0,50 RTF en lote caliente; 6,04 s en frío | Apache-2.0 | VoxCPM.cpp (Vulkan, Windows) |
| VoxCPM2 (audio.cpp 0.9.1) | 2,38 B | 2,95 GB Q8_0 | No disponible | 0,69 RTF en lote caliente; 13,13 s en frío | No disponible | audio.cpp Vulkan |
| VoxCPM2 (VoxGen) | 2,38 B | 3,60 GB | No disponible | 22,52 s en frío | No disponible | VoxGen Vulkan |
| VoxPocket v6 (original HF, no GGUF) | 0,89 B | No disponible | No disponible | No disponible | Apache-2.0 | Requiere runtime original VoxCPM |

Las cifras de RTF y tiempos son las reportadas por el autor de la conversión en el mismo equipo y con la misma cuña de referencia.

## Limitaciones y advertencias
- El backend es # exclusivo: la model card especifica que no es compatible con audio.cpp ni con VoxGen; solo funciona con VoxCPM.cpp y en Windows sobre Vulkan.
- Idiomas limitados a khmer e inglés; no se reporta soporte para castellano ni otros idiomas.
- Riesgo de uso indebido en clonación de voz: el modelo puede imitar timbres con una sola referencia de audio; el autor exige un formulario de aceptación para descargar y pide no suplantar identidades ni generar audio engañoso.
- Licencia Apache-2.0 en el original, con términos éticos de clonación añadidos por el conversor; la redistribución debe acreditar "VoxPocket, Ing Muyleang".
- La cuantización Q8_0 introduce una pérdida mínima acústica no medida formalmente; el autor recomienda la variante F16 como línea base de máxima precisión.
- Riesgo de alucinación en prosodia y pronunciación de nombres propios o extranjerismos fuera del par khmer-inglés, no cuantificado.
- No hay datos sobre sesgos de género, edad o acento en el córpus de entrenamiento, ni sobre la longitud de contexto máxima del LM/DiT.
- El CLI del conversor auto-parte frases mayores de 400 caracteres; textos muy largos generan múltiples segmentos y pueden perder coherencia prosódica entre ellos.
- Rendimiento medido solo en RX 6700 XT e i5-13400F: no hay validación publicada en NVIDIA, GPU discretas AMD más nuevas ni CPU ARM.

## Enlaces
- Repositorio Hugging Face de esta conversión: https://huggingface.co/Nukthean/VoxPocket-v6.3-Vulkan-GGUF
- Modelo base original: https://huggingface.co/muyleanging/VoxPocket-v6
- Motor Windows AMD Vulkan y CLI/servidor Python: https://github.com/NukThean/voxpocket-v6-vulkan
- Releases del motor Vulkan (voxpocket-v6-vulkan-win64.zip): https://github.com/NukThean/voxpocket-v6-vulkan/releases
- VoxCPM de OpenBMB (arquitectura base): no disponible en la información proporcionada
