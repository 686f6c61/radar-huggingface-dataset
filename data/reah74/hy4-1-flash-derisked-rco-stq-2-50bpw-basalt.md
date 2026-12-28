# reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt

## Resumen

Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt es un empaquetado cuantizado de un solo archivo del checkpoint Blackfrost-Research/Hy4.1-flash-DERISKED, una variante del modelo multimodal tencent/Hy4.1-flash. Lo publica el usuario reah74 bajo la librería Basalt (formato propietario de ese motor de inferencia) y aplica cuantización STQ-Trellis de precisión mixta exclusivamente a los 41 bloques de expertos enrutados de la arquitectura MoE, dejando el tronco denso, la torre de visión SigLIP2, la tabla Engram y el drafter DFly2.1 en sus rutas estándar del motor.

El modelo base tiene 220,26 mil millones de parámetros en BF16 (410,29 GiB) y una arquitectura híbrida de 42 capas (1 densa y 41 MoE con 512 expertos enrutados, top-16 más un experto compartido), anchura latente de 1536, 12 cabezas de atención MLA dispersa y 30 de ventana deslizante, contexto de 1M tokens, una tabla Engram de 4 capas y soporte de visión mediante SigLIP2. La cuantización reduce el paquete final a 113,34 GiB (121,70 GB), con una media efectiva de 4,42 bits por peso en el conjunto del archivo y 2,5046 bpw en los expertos enrutados.

Su relevancia radica en que demuestra que un modelo MoE de más de 200 mil millones de parámetros puede ejecutarse en una GPU de consumo de 16 GB (RTX 5080) mediante una asignación de bits por experto guiada por tablas de importancia de GSQ-RCO, sin reimplementar GSQ ni RCO y sin usar pesos GGUF de terceros. La ficha es útil para evaluar si este empaquetado es viable en producción o solo como experimento de cuantización extrema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | hy4flash (HYV4FlashForConditionalGeneration): 42 capas (1 densa + 41 MoE), 512 expertos enrutados top-16 + 1 compartido, anchura latente 1536, 12 MLA dispersa + 30 SWA, Engram de 4 capas, visión SigLIP2, drafter DFly2.1 |
| Parámetros totales | 220,26 B (checkpoint fuente BF16, 410,29 GiB) |
| Parámetros activos | No disponible |
| Longitud de contexto | 1M tokens |
| Tipos de cuantización | Expertos enrutados: STQ-Trellis PAIR1 W16, experts.layout v8 por experto, IDs de tipo 192..212 (n=34..52, 2,125–3,25 bpw). Tronco denso: Q8_0/BF16. Embedding: Q8_0. Head: BF16 en archivo, Q8_0 al cargar. Engram: F8_E4M3_RAW. Visión: BF16. Drafter: BF16 en disco, Q4_0/Q8_0 al cargar |
| Idiomas soportados | en, ko, zh, multilingüe |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | Basalt v2 STQ-Trellis (archivo único, 121.701 GB, SHA-256 e4dac2eaad0797d7506df7c9c71f6ecd28d0062e65b459a9f6aaeacf3a0a4f95) |

## Arquitectura y entrenamiento

La arquitectura hy4flash es un transformer MoE con mezcla de atención: 12 capas de atención multi-cabeza latente dispersa (MLA) y 30 de ventana deslizante (SWA), más una tabla Engram de 4 capas (capas 1, 11, 21 y 31) que ocupa 59,01 GiB en el paquete y se lee por filas con `--ple-io direct` sin consumo de RAM. Cada capa MoE contiene 512 expertos enrutados con top-16 más un experto compartido, lo que da 20.992 expertos y 62.976 matrices en total. La torre de visión SigLIP2 y su proyector ocupan 0,973 GiB en BF16 y solo aceptan imágenes (Basalt Hy4.1 no soporta vídeo). El drafter DFly2.1 (1,587 GiB en BF16 en disco, unos 0,87 GiB de VRAM al cargar) habilita decodificación especulativa verificada.

La cuantización se aplica solo a los expertos enrutados, partiendo directamente de los safetensors BF16 de DERISKED. La señal de importancia son los valores medios de bpw asignados por las builds IQ2_XXS e IQ2_S de GSQ-RCO a cada tensor de experto (capa, gate/up) y (capa, down), sin leer ningún peso GGUF. La asignación sigue un mapa monótono `m = clip(0,75 × score + 0,7035, 2,125, 3,25)` redondeado a la rejilla de 0,125 bpw con n par entre 34 y 52; el offset se calibró para que la media ponderada real sobre los 20.992 expertos (incluidos los vectores FP16 suh/svh) sea 2,504573 bpw. Dentro de cada capa, el 25% de expertos más "calientes" según el perfil de rango de enrutamiento de Basalt (`hy4flash-42x512.prof`) sube a n+2 y el 25% más frío baja a n−2, siempre que la tasa base no esté en el límite de 34. No hay reimplementación de GSQ ni de RCO, ni pesos GGUF de ISTA-DASLab, ni pesos STQ de florian862-art.

## Capacidades

- Generación de texto y razonamiento multimodal (imagen-texto a texto) mediante la torre SigLIP2.
- Procesamiento de imágenes: el pipeline es image-text-to-text; no hay soporte de vídeo ni de audio.
- Capacidades multilingües en inglés, coreano, chino y otros idiomas (etiqueta "multilingual").
- Decodificación especulativa con el drafter DFly2.1 integrado en el paquete.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- El paquete está pensado para ejecutarse con el binario Basalt v0.11.0 (commit b561e055e8482b75277ef93afef30b124ce93482) compilado con `BASALT_MODELS=hy4flash;qwen4exp;gemma4;museglimmer`.

## Casos de uso

- Inferencia de un MoE de 220 B en una GPU de consumo de 16 GB: el paquete cabe en una RTX 5080 16 GB (probado con Ryzen 9 7900 y 64 GB de RAM en Windows 11), lo que permite experimentar con un modelo de escala de servidor en hardware de escritorio.
- Análisis de documentos largos con imágenes: con 1M tokens de contexto y visión SigLIP2, se pueden pasar informes escaneados, capturas o diagramas junto con texto extenso para extracción de información y resumen.
- Asistente multilingüe para mercados asiáticos: el soporte de en, ko y zh permite atender consultas en esos idiomas con un único modelo.
- Evaluación de técnicas de cuantización extrema: el paquete sirve como referencia reproducible para estudiar el impacto de asignar 2,125–3,25 bpw por experto frente a una asignación uniforme por capa (el autor preparó un plan de control de igual tamaño).
- Investigación sobre decodificación especulativa: el drafter DFly2.1 verificado permite medir ganancias de throughput en un MoE grande con cuantización agresiva.
- Prototipado de pipelines image-text-to-text en local: al no requerir clústeres, es adecuado para pruebas de concepto de clasificación de imágenes con instrucciones textuales.
- Benchmarking de motores de inferencia: el formato Basalt v2 STQ-Trellis y el perfil de enrutamiento permiten comparar latencia y calidad frente a otras rutas de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad que aparece en la model card es una comparación interna de NMSE y similitud coseno sobre una muestra de 25 expertos entre el plan refinado por experto y un plan uniforme por capa: el plan refinado obtuvo NMSE medio 0,03204 y coseno (el valor de coseno queda truncado en la información proporcionada). No hay cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 113,34 GiB en disco, pero el autor lo probó en una RTX 5080 de 16 GB, lo que indica que la carga es por secciones y con desalojo a RAM; la tabla Engram se lee por filas con `--ple-io direct` (0 GiB de RAM adicional). El drafter ocupa unos 0,87 GiB de VRAM al cargar.
- GPU recomendadas: RTX 5080 16 GB (configuración probada por el autor). No se han documentado pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, al menos en RTX 5080 16 GB con 64 GB de RAM de sistema.
- Opciones de despliegue: binario Basalt v0.11.0 con `BASALT_MODELS=hy4flash;qwen4exp;gemma4;museglimmer` y la opción `--ple-io direct`. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt (este) | 220,26 B (MoE) | 1M | STQ-Trellis 2,50 bpw en expertos, 4,42 bpw efectivo | Tencent Hy License 1.0 | Hugging Face, formato Basalt |
| Blackfrost-Research/Hy4.1-flash-DERISKED | 220,26 B (MoE) | 1M | BF16 (410,29 GiB) | Tencent Hy License 1.0 | Hugging Face, safetensors |
| tencent/Hy4.1-flash | 220,26 B (MoE) | 1M | BF16 | Tencent Hy License 1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Las builds GSQ-RCO de ISTA-DASLab se citan como fuente de las tablas de importancia, pero no se incluyen sus pesos ni resultados.

## Limitaciones y advertencias

- Licencia Tencent Hy License 1.0: es una licencia "other" con posibles restricciones para uso comercial; hay que revisar el archivo LICENSE antes de desplegar en producción.
- El paquete es un experimento de cuantización extrema (2,50 bpw en expertos) sin benchmarks publicados; la pérdida de calidad frente al BF16 no está cuantificada.
- Solo funciona con el motor Basalt v0.11.0 y una build concreta; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en infraestructura estándar.
- La conversión de la tabla Engram a F8_E4M3 solo conserva el 6,24% de valores exactos, con un error RMS relativo del 2,658%, lo que puede afectar a tareas que dependan de esa memoria.
- No hay soporte de vídeo ni de audio; la entrada multimodal se limita a imágenes.
- El modelo base DERISKED modificó 50 de 1.968 tensores (16 de 132 shards) y la lista exacta de claves no se publica; el paquete protege la clase residual-writer manteniendo el tronco denso fuera de STQ, pero no se puede verificar tensor a tensor qué se alteró.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- El nombre del modelo incluye "DERISKED", un modificador no oficial sobre el modelo de Tencent; conviene tratar los resultados con cautela en entornos regulados.

## Enlaces

- Hugging Face: https://huggingface.co/reah74/Hy4.1-flash-DERISKED-RCO-STQ-2.50bpw-Basalt
- Modelo base: https://huggingface.co/Blackfrost-Research/Hy4.1-flash-DERISKED
- Modelo upstream: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: archivo LICENSE dentro del repositorio de Hugging Face (license_link: LICENSE)
