# TristanWong/lwc-shd

## Resumen
lwc-shd es una coleccion de 18 checkpoints de investigacion en PyTorch publicada por TristanWong (Han Wang y coautores) dentro del proyecto "Learning Without Clocks: Tie Invariance and the State Cost of Event Order" (arXiv:2610.37823). No es un modelo de lenguaje generativo, sino un conjunto de clasificadores de redes neuronales de impulsos (spiking neural networks, SNN) entrenados sobre el dataset Spiking Heidelberg Digits (SHD) para reconocer digitos hablados a partir de flujos de eventos cocleares con marcas de tiempo en microsegundos.

El objetivo es comparar experimentalmente como distintos modelos de eventos representan el orden temporal de los picos: el experimento de una capa cubre cuatro variantes (ADD, TM-Sym, EWS-2 y TM-Dir) con tres semillas cada una, y se anaden seis checkpoints para la comparativa de dos capas con un unico banco. La relevancia reside en que cuantifica el coste de estado de preservar el orden de eventos sin reloj global, un problema central en computacion neuromorfica y en el procesamiento eficiente de datos dispersos en el tiempo.

La interfaz es minima: se introducen timestamps ordenados y canales de 0 a 699, y el clasificador devuelve 20 logits de digito en cada uno de diez instantes de consulta. El repositorio ocupa 0,1 GB y no incluye grabaciones crudas ni etiquetas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de impulsos (spiking neural network) para eventos con marca de tiempo, sin reloj global; variantes de una y dos capas (ADD, TM-Sym, EWS-2, TM-Dir) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa flujos de eventos de 1 segundo en el ejemplo (timestamps en microsegundos, 1.000.000 us) |
| Tipos de cuantizacion | no disponible; pesos en PyTorch float (archivos .pt) |
| Idiomas soportados | en (etiqueta de idioma del repositorio); la tarea es reconocimiento de digitos hablados |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pt), con manifiesto CHECKPOINT_MANIFEST.json y verificacion SHA-256 |

## Arquitectura y entrenamiento
Se trata de redes neuronales de impulsos orientadas a eventos, disenadas para consumir secuencias de picos cocleares con timestamps explicitos en microsegundos y canales de entrada de 0 a 699. El eje del estudio es el mecanismo de manejo del orden temporal: las variantes ADD, TM-Sym, EWS-2 y TM-Dir representan distintas formas de codificar el orden de los eventos, y el trabajo analiza la invarianza ante empates (tie invariance) y el coste de estado asociado a conservar dicho orden. La comparativa de dos capas con un unico banco aisla el efecto de la profundidad frente al del mecanismo de orden.

Los checkpoints de una capa se entrenaron durante 44 epocas con tres semillas por variante. No se dispone de informacion sobre el numero total de tokens o eventos de entrenamiento, la composicion del dataset mas alla del propio SHD, ni sobre el uso de tecnicas de alineamiento como RLHF o DPO, que no aplican a un clasificador de este tipo. El resultado de 95,32% citado en el paper procede de un sistema multifold separado que no esta incluido en este repositorio.

## Capacidades
- Clasificacion de habla en dominio SHD: 20 clases de digito (0-9 en ingles y aleman) a partir de eventos cocleares.
- Salida en multiples instantes de consulta: 20 logits por cada uno de los 10 tiempos de consulta simultaneos (forma de salida (batch, 10, 20)).
- Procesamiento de flujos de eventos dispersos con marcas de tiempo en microsegundos, sin necesidad de enventanado con reloj global.
- Ejecucion en CPU con `torch.inference_mode()` para comprobaciones de interfaz.
- No soporta generacion de texto, tool calling, agentes, vision ni audio en sentido generativo.
- Capacidad multilingue limitada al ambito del dataset (ingles y aleman en el corpus SHD).

## Casos de uso
- Investigacion en computacion neuromorfica: reproducir y comparar las variantes ADD, TM-Sym, EWS-2 y TM-Dir sobre SHD para medir el coste de estado de preservar el orden de eventos en distintos mecanismos de codificacion.
- Evaluacion de metodos de procesamiento de eventos sin reloj: usar los 18 checkpoints como linea base para nuevos esquemas de representacion temporal en flujos de sensores.
- Ablaciones de profundidad y ancho: los seis checkpoints de dos capas con un unico banco permiten analizar el efecto de la profundidad frente a un mecanismo de orden dado.
- Prototipado de interfaces de inferencia por eventos: el ejemplo del README valida el contrato de entrada (timestamps ordenados y canales 0-699) y la forma de salida antes de integrar el modelo en un pipeline mayor.
- Ensembles de clasificadores: combinar las tres semillas de cada variante, que en la evaluacion publicada elevan la exactitud media de 82,98% a 85,64% en TM-Dir y de 68,90% a 71,82% en ADD.
- Docencia y formacion tecnica: ilustrar clasificacion con SNN sobre un benchmark estandar de habla en spikes con un codigo de carga verificada por SHA-256.

## Benchmarks y rendimiento
Evaluacion sobre las 2.264 grabaciones oficiales de test del dataset SHD, comparativa de una capa a 44 epocas con tres semillas:

| Variante | Exactitud media (3 semillas) | Exactitud del ensemble |
|---|---|---|
| TM-Dir | 82,98% | 85,64% |
| ADD | 68,90% | 71,82% |
| TM-Sym | no disponible | no disponible |
| EWS-2 | no disponible | no disponible |

El 95,32% reportado en el paper corresponde a un sistema multifold separado que no forma parte de este repositorio. No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que no aplican a esta tarea.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamano del repositorio es de 0,1 GB para 18 checkpoints, lo que sugiere modelos pequenos, pero no se detalla el numero de parametros.
- GPU recomendadas: no disponibles; el ejemplo oficial se ejecuta en CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no hay mediciones publicadas.
- Opciones de despliegue: PyTorch con el paquete `lwc` del repositorio, cargando pesos via `huggingface_hub` y el loader propio con verificacion SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en SHD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| lwc-shd (TM-Dir) | SNN por eventos | no disponible | flujo de 1 s en el ejemplo | 82,98% medio, 85,64% ensemble | no disponible | Hugging Face, 0 descargas |
| lwc-shd (ADD) | SNN por eventos | no disponible | flujo de 1 s en el ejemplo | 68,90% medio, 71,82% ensemble | no disponible | Hugging Face, 0 descargas |
| Sistema multifold del paper | SNN por eventos | no disponible | no disponible | 95,32% | no disponible | No incluido en el repositorio |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Dominio muy restringido: clasificador de 20 clases de digitos sobre SHD; no es un modelo general y no genera texto ni responde instrucciones.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero los logits pueden ser confiables fuera de dominio sin calibracion conocida.
- Licencia no especificada: no se indica licencia en el repositorio, por lo que el uso comercial no puede asumirse.
- Los resultados reproducibles requieren los datos originales de SHD y el protocolo de evaluacion completos; el repositorio no incluye grabaciones crudas ni etiquetas individuales.
- El 95,32% del paper no se obtiene con estos checkpoints, sino con un sistema multifold externo.
- El ejemplo del README valida unicamente la interfaz; las convenciones de llamada varian entre variantes y estan documentadas en `scripts/smoke_pretrained.py`.
- Repositorio sin descargas ni likes y creado el 2026-12-31: no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- La dependencia de un commit concreto del repositorio de GitHub (`a0318aa8b34968ddfc11df928142173b005dfcdd`) puede dificultar la reproducibilidad si dicho commit no se conserva.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TristanWong/lwc-shd
- Paper: https://arxiv.org/abs/2610.37823
- Repositorio GitHub: https://github.com/TristanWH/learning-without-clocks
- Definiciones del modelo: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/lwc/pretrained/loader.py
- Preparacion de datos: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/benchmarks/DATA_PREPARATION.md
- Ejemplos de entrada para todas las variantes: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/scripts/smoke_pretrained.py
- Manifiesto de checkpoints: https://github.com/TristanWH/learning-without-clocks/blob/a0318aa8b34968ddfc11df928142173b005dfcdd/checkpoints/CHECKPOINT_MANIFEST.json
- Indice de checkpoints: ./INDEX.csv (referenciado en la model card)
