# SpeechAntiSpoofingBenchmarks/AASIST

## Resumen

AASIST (Audio Anti-Spoofing using Integrated Spectro-Temporal Graph Attention Networks) es un contramedida de deteccion de deepfakes de voz publicado originalmente por Jung et al. en ICASSP 2022. Este repositorio de Hugging Face, mantenido por SpeechAntiSpoofingBenchmarks, empaqueta el checkpoint oficial de la variante `AASIST` (no la variante ligera AASIST-L) entrenado sobre ASVspoof2019 LA, en formato ONNX y bajo licencia MIT. El modelo recibe una forma de onda de voz en bruto y devuelve una puntuacion donde un valor mas alto indica mayor probabilidad de audio bona fide (autentico).

El interes actual del modelo radica en su papel como referencia historica en el campo del anti-spoofing de voz: con solo 297.866 parametros (0,298 M) y un repositorio de 0,2 GB, ofrece un rendimiento excelente en el dominio en el que fue entrenado (EER del 0,83 % en ASVspoof2019 LA) pero se degrada notablemente en condiciones fuera de dominio, con tasas de error que superan el 40 % en varios conjuntos de evaluacion modernos. Esto lo convierte en una linea base util para investigacion y para entender la evolucion de las tecnicas de deteccion, no en un detector listo para produccion.

La ficha se centra en el artefacto publicado en Hugging Face como modelo ONNX de inferencia, no en el codigo de entrenamiento original del repositorio clovaai/aasist.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con graph attention networks espectro-temporales integradas (AASIST) |
| Parametros totales | 297.866 (0,298 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (artefacto distribuido en ONNX) |
| Idiomas soportados | no disponible (deteccion acustica independiente del idioma en teoria; sin declaracion oficial) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

AASIST es una red neuronal disenada especificamente para anti-spoofing de voz que combina un front-end de extraccion de caracteristicas espectro-temporales con graph attention networks (GAT) que modelan las relaciones entre nodos espectrales y temporales de forma integrada. La innovacion principal del trabajo original es el uso de un grafo heterogeneo que captura simultaneamente patrones locales y globales, lo que permite detectar artefactos sutiles introducidos por sistemas de sintesis de voz y conversion de voz. El modelo consume directamente la forma de onda en bruto y produce una puntuacion escalar de autenticidad.

El checkpoint publicado corresponde al entrenamiento oficial sobre el subconjunto ASVspoof2019 LA (logical access), siguiendo el protocolo del repositorio clovaai/aasist. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens o muestras de audio, la composicion completa del dataset, ni sobre el uso de tecnicas de refinamiento posteriores (RLHF/DPO no aplican a este tipo de modelo). La variante publicada es la `AASIST` completa, no la `AASIST-L` reducida. El artefacto se distribuye como modelo ONNX para inferencia.

## Capacidades

- Deteccion de audio deepfake: clasifica una forma de onda de voz como bona fide o spoof, devolviendo una puntuacion continua (mayor = mas autentico).
- Anti-spoofing para sistemas de verificacion de hablante (ASV): pensado como contramedida en pipelines de autenticacion biometrica por voz.
- Funcionamiento sobre waveform en bruto: no requiere extraccion manual de caracteristicas; el modelo procesa la senal de audio directamente.
- Independencia teorica del idioma: al operar sobre caracteristicas acusticas, no depende de transcripcion ni de un idioma concreto, aunque no hay declaracion oficial al respecto.
- Inferencia ligera: con 0,298 M de parametros, es adecuado para despliegue en entornos con recursos limitados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio generativo: es exclusivamente un clasificador binario de autenticidad de voz.

## Casos de uso

- Linea base en investigacion de anti-spoofing: util para comparar nuevos detectores contra un modelo de referencia bien conocido con resultados publicados en multiples benchmarks (ASVspoof2019, ASVspoof2021, InTheWild, etc.).
- Verificacion de autenticidad en sistemas de autenticacion por voz: integrado como segunda etapa de un pipeline ASV para rechazar intentos de suplantacion con audio sintetico, aunque su degradacion fuera de dominio limita su uso en produccion sin ajuste fino.
- Filtrado de audio en plataformas de contenido: precribado de grabaciones subidas por usuarios para marcar posibles voces sinteticas antes de una revision humana.
- Deteccion de fraude telefonico: analisis de llamadas entrantes para senalar posibles deepfakes de voz en escenarios de ingenieria social, como capa complementaria a otras senales.
- Evaluacion de sistemas TTS y de conversion de voz: uso del modelo como discriminador para medir la calidad y naturalidad de audios generados durante el desarrollo de sistemas de sintesis.
- Educacion y prototipado: ejemplo compacto y de licencia permisiva (MIT) para ensenar tecnicas de graph attention aplicadas a audio o para construir demos interactivas de deteccion de deepfakes.
- Benchmarking de robustez: su marcada caida de rendimiento fuera de dominio lo hace util para estudiar generalizacion y sesgos de dominio en detectores de audio.

## Benchmarks y rendimiento

Resultados de EER (Equal Error Rate, menor es mejor) publicados en la model card. La metrica 1-SRR se reporta para dos conjuntos concretos.

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| ASVspoof2019 LA | EER | 0,83 % |
| ASVspoof2021 LA | EER | 12,35 % |
| ASVspoof2021 DF | EER | 17,04 % |
| InTheWild | EER | 43,01 % |
| CD-ADD | EER | 51,05 % |
| SONAR | EER | 57,61 % |
| LibriSeVoc | EER | 37,98 % |
| CFAD | EER | 46,11 % |
| CVoiceFake_small | EER | 54,35 % |
| ASVspoof5 | EER | 35,53 % |
| DeepVoice | EER | 46,02 % |
| ArAD | EER | 46,07 % |
| DECRO | EER | 29,74 % |
| J-SPAW_LA | EER | 39,82 % |
| ODSS | EER | 50,41 % |
| HABLA | EER | 37,36 % |
| DFADD | EER | 39 % |
| PyAra | EER | 29,89 % |
| XMAD | EER | 47,11 % |
| LRLspoof | 1-SRR | 30,83 % |
| ADD22_eval_31 | EER | 30,93 % |
| ADD2023_track12_test_r1 | EER | 47,75 % |
| EmoFake_test | EER | 13,6 % |
| EmoSpoofTTS | 1-SRR | 78,54 % |

No se proporcionan en la informacion disponible resultados comparativos directos con otros modelos en estos mismos conjuntos, mas alla de los enlaces a la SpeechAntiSpoofingArena donde puede consultarse el ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Con 0,298 M de parametros, el modelo ocupa del orden de unos pocos MB en memoria en precision completa; el repositorio completo (0,2 GB) incluye el artefacto ONNX y posibles ficheros auxiliares.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; una CPU moderna puede ejecutar la inferencia con latencia aceptable. GPU como T4, RTX 3060 o superiores no suponen cuello de botella.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo e incluso en CPU y dispositivos embebidos, dado su tamano minimo.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto), con posibilidad de exportacion a otros runtimes. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el reducido numero de parametros, se espera una latencia muy baja por fragmento de audio, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| AASIST (este) | 0,298 M | Graph attention espectro-temporal | MIT | Hugging Face (ONNX) |
| AASIST-L | no disponible | Variante ligera de AASIST | no disponible | Repositorio clovaai/aasist |
| Otros detectores del arena | no disponible | no disponible | no disponible | SpeechAntiSpoofingArena |

No se dispone en la informacion proporcionada de datos comparativos de rendimiento entre AASIST y alternativas concretas sobre los mismos conjuntos. La SpeechAntiSpoofingArena referenciada en la model card permite consultar rankings comparativos actualizados.

## Limitaciones y advertencias

- Degradacion severa fuera de dominio: el EER pasa del 0,83 % en ASVspoof2019 LA a valores superiores al 40 % en conjuntos como InTheWild, CD-ADD, SONAR, CVoiceFake_small u ODSS, lo que indica una generalizacion muy limitada a condiciones acusticas y ataques no vistos en entrenamiento.
- Entrenado exclusivamente sobre ASVspoof2019 LA: no incorpora datos de ataques mas recientes ni de dominios diversos; su uso en produccion sin ajuste fino o sin ensembles es arriesgado.
- Riesgo de falsos negativos y falsos positivos elevado en escenarios reales: un EER del 50 % equivale practicamente a azar en algunos conjuntos.
- Sin informacion sobre sesgos: no se documentan sesgos por idioma, genero, edad o acento; la independencia linguistica es teorica y no esta validada oficialmente.
- Licencia MIT: permisiva para uso comercial, pero el autor del artefacto no ofrece garantias sobre el rendimiento en produccion.
- Modelo de clasificacion binaria: no genera texto ni audio, no soporta instrucciones ni razonamiento; no debe confundirse con un LLM.
- El repositorio es un empaquetado de terceros (SpeechAntiSpoofingBenchmarks) del checkpoint oficial de clovaai; conviene verificar la integridad y procedencia del ONNX antes de desplegarlo.
- No se documentan requisitos de preprocesado (frecuencia de muestreo, duracion de audio) en la informacion disponible; es necesario consultar el codigo original para detalles de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/AASIST
- SpeechAntiSpoofingArena (ranking y evaluacion): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=aasist
- Codigo oficial: https://github.com/clovaai/aasist
- Paper (arXiv): https://arxiv.org/abs/2110.01200
