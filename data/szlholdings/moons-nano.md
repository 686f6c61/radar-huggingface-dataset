# SZLHOLDINGS/Moons-Nano

## Resumen

Moons-Nano es un artefacto de software publicado por SZLHOLDINGS (Stephen P. Lutar Jr.) en Hugging Face bajo licencia Apache-2.0. No es un modelo de lenguaje ni un modelo fundacional: se trata de un archivo de pesos NumPy (`moons.npz`, 1.302 bytes) que contiene un perceptron multicapa mínimo de arquitectura 2→8→2 con activaciones tanh y softmax, entrenado mediante descenso de gradiente estocastico sobre el clásico problema sintetico de las dos lunas (two-moons). El autor lo etiqueta explicitamente como "software / reference / test fixture", es decir, una pieza de referencia para validar pipelines de entrenamiento e inferencia, no un modelo para producción.

El interés de esta ficha es, por tanto, documental y de trazabilidad: el repositorio sirve como ejemplo de model card con declaraciones de honestidad etiquetadas (REPORTED, UNAVAILABLE, ADVISORY) y de un contrato de artefacto mínimo. No dispone de tokenizador, de ventana de contexto, de capacidades de generacion de texto ni de pesos en formatos habituales como safetensors o GGUF. La implementacion de carga y forward-pass vive fuera del repositorio, en el paquete `szl_khipu` alojado en GitHub.

La relevancia actual es limitada a efectos prácticos: no compite con ningun LLM y el propio autor advierte que "no es 1.5B, no es Qwen, no es un modelo fundacional". Se incluye aqui unicamente para dejar constancia rigurosa de sus especificaciones reales y evitar confusiones con modelos de nombre similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP) 2→8→2 con tanh y softmax, entrenado con SGD |
| Parametros totales | 42 (W1 8×2 = 16, b1 8, W2 2×8 = 16, b2 2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en float64) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | NumPy `.npz` (`moons.npz`, 1.302 bytes, float64) |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas completamente conectadas: una capa oculta de 8 neuronas con activacion tanh y una capa de salida de 2 neuronas con softmax. Los pesos se almacenan como cuatro arrays float64 (`W1` de forma [8, 2], `b1` de forma [8], `W2` de forma [2, 8] y `b2` de forma [2]). El entrenamiento se realizo en CPU con NumPy puro, semilla 20260721 y 400 pasos de SGD, segun el recibo de entrenamiento (`TRAINING_RECEIPT.json`) referenciado en la model card.

No hay datos de preentrenamiento, RLHF ni DPO: el conjunto de entrenamiento es el dataset sintetico de dos lunas generado por el propio paquete `szl_khipu`. La model card declara una precision de 0,93 y una perdida de 0,12973121797997034 sobre las lunas de entrenamiento, etiquetadas como REPORTED y explicitamente no generalizables a datos no vistos. El sha256 reportado del archivo es `dda50e3b293534de3f5aec01ebf9f8d6688e06069931618dfd35f01369904104`, aunque la revision de la propia card indica que no se ha recalculado ni reproducido el entrenamiento.

## Capacidades

- Clasificacion binaria de puntos 2D en el problema sintetico de dos lunas.
- Forward-pass determinista sobre entradas de dos dimensiones con salida softmax de dos clases.
- Ninguna capacidad de generacion de texto, razonamiento, codigo, matematicas ni vision.
- Sin soporte de tool calling ni de function calling.
- Sin soporte de agentes ni de razonamiento multi-paso.
- Sin capacidades multilingues.
- Sin modo de razonamiento (thinking) ni etiquetas think.
- Uso previsto como fixture de test para validar cargadores, esquemas de arrays y pipelines de entrenamiento.

## Casos de uso

- Validacion de cargadores NumPy: sirve para comprobar que un loader lee correctamente arrays float64 con `allow_pickle=False` y verifica formas y tipos antes de ejecutar inferencia.
- Pruebas de integracion en CI: al ser un artefacto de 1.302 bytes con sha256 reportado, puede usarse como fixture ligero para tests de descarga, integridad y carga en pipelines de software.
- Docencia de redes neuronales: ejemplo minimo de MLP con dos capas y softmax para ilustrar descenso de gradiente y fronteras de decision en el problema de dos lunas.
- Verificacion de contratos de artefactos: permite probar un esquema de recibo de entrenamiento (`TRAINING_RECEIPT.json`) y su correspondencia con los arrays publicados.
- Referencia de model card: sirve como plantilla de documentacion con etiquetas de honestidad para equipos que quieran declarar explicitamente que evidencia tienen y cual no.
- Pruebas de regresion de reproducibilidad: con la semilla 20260721 y 400 pasos documentados, un equipo puede intentar reproducir el fixture y comparar resultados con los REPORTED.

## Benchmarks y rendimiento

| Metrica | Valor | Etiqueta |
|---|---|---|
| Precision de entrenamiento (lunas sinteticas) | 0,93 | REPORTED |
| Perdida de entrenamiento | 0,12973121797997034 | REPORTED |
| Precision en held-out | no disponible | no publicada |
| Benchmarks estandar (MMLU, HumanEval, GSM8K) | no aplica | no es un LLM |
| Consumo energetico | no disponible | UNAVAILABLE |
| Aceleracion CUDA | no disponible | UNAVAILABLE |

No se han publicado resultados de benchmarks en la informacion disponible. Las cifras anteriores son de entrenamiento sobre el propio fixture y no constituyen una evaluacion independiente.

## Requisitos de hardware

- VRAM: 0 GB; el artefacto ocupa 1.302 bytes y se ejecuta en CPU con NumPy.
- GPU: no requiere ninguna; CUDA declarada como UNAVAILABLE.
- Cabe en cualquier equipo consumer, incluido un Raspberry Pi, por el tamano del archivo y el coste computacional del forward-pass (42 parametros).
- Despliegue: no hay opciones tipo vLLM, llama.cpp, Ollama o TGI; la unica via es cargar el `.npz` con NumPy y ejecutar el forward-pass implementado en `szl_khipu`.
- Latencia y throughput: no disponibles de forma medida; por la magnitud del modelo, el forward-pass es del orden de microsegundos en CPU.
- Medicion energetica: declarada UNAVAILABLE; el autor prohibe explicitamente inventar cifras de julios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moons-Nano (SZLHOLDINGS) | 42 | no aplica | Clasificacion 2D sintetica | Apache-2.0 | Hugging Face, pesos `.npz` sin loader |
| MLP two-moons de scikit-learn | ~40-50 | no aplica | Clasificacion 2D sintetica | BSD-3-Clause | Paquete `scikit-learn` |
| Fixtures de test tipo TinyMLP | decenas | no aplica | Pruebas de pipeline | variable | Repositorios de ejemplo |

No se dispone de comparativas con modelos de lenguaje porque Moons-Nano no pertenece a esa categoria. Frente a la implementacion de referencia de scikit-learn, la diferencia principal es que Moons-Nano publica los pesos como artefacto independiente con recibo y sha256, mientras que scikit-learn entrena en el momento de uso.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo fundacional; no debe usarse para generacion de texto, codigo ni razonamiento.
- La precision de 0,93 es de entrenamiento sobre datos sinteticos y no demuestra generalizacion a datos no vistos.
- El ejemplo de la model card entrena un nuevo fixture en lugar de cargar el archivo publicado; hay que ajustar el esquema de arrays y el loader antes de usarlo.
- No se incluye `config.json` ni loader empaquetado en el repositorio de Hugging Face; la implementacion vive en el paquete `szl_khipu`.
- El sha256 reportado no ha sido recalculado por la revision de la card; un digest sin firmar no autentica autoría ni medicion.
- La conjetura Λ permanece abierta (Conjecture 1 OPEN) y se etiqueta como ADVISORY; no debe presentarse como teorema.
- No hay endpoint alojado ni garantia de despliegue; la ruta `POST /api/infer` mencionada es contexto ilustrativo de una demo.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero su utilidad comercial es practicamente nula por su naturaleza de fixture.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/Moons-Nano
- Snapshot inmutable revisado: https://huggingface.co/SZLHOLDINGS/Moons-Nano/blob/77d002f9314dc0c86cd0f14e63fff60364929652/README.md
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/Moons-Nano/blob/77d002f9314dc0c86cd0f14e63fff60364929652/TRAINING_RECEIPT.json
- Fuente canonica en GitHub: https://github.com/szl-holdings/szl-khipu
- README fuente del publicador: https://github.com/szl-holdings/szl-khipu/blob/e53e3d24b22e356eb986c373aee27b3b3e7947ec/hf/Moons-Nano/README.md
- README revisado en el repositorio: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/Moons-Nano/README.md
- Model card hermana: https://huggingface.co/SZLHOLDINGS/szl-khipu
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Perfil del autor: https://huggingface.co/SZLHOLDINGS
- ORCID del autor: https://orcid.org/0009-0001-0110-4173
