# tensorhydra/enveda-casmi-2026-checkpoints

## Resumen

Enveda CASMI 2026 checkpoints es una coleccion de artefactos de investigacion publicados por el usuario tensorhydra para la competicion de Kaggle "Molecule ID From Mass Spectra" (Enveda CASMI 2026). No es un modelo generativo de lenguaje ni una red neuronal unica, sino un conjunto heterogeneo de componentes entrenados para tareas de quimioinformatica y espectrometria de masas: puntuacion de candidatos moleculares, prediccion de huellas dactilares (fingerprints) y estimacion de patrones de fragmentacion a partir de estructuras moleculares.

El repositorio incluye checkpoints de Transformers espectro-candidato, encoders de grafos con message passing, clasificadores espectro-a-fingerprint, modelos de energia condicionada, regresores forward por polaridad, mapas dispersos de espectro-a-estructura y un ensemble de arboles scikit-learn en formato Joblib. El autor advierte explicitamente de que no existe un pipeline unico de entrada y que se debe comenzar por el fichero `manifest.json`, que registra familia, ruta, tamano y SHA-256 de cada artefacto.

El repo ocupa 1,3 GB y se publica sin licencia declarada, sin idiomas especificados y sin pipeline de Hugging Face asignado. Su relevancia es acotada: se trata de material de investigacion de una competicion concreta, no de un modelo listo para produccion, y su uso esta sujeto a los terminos de la competicion y de los modelos upstream de terceros citados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea: Transformer espectro-candidato, encoder de grafos con message passing (GraphNet), clasificadores espectro-a-fingerprint, regresores forward, ensemble de arboles scikit-learn (Joblib) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors sin cuantizar; el baseline usa Joblib/pickle) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (redes neuronales), Joblib/pickle (baseline), NumPy NPZ (mapas dispersos de fingerprints), SciPy NPZ |

## Arquitectura y entrenamiento

El repositorio agrupa multiples familias de modelos. La carpeta `spectrum/` contiene Transformers espectro-candidato con etapas de validacion y refits separados. `graphnet/` incluye un encoder de espectro y un ranker de message passing sobre grafos moleculares. `fpnet/` agrupa clasificadores espectro-a-fingerprint y experimentos de ranking. `energy_model/`, `isomer_model/` y `direct_isomer/` cubren espectros forward condicionados por energia, refinamiento de misma formula y matching directo. `forward/`, `forward480/`, `compact_models/` y `fragment_difference_fit/` contienen regresores forward especificos por polaridad. `neural_tail/` incluye once pesos ajustados para reranking de posiciones 2 a 25, que requieren las puntuaciones upstream originales.

Los dos runs de fine-tuning sobre timsTOF usaron la semilla 20261110 y partieron de pesos de `casmi26-scorer-v8-model` y `casmi26-v9np-bundle`, ambos publicados en Kaggle. El autor no detalla el numero de tokens ni la composicion del dataset de entrenamiento, y excluye del archivo los espectros de competicion, identidades de validacion, predicciones crudas, credenciales y bundles de terceros sin modificar. La carga de los checkpoints neuronales requiere PyTorch y safetensors, y el helper `verify.py` separa tensores auxiliares como indices de bin e inverse document frequencies. Para los modelos de energia hay que reconstruir el buffer determinista de centros a partir de los bins guardados.

## Capacidades

- Puntuacion de candidatos moleculares a partir de espectros de masas (ranking de estructuras candidatas).
- Prediccion de huellas dactilares moleculares desde espectros (clasificadores espectro-a-fingerprint).
- Estimacion de patrones de fragmentacion (espectros forward) a partir de estructuras moleculares, con variantes condicionadas por energia y por polaridad.
- Refinamiento de isomeros de misma formula y matching directo.
- Reranking de posiciones 2 a 25 mediante el modulo `neural_tail`, condicionado a puntuaciones upstream.
- Proyecciones de contraste, evidencia de iones, prediccion de propiedades estructurales, calibracion y parametros de busqueda en carpetas adicionales.
- No se documentan capacidades de generacion de texto, razonamiento general, codigo, matematicas, vision, tool calling, agentes ni multilingue.

## Casos de uso

- Identificacion de moleculas desconocidas en espectrometria de masas: el ranker GraphNet y los Transformers espectro-candidato puntuan una lista de estructuras candidatas generada por busqueda en base de datos, ordenandolas para que el analista revise primero las mas plausibles.
- Anotacion de bibliotecas espectrales: los clasificadores de `fpnet/` predicen fingerprints moleculares desde espectros y permiten agrupar o filtrar espectros por similitud estructural sin necesidad de estructura conocida.
- Simulacion de espectros MS/MS para validacion de candidatos: los regresores `forward/` y `forward480/` estiman patrones de fragmentacion por polaridad a partir de una estructura propuesta, lo que permite comparar el espectro simulado con el experimental.
- Diferenciacion de isomeros: `isomer_model/` y `direct_isomer/` refinan candidatos de misma formula molecular, un escenario habitual cuando la masa exacta no basta para discriminar.
- Reranking de resultados de motores de busqueda espectral: `neural_tail/` reordena las posiciones 2 a 25 de una lista ya puntuada por un scorer upstream, mejorando el recall en el top-k sin reentrenar el sistema completo.
- Investigacion reproducible en quimioinformatica: el `manifest.json` con SHA-256 y el script `verify.py` permiten auditar y reproducir experimentos de ablacion, util en publicaciones y revisiones internas.
- Integracion en pipelines de analisis metabolomico: los mapas dispersos de `diagnostic_fingerprints/` y `native_fingerprints/` en formato SciPy NPZ pueden consumirse desde Python para mapear espectros a estructuras de forma eficiente en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje. La model card reporta unicamente resultados de la competicion: en el snapshot de la leaderboard privada del 15 de diciembre de 2026, el equipo obtuvo 0,376, y la mejor puntuacion privada individual registrada en el momento del archivo fue 0,378 para Neural Tail. El autor advierte de que son resultados de submision completa y no pueden asignarse a un checkpoint aislado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 1,3 GB en disco, pero no se desglosa por checkpoint ni se indica el numero de parametros de cada red.
- GPU recomendadas: no disponible. Los componentes son redes neuronales pequenas de quimioinformatica, pero el autor no publica requisitos de GPU.
- Cabe en GPU consumer: no disponible de forma explicita; por el tamano del archivo (1,3 GB en total, repartido entre decenas de artefactos) es plausible que los checkpoints individuales quepan en GPUs consumer, pero no hay dato confirmado.
- Opciones de despliegue: carga directa con PyTorch y safetensors segun el ejemplo de la model card; el baseline usa Joblib; los mapas dispersos se leen con `scipy.sparse.load_npz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La model card no compara con modelos alternativos de identificacion molecular desde espectros de masas, y no se dispone de datos de parametros, contexto ni rendimiento de los checkpoints individuales para establecer una comparativa rigurosa.

## Limitaciones y advertencias

- No existe un pipeline unico de entrada: cada carpeta contiene un componente o ablacion independiente y el usuario debe orquestarlos.
- El fichero `baseline/ranker.joblib` usa serializacion pickle y su carga puede ejecutar codigo arbitrario; solo debe cargarse si se confia en la fuente y se ha verificado su digest.
- Los pesos finetuneados sobre timsTOF derivan de modelos upstream de Kaggle (`casmi26-scorer-v8-model` y `casmi26-v9np-bundle`); hay que consultar sus terminos antes de reutilizar o compartir los pesos.
- El archivo excluye espectros de competicion, identidades de validacion, predicciones crudas, credenciales y bundles de terceros sin modificar; el acceso a los pesos no otorga derechos de redistribucion sobre los materiales subyacentes.
- Las estructuras de salida deben tratarse como hipotesis que requieren confirmacion independiente.
- No se declara licencia, lo que impide asumir permisos de uso comercial.
- Los resultados de leaderboard (0,376 de equipo, 0,378 de Neural Tail) son de submision completa y no son atribuibles a checkpoints individuales.
- No hay informacion sobre sesgos, alucinacion, cobertura idiomatica ni limitaciones de contexto, porque el modelo no es de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/tensorhydra/enveda-casmi-2026-checkpoints
- Repositorio fuente: https://github.com/kelvinweijun/enveda-casmi-2026
- Competicion Kaggle: https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra
- Reglas de la competicion: https://www.kaggle.com/competitions/enveda-CASMI26-molecule-id-mass-spectra/rules
- Modelo upstream 1: https://www.kaggle.com/datasets/bgunshui/casmi26-scorer-v8-model
- Modelo upstream 2: https://www.kaggle.com/datasets/youyouwou/casmi26-v9np-bundle
