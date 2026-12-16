# SpeechAntiSpoofingBenchmarks/ResCapsGuard

## Resumen

ResCapsGuard es un contramedida de deteccion de audio falsificado (anti-spoofing) basada en redes de capsulas, propuesta en el articulo "Capsule-based and TCN-based Approaches for Spoofing Detection in Voice Biometry" (Borodin et al., ETASR 2024). El modelo recibe una forma de onda de voz en bruto y devuelve una puntuacion donde un valor mas alto indica mayor probabilidad de que la voz sea genuina (bona fide). Es el hermano basado en capsulas de Res2TCNGuard, del mismo autor y familia.

El modelo se distribuye en formato ONNX con un tamano de repositorio de aproximadamente 0,2 GB y licencia MIT. Su relevancia radica en su uso como contramedida en sistemas de biometria de voz y en la deteccion de deepfakes de audio, un area en crecimiento ante la proliferacion de voces sinteticas generadas por TTS y clonacion de voz.

Aunque el rendimiento es competitivo en el conjunto de referencia ASVspoof2019_LA (EER del 1,86 %), los resultados en conjuntos mas recientes y diversos son notablemente peores, con tasas de error que superan el 40 % en varios benchmarks, lo que refleja la dificultad de generalizacion a dominios no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de capsulas (capsule network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda de audio) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible (independiente del idioma; opera sobre audio) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | ~0,2 GB |
| Entrada | Forma de onda de voz en bruto |
| Salida | Puntuacion continua (mayor = mas bona fide) |

## Arquitectura y entrenamiento

ResCapsGuard emplea una arquitectura de red de capsulas (capsule network) para la deteccion de spoofing en biometria de voz. A diferencia de los enfoques basados en transformers o en redes convolucionales temporales (TCN), las redes de capsulas codifican relaciones jerarquicas y espaciales entre caracteristicas mediante vectores de actividad, lo que en teoria permite capturar patrones mas robustos de artefactos de sintesis. El modelo procesa directamente la forma de onda de voz en bruto, sin necesidad de extraccion manual de caracteristicas como MFCC o espectrogramas.

El articulo de referencia (Borodin et al., ETASR 2024) compara enfoques basados en capsulas y en TCN para la deteccion de spoofing; ResCapsGuard es la variante de capsulas. No se dispone de informacion detallada sobre el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de aumento de datos o ajuste fino especificas. El modelo se evalua en el marco de SpeechAntiSpoofingBenchmarks, que agrupa multiples conjuntos de datos de anti-spoofing.

## Capacidades

- Deteccion de audio falsificado (voice-deepfake detection) a partir de forma de onda en bruto.
- Clasificacion binaria implicita mediante puntuacion continua: mayor valor indica voz genuina.
- Evaluacion en multiples benchmarks de anti-spoofing: ASVspoof2019_LA, ASVspoof2021_LA, ASVspoof2021_DF, ASVspoof5, CD-ADD, InTheWild, SONAR, LibriSeVoc, CFAD, CVoiceFake_small, DeepVoice, ArAD, DECRO, J-SPAW_LA, ODSS, HABLA, DFADD, PyAra, XMAD, LRLspoof, ADD22_eval_31, ADD2023_track12_test_r1, EmoFake_test, EmoSpoofTTS.
- Operacion independiente del idioma (procesa audio, no texto).
- No soporta tool calling, generacion de texto, razonamiento, codigo, vision ni capacidades de agente; es un modelo discriminativo de audio.

## Casos de uso

- Verificacion de autenticidad en sistemas de biometria de voz: el modelo puede integrarse como contramedida en un pipeline de reconocimiento de hablante para rechazar intentos de suplantacion con voz sintetica, evaluando cada grabacion con la puntuacion de bona fide antes de aceptar la identidad.
- Deteccion de deepfakes en llamadas telefonicas: en centros de atencion o verificacion telefonica, se puede ejecutar el modelo sobre segmentos de audio entrantes para marcar llamadas sospechosas de usar voz clonada, especialmente util en conjuntos como ASVspoof2019_LA donde el EER es bajo (1,86 %).
- Moderacion de contenido en plataformas de audio: analisis de grabaciones subidas por usuarios para detectar voces sinteticas generadas por TTS, usando el modelo como filtro preliminar en pipelines de moderacion.
- Investigacion en anti-spoofing: el modelo sirve como linea base reproducible en el marco SpeechAntiSpoofingArena para comparar enfoques de capsulas frente a TCN y otros sistemas en multiples conjuntos de datos.
- Auditoria de datasets de voz: verificacion de la presencia de muestras sinteticas en corpus de habla antes de usarlos para entrenar sistemas de biometria o ASR.
- Evaluacion de robustez de sistemas TTS: uso del modelo para medir si las voces generadas por un sistema TTS concreto son detectables como sinteticas, informando sobre la calidad o el realismo del generador.
- Filtrado en tiempo real en dispositivos con recursos limitados: al distribuirse en ONNX y con un tamano de repositorio de 0,2 GB, puede desplegarse en entornos de inferencia ligera para analisis de audio en el borde.

## Benchmarks y rendimiento

Los resultados publicados en la model card (tasa de error igual, EER, y tasa de exito de 1-SRR) son los siguientes:

| Conjunto de datos | Metrica | Valor |
|---|---|---|
| ASVspoof2019_LA | EER | 1,86 % |
| ASVspoof2021_LA | EER | 18,70 % |
| ASVspoof2021_DF | EER | 17,00 % |
| ASVspoof5 | EER | 41,29 % |
| CD-ADD | EER | 54,55 % |
| InTheWild | EER | 55,92 % |
| SONAR | EER | 42,11 % |
| LibriSeVoc | EER | 42,22 % |
| CFAD | EER | 37,83 % |
| CVoiceFake_small | EER | 57,34 % |
| DeepVoice | EER | 38,71 % |
| ArAD | EER | 48,55 % |
| DECRO | EER | 21,72 % |
| J-SPAW_LA | EER | 41,58 % |
| ODSS | EER | 51,96 % |
| HABLA | EER | 38,68 % |
| DFADD | EER | 41,73 % |
| PyAra | EER | 33,27 % |
| XMAD | EER | 48,00 % |
| LRLspoof | 1-SRR | 27,26 % |
| ADD22_eval_31 | EER | 23,55 % |
| ADD2023_track12_test_r1 | EER | 43,21 % |
| EmoFake_test | EER | 24,27 % |
| EmoSpoofTTS | 1-SRR | 95,86 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible, aunque la model card enlaza a la SpeechAntiSpoofingArena donde se puede consultar el ranking y el tier del sistema.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa ~0,2 GB en ONNX, por lo que la huella en memoria es reducida y compatible con CPU y GPU de gama baja.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, es viable en GPU consumer (RTX 3060, RTX 4090) y en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM disponible, dado el tamano del artefacto ONNX.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), integracion via Hugging Face Spaces (SpeechAntiSpoofingArena); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo discriminativo de audio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ResCapsGuard | Capsule network | no disponible | Forma de onda de audio | EER 1,86 % en ASVspoof2019_LA | MIT | Hugging Face (ONNX) |
| Res2TCNGuard | TCN | no disponible | Forma de onda de audio | no disponible en la informacion proporcionada | no disponible | Hugging Face (mismo autor) |
| Otros sistemas de SpeechAntiSpoofingArena | no disponible | no disponible | audio | ranking en la arena | no disponible | Hugging Face Spaces |

La comparativa se limita a Res2TCNGuard, el modelo hermano del mismo autor basado en TCN, y a los sistemas agregados en la SpeechAntiSpoofingArena. No se dispone de datos de benchmarks de Res2TCNGuard en la informacion proporcionada para establecer una comparacion numerica directa.

## Limitaciones y advertencias

- Generalizacion limitada: aunque el EER es bajo en ASVspoof2019_LA (1,86 %), en conjuntos mas recientes y diversos supera el 40 % (por ejemplo, 54,55 % en CD-ADD, 55,92 % en InTheWild, 57,34 % en CVoiceFake_small), lo que indica una degradacion notable en dominios no vistos.
- Riesgo de falsos positivos y falsos negativos en produccion: las tasas de error elevadas en varios benchmarks implican que no debe usarse como unico mecanismo de decision en sistemas criticos de biometria.
- Sesgos conocidos: no disponibles en la informacion proporcionada; la evaluacion en conjuntos multilingues (PyAra, XMAD, LRLspoof) sugiere variabilidad segun el idioma y el tipo de ataque.
- Dependencia del dominio de entrenamiento: el rendimiento cae drasticamente fuera de ASVspoof2019_LA, por lo que se recomienda validar en el dominio objetivo antes de desplegar.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero sin garantias implicitas.
- Caveat para produccion: el modelo devuelve una puntuacion continua, no una etiqueta binaria; es necesario definir un umbral calibrado segun el coste de falsos positivos y falsos negativos.
- No es un modelo generativo: no produce texto ni realiza tareas de razonamiento, codigo o vision.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/ResCapsGuard
- SpeechAntiSpoofingArena (Space): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=rescapsguard
- Modelo hermano Res2TCNGuard: https://huggingface.co/SpeechAntiSpoofingBenchmarks/Res2TCNGuard
- Articulo de referencia: Borodin et al., "Capsule-based and TCN-based Approaches for Spoofing Detection in Voice Biometry", ETASR 2024 (no se proporciona URL directa en la informacion disponible)
