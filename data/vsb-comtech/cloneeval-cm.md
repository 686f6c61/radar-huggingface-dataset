# VSB-ComTech/CloneEval-CM

## Resumen

CloneEval-CM es un repositorio de checkpoints publicado por el ComTech Lab de la Universidad Tecnica de Ostrava (VSB-ComTech) que contiene cuatro contramedidas anti-spoofing (CM) entrenadas para la deteccion de voz clonada y deepfakes de audio. El modelo no es un unico checkpoint, sino un conjunto de cuatro sistemas clasicos de la literatura ASVspoof: RawGAT-ST, RawNet2 (dos variantes, entrenadas sobre ASVspoof 2019 LA y ASVspoof 5) y XLS-R 300M + AASIST (entrenado sobre ASVspoof 5). Todos ellos clasifican audio de 16 kHz en dos clases (spoof frente a bona fide) mediante dos logits.

El proposito del repositorio es servir de base reproducible para el protocolo **ComTech CloneEval**, un marco controlado para evaluar contramedidas anti-spoofing frente a voces clonadas, descrito en el articulo arXiv:2612.14852 y en el registro Zenodo 10.5281/zenodo.24539652. El autor advierte explicitamente de que estos checkpoints son lineas base de investigacion y **no son detectores para uso en produccion**. Su relevancia actual radica en que permiten reproducir resultados y analizar el efecto de la duracion del audio y del relleno (padding) en la evaluacion de CMs, un problema poco estudiado en la deteccion de deepfakes de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro modelos distintos: RawGAT-ST (GAT sobre features espectrales), RawNet2 (CNN + GRU sobre waveform), XLS-R 300M + AASIST (front-end SSL wav2vec 2.0 + clasificador AASIST) |
| Parametros totales | No disponible (el repo pesa 1,4 GB; XLS-R 300M ronda los 300M, el resto son modelos ligeros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio fija: 64.600 muestras (4,04 s) para RawGAT-ST, RawNet2 (ASVspoof 2019) y XLS-R + AASIST; 64.000 muestras (4,0 s) para RawNet2 (ASVspoof 5) a 16 kHz |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en fp32, sin versiones cuantizadas publicadas) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card; el modelo procesa audio, no texto) |
| Licencia | CC BY 4.0 (pesos); los datasets de entrenamiento ASVspoof 2019 LA y ASVspoof 5 tienen licencia ODC-By 1.0 |
| Formato de pesos | PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro checkpoints entrenados con recetas de referencia de la literatura anti-spoofing. **RawGAT-ST** y **RawNet2 (ASVspoof 2019 LA)** se entrenaron con el codigo de clovaai/aasist (commit `a04c9863`), semilla 1234, 100 epocas y tamano de lote 24 y 32 respectivamente; los cambios locales se limitan a la ruta de datos y a un parche de compatibilidad con NumPy. El checkpoint `best.pth` es el modelo con promediado estocastico de pesos (SWA) que genera la receta de referencia. Un caveat importante: esa receta usa la particion de **evaluacion** de ASVspoof 2019 LA para decidir que checkpoint conservar, por lo que las metricas de evaluacion no son estrictamente independientes de la seleccion.

**RawNet2 (ASVspoof 5)** sigue la receta oficial `Baseline-RawNet2` con semilla 1234; el checkpoint corresponde a la epoca 75, la de menor EER en la particion de desarrollo, sin usar la particion de evaluacion. La configuracion y el log de entrenamiento no se conservaron. **XLS-R 300M + AASIST (ASVspoof 5)** se entreno con el codigo SSL_Anti-spoofing (commit `4acaa61d`), front-end XLS-R 300M afinado, aumento de datos RawBoost (algoritmo 3), optimizador Adam y tasa de aprendizaje 1e-6; `epoch_0.pth` es el modelo tras la primera epoca, la de menor EER en desarrollo. El modelo XLS-R + SLS usado en el estudio no se publica porque el repositorio de su back-end carece de licencia.

Todos los modelos reciben los primeros N muestras de un fichero de 16 kHz y devuelven dos logits (spoof, bona fide). La puntuacion empleada en el estudio es `logit(bona fide) − logit(spoof)`. En entrenamiento, las entradas mas cortas que la ventana se rellenan por repeticion; en puntuacion, los modelos ASVspoof 5 usan repeticion y los de ASVspoof 2019 usan relleno con ceros (el registro Zenodo incluye puntuaciones con ambos rellenos).

## Capacidades

- Clasificacion binaria de audio para deteccion de voz sintetica o clonada (spoof frente a bona fide).
- Salida de dos logits por fichero, con puntuacion derivada `logit(bona fide) − logit(spoof)`.
- Procesamiento de audio a 16 kHz con ventana fija de aproximadamente 4 segundos.
- Cuatro lineas base complementarias: dos modelos ligeros basados en waveform/espectrograma (RawGAT-ST, RawNet2) y un modelo con representaciones auto-supervisadas (XLS-R 300M + AASIST).
- Soporte de umbrales de decision calibrados en desarrollo para los modelos ASVspoof 5 (θ_dev = 12,665365 para RawNet2; θ_dev = 9,263214 para XLS-R + AASIST).
- No soporta tool calling, agentes, generacion de texto, vision ni capacidades multilingues: es un clasificador de audio puro.

## Casos de uso

- **Reproduccion de resultados academicos en anti-spoofing**: cargar los checkpoints con los scripts de puntuacion del registro Zenodo (`code/scoring_cm/`) para replicar las cifras del articulo arXiv:2612.14852 y comparar protocolos de evaluacion.
- **Estudio del efecto de la duracion y el relleno en CMs**: el protocolo CloneEval esta disenado para medir como varian las puntuaciones al rellenar con ceros frente a repeticion en audios mas cortos que la ventana de 4 segundos, un escenario habitual en muestras cortas de voz clonada.
- **Linea base para investigacion en deteccion de deepfakes de voz**: comparar nuevos detectores contra RawGAT-ST (EER 1,51 % en ASVspoof 2019 LA) y RawNet2 (EER 4,91 %) como referencias publicadas y verificables por SHA-256.
- **Evaluacion de modelos SSL para anti-spoofing**: usar XLS-R 300M + AASIST como punto de partida para estudiar el impacto de afinar un front-end wav2vec 2.0 en tareas de contramedida (EER 6,95 % en ASVspoof 5).
- **Analisis de calibracion de umbrales**: emplear los umbrales θ_dev publicados y las puntuaciones por ensayo del registro Zenodo para estudiar el compromiso entre falsos positivos y falsos negativos en distintos subconjuntos de ataque.
- **Validacion de pipelines de puntuacion**: los checksums SHA-256 de cada checkpoint permiten verificar la integridad de los pesos en entornos de investigacion reproducibles.

## Benchmarks y rendimiento

| Modelo | Dataset de evaluacion | EER (%) | min t-DCF | Notas |
|---|---|---|---|---|
| RawGAT-ST | ASVspoof 2019 LA eval | 1,51 | 0,0508 | Seleccion de checkpoint uso la particion de eval |
| RawNet2 (ASVspoof 2019) | ASVspoof 2019 LA eval | 4,91 | 0,1301 | Seleccion de checkpoint uso la particion de eval |
| RawNet2 (ASVspoof 5) | ASVspoof 5 dev | 29,73 | No disponible | Umbral θ_dev = 12,665365; EER de evaluacion no publicado |
| XLS-R 300M + AASIST | ASVspoof 5 dev / eval | 0,900 (dev) / 6,95 (eval) | No disponible | Umbral θ_dev = 9,263214 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval, no aplicables a un clasificador de audio) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 1,4 GB, por lo que cada checkpoint individual es manejable en GPU consumer. El modelo XLS-R 300M + AASIST es el mas pesado y requiere ademas el checkpoint `xlsr2_300m.pt` de fairseq (no incluido).
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder cargar los modelos RawNet2 y RawGAT-ST; XLS-R 300M + AASIST necesita mas memoria (estimacion no disponible).
- Cabe en GPU consumer: previsiblemente si para RawNet2 y RawGAT-ST; para XLS-R + AASIST no hay dato confirmado.
- Opciones de despliegue: los scripts de puntuacion del registro Zenodo (`code/scoring_cm/`) sobre PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de entrada | EER (ASVspoof 2019 LA) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RawGAT-ST (este repo) | No disponible | 4,04 s a 16 kHz | 1,51 % | CC BY 4.0 | Hugging Face + Zenodo |
| RawNet2 (este repo) | No disponible | 4,04 s a 16 kHz | 4,91 % | CC BY 4.0 | Hugging Face + Zenodo |
| XLS-R 300M + AASIST (este repo) | ~300M (front-end) | 4,04 s a 16 kHz | No evaluado en 2019 LA (6,95 % en ASVspoof 5) | CC BY 4.0 | Hugging Face + Zenodo |
| Modelos AASIST de referencia (clovaai/aasist) | No disponible | Variable | ~0,83 % reportado en la literatura | Licencia del repo original | GitHub |

La comparativa con modelos externos concretos no esta disponible en la informacion proporcionada; los cuatro checkpoints del repositorio comparten protocolo y codigo de puntuacion, lo que facilita la comparacion interna.

## Limitaciones y advertencias

- **No aptos para produccion**: la model card indica explicitamente que son lineas base de investigacion, no detectores para uso real.
- **Fuga en la seleccion de checkpoint**: en RawGAT-ST y RawNet2 (ASVspoof 2019) el checkpoint se eligio usando la particion de evaluacion, por lo que las cifras de EER y min t-DCF no son estrictamente independientes.
- **Rendimiento bajo en ASVspoof 5**: RawNet2 (ASVspoof 5) presenta un EER de desarrollo del 29,73 %, muy superior al de las otras variantes.
- **Dependencia externa no incluida**: XLS-R 300M + AASIST requiere el checkpoint `xlsr2_300m.pt` de fairseq, que no forma parte del repositorio.
- **Modelo no publicado**: el modelo XLS-R + SLS usado en el estudio no se libera por falta de licencia de su back-end.
- **Ventana fija de ~4 segundos**: los audios mas largos se truncan a las primeras N muestras y los mas cortos se rellenan, lo que puede afectar a la deteccion en grabaciones de otra duracion.
- **Sesgo de dominio**: entrenados exclusivamente sobre ASVspoof 2019 LA y ASVspoof 5 (datos en ingles); el rendimiento fuera de esas condiciones no esta caracterizado.
- **Licencias de datos**: los pesos son CC BY 4.0, pero el uso requiere citar ASVspoof 2019 LA y ASVspoof 5 (ODC-By 1.0); el codigo de entrenamiento conserva las licencias de los repositorios originales.
- **Riesgo de alucinacion**: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea (falsos positivos y falsos negativos) sin garantias de calibracion fuera del dominio de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/VSB-ComTech/CloneEval-CM
- Registro Zenodo (protocolo, codigo de puntuacion, puntuaciones por ensayo y checksums): https://doi.org/10.5281/zenodo.24539652
- Preprint arXiv: https://arxiv.org/abs/2612.14852
- Repositorio AASIST (clovaai/aasist, commit `a04c9863`): https://github.com/clovaai/aasist
- Codigo SSL_Anti-spoofing (commit `4acaa61d`): no disponible como URL directa en la informacion proporcionada
- ComTech Lab, VSB – Technical University of Ostrava: https://livinglab.vsb.cz/comtech-lab/
- Contacto: Pavol Partila (pavol.partila@vsb.cz), Michal Pytlik
