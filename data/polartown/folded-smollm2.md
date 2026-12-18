# polartown/folded-smollm2

## Resumen

`polartown/folded-smollm2` es un conjunto de factores BF16 publicados por el usuario polartown sobre el modelo base `HuggingFaceTB/SmolLM2-135M` de Hugging Face. No se trata de un modelo completo con pesos desplegables de forma autonoma, sino de factores de proyeccion de salida de atencion para las capas 10 a 21 (indexadas desde cero), que deben cargarse con un cargador de proyecciones especifico y el modelo base identificado por su SHA-256 en un manifiesto.

El trabajo describe una inicializacion mediante SVD ponderada por activaciones, seguida de cinco actualizaciones seleccionadas con una tasa de 0.00003. Las mediciones reportadas por el autor sobre nueve prefijos de documento indican una KL frente al profesor de 0.02300 y una concordancia del token superior del 90.53 %, aunque el propio autor aclara que estas cifras caracterizan un panel de desarrollo pequeno.

Su relevancia es limitada pero concreta: se trata de un experimento de compresion o adaptacion de bajo rango sobre un modelo pequeno (135 millones de parametros), util para quien investigue tecnicas de factorizacion de proyecciones de atencion y quiera reproducir o comparar resultados en un entorno de recursos muy reducidos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M); el artefacto publicado son factores BF16 de proyecciones de salida de atencion |
| Parametros totales | 135 millones en el modelo base; los factores publicados no declaran su numero de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los factores se publican en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Factores BF16 (no se especifica safetensors ni GGUF); requiere cargador de proyecciones propio |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M, un transformer decoder-only de 135 millones de parametros. Sobre el, este repositorio publica factores BF16 para las proyecciones de salida de atencion de las capas 10 a 21, indexadas desde cero. La carga requiere un cargador de proyecciones acompanante y verificar el SHA-256 del modelo base contra el manifiesto, lo que implica que no es un checkpoint autocontenido.

El procedimiento de entrenamiento descrito consiste en una inicializacion mediante SVD ponderada por activaciones, seguida de cinco actualizaciones seleccionadas con una tasa de 0.00003. El autor reporta, sobre nueve prefijos de documento, una divergencia KL frente al modelo profesor de 0.02300 y una concordancia del token superior del 90.53 %. No se detallan el dataset de calibracion, el numero de tokens empleados ni si hubo etapas de RLHF o DPO; el autor indica explicitamente que las mediciones provienen de un panel de desarrollo pequeno.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base SmolLM2-135M.
- Razonamiento basico y generacion de codigo de complejidad baja, limitados por el tamano de 135 millones de parametros.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling o function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.
- El artefacto en si no anade capacidades nuevas; sustituye proyecciones de atencion en las capas 10 a 21 del modelo base.

## Casos de uso

- Investigacion en factorizacion de proyecciones de atencion: el repositorio permite reproducir el procedimiento de SVD ponderada por activaciones y las cinco actualizaciones con tasa 0.00003 sobre las capas 10 a 21, comparando la KL de 0.02300 y la concordancia del 90.53 % frente al modelo original.
- Validacion de cargadores de proyecciones: sirve como caso de prueba para implementar o verificar un cargador que sustituya proyecciones de salida de atencion por factores BF16 y compruebe el SHA-256 del modelo base contra un manifiesto.
- Experimentos de destilacion de bajo coste: el esquema de KL frente a un profesor y concordancia del token superior puede reutilizarse como plantilla para medir la fidelidad de variantes comprimidas de modelos pequenos.
- Prototipado en entornos sin GPU: al partir de un modelo de 135 millones de parametros, las pruebas de generacion de texto y de evaluacion de fidelidad pueden ejecutarse en CPU o en GPU de gama baja.
- Docencia y formacion: el caso ilustra de forma acotada como se mide la degradacion introducida por una factorizacion de bajo rango usando metricas de distribucion (KL) y de prediccion (concordancia del token superior).
- Evaluacion comparativa de tecnicas de compresion: los factores publicados pueden servir como linea base frente a otras estrategias de reduccion de rango o cuantizacion aplicadas a las mismas capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta metricas internas de fidelidad frente al modelo profesor:

| Metrica | Valor | Condiciones |
|---|---|---|
| Divergencia KL frente al profesor | 0.02300 | Nueve prefijos de documento |
| Concordancia del token superior | 90.53 % | Nueve prefijos de documento |
| Tasa de actualizacion | 0.00003 | Cinco actualizaciones seleccionadas |
| Capas modificadas | 10 a 21 (indexadas desde cero) | Proyecciones de salida de atencion |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, un modelo de 135 millones de parametros en BF16 ocupa aproximadamente 0.27 GB solo en pesos, mas la cache KV y el overhead del runtime.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU consumer reciente es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: no se documentan opciones estandar (vLLM, llama.cpp, Ollama, TGI) porque el artefacto no es un checkpoint completo y requiere el cargador de proyecciones acompanante junto con SmolLM2-135M.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| polartown/folded-smollm2 | 135 M (base) + factores BF16 | No disponible | KL 0.02300 y 90.53 % de concordancia en panel de 9 prefijos | No disponible | Repo HF, 0 descargas |
| HuggingFaceTB/SmolLM2-135M | 135 M | No disponible en la informacion | Modelo base de referencia del autor | No disponible en la informacion | Repo HF publico |
| SmolLM2-360M | 360 M | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Repo HF publico |

La comparativa se limita al modelo base y a la variante de mayor tamano de la misma familia; no se dispone de datos de benchmarks para establecer diferencias de rendimiento con alternativas.

## Limitaciones y advertencias

- El repositorio no contiene un modelo autonomo: son factores BF16 que exigen un cargador de proyecciones especifico y el modelo base verificado por SHA-256 en el manifiesto.
- Las metricas reportadas (KL 0.02300 y 90.53 % de concordancia) proceden de un panel de desarrollo de solo nueve prefijos de documento, por lo que no son extrapolables a cargas reales.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; conviene consultar la licencia del modelo base SmolLM2-135M antes de cualquier despliegue.
- No se documentan idiomas soportados ni longitud de contexto; cualquier afirmacion al respecto seria una suposicion.
- Al tratarse de un modelo de 135 millones de parametros, el riesgo de alucinacion y de errores en razonamiento, matematicas y codigo es alto en comparacion con modelos de mayor escala.
- No hay evidencia de evaluaciones de sesgo, seguridad o robustez en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/polartown/folded-smollm2
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
