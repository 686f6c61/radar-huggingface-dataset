# roboco-io/pv-partial-shading-mppt

## Resumen

`roboco-io/pv-partial-shading-mppt` es un modelo predictivo ligero publicado por roboco-io que resuelve un problema de control en sistemas fotovoltaicos: recomendar una tension de operacion dentro de un espaciado de sonda respecto al pico de potencia mas alto medido en una cadena PV sometida a sombreado parcial. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un predictor basado en vecinos mas cercanos (k-NN, k=5) sobre caracteristicas normalizadas de sondas de tension y corriente, entrenado desde cero sin pesos preentrenados.

El modelo se distribuye como un fichero `model.json` con los datos de referencia y se ejecuta con NumPy desde el directorio del modelo mediante la funcion `predict`. Su relevancia es acotada pero concreta: ofrece una linea base reproducible para tareas de MPPT (maximum power point tracking) bajo sombreado parcial en cadenas PV sinteticas de tres secciones, con metricas publicadas frente a un baseline de corriente lineal local.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara pipeline ni idiomas. La informacion disponible proviene integramente de la model card y de los enlaces que esta referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | k-NN (k=5) sobre caracteristicas normalizadas de sondas; sin red neuronal |
| Parametros totales | no disponible (modelo basado en instancias, no en pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada: 8 pares tension-corriente) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.json` (datos de referencia serializados en JSON) |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura transformer ni MoE ni SSM. Es un predictor basado en instancias: almacena caracteristicas normalizadas de las sondas de entrada junto con los desplazamientos (offsets) hacia el optimo local, y en inferencia toma la mediana de los offsets de los cinco vecinos mas cercanos en distancia euclidea. La entrada esperada son ocho pares positivos (volt, ampere) a tensiones equiespaciadas que comienzan en un espaciado, y la salida es una tension recomendada dentro de un espaciado de sonda respecto al pico de potencia medido.

El entrenamiento se realizo desde cero, sin pesos preentrenados, sobre 384 casos sinteticos de barrido PV con sombreado parcial, agrupados en 48 familias de tres secciones, bajo licencia Apache-2.0. La evaluacion se llevo a cabo el 2026-12-16 sobre el conjunto `synthetic-pv-three-section-heldout-v1` (96 casos de 24 familias no vistas), con la referencia definida como el maximo en un barrido de 4097 puntos y cada familia ponderada por igual.

## Capacidades

- Prediccion de tension de operacion recomendada en cadenas PV con sombreado parcial a partir de 8 sondas de tension y corriente.
- Regresion basada en k-NN (k=5, mediana de offsets) sobre caracteristicas normalizadas.
- Ejecucion local con NumPy, sin dependencias de frameworks de deep learning.
- Inferencia determinista y reproducible a partir de `model.json`.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni razonamiento multi-paso.
- No dispone de tool calling, function calling ni soporte de agentes.
- No es multilingue: no procesa lenguaje natural.

## Casos de uso

- Linea base para investigacion en MPPT bajo sombreado parcial: el modelo sirve como referencia reproducible para comparar algoritmos de seguimiento del punto de maxima potencia en cadenas PV sinteticas de tres secciones, gracias a su metrica publicada de perdida media de potencia (2,548736 %).
- Validacion de pipelines de simulacion fotovoltaica: al ejecutarse con NumPy y un `model.json`, se integra en scripts de simulacion para comprobar que la logica de recomendacion de tension produce resultados coherentes con el barrido de referencia de 4097 puntos.
- Prototipado rapido de controladores de tension: un desarrollador puede usar `predict(probes, config)` como componente de un lazo de control simulado antes de sustituirlo por un controlador mas complejo.
- Docencia y experimentacion con metodos basados en instancias: el modelo ilustra un caso real de k-NN con normalizacion y agregacion por mediana aplicado a un problema de ingenieria electrica.
- Benchmarking de algoritmos de optimizacion local: la comparacion frente al baseline `local-linear-current-201` (4,157395 % de perdida) permite medir mejoras relativas de nuevos metodos sobre el mismo conjunto held-out.
- Pruebas de regresion en fabricas de modelos sinteticos: el repositorio forma parte de `silicon-model-factory` y puede usarse como caso de prueba para verificar que el pipeline de generacion, entrenamiento y evaluacion de modelos sinteticos funciona de extremo a extremo.

## Benchmarks y rendimiento

Evaluacion sobre `synthetic-pv-three-section-heldout-v1` (96 casos, 24 familias held-out), medida el 2026-12-16. Metrica: perdida media porcentual de potencia (menor es mejor), con cada familia ponderada por igual y referencia definida como el maximo en un barrido de 4097 puntos.

| Modelo | Perdida media de potencia (%) |
|---|---|
| roboco-io/pv-partial-shading-mppt | 2,548736 |
| local-linear-current-201 (baseline) | 4,157395 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU con NumPy y un fichero `model.json` de tamano no especificado.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo consumer: si, en CPU, siempre que haya Python y NumPy disponibles.
- Opciones de despliegue: ejecucion directa con Python y NumPy desde el directorio del modelo, invocando `predict(probes, config)`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (perdida media %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| roboco-io/pv-partial-shading-mppt | k-NN (k=5) sobre sondas PV | no aplica (basado en instancias) | no aplica | 2,548736 | Apache-2.0 | Hugging Face |
| local-linear-current-201 | Baseline de corriente lineal local | no disponible | no aplica | 4,157395 | no disponible | Referenciado en la model card |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Un pico distante puede quedar fuera del alcance dentro del paso permitido por el espaciado de sonda.
- La simulacion asume celdas ideales y tension de bypass fija.
- No se han probado ruido de sensores, cambios de temperatura, cadenas en paralelo ni dinamicas del convertidor.
- El modelo es solo para simulacion; no debe usarse en control real de inversores o convertidores sin validacion adicional.
- Al ser un metodo basado en instancias entrenado con 384 casos sinteticos de 48 familias, la generalizacion a configuraciones PV reales o a topologias distintas de tres secciones no esta garantizada.
- La licencia Apache-2.0 permite uso comercial, pero el autor restringe explicitamente el ambito a simulacion.
- No hay datos sobre sesgos, alucinacion o limitaciones de idioma porque el modelo no procesa lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/roboco-io/pv-partial-shading-mppt
- Repositorio de datos de entrenamiento: https://github.com/roboco-io/silicon-model-factory/blob/main/tasks/pv-partial-shading-mppt/count_samples.py
