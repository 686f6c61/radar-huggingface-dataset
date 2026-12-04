# VSB-ComTech/CloneEval-CM

## Resumen

CloneEval-CM es un conjunto de cuatro checkpoints de contramedidas de suplantación (spoofing countermeasures, CM) para detección de voces clonadas, publicados por el ComTech Lab de la Universidad Técnica de Ostrava (VSB) como parte del protocolo de evaluación **ComTech CloneEval**. No es un modelo único, sino una colección de baselines de investigación: RawGAT-ST y RawNet2 entrenados sobre ASVspoof 2019 LA, y RawNet2 y XLS-R 300M + AASIST entrenados sobre ASVspoof 5. El objetivo es permitir la reproducción del estudio sobre cómo la duración del audio y el relleno de entrada (padding) afectan a la evaluación de detectores de deepfakes de voz.

Los cuatro modelos son clasificadores binarios (spoof frente a bona fide) que operan sobre ventanas de aproximadamente 4 segundos de audio a 16 kHz. La arquitectura subyacente es la de los repositorios de referencia de AASIST y SSL_Anti-spoofing: RawNet2 y RawGAT-ST son redes de dominio temporal con front-ends convolucionales y atención sobre grafos (en el caso de RawGAT-ST), mientras que XLS-R + AASIST combina un front-end auto-supervisado XLS-R de 300M parámetros con el clasificador AASIST.

La relevancia de esta publicación es metodológica más que de producto: expone explícitamente que los checkpoints de ASVspoof 2019 se seleccionaron usando la partición de evaluación, que los modelos de ASVspoof 5 se seleccionaron por EER de desarrollo, y que el modelo XLS-R + SLS del estudio no se publica por falta de licencia de su back-end. Los autores advierten que son baselines de investigación y no detectores para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro CMs: RawGAT-ST, RawNet2 (x2), XLS-R 300M + AASIST |
| Parametros totales | no disponible (XLS-R 300M + AASIST incluye front-end de 300M; resto no disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 64.600 muestras (4,04 s) o 64.000 muestras (4,0 s) a 16 kHz |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pth` en FP32) |
| Idiomas soportados | en (ingles; el modelo clasifica audio, no transcribe) |
| Licencia | CC BY 4.0 |
| Formato de pesos | PyTorch `.pth` (no safetensors, no GGUF) |

## Arquitectura y entrenamiento

Los cuatro checkpoints siguen recetas de referencia distintas. **RawGAT-ST** y **RawNet2 (ASVspoof 2019 LA)** se entrenaron con el código del repositorio clovaai/aasist (commit `a04c9863`), semilla 1234, 100 épocas, batch 24 y 32 respectivamente; solo se modificaron rutas de datos y un parche de compatibilidad con NumPy. El checkpoint `best.pth` es el modelo con promedio estocástico de pesos (SWA) que produce la receta original, y esta receta usa la partición de **evaluación** de ASVspoof 2019 LA para decidir qué checkpoint conservar, por lo que las cifras de evaluación no son sobre datos independientes de la selección. **RawNet2 (ASVspoof 5)** sigue la receta oficial `Baseline-RawNet2` con semilla 1234; se conservó la época con menor EER de desarrollo (índice 75), sin usar la partición de evaluación, pero no se conservaron el fichero de configuración ni el log de entrenamiento. **XLS-R 300M + AASIST (ASVspoof 5)** usa el código SSL_Anti-spoofing (commit `4acaa61d`) con front-end XLS-R 300M afinado, RawBoost (algoritmo 3), Adam, learning rate 1e-6 y semilla 1234; `epoch_0.pth` es el modelo tras la primera época, con el menor EER de desarrollo.

La puntuación común a los cuatro modelos es `logit(bona fide) − logit(spoof)`, donde una puntuación mayor indica más probabilidad de audio genuino. En entrenamiento, las entradas más cortas que la ventana se rellenan por repetición en los cuatro modelos. En puntuación, los modelos de ASVspoof 5 usan repetición, mientras que RawGAT-ST y RawNet2 (ASVspoof 2019) usaron originalmente relleno con ceros; el registro de Zenodo incluye las puntuaciones con ambos rellenos y los scripts aceptan el padding como parámetro. Los umbrales de decisión del estudio son 0 (diferencia de logits, decisión argmax) para los dos modelos de ASVspoof 2019, θ_dev = 12,665365 para RawNet2 (ASVspoof 5) y θ_dev = 9,263214 para XLS-R + AASIST (ASVspoof 5), ambos calculados como umbral EER sobre la partición de desarrollo completa con relleno por repetición.

## Capacidades

- Clasificación binaria de audio: distingue voz bona fide de voz clonada o suplantada (spoof) a partir de una ventana de audio de 16 kHz.
- Detección de deepfakes de voz y contramedidas anti-spoofing en el marco de ASVspoof.
- Salida de dos logits (spoof, bona fide) que permiten calcular una puntuación continua de verosimilitud.
- Evaluación controlada del efecto de la duración del audio y del tipo de relleno (ceros frente a repetición) sobre el rendimiento.
- Reproducción de resultados de investigación mediante scripts de puntuación y checksums SHA-256 publicados.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No soporta visión, audio generativo ni otras modalidades que no sean clasificación de audio.
- Capacidad multilingüe: no disponible; la model card solo declara inglés y el modelo no transcribe.

## Casos de uso

- **Reproducción de estudios académicos sobre anti-spoofing**: cargar los cuatro checkpoints con los scripts de `code/scoring_cm/` del registro de Zenodo y recalcular las puntuaciones por ensayo con los checksums publicados, para verificar los resultados del artículo sobre duración y padding.
- **Análisis del efecto del padding en la evaluación**: comparar las puntuaciones con relleno de ceros y con repetición en los modelos de ASVspoof 2019, usando el parámetro de padding de los scripts, para estudiar la sensibilidad del EER a esta decisión de preprocesado.
- **Línea base para nuevos detectores de voz clonada**: usar RawGAT-ST (EER 1,51 % en ASVspoof 2019 LA eval) y XLS-R + AASIST (EER 6,95 % en ASVspoof 5 eval) como referencias cuantitativas al desarrollar y comparar nuevos clasificadores.
- **Auditoría de sistemas de verificación de hablante**: integrar la puntuación `logit(bona fide) − logit(spoof)` como señal auxiliar en un pipeline de investigación de ASV para marcar segmentos sospechosos de síntesis, siempre en entorno controlado y no en producción.
- **Estudio comparativo de arquitecturas CM**: contrastar el rendimiento de un front-end clásico (RawNet2) frente a un front-end auto-supervisado (XLS-R 300M) sobre la misma base ASVspoof 5, con umbrales EER de desarrollo documentados.
- **Docencia y formación en evaluación de biometría de voz**: emplear los cuatro checkpoints y el protocolo CloneEval como material práctico para ilustrar fugas de datos (selección de checkpoint sobre evaluación) y buenas prácticas de validación.
- **Investigación sobre robustez a duración de audio**: explotar la ventana fija de 4 s y el relleno por repetición para estudiar cómo varía la detección en clips más cortos que la ventana.

## Benchmarks y rendimiento

| Modelo | Base de entrenamiento | Partición de evaluación | EER | min t-DCF |
|---|---|---|---|---|
| RawGAT-ST | ASVspoof 2019 LA train | ASVspoof 2019 LA eval | 1,51 % | 0,0508 |
| RawNet2 | ASVspoof 2019 LA train | ASVspoof 2019 LA eval | 4,91 % | 0,1301 |
| RawNet2 | ASVspoof 5 train | ASVspoof 5 eval | no disponible | no disponible |
| XLS-R 300M + AASIST | ASVspoof 5 train | ASVspoof 5 eval | 6,95 % | no disponible |

EER de desarrollo con relleno por repetición: RawNet2 (ASVspoof 5) 29,73 % con umbral θ_dev = 12,665365; XLS-R + AASIST (ASVspoof 5) 0,900 % con umbral θ_dev = 9,263214. Los autores advierten que las cifras de ASVspoof 2019 LA no se calculan sobre datos independientes de la selección del checkpoint. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por no ser aplicables a un modelo de clasificación de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 1,4 GB, lo que sugiere que los checkpoints caben en GPUs de consumo, pero no se publican cifras de memoria.
- GPU recomendadas: no disponible. Por el tamaño del front-end XLS-R 300M, una GPU con al menos 8-16 GB de VRAM es un punto de partida razonable para ese checkpoint, pero es una estimación no confirmada por los autores.
- Cabe en GPU de consumo: probablemente sí para RawNet2 y RawGAT-ST; para XLS-R + AASIST no confirmado.
- Opciones de despliegue: scripts de puntuación del registro de Zenodo (`code/scoring_cm/`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo. El modelo XLS-R requiere además el checkpoint fairseq `xlsr2_300m.pt` (SHA-256 `b0892759…5d80ed9`), no incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto (ventana) | EER ASVspoof 2019 LA eval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CloneEval-CM RawGAT-ST | no disponible | 4,04 s | 1,51 % | CC BY 4.0 | Hugging Face |
| CloneEval-CM RawNet2 (2019) | no disponible | 4,04 s | 4,91 % | CC BY 4.0 | Hugging Face |
| CloneEval-CM XLS-R + AASIST | 300M (front-end) | 4,04 s | no aplica (eval en ASVspoof 5: 6,95 %) | CC BY 4.0 | Hugging Face |
| AASIST (clovaai) | no disponible | variable | referencia del repositorio original | licencia del repositorio original | GitHub |
| SSL_Anti-spoofing | XLS-R 300M | variable | no disponible | licencia del repositorio original | GitHub |

La comparativa con alternativas comerciales o de otros laboratorios no está disponible en la información proporcionada. Los modelos de referencia citados (AASIST, SSL_Anti-spoofing) son los repositorios de código de los que derivan estos checkpoints, no alternativas independientes evaluadas en el mismo protocolo.

## Limitaciones y advertencias

- **No son detectores para producción**: la propia model card indica que son baselines de investigación para reproducir el estudio.
- **Fuga de datos en ASVspoof 2019**: RawGAT-ST y RawNet2 (2019) usan la partición de evaluación para seleccionar el checkpoint, por lo que sus EER de 1,51 % y 4,91 % están optimistas.
- **Metadatos incompletos en RawNet2 (ASVspoof 5)**: no se conservaron configuración ni log de entrenamiento, y no hay EER por época de desarrollo.
- **Modelo no publicado**: el XLS-R + SLS del estudio no se libera por falta de licencia de su back-end, lo que impide reproducir esa parte del estudio.
- **Dependencia externa**: el checkpoint XLS-R + AASIST necesita el peso fairseq `xlsr2_300m.pt`, que no se incluye en el repositorio.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos y falsos positivos en la clasificación; el umbral EER de desarrollo de RawNet2 (ASVspoof 5) es 29,73 %, muy alto.
- **Idioma**: solo se declara inglés; el comportamiento en otras lenguas no está documentado.
- **Licencia**: pesos bajo CC BY 4.0, que permite uso comercial con atribución, pero los datos de entrenamiento (ASVspoof 2019 LA y ASVspoof 5, Open Data Commons Attribution License 1.0) imponen obligaciones de citación; el código de entrenamiento conserva las licencias de sus repositorios de origen.
- **Entrada fija**: la ventana de ~4 s y el padding por repetición o ceros condicionan fuertemente las puntuaciones; usar un padding distinto al del estudio invalida la comparación con los umbrales publicados.
- **Sin cuantizaciones ni formatos de despliegue ligero**: solo se distribuyen pesos PyTorch `.pth`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VSB-ComTech/CloneEval-CM
- Registro de Zenodo (protocolo, código de puntuación, puntuaciones por ensayo y checksums): https://doi.org/10.5281/zenodo.24539652
- Repositorio AASIST (clovaai/aasist, commit `a04c9863`): https://github.com/clovaai/aasist
- Repositorio SSL_Anti-spoofing (commit `4acaa61d`): no disponible como enlace directo en la información proporcionada
- Checkpoint fairseq XLS-R 300M (`xlsr2_300m.pt`): no disponible como enlace directo en la información proporcionada
- Artículo asociado: *Beyond Silence: How Duration and Input Padding Affect the Evaluation of Spoofing Countermeasures Against Voice Clones* (sometido; sin enlace disponible)
- Contacto: Pavol Partila (pavol.partila@vsb.cz), Michal Pytlík, ComTech Lab, VSB – Technical University of Ostrava
