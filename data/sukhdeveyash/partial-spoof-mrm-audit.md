# sukhdeveyash/partial-spoof-mrm-audit

## Resumen

MRM (Multi-Resolution Model) es un checkpoint de un detector de *partial spoofing* en audio, es decir, un modelo entrenado para identificar fragmentos falsos de corta duración (a nivel de 20 ms) insertados dentro de una locución que por lo demás es auténtica. Lo publica Yash Sukhdeve (Clarkson University) como artefacto que acompaña al artículo *How Trustworthy Are Partial Spoof Detectors? A Cross-Domain Operational Audit*, aceptado en IJCB 2026, y se distribuye como un único fichero `55.pth` de 4,2 GB en el repositorio.

Técnicamente se trata de una reimplementación abierta (`MultiResoModel-Simple`, Luong et al.) del modelo de Zhang et al. (IEEE/ACM TASLP 2023), con front-end wav2vec 2.0 Large y una cabeza supervisada de forma conjunta a tres escalas: trama (20 ms), segmento y enunciado. No es el checkpoint oficial de los autores originales ni el checkpoint público de la reimplementación, sino un reentrenamiento propio sobre el conjunto de entrenamiento de PartialSpoof.

Su relevancia es metodológica más que de producto: sirve para auditar la fiabilidad de detectores de deepfake parciales bajo ataques de cambio de dominio (LlamaPartialSpoof, PartialEdit, HQ-MPSD), y el propio autor lo restringe explícitamente a investigación y reproducibilidad, sin pretensión de uso forense desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Front-end wav2vec 2.0 Large + back-end multi-resolución con supervisión conjunta a nivel de trama (20 ms), segmento y enunciado (reimplementación `MultiResoModel-Simple`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de segmento de 9,6 s durante el entrenamiento |
| Tipos de cuantizacion | no disponible (checkpoint en `float32`/PyTorch `.pth`) |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma; entrenado sobre PartialSpoof, en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`), fichero `55.pth`, SHA256 `5b753752f7c25370c6abf973f69f58e100dad4b5d3ea035872335358a876fdd1` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de contramedida multi-resolución para PartialSpoof. El front-end es wav2vec 2.0 Large, que extrae representaciones auto-supervisadas del audio; el back-end opera con unidades de resolución múltiple de {0,02, 0,04, 0,08, 0,16, 0,32, 0,64} s, de modo que la pérdida se calcula simultáneamente a escala de trama (20 ms), de segmento y de enunciado. La función de pérdida es `P2SGradLoss`. El entrenamiento usa segmentos de 9,6 s con `random_seek = true` y `use_mask = true`, optimizador Adam con lr 1e-5, scheduler StepLR (step 10, gamma 0,5), batch size 8 y 6 workers de dataloader, hasta la época 55 (de ahí el nombre del fichero).

El conjunto de entrenamiento es el split de entrenamiento de PartialSpoof. La implementación de referencia es `github.com/hieuthi/MultiResoModel-Simple` en el commit `0f69db3a2d654de47822d951fe6ad256bbaac9ba`. La model card corrige una versión anterior y aclara que sí se fijó semilla (`--seed 1234`, con `reproducibility(seed)` sembrando `torch`, `random`, `numpy`, `PYTHONHASHSEED` y CUDA, y `cudnn.deterministic = True`, `cudnn.benchmark = False`); aun así no garantiza reproducción bit a bit porque no se activa `torch.use_deterministic_algorithms(True)` y no se conservó el log original de entrenamiento. El autor señala que los pesos publicados, no la receta, son el artefacto autoritativo.

## Capacidades

- Detección de *partial spoofing*: localiza fragmentos falsos cortos (hasta 20 ms de granularidad) embebidos en audio aparentemente genuino.
- Puntuación a dos niveles: salida a nivel de enunciado y a nivel de segmento/trama.
- Detección de deepfake de voz en el dominio de PartialSpoof (audio en inglés, condiciones de grabación del corpus).
- Evaluación de robustez cross-domain sobre LlamaPartialSpoof, PartialEdit y HQ-MPSD (objeto del artículo asociado).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador acústico, no un modelo generativo.
- No dispone de modo de razonamiento (*thinking*) ni capacidades de visión o audio generativo.

## Casos de uso

- Auditoría de robustez de detectores anti-spoofing: usar el checkpoint como referencia in-domain y comparar sus puntuaciones frente a las de otros detectores sobre LlamaPartialSpoof, PartialEdit y HQ-MPSD, tal como plantea el artículo asociado.
- Reproducción de experimentos académicos: replicar las cifras de EER del artículo con los pesos publicados y el código del repositorio de reproducibilidad, verificando el SHA256 del fichero `55.pth`.
- Análisis de sensibilidad a la resolución temporal: al puntuar a nivel de trama (20 ms) y de enunciado, permite estudiar cómo cambia la detección según la duración del fragmento falso insertado.
- Estudio de calibración de umbrales: las salidas frame-level y utterance-level publicadas en el dataset asociado permiten analizar curvas DET/EER y elegir umbrales en escenarios de investigación.
- Benchmark de referencia para nuevos detectores: servir de línea base in-domain (0,94 % EER a nivel de enunciado) frente a la cual medir propuestas alternativas bajo el mismo protocolo.
- Docencia y formación en seguridad biométrica: ilustrar en un curso o seminario las diferencias entre métricas a nivel de enunciado y de segmento en tareas de detección de audio manipulado.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el split de evaluación de PartialSpoof:

| Metrica | MRM (este checkpoint) | Reimplementacion publica `MultiResoModel-Simple` | Modelo original Zhang et al. |
|---|---|---|---|
| EER a nivel de enunciado | 0,94 % | ~1,48 % | 0,49 % |
| EER a nivel de segmento (trama de 20 ms) | 13,91 % | ~13,67 % | no disponible |

Advertencia del propio autor: estas cifras se derivan del split de evaluación de PartialSpoof sin haber reservado un split de desarrollo independiente, por lo que los valores in-domain son optimistas. Los resultados cross-domain (LlamaPartialSpoof, PartialEdit, HQ-MPSD) son el objeto del artículo y no se detallan en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,2 GB, lo que da una cota inferior del orden de 4-5 GB en precisión nativa (wav2vec 2.0 Large más cabeza). Con cuantización a fp16 podría reducirse a la mitad, aunque no se documentan recetas de cuantización.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del checkpoint, cabría esperar que quepa en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4070, RTX 4090), pero el autor no publica requisitos.
- Cabe en GPU de consumo: probablemente sí, pero no confirmado por el autor.
- Opciones de despliegue: no se documentan. Al ser un `.pth` de PyTorch con wav2vec 2.0, el despliegue pasaría por cargarlo con PyTorch y el código de `MultiResoModel-Simple`; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | EER enunciado (PartialSpoof eval) | EER segmento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MRM (este checkpoint) | wav2vec 2.0 Large + multi-resolución | 0,94 % | 13,91 % | MIT | Hugging Face, `.pth` |
| `MultiResoModel-Simple` (Luong et al.) | wav2vec 2.0 Large + multi-resolución | ~1,48 % | ~13,67 % | MIT | Checkpoint público del repositorio |
| Modelo original Zhang et al. | Multi-resolución (referencia) | 0,49 % | no disponible | no disponible | Zenodo record 6674660 (`multi-reso.tar.gz`) |

No se dispone de comparación con detectores anti-spoofing de propósito general (por ejemplo, AASIST o RawNet2) en la información proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigación y reproducibilidad; el autor indica explícitamente que no es una herramienta forense desplegable ni se avala su fiabilidad fuera de los corpus estudiados.
- Las métricas in-domain son optimistas: no se reservó split de desarrollo y los umbrales se derivaron del propio split de evaluación.
- No es el checkpoint oficial de Zhang et al. ni el checkpoint público de `MultiResoModel-Simple`; los resultados obtenidos no deben interpretarse como reproducción de esos artefactos.
- Reproducción bit a bit no garantizada: no se activa `torch.use_deterministic_algorithms(True)` y no se conservó el log de entrenamiento original.
- Sesgos y dominio: entrenado solo con PartialSpoof (inglés, condiciones acústicas del corpus); el comportamiento fuera de dominio es precisamente lo que el artículo audita y no está garantizado.
- Riesgo de falsos positivos y negativos a nivel de trama: el EER de segmento (13,91 %) es sustancialmente peor que el de enunciado (0,94 %), lo que limita la localización fina de fragmentos falsos.
- Licencia MIT: permite uso comercial, pero el autor restringe el uso previsto a investigación; conviene revisar la atribución exigida (Zhang et al. 2023, Luong et al. 2025 y el artículo de IJCB 2026).
- No hay información sobre cuantización, latencia ni requisitos de hardware, lo que complica planificar un despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sukhdeveyash/partial-spoof-mrm-audit
- Dataset asociado (puntuaciones frame-level y utterance-level): https://huggingface.co/datasets/sukhdeveyash/partial-spoof-cross-domain-audit-data
- Código y suite de verificación: https://github.com/AVHBAC/partial-spoof-cross-domain-audit-reproducibility
- Reimplementación `MultiResoModel-Simple` (commit `0f69db3a2d654de47822d951fe6ad256bbaac9ba`): https://github.com/hieuthi/MultiResoModel-Simple
- Checkpoints originales multi-resolución (Zenodo record 6674660): https://zenodo.org/record/6674660
- Artículo original de referencia: Zhang et al., *The PartialSpoof Database and Countermeasures for the Detection of Short Fake Speech Segments Embedded in an Utterance*, IEEE/ACM TASLP 2023
- Reimplementación citada: Luong et al., *LlamaPartialSpoof*, ICASSP 2025
- Artículo asociado: *How Trustworthy Are Partial Spoof Detectors? A Cross-Domain Operational Audit*, IJCB 2026, Special Session 1
