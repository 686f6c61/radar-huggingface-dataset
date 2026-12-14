# WUrbane/vartrace-multipass-520m

## Resumen

VarTrace multipass 520m es un repositorio experimental publicado por el usuario WUrbane en Hugging Face que agrupa dieciseis modelos de lenguaje de aproximadamente 520 millones de parametros, todos derivados de un mismo experimento de ajuste fino multi-pasada denominado VarTrace v1 E1. Cada subcarpeta del repositorio contiene un directorio de modelo completo con su propia model card y un fichero `EXPORT.json`, y se corresponde con una combinacion concreta de optimizador de preentrenamiento (AdamW o Muon), optimizador de ajuste fino (AdamW o Muon) y numero de pasadas sobre los datos (1, 2, 4 u 8).

El objetivo del experimento no es tanto ofrecer un modelo listo para produccion como estudiar el efecto del numero de pasadas de ajuste fino y de la eleccion de optimizador sobre un modelo base preentrenado. Los modelos base pertenecen a las familias `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`, y el ajuste se realiza con AdamW o Muon segun la variante. El bloque experimental es unico (semilla de orden 20261023, rotacion k0), lo que significa que no hay replicas por configuracion y, por tanto, no se puede estimar varianza entre semillas.

La relevancia actual es metodologica: el repositorio permite comparar de forma controlada como interactuan el optimizador de preentrenamiento y el de ajuste fino, y como escala el numero de pasadas (de 682 a 5456 pasos) en terminos de coste de computo (clases de host A100, H200 y H100). La licencia, los idiomas y el pipeline no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer decoder-only por el uso de `AutoModelForCausalLM`, sin confirmacion en la model card) |
| Parametros totales | aproximadamente 520 millones (segun el nombre del repositorio) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 51.2 GB (conjunto de las 16 variantes) |
| Libreria | transformers |
| Optimizadores | AdamW y Muon (preentrenamiento y ajuste fino) |
| Pasadas de ajuste fino | 1, 2, 4 y 8 |
| Pasos de entrenamiento | 682, 1364, 2728 y 5456 |
| Learning rates | 3e-05 (adamw/adamw), 0.001 (adamw/muon), 3e-06 (muon/adamw), 0.0001 (muon/muon) |
| Precision matmul | tf32 |
| Rotacion / semilla | k0 / 20261023 |
| Clases de host | A100 (1 y 2 pasadas), H200 (4 pasadas), H100 (8 pasadas) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimension oculta, cabezas de atencion, tipo de normalizacion o activacion). El uso de `AutoModelForCausalLM` y `AutoTokenizer` de la libreria transformers es compatible con un transformer decoder-only autorregresivo, pero la model card no lo confirma explicitamente. Tampoco se especifica el tokenizador, el vocabulario ni la longitud de contexto.

El entrenamiento descrito es un ajuste fino sobre modelos preentrenados de la familia `OptimizerStudy` (con variantes preentrenadas con AdamW y con Muon). El experimento VarTrace multipass ejecuta el mismo schedule VarTrace v1 E1 con 1, 2, 4 y 8 pasadas, y para cada pasada entrena dos variantes de ajuste fino (AdamW y Muon) sobre cada uno de los dos modelos base, dando lugar a las 16 combinaciones del repositorio. Los learning rates difieren por combinacion (3e-05, 0.001, 3e-06 y 0.0001), lo que sugiere que cada par de optimizadores requiere un rango de LR distinto. El bloque es unico (semilla 20261023, rotacion k0), por lo que no hay replicas que permitan estimar la variabilidad del resultado.

No se documentan el volumen de tokens de ajuste fino, la composicion del dataset, si hubo RLHF, DPO o cualquier otra etapa de alineamiento, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La unica innovacion metodologica identificable es el propio diseno factorial (optimizador de preentrenamiento x optimizador de ajuste fino x numero de pasadas) y el uso de precision tf32 en las matmuls.

## Capacidades

- Generacion de texto autorregresiva (se infiere del uso de `AutoModelForCausalLM`; no confirmado en la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni idiomas cubiertos.
- No se documentan modos especiales (thinking mode, vision, audio) ni capacidades de codigo o matematicas.
- No se documentan capacidades de contexto largo.

La model card no describe ninguna capacidad funcional mas alla del propio ajuste fino; cualquier afirmacion sobre habilidades concretas carece de respaldo en la informacion disponible.

## Casos de uso

- Estudio de ablacion de optimizadores: comparar, con el mismo schedule y los mismos datos, el efecto de AdamW frente a Muon en el ajuste fino sobre un modelo preentrenado con AdamW o con Muon, manteniendo constantes el resto de factores.
- Analisis del numero de pasadas: evaluar si el rendimiento mejora de forma monotona al pasar de 1 a 2, 4 y 8 pasadas (682, 1364, 2728 y 5456 pasos) o si aparece sobreajuste, usando las 16 variantes como puntos de medida.
- Reproduccion de experimentos de investigacion: el repositorio incluye `EXPORT.json` por subcarpeta y una semilla y rotacion fijas, lo que facilita reproducir o auditar la configuracion exacta de cada ejecucion.
- Base para ajuste fino posterior en tareas concretas: al ser modelos de 520 millones de parametros, son manejables en una sola GPU y sirven como punto de partida para experimentos de bajo coste antes de escalar a modelos mayores.
- Docencia y divulgacion: el diseno factorial y el tamano reducido permiten ilustrar en clase como interactuan optimizador, learning rate y presupuesto de entrenamiento sin necesidad de infraestructura grande.
- Investigacion sobre Muon: dado que el repositorio incluye variantes preentrenadas y ajustadas con Muon, permite estudiar el comportamiento de este optimizador en regimen de ajuste fino con learning rates especificos (0.001 y 0.0001).

No se dispone de informacion para proponer casos de uso de produccion (atencion al cliente, generacion de codigo en CI/CD, etc.) con garantias, porque no se documentan capacidades, idiomas ni licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un modelo de aproximadamente 520 millones de parametros en safetensors, una estimacion orientativa en precision completa (fp32) seria de unos 2 GB de pesos, y en bf16/fp16 de aproximadamente 1 GB, a lo que habria que sumar el coste de activaciones y cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas para entrenamiento: el autor cita A100 para 1 y 2 pasadas, H200 para 4 pasadas y H100 para 8 pasadas, con precision tf32.
- GPU de consumo: por tamano, el modelo deberia caber en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 3090 o RTX 4090) para inferencia, aunque no hay confirmacion ni mediciones en la informacion disponible.
- Opciones de despliegue: al estar en formato transformers con safetensors, es compatible con el ecosistema transformers (por ejemplo, `AutoModelForCausalLM.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni existen pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio agrupa 16 variantes experimentales; no hay un unico modelo "oficial" y el usuario debe elegir subcarpeta explicitamente.
- Cada configuracion se ha entrenado con un solo bloque (semilla 20261023, rotacion k0), sin replicas, por lo que no se puede estimar la varianza entre semillas ni la significancia estadistica de las diferencias.
- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier uso en produccion.
- No se declaran idiomas soportados ni se documenta el dataset de entrenamiento, por lo que se desconocen sesgos y cobertura linguistica.
- No se documentan evaluaciones de calidad, seguridad ni alineamiento; el riesgo de alucinacion y de respuestas inadecuadas no esta caracterizado.
- No se especifica la longitud de contexto, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- El modelo tiene aproximadamente 520 millones de parametros, un tamano propio de experimentacion mas que de despliegue en tareas de alta exigencia.
- El repositorio ocupa 51.2 GB en total; descargar solo la subcarpeta necesaria para evitar transferencias innecesarias.
- No hay informacion sobre el pipeline ni sobre tareas soportadas de forma nativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/vartrace-multipass-520m
- No se han encontrado en la busqueda web otros enlaces (papers, blogs, repositorios de codigo o demos) asociados a este modelo.
