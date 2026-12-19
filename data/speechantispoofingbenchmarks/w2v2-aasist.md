# SpeechAntiSpoofingBenchmarks/W2V2-AASIST

## Resumen

W2V2-AASIST es un modelo de detección de audio falso (anti-spoofing) que combina un front-end auto-supervisado wav2vec 2.0 (variante XLS-R de 300M de parámetros) con un back-end AASIST basado en atención de grafos espectro-temporales. Lo desarrolla el grupo SpeechAntiSpoofingBenchmarks y procede del trabajo "Automatic speaker verification spoofing and deepfake detection using wav2vec 2.0 and data augmentation" (Tak, Todisco, Wang, Jung, Yamagishi y Evans, Odyssey 2022).

El modelo resuelve un problema concreto: distinguir voz humana genuina (bona fide) de voz sintética o manipulada (spoof), algo crítico para sistemas de verificación de locutor (ASV) y para la detección de deepfakes de audio. Recibe una forma de onda de voz en bruto y devuelve una puntuación donde un valor más alto indica mayor probabilidad de que la voz sea genuina.

Su relevancia actual radica en que el ecosistema de benchmarks de anti-spoofing lo evalúa de forma continua en más de veinte conjuntos de datos (ASVspoof2019/2021/5, InTheWild, ADD, EmoFake, entre otros), lo que permite compararlo de forma reproducible frente a otros detectores. Se distribuye en formato ONNX con licencia MIT y un tamaño de repositorio de 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 (XLS-R 300M) como front-end + AASIST (graph attention espectro-temporal) como back-end |
| Parametros totales | Aproximadamente 300M en el front-end XLS-R (cifra del back-end no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; ventana de entrada en muestras no especificada) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | No disponible (modelo acustico multilingue por herencia de XLS-R, no declarado explicitamente) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas acopladas de extremo a extremo. El front-end es wav2vec 2.0 en su variante XLS-R de 300M de parámetros, preentrenado de forma auto-supervisada sobre audio multilingüe, que se ajusta finamente de forma conjunta con el back-end. El back-end es AASIST, una red de atención de grafos espectro-temporales que modela las relaciones entre parches tiempo-frecuencia para discriminar artefactos de síntesis y manipulación.

El entrenamiento se apoya en aumento de datos (data augmentation), según el artículo de Odyssey 2022 que da origen al modelo. No se dispone en la información proporcionada del número exacto de tokens o muestras de audio empleados, ni de la composición detallada del dataset, ni de si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). La innovación técnica destacable es el uso de un front-end auto-supervisado de gran escala (XLS-R) en lugar de características acústicas clásicas como LFCC o CQT, lo que mejora la generalización a condiciones no vistas.

## Capacidades

- Detección binaria de voz genuina frente a voz sintética o manipulada (anti-spoofing), devolviendo una puntuación continua donde mayor valor implica mayor probabilidad de bona fide.
- Detección de deepfakes de audio generados por sistemas TTS y de conversión de voz.
- Evaluación de sistemas de verificación de locutor (ASV) frente a ataques de suplantación.
- Funcionamiento sobre forma de onda de voz en bruto, sin extracción manual de características.
- Robustez evaluada en más de veinte benchmarks, incluyendo condiciones in-the-wild y conjuntos multilingües.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo discriminativo, no generativo.
- Capacidades multilingües no declaradas explícitamente, aunque el front-end XLS-R es multilingüe por construcción.

## Casos de uso

- Verificación de locutor en banca y telecomunicaciones: el modelo actúa como filtro previo que puntúa cada audio entrante y rechaza aquellos con alta probabilidad de ser sintéticos antes de pasar al sistema ASV, reduciendo ataques de suplantación.
- Detección de deepfakes en contenidos audiovisuales: integrado en pipelines de moderación, permite marcar automáticamente audios sospechosos en plataformas de vídeo o redes sociales antes de su publicación.
- Autenticación por voz en servicios de atención telefónica: al evaluar la puntuación bona fide en tiempo real, se puede exigir una segunda factor de autenticación cuando el score cae por debajo de un umbral configurable.
- Auditoría de datasets de voz: antes de entrenar modelos TTS o ASR, el detector permite filtrar grabaciones sintéticas o manipuladas que contaminarían el corpus.
- Evaluación comparativa de generadores de voz: sirve como métrica objetiva (EER) para medir la detectabilidad de un sistema TTS o de conversión de voz concreto.
- Monitorización de fraude en call centers: análisis por lotes de grabaciones para identificar llamadas generadas por voz sintética en reclamaciones o transacciones sospechosas.
- Investigación en seguridad de biometría: línea base reproducible para comparar nuevos detectores de spoofing gracias a su evaluación pública en el arena de SpeechAntiSpoofingBenchmarks.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la tasa de error igual (EER) en distintos conjuntos de evaluación. Menor EER indica mejor rendimiento.

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| ASVspoof2019_LA | EER | 0,22 % |
| ASVspoof2021_LA | EER | 8,11 % |
| ASVspoof2021_DF | EER | 8,32 % |
| InTheWild | EER | 11,22 % |
| CD-ADD | EER | 38,57 % |
| SONAR | EER | 46,12 % |
| LibriSeVoc | EER | 11,21 % |
| CFAD | EER | 17,28 % |
| CVoiceFake_small | EER | 21,79 % |
| ASVspoof5 | EER | 16,25 % |
| DeepVoice | EER | 45,06 % |
| ArAD | EER | 30,98 % |
| DECRO | EER | 9,57 % |
| J-SPAW_LA | EER | 26,17 % |
| ODSS | EER | 39,22 % |
| HABLA | EER | 7,11 % |
| DFADD | EER | 11,92 % |
| PyAra | EER | 3,01 % |
| XMAD | EER | 24,14 % |
| LRLspoof | 1-SRR | 28,06 % |
| ADD22_eval_31 | EER | 14,80 % |
| ADD2023_track12_test_r1 | EER | 27,75 % |
| EmoFake_test | EER | 1,34 % |
| EmoSpoofTTS | 1-SRR | 70,98 % |

No se han proporcionado en la información disponible resultados comparativos frente a otros modelos concretos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,7 GB en formato ONNX; en FP32 el modelo de aproximadamente 300M de parámetros requiere del orden de 1,2 GB solo para pesos, más activaciones, por lo que se estima un consumo de 2 a 3 GB en inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores funcionan sin problema. Para procesamiento por lotes a gran escala se recomiendan A100, H100 o L40S.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: al estar en formato ONNX, es compatible con ONNX Runtime (CPU y GPU), TensorRT y cualquier runtime que soporte el formato. No se distribuye en GGUF, por lo que llama.cpp u Ollama no son aplicables directamente. vLLM y TGI no están orientados a modelos discriminativos de audio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| W2V2-AASIST | ~300M (front-end XLS-R) + back-end AASIST | wav2vec 2.0 + graph attention | MIT | ONNX en Hugging Face |
| AASIST clasico | No disponible | Espectrograma + graph attention | No disponible | Repositorio de investigacion |
| RawNet2 | No disponible | Red neuronal sobre waveform en bruto | No disponible | Repositorio de investigacion |
| WavLM-based anti-spoofing | No disponible | WavLM + back-end | No disponible | No disponible |

La información disponible no permite establecer una comparativa cuantitativa detallada con estos modelos; los datos de EER de W2V2-AASIST sí están publicados en su model card y son reproducibles a través del arena de SpeechAntiSpoofingBenchmarks.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de clasificación errónea: los EER elevados en conjuntos como SONAR (46,12 %), DeepVoice (45,06 %) y ODSS (39,22 %) indican que el modelo no generaliza bien a todos los dominios de ataque.
- El rendimiento cae notablemente en condiciones in-the-wild (InTheWild, EER 11,22 %) y en ataques de conversión de voz (ASVspoof2021_DF, 8,32 %), por lo que no debe usarse como único mecanismo de seguridad.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque el modelo hereda los sesgos del corpus de preentrenamiento de XLS-R.
- Limitaciones de idioma: la model card no declara idiomas soportados; el rendimiento en lenguas de bajos recursos se refleja en LRLspoof (1-SRR 28,06 %), lo que sugiere menor fiabilidad en esos escenarios.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las licencias de los datasets de evaluación empleados si se redistribuyen resultados.
- Caveat para producción: el modelo devuelve una puntuación, no una decisión binaria; es necesario calibrar el umbral según el coste de falsos positivos y falsos negativos del caso de uso concreto.
- Los repositorios y el arena de evaluación pueden actualizarse; los valores de EER publicados corresponden a la versión de la model card en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/W2V2-AASIST
- SpeechAntiSpoofingArena (demo y ranking): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Articulo de origen (arXiv): https://arxiv.org/abs/2202.12233
