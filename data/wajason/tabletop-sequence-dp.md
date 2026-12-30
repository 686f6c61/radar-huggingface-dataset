# wajason/tabletop-sequence-dp

## Resumen

`wajason/tabletop-sequence-dp` es un checkpoint de Diffusion Policy condicionado por lenguaje y basado unicamente en camara, entrenado para la tarea de manipular dos bloques en un orden especifico sobre una mesa (`HCIS-ToyColorSequence-SingleArm-v0`) en NVIDIA Isaac Sim. Lo publica el usuario wajason (Hsiao, Yu-Jou y colaboradores) como parte del proyecto Tabletop Policy Lab, con codigo de entrenamiento y evaluacion reproducible en un repositorio de GitHub.

El modelo resuelve un problema concreto de robotica visuomotora: dado un brazo Franka y una instruccion en lenguaje natural que indica dos de tres bloques (puente verde, cilindro azul, triangulo rojo) por forma o color y su orden de colocacion, el policy genera una trayectoria de acciones. Su innovacion principal es el troceado de clausulas en `", then"` antes de calcular los embeddings con `all-MiniLM-L6-v2`, lo que eleva la distancia minima entre embeddings de ordenes distintas de 0,076 a 0,591 y reduce los errores de orden a 0 de 512 en evaluaciones independientes.

Es relevante ahora porque ofrece un baseline reproducible con evaluacion estadistica rigurosa (intervalos de confianza de Wilson, test de McNemar) y una comparacion directa contra ACT y SmolVLA bajo el mismo protocolo, algo poco frecuente en checkpoints de robotica de codigo abierto. El modelo card declara 87,3 M de parametros, mientras que los metadatos del Hub cifran 98.361.016 parametros totales; el repositorio ocupa 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM/DDIM) con doble ResNet-18 y Spatial Softmax, condicionada por lenguaje |
| Parametros totales | 98.361.016 (metadatos del Hub); 87,3 M segun la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (encoder de texto `all-MiniLM-L6-v2` con embeddings por clausula; longitud maxima no especificada) |
| Tipos de cuantizacion | No disponible (checkpoint en punto flotante; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | No disponibles (instrucciones en ingles segun los ejemplos; no se documenta soporte multilingue) |
| Licencia | MIT |
| Formato de pesos | Safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy que predice acciones a partir de observaciones de camara y de una representacion de la instruccion en lenguaje. El backbone visual esta formado por dos ResNet-18 (una por cada camara, segun el esquema "dual ResNet-18") seguidas de Spatial Softmax para extraer caracteristicas espaciales de la escena de mesa. La condicion de lenguaje se obtiene troceando la instruccion en clausulas separadas por `", then"`, calculando un embedding `all-MiniLM-L6-v2` por clausula y normalizando cada uno a vector unitario. La inferencia utiliza 10 pasos de DDIM, lo que reduce el coste frente a una difusion completa.

El entrenamiento se realizo durante 60.000 pasos con EMA sobre el dataset `wajason/tabletop-sequence-img`, compuesto por 376 episodios de tarea en Isaac Sim. No se documenta el numero de tokens, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO (no aplica a un policy de robotica).

## Capacidades

- Generacion de trayectorias de accion para un brazo Franka en un entorno de mesa simulado (Isaac Sim, tarea `HCIS-ToyColorSequence-SingleArm-v0`).
- Condicionamiento por lenguaje natural: identifica dos bloques de tres posibles por forma (`bridge`, `cylinder`, `triangle`) o por color (`green`, `blue`, `red`).
- Respeto estricto del orden de colocacion indicado, gracias al troceado de clausulas.
- Percepcion visuomotora basada solo en camara (sin estado privilegiado del simulador).
- Generalizacion parcial fuera del rango de cobertura de entrenamiento: 82,8 % de exito con posiciones iniciales desplazadas +-7 cm.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generation de texto general.

## Casos de uso

- Reproduccion de experimentos de robotica: el repositorio `tabletop-policy-lab` permite clonar, descargar el checkpoint y ejecutar `uv run reproduce.py eval` para obtener los mismos resultados estadisticos (93,2 % agrupado en 512 episodios).
- Baseline de comparacion para politicalas visuomotoras: sirve como referencia para medir ACT, SmolVLA u otros metodos de imitation learning en la misma tarea y protocolo de evaluacion, con intervalos de confianza de Wilson y test de McNemar.
- Investigacion en condicionamiento por lenguaje en robotica: el caso de estudio del troceado en `", then"` (distancia inter-orden de 0,076 a 0,591) es un ejemplo concreto de como afecta la tokenizacion semantica de instrucciones a la precision del control.
- Evaluacion de tecnicas de difusion en control: al usar 10 pasos de DDIM y un modelo de 87,3 M de parametros, resulta util para estudiar la relacion entre numero de pasos, latencia de inferencia y tasa de exito.
- Pruebas de sim-a-real o de curriculum en entornos Isaac: el checkpoint sirve como punto de partida para fine-tuning con nuevos conjuntos de bloques, posiciones iniciales o instrucciones mas complejas.
- Analisis de robustez ante sesgos de posicion inicial: los resultados de 82,8 % con desplazamientos de +-7 cm documentan el umbral de cobertura y ayudan a disenar conjuntos de test adversariales.

## Benchmarks y rendimiento

| Evaluacion | Protocolo | Exitos | Tasa | IC 95 % (Wilson) | Errores de orden |
|---|---|---:|---:|---|---:|
| Ejecucion publica original | Semilla 42, 256 episodios, ejecucion unica | 239/256 | 93,4 % | [89,6 %, 95,8 %] | 0/256 |
| Repeticion independiente en RTX 4090 | Docker, mismas 256 condiciones iniciales | 238/256 | 93,0 % | [89,2 %, 95,5 %] | 0/256 |
| Agregado entre GPUs | McNemar exacto, p = 1,00 | 477/512 | 93,2 % | [90,6 %, 95,0 %] | 0/512 |
| Prueba de estres fuera de cobertura | Posiciones iniciales +-7 cm, semilla 7, 64 episodios | 53/64 | 82,8 % | [71,8 %, 90,1 %] | 0/64 |
| Comparacion de 3 modelos (semilla 7) | 64 condiciones iniciales comunes (ACT 43/64, SmolVLA 37/64) | 64/64 | 100,0 % | [94,3 %, 100,0 %] | 0/64 |

No se publican resultados de benchmarks generales de lenguaje o razonamiento (MMLU, HumanEval, GSM8K), lo que es coherente con la naturaleza del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 87,3-98,4 M de parametros y dos ResNet-18, el peso en fp32 rondaria los 350-400 MB, por lo que un presupuesto de 2-4 GB de VRAM es plausibe teniendo en cuenta activaciones y batching; el autor no publica mediciones.
- GPU recomendadas: la repeticion independiente de evaluacion se ejecuto en una RTX 4090, de modo que una GPU de consumo de gama alta es suficiente para inferencia y evaluacion.
- Cabe en GPU de consumo: si, como minimo en RTX 4090 segun la evaluacion publicada; no se documentan pruebas en GPUs mas pequenas.
- Opciones de despliegue: el flujo oficial es la libreria `lerobot` con `checkpoints/sequence` y el script `reproduce.py` del repositorio Tabletop Policy Lab, sobre Isaac Sim. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Solo se conoce el coste de difusion inferencial, 10 pasos de DDIM, sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tasa en la comparacion (64 episodios, semilla 7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wajason/tabletop-sequence-dp` | 98,4 M (Hub) / 87,3 M (card) | Dual camara + instruccion de lenguaje; 10 pasos DDIM | 64/64 (100,0 %) | MIT | Hugging Face (`lerobot`) y GitHub |
| ACT | No disponible en la informacion proporcionada | No disponible | 43/64 (67,2 %) | No disponible | No disponible |
| SmolVLA | No disponible en la informacion proporcionada | No disponible | 37/64 (57,8 %) | No disponible | No disponible |

Los datos de ACT y SmolVLA provienen de la model card del propio autor y solo cubren la comparacion de 64 episodios comunes; no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulacion (NVIDIA Isaac Sim) para la tarea `HCIS-ToyColorSequence-SingleArm-v0`; no hay evidencia de transferencia a un brazo Franka real.
- Vocabulario y dominio muy acotados: tres bloques (puente verde, cilindro azul, triangulo rojo), instrucciones en ingles y una unica tarea. No generaliza a objetos, tareas o idiomas fuera de ese conjunto.
- Cobertura limitada de posiciones iniciales: el rendimiento cae del 93,2 % al 82,8 % con desplazamientos de +-7 cm, y la tarjeta no documenta el comportamiento fuera de ese margen.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe el riesgo analogo de acciones incoherentes con la instruccion ante entradas fuera de distribucion; los 0/512 errores de orden se limitan al dominio evaluado.
- Discrepancia documental: la model card declara 87,3 M de parametros y los metadatos del Hub 98.361.016; conviene verificar el conteo real antes de usar el dato en publicaciones.
- El modelo requiere `lerobot`, Isaac Sim y el entorno de evaluacion del repositorio; no es desplegable en un pipeline de texto generico ni mediante servidores de inferencia LLM habituales.
- Licencia MIT: permite uso comercial siempre que se conserve el aviso de copyright y la licencia; no se documentan restricciones adicionales ni patentes asociadas.
- No se documentan sesgos demograficos ni de otro tipo; en robotica los sesgos relevantes son de distribucion de objetos y posiciones, ya senalados en la cobertura de entrenamiento.
- Uso no verificado en produccion fisica: sin evaluacion en hardware real, no debe desplegarse en entornos robotizados de produccion sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wajason/tabletop-sequence-dp
- Repositorio de codigo (Tabletop Policy Lab): https://github.com/wajason/tabletop-policy-lab
- Dataset de entrenamiento (376 episodios): https://huggingface.co/datasets/wajason/tabletop-sequence-img
- Policy complementario de cubiertos: https://huggingface.co/wajason/tabletop-cutlery-dp
- Dataset complementario de cubiertos: https://huggingface.co/datasets/wajason/tabletop-cutlery-img
- Listado de modelos del autor: https://huggingface.co/wajason/models
