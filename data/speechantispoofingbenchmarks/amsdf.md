# SpeechAntiSpoofingBenchmarks/AMSDF

## Resumen

AMSDF (Audio Multi-view Spoofing Detection Framework) es un modelo de deteccion de audio falsificado (anti-spoofing) publicado por Junyan Wu, Qilin Yin, Ziqi Sheng, Wei Lu, Jiwu Huang y Bin Li en IEEE TIFS 2024, y redistribuido en Hugging Face por la organizacion SpeechAntiSpoofingBenchmarks. Su objetivo es distinguir voz genuina de voz sintetica o manipulada, un problema central para la verificacion de locutor (ASV) y la deteccion de deepfakes de audio.

El modelo combina tres vistas complementarias: una vista textual derivada de un XLS-R (wav2vec2-xls-r-300m), una vista emocional mediante una ACRNN sobre logfbank con delta y delta cuadrado, y una vista grafica sobre el audio crudo. Las tres se fusionan con atencion de grafo heterogeneo y una lectura agrupada (group-based readout). Recibe una forma de onda de voz y devuelve una puntuacion donde un valor mayor indica mayor probabilidad de voz bona fide.

Con aproximadamente 325,4 millones de parametros y un checkpoint principal (`M1.pth`) de 1,5 GB, el modelo es relevante porque ofrece una implementacion autocontenida para inferencia (red, builder y wrapper incluidos en el repositorio) y resultados publicados en un conjunto amplio de benchmarks de anti-spoofing, con un EER de 0,3 % en ASVspoof2019_LA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-vista: XLS-R (wav2vec2-xls-r-300m) como vista textual, ACRNN como vista emocional, vista grafica sobre audio crudo, fusionadas con atencion de grafo heterogeneo y group-based readout |
| Parametros totales | ~325,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`: `M1.pth`, `M2.pth`, `M3.pth`) |

## Arquitectura y entrenamiento

AMSDF es un framework de deteccion multi-vista disenado para capturar indicios de spoofing intra-vista e inter-vista a partir de correlaciones audio-texto-emocion. La vista textual emplea un XLS-R de 300 M de parametros (wav2vec2-xls-r-300m); la vista emocional usa una ACRNN alimentada con caracteristicas logfbank junto con sus derivadas delta y delta cuadrado; y la vista grafica opera sobre el audio crudo. Las representaciones de las tres vistas se integran mediante atencion de grafo heterogeneo, seguida de una lectura agrupada que produce la puntuacion final.

El repositorio se distribuye autocontenido para inferencia: la red multi-vista esta incluida en `models/`, el constructor en `_net.py` y el wrapper exacto en `amsdf.py`. Se publican tres checkpoints (`M1.pth`, `M2.pth` y `M3.pth`), siendo `M1.pth` la semilla con mejor EER de los autores. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas de RLHF o DPO, que no aplican a un modelo discriminativo de este tipo.

## Capacidades

- Deteccion de voz sintetica o manipulada (audio deepfake detection) a partir de una forma de onda de voz.
- Salida como puntuacion continua: valores mas altos indican mayor probabilidad de voz bona fide.
- Analisis multi-vista combinando informacion textual (XLS-R), emocional (ACRNN sobre logfbank) y grafica (audio crudo).
- Evaluacion en un amplio conjunto de benchmarks de anti-spoofing (ASVspoof 2019/2021/5, ADD22, ADD2023, CFAD, CD-ADD, CVoiceFake, DeepVoice, LibriSeVoc, SONAR, ArAD, DECRO, J-SPAW, ODSS, HABLA, DFADD, PyAra, XMAD, entre otros).
- No es un modelo generativo: no soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Verificacion de locutor en sistemas ASV: integrar AMSDF como modulo de anti-spoofing previo a la verificacion para rechazar audios sinteticos antes de autenticar a un usuario, aprovechando su EER de 0,3 % en ASVspoof2019_LA.
- Deteccion de deepfakes en llamadas telefonicas: analizar la forma de onda entrante en tiempo de llamada para marcar posibles voces clonadas, usando la puntuacion continua como umbral configurable.
- Moderacion de contenido en plataformas de audio: procesar audios subidos por usuarios para detectar voces generadas por TTS y priorizar revision humana.
- Analisis forense de grabaciones: usar el modelo como herramienta auxiliar en peritajes para cuantificar la probabilidad de que una grabacion sea bona fide frente a sintetica.
- Filtrado en pipelines de datos de entrenamiento: descartar muestras sinteticas de un corpus de voz antes de usarlo para entrenar modelos ASR o TTS, reduciendo contaminacion del dataset.
- Evaluacion comparativa de sistemas TTS: emplear AMSDF como detector de referencia para medir la detectabilidad de audios generados por distintos sistemas de sintesis.
- Investigacion en anti-spoofing: reproducir y comparar resultados en los benchmarks publicados (ASVspoof, ADD, InTheWild, etc.) gracias a que el repositorio es autocontenido para inferencia.

## Benchmarks y rendimiento

Los resultados publicados corresponden a EER % (menor es mejor). EmoSpoofTTS y LRLspoof son solo de spoof y usan 1-SRR % en el umbral EER de DeepVoice del modelo.

| Dataset | EER % |
|---|---|
| ASVspoof2019_LA | 0,3 |
| ASVspoof2021_LA | 7,83 |
| ASVspoof2021_DF | 5,28 |
| ASVspoof5 | 20,4 |
| InTheWild | 18,44 |
| ADD22_eval_31 | 18,78 |
| ADD2023_track12_test_r1 | 27,54 |
| CFAD | 23,25 |
| CD-ADD | 16,63 |
| CVoiceFake_small | 15,6 |
| DeepVoice | 46,15 |
| LibriSeVoc | 5,6 |
| SONAR | 39,25 |
| ArAD | 34,8 |
| DECRO | 14,99 |
| J-SPAW_LA | 21,75 |
| ODSS | 31,9 |
| HABLA | 4,07 |
| DFADD | 18,5 |
| PyAra | 19,24 |
| XMAD | 21,74 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos concretos; los resultados por dataset estan disponibles en `.eval_results/` del repositorio y en la SpeechAntiSpoofingArena.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~325,4 M de parametros en precision completa (FP32) el peso ocupa aproximadamente 1,3 GB, y el repo completo ocupa 1,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible de forma explicita, pero por tamano de parametros (~325 M) es plausible su ejecucion en GPU consumer con VRAM suficiente; no se confirma en la informacion.
- Opciones de despliegue: inferencia mediante PyTorch con el wrapper `amsdf.py` y la red incluida en `models/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo discriminativo de audio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento, licencia) para construir una comparativa fiable. Los resultados de AMSDF estan disponibles en la SpeechAntiSpoofingArena, que agrupa sistemas de anti-spoofing, pero no se han extraido cifras de otros sistemas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AMSDF | ~325,4 M | no disponible | EER 0,3 % en ASVspoof2019_LA | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento varia mucho segun el dataset: el EER es bajo en ASVspoof2019_LA (0,3 %) y HABLA (4,07 %), pero alto en DeepVoice (46,15 %), SONAR (39,25 %), ArAD (34,8 %) y ODSS (31,9 %), lo que indica poca robustez fuera de dominios cercanos al entrenamiento.
- Riesgo de falsos positivos y falsos negativos en condiciones acusticas distintas a las de entrenamiento; la puntuacion continua requiere calibrar el umbral por caso de uso.
- No se dispone de informacion sobre sesgos por idioma, genero, edad o acento; los idiomas soportados no estan documentados.
- La licencia MIT permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento ni sobre el modelo base XLS-R subyacente.
- Es un modelo discriminativo: no genera texto ni realiza tareas de razonamiento; no debe esperarse soporte de tool calling ni de agentes.
- No se documentan requisitos de hardware, latencia ni cuantizaciones, lo que complica la planificacion de despliegue en produccion.
- El repositorio tiene muy pocas descargas (41) y ningun like, lo que sugiere una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/SpeechAntiSpoofingBenchmarks/AMSDF
- Codigo original: https://github.com/ItzJuny/AMSDF
- Paper (IEEE TIFS 2024): https://ieeexplore.ieee.org/document/10605761
- SpeechAntiSpoofingArena: https://huggingface.co/spaces/SpeechAntiSpoofingBenchmarks/SpeechAntiSpoofingArena?system=amsdf
