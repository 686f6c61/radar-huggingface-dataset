# SpeechAntiSpoofingBenchmarks/Res2TCNGuard

## Resumen

Res2TCNGuard es un contramedida de anti-spoofing de audio (deteccion de deepfakes de voz) basada en una red temporal convolucional (TCN) con bloques residuales, propuesta en el articulo "Capsule-based and TCN-based Approaches for Spoofing Detection in Voice Biometry" (Borodin et al., ETASR 2024). El modelo recibe una forma de onda de voz en bruto y devuelve una puntuacion donde un valor mas alto indica mayor probabilidad de que el audio sea bona fide (locucion genuina) frente a un ataque de suplantacion.

Su relevancia actual radica en la proliferacion de voces sinteticas de alta calidad (TTS y clonacion de voz), que amenazan sistemas de verificacion biomedica de locutor (ASV) y procesos de autenticacion. Res2TCNGuard ofrece un detector ligero, distribuido en formato ONNX (repo de 0,2 GB) y con licencia MIT, lo que facilita su integracion en pipelines de produccion sin restricciones de uso comercial.

El modelo se distribuye en el ecosistema de SpeechAntiSpoofingBenchmarks junto a un espacio de evaluacion abierto (SpeechAntiSpoofingArena) con resultados publicados en mas de veinte bases de datos de spoofing, lo que permite comparar su comportamiento de forma transparente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN (temporal convolutional network) con bloques residuales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada: forma de onda de audio en bruto) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible (el modelo opera sobre senal de audio, no sobre texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,2 GB |
| Entrada | forma de onda de voz en bruto |
| Salida | puntuacion continua (mayor = mas bona fide) |

## Arquitectura y entrenamiento

El modelo emplea una red temporal convolucional (TCN) con conexiones residuales, una arquitectura disenada para modelar dependencias temporales de largo alcance en secuencias de audio mediante convoluciones dilatadas. A diferencia de los enfoques clasicos basados en caracteristicas espectrales (LFCC, CQCC) o en transformers, la TCN opera directamente sobre la forma de onda, lo que reduce el preprocesado y permite capturar artefactos de sintesis en el dominio temporal.

El articulo de referencia (Borodin et al., ETASR 2024) propone enfoques basados en capsulas y en TCN para la deteccion de suplantacion en biometria de voz. No se dispone en la informacion proporcionada de datos sobre el numero de tokens o horas de audio de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino como DPO o RLHF. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal, que no aplican a un modelo discriminativo de este tipo.

## Capacidades

- Deteccion de audio sintetico o manipulado (voice deepfake detection) a partir de forma de onda en bruto.
- Clasificacion binaria implicita mediante puntuacion continua: valores altos indican audio bona fide y valores bajos indican ataque de suplantacion.
- Funcionamiento independiente del idioma, al operar sobre senal acustica y no sobre transcripciones.
- Distribucion en ONNX, lo que permite inferencia en CPU, GPU y entornos embebidos mediante ONNX Runtime.
- Integracion como contramedida en sistemas de verificacion de locutor (ASV) y en pipelines de autenticacion.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; es un modelo puramente discriminativo de audio.

## Casos de uso

- Verificacion biomedica de locutor: Res2TCNGuard se situa como contramedida delante o detras del modulo ASV para rechazar intentos de acceso con voz clonada o sintetizada, aprovechando su salida continua para fijar umbrales de aceptacion.
- Autenticacion telefonica en banca y servicios financieros: el modelo analiza la forma de onda de la llamada en tiempo real (o en diferido) y marca como sospechosas las locuciones con puntuaciones bajas, reduciendo el fraude por suplantacion.
- Moderacion de contenido en plataformas de audio: permite filtrar clips de voz generados por IA en redes sociales, podcasts o foros, procesando lotes de audio en ONNX Runtime sin necesidad de GPU.
- Deteccion de fraude en campanas de voz sintetica: en centralitas y sistemas IVR se puede ejecutar el detector sobre las grabaciones de cada interaccion para auditar intentos de manipulacion.
- Evaluacion de sistemas TTS y clonacion de voz: investigadores pueden usar el modelo como referencia para medir la detectabilidad de sus sintetizadores frente a una contramedida TCN.
- Analisis forense de grabaciones: peritajes que necesiten una primera senal automatica sobre si un audio presenta indicios de sintesis, combinable con otros detectores en un ensemble.
- Benchmarking de contramedidas: al estar integrado en SpeechAntiSpoofingArena, sirve como linea base reproducible para comparar nuevos detectores en mas de veinte datasets.

## Benchmarks y rendimiento

Resultados publicados en la model card (metrica EER, salvo indicacion; menor es mejor):

| Dataset | Metrica | Valor |
|---|---|---|
| ASVspoof2019_LA | EER | 1,5 % |
| ASVspoof2021_DF | EER | 17,02 % |
| ASVspoof2021_LA | EER | 13,67 % |
| CD-ADD | EER | 56,10 % |
| InTheWild | EER | 52,52 % |
| SONAR | EER | 53,17 % |
| LibriSeVoc | EER | 39,90 % |
| CFAD | EER | 38,99 % |
| CVoiceFake_small | EER | 59,8 % |
| ASVspoof5 | EER | 37,61 % |
| DeepVoice | EER | 44,11 % |
| ArAD | EER | 45,66 % |
| DECRO | EER | 25,88 % |
| J-SPAW_LA | EER | 42,02 % |
| ODSS | EER | 53,01 % |
| HABLA | EER | 31,52 % |
| DFADD | EER | 28,13 % |
| PyAra | EER | 41,58 % |
| XMAD | EER | 50,45 % |
| LRLspoof | 1-SRR | 43,08 % |
| ADD22_eval_31 | EER | 36,12 % |
| ADD2023_track12_test_r1 | EER | 50,47 % |
| EmoFake_test | EER | 20,17 % |
| EmoSpoofTTS | 1-SRR | 97,77 % |

El rendimiento es solido en ASVspoof2019_LA (1,5 % EER) y ASVspoof2021_LA/DF (13,67 % y 17,02 %), pero se degrada notablemente en conjuntos mas recientes o fuera de dominio (CVoiceFake_small 59,8 %, CD-ADD 56,10 %, SONAR 53,17 %). No se proporcionan comparaciones numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB en ONNX y, por el tipo de arquitectura TCN sobre audio, la inferencia cabe holgadamente en memoria de CPU o GPU de gama baja.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, cualquier GPU consumer (RTX 3060 o superior) es sobrada, y en la practica puede ejecutarse en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con unos pocos GB de VRAM; tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML), integracion en Python via `onnxruntime`, y despliegue en servidores de inferencia compatibles con ONNX (Triton, ONNX Runtime Server). No se documenta soporte nativo en vLLM, llama.cpp u Ollama, que no aplican a un modelo discriminativo de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros detectores de deepfake de voz (por ejemplo, AASIST, RawNet2 o WavLM-based countermeasures) en la informacion proporcionada. La model card enlaza al espacio SpeechAntiSpoofingArena, donde el modelo compite frente a otros sistemas, pero no se han extraido resultados de esa comparativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Res2TCNGuard | no disponible | no aplica (audio) | MIT | ONNX | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento cae de forma acusada fuera de dominio: EER superiores al 50 % en CD-ADD, InTheWild, SONAR, CVoiceFake_small, XMAD y ADD2023_track12_test_r1, lo que limita su uso en escenarios reales no vistos durante el entrenamiento.
- Riesgo de falsos positivos y falsos negativos en audio con ruido, canales telefonicos, codecs agresivos o condiciones acusticas adversas; no se documentan curvas DET ni umbrales recomendados.
- No se especifican los datos de entrenamiento ni los ataques cubiertos, por lo que no se puede garantizar cobertura frente a sintetizadores o tecnicas de clonacion recientes.
- El modelo es discriminativo y no genera texto ni razonamiento; no debe emplearse fuera de su tarea de deteccion de spoofing.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece garantia alguna sobre el rendimiento en produccion.
- No se documentan sesgos por idioma o acento, si bien el rendimiento en datasets multilingues (HABLA, PyAra, LRLspoof, XMAD) sugiere una generalizacion limitada fuera de ingles.
- La salida es una puntuacion continua sin calibracion documentada; cualquier umbral de decision debe calibrarse sobre datos propios.
- El modelo no esta pensado para sustituir a un peritaje forense humano; debe usarse como senal auxiliar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/Res2TCNGuard
- SpeechAntiSpoofingArena (evaluacion): https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena
- Codigo: https://github.com/lab260ai/Res2TCNGuard
- Articulo (ETASR 2024): https://etasr.com/index.php/ETASR/article/view/89
