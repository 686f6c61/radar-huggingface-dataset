# organicresearch/genome-0

## Resumen

Genome-0 es una herramienta de investigacion desarrollada por Organic Research que predice la funcion de activacion utilizada por una red neuronal convolucional (CNN3) de 10.853 parametros a partir unicamente de sus pesos, sin ejecutar el clasificador ni ver imagenes. El modelo resuelve un problema concreto de interpretabilidad y recuperacion de artefactos: cuando se dispone de los pesos de un clasificador pero se ha perdido el codigo que lo construyo, cargar esos pesos con una funcion de activacion incorrecta (ReLU en lugar de GELU, por ejemplo) puede alterar las predicciones del clasificador sobre las mismas imagenes.

Genome-0 no es un modelo de lenguaje ni un transformer: es un sistema hibrido compuesto por tres redes PyTorch pequenas y un bosque de 96 arboles de decision que clasifica entre cuatro funciones (GELU, ReLU, sigmoid y tanh). La entrada es un CNN3 de 10.853 parametros o sus 70 estadisticas resumen (siete estadisticas por tensor en cinco capas). Sobre diez tareas nuevas de CIFAR-100, identifico correctamente la activacion en 173 de 200 clasificadores, frente a 129/200 de un prototipo anterior y 120/200 de un readout basado en Theta-200M.

Su relevancia actual es metodologica: demuestra que la informacion sobre la funcion de activacion queda codificada en el espacio de pesos y es recuperable con tecnicas de weight-space learning, y publica tanto el codigo como los datos de benchmark para replicar los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: tres redes PyTorch pequenas + bosque de 96 arboles de decision |
| Parametros totales | No disponible (el checkpoint contiene tres redes pequenas y un bosque de 96 arboles; no se especifica el recuento de parametros del predictor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (entrada: pesos de CNN3 o 70 estadisticas numericas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors comprimido con gzip (`recovery.safetensors.gz`) |

## Arquitectura y entrenamiento

Genome-0 combina dos componentes que reparten el voto final al 50%: tres redes neuronales PyTorch y un bosque de 96 arboles de decision. La entrada puede ser el propio CNN3 de 10.853 parametros o un vector de 70 estadisticas resumen calculadas como siete estadisticas por tensor sobre las cinco capas del clasificador (10.853 numeros reducidos a 70). El modelo predice siempre una de las cuatro clases (GELU, ReLU, sigmoid, tanh), incluso para entradas fuera de la distribucion de entrenamiento.

El entrenamiento se realizo sobre 121.240 snapshots procedentes de siete model zoos. En el experimento de control principal, se entrenaron cuatro copias de un clasificador con pesos iniciales identicos, las mismas imagenes en el mismo orden y solo la funcion de activacion variando (aplicada en las cuatro capas ocultas). Antes del entrenamiento, Genome-0 debia asignar la misma respuesta a las cuatro copias; despues del entrenamiento, la precision paso del 25% (azar) al 86,5% en 50 conjuntos de este tipo. No se menciona el uso de RLHF ni DPO, por tratarse de un clasificador supervisado y no de un modelo generativo.

## Capacidades

- Prediccion de la funcion de activacion (GELU, ReLU, sigmoid o tanh) de un CNN3 a partir de sus pesos o de sus 70 estadisticas resumen.
- Inferencia puramente en espacio de pesos: no ejecuta el clasificador ni requiere imagenes.
- Funcionamiento offline en CPU una vez instaladas las dependencias (Python 3.12, macOS o Linux, Git LFS).
- Clasificacion forzada a una de las cuatro clases, incluso con entradas fuera de distribucion.
- Exportacion de CNN3 propios mediante el script incluido (`genome.py`) y la guia del modelo.
- Replicacion de benchmarks mediante `python -m benchmarks.replay` (400 predicciones guardadas) y `python3 benchmarks/score.py` (recuento sin dependencias).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Recuperacion de artefactos en produccion: cuando se conservan los pesos de un clasificador convolucional pero se ha perdido el codigo de construccion, Genome-0 permite reconstruir la funcion de activacion antes de re-desplegar el modelo, evitando cambios silenciosos en las predicciones.
- Auditoria de modelos heredados: en pipelines de MLOps con modelos antiguos sin documentacion, se puede ejecutar Genome-0 sobre los checkpoints almacenados para documentar la arquitectura efectiva y detectar discrepancias entre la configuracion declarada y los pesos reales.
- Verificacion de integridad tras migraciones: al convertir o reempaquetar pesos entre formatos, Genome-0 sirve como comprobacion de que la funcion de activacion implicita no ha cambiado.
- Investigacion en interpretabilidad: como banco de pruebas para estudiar que informacion sobre el entrenamiento queda codificada en el espacio de pesos, con datos y codigo de benchmark publicados para replicar los experimentos.
- Analisis forense de modelos: en escenarios donde se recibe un modelo de terceros sin codigo, Genome-0 aporta una senal sobre como fue entrenado (por ejemplo, si uso GELU o ReLU en las capas ocultas).
- Docencia y experimentacion: el ejemplo incluido con cuatro clasificadores de CIFAR-100 (predicciones esperadas `relu`, `relu`, `gelu`, `sigmoid`) permite ilustrar el impacto de la funcion de activacion y las limitaciones de las estadisticas resumen.
- Validacion de pipelines de entrenamiento: comparar snapshots antes y despues del entrenamiento para confirmar que la funcion de activacion asignada se refleja en los pesos, replicando el experimento de las cuatro copias.

## Benchmarks y rendimiento

| Clasificadores | Genome-0 | Prototipo anterior | Readout Theta-200M | GPT-6.3 Astra | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|
| CIFAR-100, diez tareas | 173/200 | 129/200 | 120/200 | n/a | n/a |
| CIFAR-10, conjunto completo | 162/200 | 136/200 | 122/200 | n/a | n/a |
| CIFAR-10, primeros 80 | 69/80 | 53/80 | 52/80 | 55/80 | n/a |
| CIFAR-10, primeros 40 | 34/40 | 24/40 | 28/40 | 29/40 | 22/40 |

Desglose por activacion en el experimento de 50 conjuntos (aciertos sobre 50, CIFAR-10 y CIFAR-100 respectivamente): GELU 22 y 37; ReLU 40 y 41; sigmoid 50 y 49; tanh 50 y 46. En CIFAR-10, Genome-0 reconocio todas las redes sigmoid y tanh; de las 50 redes GELU etiqueto correctamente 22 y confundio otras 22 con ReLU. La comparacion con GPT-6.3 Astra y Claude Opus 5.5 es exploratoria: Astra vio los primeros 80 clasificadores y Opus los primeros 40, y la eleccion del modelo se fijo antes de entrenar los clasificadores de CIFAR-100.

## Requisitos de hardware

- Inferencia en CPU: el propio autor indica que, una vez instaladas las dependencias, la inferencia se ejecuta offline en CPU (macOS o Linux, Python 3.12).
- VRAM estimada: no disponible; el checkpoint contiene tres redes pequenas y un bosque de 96 arboles, y el repositorio ocupa 0,0 GB, por lo que no requiere GPU.
- GPU recomendadas: no aplica; no se documenta uso de GPU para inferencia.
- Cabe en cualquier equipo consumer: si, al ejecutarse en CPU.
- Opciones de despliegue: script `genome.py` incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros de entrada | Precision (CIFAR-10 completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genome-0 | Redes + bosque de arboles | CNN3 de 10.853 parametros o 70 estadisticas | 162/200 | Apache 2.0 | Hugging Face + GitHub |
| Prototipo anterior | No disponible | No disponible | 136/200 | No disponible | No disponible |
| Readout Theta-200M | No disponible | No disponible | 122/200 | No disponible | No disponible |
| GPT-6.3 Astra | Modelo generativo (evaluado solo en los primeros 80) | No disponible | 55/80 | No disponible | No disponible |
| Claude Opus 5.5 | Modelo generativo (evaluado solo en los primeros 40) | No disponible | 22/40 | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (weight-space learning para recuperacion de funciones de activacion) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de informacion por el resumen de 70 estadisticas: al desplazar los canales de salida de la primera capa una posicion sin cambiar la siguiente capa, las 70 estadisticas permanecen identicas, pero los clasificadores cambian 84.410 de 200.000 decisiones sobre imagenes; Genome-0 no puede detectar esa diferencia.
- Confusion sistematica entre GELU y ReLU: en CIFAR-10, de 50 redes GELU etiqueto 22 correctamente y confundio 22 con ReLU.
- Clasificacion forzada: siempre devuelve una de las cuatro funciones, incluso para entradas fuera de la distribucion de entrenamiento, sin senal de incertidumbre explicita salvo el desglose de votos.
- Ambito restringido: solo admite CNN3 de 10.853 parametros (o sus 70 estadisticas); no se documenta soporte para otras arquitecturas.
- Comparaciones con modelos generativos exploratorias: Astra y Opus se evaluaron solo sobre subconjuntos (80 y 40 clasificadores) y la eleccion del modelo se hizo tras ver resultados locales de CIFAR-10.
- Sin datos de sesgo, alucinacion o multilingue: no aplican a este tipo de modelo, pero tampoco se documentan analisis de robustez fuera de los experimentos descritos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta: ecosistema muy reducido y sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/organicresearch/genome-0
- Checkpoint: https://huggingface.co/organicresearch/genome-0/resolve/main/recovery.safetensors.gz
- Guia del modelo: https://huggingface.co/organicresearch/genome-0/blob/main/docs/model.md
- Benchmarks y datos: https://huggingface.co/organicresearch/genome-0/blob/main/benchmarks/README.md
- Resultados CIFAR-100: https://huggingface.co/organicresearch/genome-0/blob/main/benchmarks/cifar100.csv
- Explicacion del primer ejemplo: https://huggingface.co/organicresearch/genome-0/blob/main/docs/model.md#why-the-first-example-is-wrong
- GitHub: https://github.com/organicresearch/genome-0
- Licencia: https://github.com/organicresearch/genome-0/blob/main/LICENSE
- Web de Organic Research: https://organicresearch.dev/#genome-0
- Actualizacion de investigacion: https://organicresearch.dev/#benchmarks
- Model zoos: https://github.com/ModelZoos/ModelZooDatas
