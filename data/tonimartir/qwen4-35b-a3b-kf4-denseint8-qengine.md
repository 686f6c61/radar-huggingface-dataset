# tonimartir/Qwen4-35B-A3B-KF4-DenseINT8-QEngine

## Resumen

`tonimartir/Qwen4-35B-A3B-KF4-DenseINT8-QEngine` es un espejo (mirror) de una cuantizacion en 8 bits del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Cloud. El trabajo de cuantizacion, denominado KF4-DenseINT8-QEngine, lo realizo el autor bpx03, creador del motor de inferencia QEngine, y tonimartir lo replica sin modificaciones para que sus programas (Reportman AI) descarguen siempre ficheros identicos y probados.

El modelo resuelve el problema de desplegar un MoE de gran tamano en entornos con recursos limitados mediante cuantizacion híbrida en 8 bits y un motor especifico (QEngine 1.7.3 o superior) que incluye decodificacion especulativa mediante un modelo draft (`dflash2.safetensors`) y tablas n-gram. El repositorio ocupa 46,9 GB en formato safetensors y no dispone de datos verificados de parametros activos, contexto, licencia de la cuantizacion ni benchmarks en la informacion disponible.

Su relevancia reside en ser una copia reproducible de una cuantizacion de Qwen4 para el stack QEngine, con verificacion SHA-256 fichero a fichero, lo que facilita despliegues deterministas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), etiqueta `qwen4_moe`; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre del modelo indica 35B, dato no verificado en la informacion proporcionada) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, dato no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (KF4-DenseINT8-QEngine); cuantizacion hibrida que combina capas densas en INT8 con formato KF4; tablas n-gram lowbit opcionales (4 y 6 bits) en un repositorio aparte |
| Idiomas soportados | No disponible (el modelo base Qwen4-35B-A3B es de Qwen; idiomas no confirmados en la informacion disponible) |
| Licencia | Modelo base: Apache 2.0 (`LICENSE-Qwen4`). El modelo draft: Apache 2.0 (`LICENSE-DFlash2`). La cuantizacion de bpx03 no declara licencia propia |
| Formato de pesos | safetensors (repo de 46,9 GB); fichero draft `dflash2.safetensors` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos del equipo Qwen (Alibaba Cloud) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token segun la nomenclatura del identificador; estos valores no estan verificados en la informacion proporcionada. Esta copia concreta es una cuantizacion de los pesos originales, no un reentrenamiento: los pesos han sido convertidos a 8 bits en las capas densas y a un formato KF4 en las restantes por bpx03 para el motor QEngine.

El despliegue usa QEngine 1.7.3 o superior, que incorpora dos componentes adicionales orientados a acelerar la generacion: un modelo draft (`dflash2.safetensors`, procedente de RadixArk/Qwen4-35B-A3B-Dflash2) para decodificacion especulativa y tablas n-gram que complementan la prediccion. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante el motor QEngine, con decodificacion especulativa asistida por el modelo draft `dflash2.safetensors`.
- Razonamiento y generacion de codigo: capacidades inherentes al modelo base Qwen4-35B-A3B, no documentadas de forma explicita en la informacion disponible.
- Uso de tablas n-gram para prediccion de tokens y aceleracion en entornos con menos RAM (variante lowbit de 4 y 6 bits en repositorio separado).
- Capacidades multilingues: no disponibles.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Restriccion de ejecucion: solo funciona en QEngine 1.7.3 o versiones posteriores; no es compatible con otros motores sin conversion.

## Casos de uso

- Despliegue reproducible en pipelines de Reportman AI: los programas descargan siempre los mismos ficheros con SHA-256 identicos al original, evitando variaciones no controladas entre entornos y facilitando auditorias de version.
- Inferencia local acelerada con QEngine: el motor aprovecha la cuantizacion 8 bits y la decodificacion especulativa para reducir latencia frente a la ejecucion en precision completa, aunque no se publican cifras concretas de speedup.
- Entornos con VRAM limitada: la cuantizacion en 8 bits reduce la huella de un MoE de 35B nominales frente a BF16, permitiendo servirlo en GPUs en las que la version original no cabe.
- Servicio de generacion de texto con modelo propio en produccion: al ser un MoE con parametros activos reducidos (A3B segun el identificador), el coste por token es menor que el de un modelo denso de tamano comparable.
- Copia de respaldo y archivado de la cuantizacion original: al ser un espejo fiel de bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine, sirve para garantizar disponibilidad si la pagina original cambia o se retira.
- Experimentacion con cuantizacion hibrida KF4/DenseINT8: util para investigadores que quieran comparar calidad y velocidad de este esquema frente a otras cuantizaciones (GGUF, AWQ, GPTQ) del mismo modelo base.
- Evaluacion en estaciones de trabajo con menos RAM: la variante `tonimartir/Qwen4-35B-A3B-ngram-lowbit-QEngine` permite reducir el consumo de memoria de las tablas n-gram a 4 o 6 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repo ocupa 46,9 GB en disco, lo que orienta sobre el tamano de los pesos cuantizados, pero no se infiere la VRAM exacta ni el reparto entre pesos y estado de ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: exclusivamente QEngine 1.7.3 o superior. No se menciona soporte de vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: no disponible.
- Componentes adicionales: fichero `dflash2.safetensors` (modelo draft para decodificacion especulativa) y tablas n-gram; los ficheros de `qengine-assets/`, necesarios para convertir otros modelos, no estan incluidos y deben obtenerse de la pagina original.
- Variante para menos RAM: `tonimartir/Qwen4-35B-A3B-ngram-lowbit-QEngine` (tablas n-gram de 4 y 6 bits).

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B | Original sin cuantizar | 35B (A3B segun identificador) | No disponible | Apache 2.0 | Hugging Face (Qwen) |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | Cuantizacion original (revision `93d42a4a509a2ef71987ef459be52c59ba9e51c9`) | No disponible | No disponible | Sin licencia declarada para la cuantizacion | Hugging Face (bpx03) |
| tonimartir/Qwen4-35B-A3B-ngram-lowbit-QEngine | Variante con tablas n-gram de 4 y 6 bits | No disponible | No disponible | No disponible | Hugging Face (tonimartir) |
| tonimartir/Qwen4-35B-A3B-KF4-DenseINT8-QEngine (este) | Espejo identico fichero a fichero de la cuantizacion original | No disponible | No disponible | Base y draft Apache 2.0; cuantizacion sin licencia propia | Hugging Face (tonimartir) |

No se dispone de datos de rendimiento que permitan comparar numericamente estos modelos entre si.

## Limitaciones y advertencias

- Este repositorio no es trabajo original: es una copia no modificada de la cuantizacion de bpx03; cualquier cita o atribucion debe dirigirse a la pagina original.
- La cuantizacion original no declara licencia propia, lo que genera incertidumbre juridica sobre el uso comercial de los pesos cuantizados, aunque el modelo base y el draft si son Apache 2.0.
- Solo funciona en QEngine 1.7.3 o posterior, dependencia que limita la portabilidad frente a formatos como GGUF o motores como vLLM y llama.cpp.
- La cuantizacion en 8 bits y KF4 puede introducir degradacion de calidad respecto al modelo original; no se publican evaluaciones que cuantifiquen esa perdida.
- No se especifican idiomas soportados, longitud de contexto ni parametros activos verificados; cualquier uso en produccion deberia validar estos puntos con pruebas propias.
- Riesgo de alucinacion inherente a los modelos generativos; no hay informacion sobre mitigaciones en esta cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Los ficheros `qengine-assets/` no se incluyen en este espejo, por lo que no se puede reutilizar el repositorio para convertir otros modelos sin obtenerlos de la pagina de bpx03.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe usarse para estimar regex ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tonimartir/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Cuantizacion original: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Repositorio de QEngine: https://github.com/bpx03/QEngine
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo draft: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante n-gram lowbit: https://huggingface.co/tonimartir/Qwen4-35B-A3B-ngram-lowbit-QEngine
