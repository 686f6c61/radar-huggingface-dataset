# openssi-dev/frontierai4s-target-based-drug-screening-reference

## Resumen

FrontierAI4S Drug Screening: DrugCLIP reference checkpoint es un punto de control de referencia publicado por openssi-dev como línea base para la tarea de cribado virtual basado en diana (target-based drug screening) del benchmark FrontierAI4S. No es un modelo generativo de lenguaje, sino un sistema de representación molecular 3D compuesto por dos codificadores Uni-Mol: uno para moléculas pequeñas y otro para bolsillos proteicos. El objetivo es puntuar y ordenar moléculas candidatas según su probabilidad de unión a un bolsillo proteico concreto.

El checkpoint corresponde a la época 14 de entrenamiento y fue seleccionado por su rendimiento BEDROC en el conjunto de desarrollo BioLiP. Contiene 95.305.418 parámetros (0,381 GB) y se distribuye junto con un fichero de configuración de arquitectura y un manifiesto con checksum SHA-256, de modo que el cargador de la tarea verifica integridad y coherencia de ajustes antes de la inferencia.

Su relevancia es metodológica: sirve como baseline reproducible y verificable para comparar nuevas aproximaciones de cribado virtual a escala genómica dentro del ecosistema FrontierAI4S. La licencia de los pesos upstream es CC BY-NC 4.0, lo que restringe el uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos codificadores Uni-Mol (representación molecular 3D): uno para moléculas y otro para bolsillos proteicos |
| Parametros totales | 95.305.418 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada basada en grafos/coordenadas 3D, no en tokens de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other; pesos upstream CC BY-NC 4.0, código upstream Apache 2.0 con componentes Uni-Mol MIT |
| Formato de pesos | PyTorch (`model.pt`), más `model_config.json` y `model_manifest.json` |

## Arquitectura y entrenamiento

El sistema sigue el método DrugCLIP y se compone de dos codificadores Uni-Mol independientes, uno para moléculas y otro para bolsillos proteicos, que proyectan ambas modalidades a un espacio común para el emparejamiento y ranking de afinidad. El preentrenamiento genérico de la parte molecular proviene de Uni-Mol; el preentrenamiento del codificador de bolsillos se apoya en ProFSA (alineamiento de fragmentos y entornos proteicos). El ajuste fino y la selección de modelo se realizaron con registros proteína-ligando de BioLiP2/Q-BioLiP, usando BEDROC sobre el conjunto de desarrollo BioLiP como criterio de selección (época 14 elegida).

El preentrenamiento utilizó 500.000 pares filtrados de ProFSADB (licencia CC BY 4.0, código ProFSA MIT). La evaluación de test se mantiene oculta sobre 102 dianas DUD-E y 15 dianas LIT-PCBA, gestionadas por el verificador de la tarea. No se detallan en la información disponible innovaciones como decodificación especulativa ni atención lineal; el paradigma es de aprendizaje contrastivo sobre representaciones 3D, no de generación autorregresiva.

## Capacidades

- Puntuación de afinidad proteína-ligando: ordena moléculas candidatas por probabilidad de unión a un bolsillo proteico dado.
- Representación molecular 3D mediante Uni-Mol (grafos con coordenadas atómicas).
- Representación de bolsillos proteicos mediante codificador Uni-Mol específico.
- Cribado virtual a escala: diseñado para ranking masivo de compuestos contra dianas.
- Verificación de integridad de checkpoint mediante SHA-256 y comprobación de configuración.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponible (no aplica).
- Capacidades especiales (thinking mode, visión, audio): no disponible (no aplica).

## Casos de uso

- Cribado virtual de librerías químicas: dado un bolsillo proteico de interés, el modelo puntúa y ordena miles de compuestos para priorizar los más prometedores antes de validación experimental, reduciendo coste de ensayos in vitro.
- Reproducción de baselines en investigación: equipos que trabajan sobre FrontierAI4S pueden usar este checkpoint como referencia fija y verificable para comparar nuevas arquitecturas o estrategias de entrenamiento.
- Descubrimiento de fármacos basado en estructura: para dianas con estructura 3D resuelta, el codificador de bolsillos permite evaluar la complementariedad de ligandos sin necesidad de docking clásico.
- Enriquecimiento en pipelines de hit-finding: integrado como etapa de ranking previa a docking molecular o a simulación de dinámica molecular, para filtrar candidatos con mayor probabilidad de unión.
- Evaluación comparativa de métodos de cribado: al disponer de conjuntos de test DUD-E y LIT-PCBA con etiquetas ocultas, sirve para medir de forma estandarizada el rendimiento de nuevas propuestas.
- Formación y docencia en quimioinformática: como ejemplo reproducible de sistema contrastivo multimodal (molécula-bolsillo) con verificación de integridad y licencias documentadas.
- Validación de infraestructura de inferencia: el manifiesto y checksum permiten probar pipelines de carga y verificación de modelos en entornos de producción científica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la época 14 fue seleccionada por BEDROC en el conjunto de desarrollo BioLiP, sin aportar cifras concretas ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,381 GB en FP32; la inferencia requiere además memoria para activaciones y estructuras 3D de entrada, no cuantificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM podría albergarlo, pero no se especifica.
- ¿Cabe en GPU de consumo? Probablemente sí por tamaño de pesos, pero no se confirma en la documentación.
- Opciones de despliegue: carga directa mediante PyTorch y el cargador `predict.py` de la tarea FrontierAI4S, que verifica SHA-256 y configuración. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrontierAI4S DrugCLIP reference (este) | 95.305.418 | no aplica | Cribado virtual proteína-ligando | other (pesos CC BY-NC 4.0) | Hugging Face |
| DrugCLIP upstream (THU-ATOM) | no disponible | no aplica | Cribado virtual a escala genómica | CC BY-NC 4.0 (pesos) | Repositorio upstream |
| Uni-Mol | no disponible | no aplica | Representación molecular 3D | MIT (código) | Repositorio Uni-Mol |

No se dispone de datos numéricos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos upstream están bajo CC BY-NC 4.0, lo que prohíbe el uso comercial directo de modelos y salidas sin autorización.
- Restricciones de atribución y citación: los datasets subyacentes (DUD-E, LIT-PCBA, BioLiP2, ProFSADB) mantienen sus propios términos y requisitos de citación.
- Sesgos conocidos: no documentados en la información disponible; los sesgos del modelo dependerán de la composición de ProFSADB y BioLiP2.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el ranking puede producir falsos positivos en la predicción de unión; requiere validación experimental.
- Limitaciones de contexto o idioma: no aplica (modelo no lingüístico); su alcance se limita a la representación 3D de moléculas y bolsillos.
- Caveat de producción: el cargador exige coherencia entre `model.pt`, `model_config.json`, `model_manifest.json` y un `training_summary.json` compatible con los ajustes de recorte de bolsillo; un desajuste impide la inferencia.
- Verificación obligatoria: el SHA-256 del checkpoint debe coincidir con el del manifiesto (`bb108dce...8da7c772`); no debe alterarse el fichero.
- Conjuntos de test ocultos: las etiquetas de 102 dianas DUD-E y 15 LIT-PCBA están retenidas por el verificador, por lo que no es posible una evaluación local completa sin el runner oficial.

## Enlaces

- Hugging Face: https://huggingface.co/openssi-dev/frontierai4s-target-based-drug-screening-reference
- Tarea FrontierAI4S (GitHub): https://github.com/openssi-dev/FrontierAI4S/tree/main/tasks/target-based-drug-screening
- Código baseline DrugCLIP: https://github.com/openssi-dev/FrontierAI4S/tree/main/tasks/target-based-drug-screening/environment/baseline/drugclip
- Leaderboard FrontierAI4S: https://openssi.dev/frontier-ai4s/
- DrugCLIP upstream y licencias: https://github.com/THU-ATOM/Drug-The-Whole-Genome#license
- Uni-Mol: https://github.com/deepmodeling/Uni-Mol
- ProFSADB (dataset): https://huggingface.co/datasets/THU-ATOM/ProFSADB
- ProFSA (código): https://github.com/THU-ATOM/ProFSA
- Q-BioLiP (datos): https://yanglab.qd.sdu.edu.cn/BioLiP2/Download/
- DrugCLIP data: https://huggingface.co/datasets/THU-ATOM/DrugCLIP_data
- DUD-E: https://dude.docking.org/
- LIT-PCBA: https://drugdesign.unistra.fr/LIT-PCBA/
- Paper DrugCLIP (Science, 2026): https://www.science.org/doi/10.1126/science.ads9530
- Paper Uni-Mol (ICLR 2023): https://openreview.net/forum?id=6K2RM6wVqKu
- Paper ProFSA: https://openreview.net/forum?id=uMAujpVi9m
- Paper Q-BioLiP (2024): https://doi.org/10.1093/gpbjnl/qzae001
- Paper DUD-E (2012): https://doi.org/10.1021/jm300687e
- Paper LIT-PCBA (2020): https://doi.org/10.1021/acs.jcim.0c00155
