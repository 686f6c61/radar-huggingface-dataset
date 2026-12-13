# tjarvis91/qovaryx-50m-scratch-base

## Resumen

Qovaryx 50M scratch base es un checkpoint de investigacion publicado por Thomas D. Jarvis (JE Horizon LLC) en Hugging Face. Se trata de un modelo decoder-only de arquitectura transformer con inicializacion aleatoria de pesos: no ha sido entrenado y, por tanto, no es capaz de generar lenguaje util ni de resolver tareas de clasificacion. Su proposito es servir como sustrato de investigacion para experimentos de preentrenamiento desde cero (scratch-training), acompanado de un tokenizer y de un wrapper propio de Transformers.

El modelo se distribuye con la clase `QovaryxForCausalLM`, una anchura de 512, 12 capas de decoder, 8 cabezas de atencion y una anchura de feed-forward de 1408. El vocabulario es de 20.242 tokens y la longitud maxima de secuencia configurada es de 1.024 tokens. El sufijo "50M" del nombre es una etiqueta de familia, no un resultado de benchmark ni una medicion de capacidad.

Es relevante ahora porque documenta de forma explicita el estado "no entrenado" (`n = 0` evaluaciones) y separa este artefacto del producto comercial Qovaryx 3.1.22.0, que es un rebalanceador determinista de carteras ETF sin IA. La version v2 del mismo repositorio ofrece carga con Transformers estandar y safetensors, y no es compatible a nivel de checkpoint con esta v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `QovaryxForCausalLM` (decoder-only transformer) |
| Parametros totales | no disponible (etiqueta de familia "50M"; no se declara recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en `pytorch_model.bin`) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.bin` (PyTorch); sin safetensors en esta version |

Configuracion adicional declarada en `config.json`:

| Campo | Valor |
|---|---|
| Anchura (hidden size) | 512 |
| Capas de decoder | 12 |
| Cabezas de atencion | 8 |
| Anchura de feed-forward | 1.408 |
| Tamano de vocabulario | 20.242 |
| Longitud maxima de secuencia | 1.024 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT clasico, implementado mediante un wrapper propio (`_qovaryx_decoder.py`, `configuration_qovaryx.py`, `modeling_qovaryx.py`) que requiere `trust_remote_code=True` para cargarse. La configuracion publicada describe unicamente la geometria del modelo; la model card advierte que los posibles mecanismos arquitectonicos opcionales requieren codigo, configuracion y entrenamiento compatibles, y que su presencia no implica rendimiento aprendido.

No hay entrenamiento: los pesos son de inicializacion aleatoria y el autor declara explicitamente `n = 0` evaluaciones de tarea, sin intervalo de confianza aplicable. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset, ni fases de RLHF o DPO. El repositorio incluye `train_quickstart.py` como referencia de entrenamiento, pero no se certifica ningun ajuste de memoria GPU ni soporte universal en CPU. La model card subraya que los resultados de especialistas Q-* entrenados por separado no pueden atribuirse a este checkpoint sin entrenar.

## Capacidades

- Generacion de texto: no disponible en el estado actual; los pesos aleatorios no producen lenguaje coherente.
- Razonamiento, codigo y matematicas: no disponible sin entrenamiento previo.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: limitadas al idioma declarado (en); sin evidencia de rendimiento.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Uso previsto: sustrato para experimentos de preentrenamiento, no para inferencia directa.

## Casos de uso

- Investigacion de preentrenamiento desde cero: el checkpoint y el tokenizer permiten inicializar experimentos de entrenamiento con una geometria fija y reproducible, sin partir de un modelo preentrenado de terceros.
- Reproducibilidad de experimentos: al fijar configuracion, vocabulario y wrapper, se puede comparar el efecto de distintas recetas de entrenamiento sobre la misma arquitectura.
- Estudio de dinamicas de inicializacion: util para analizar como evolucionan las metricas de perdida y las activaciones desde pesos aleatorios en un modelo de ~50M de parametros.
- Docencia y formacion: sirve como ejemplo practico de como se estructura un repositorio de investigacion con codigo custom de Transformers y referencia de entrenamiento (`train_quickstart.py`).
- Desarrollo de pipelines de entrenamiento: el `train_quickstart.py` puede adaptarse como plantilla para integrar el modelo en flujos de entrenamiento propios.
- Base para especialistas downstream: punto de partida documentado para quien quiera entrenar clasificadores o modelos de lenguaje especializados, asumiendo que el resultado no constituye una senal de trading ni una ventaja de inversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` del autor declara una lista de resultados vacia (`results: []`) y la model card indica explicitamente `n = 0` evaluaciones de tarea para estos pesos aleatorios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el autor no certifica ningun ajuste de memoria GPU.
- GPU recomendadas: no disponible; no se declara compatibilidad con A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: no confirmado por el autor; el tamano del repositorio (0,1 GB) sugiere que el checkpoint es ligero, pero no se certifica el ajuste en memoria.
- Opciones de despliegue: carga mediante `transformers` con `AutoConfig` y `AutoModelForCausalLM` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Formato |
|---|---|---|---|---|---|
| Qovaryx 50M scratch base (v1) | etiqueta "50M" | 1.024 | Sin entrenar (random-init) | Apache-2.0 | `pytorch_model.bin` |
| Qovaryx 50M scratch base v2 | etiqueta "50M" | no disponible | Sin entrenar (random-init) | Apache-2.0 | safetensors |
| Qovaryx Elastic Intelligence 1B scratch base v3 experimental | etiqueta "1B" | no disponible | Sin entrenar (random-init) | no disponible | no disponible |

No se dispone de modelos comparables de terceros en la informacion proporcionada. La comparativa se limita a las variantes de la propia familia Qovaryx publicadas por el autor.

## Limitaciones y advertencias

- Pesos de inicializacion aleatoria: el modelo no realiza ninguna tarea util sin entrenamiento previo; cualquier uso en inferencia directa producira salidas sin sentido.
- Sin evaluacion: no existe ningun resultado de benchmark ni intervalo de confianza aplicable a estos pesos.
- Sesgos: no evaluados; al no haber datos de entrenamiento, no se puede caracterizar el sesgo.
- Riesgo de alucinacion: no aplica en el estado actual, pero cualquier modelo entrenado a partir de esta base heredara los riesgos habituales de los LLM.
- Limitacion de contexto: 1.024 tokens, adecuado solo para experimentos de investigacion, no para produccion con documentos largos.
- Idioma: unicamente ingles declarado; sin evidencia de capacidades multilingues.
- Licencia: Apache-2.0 permite uso comercial del codigo y los pesos, pero el autor recomienda revisar por separado el codigo suministrado y cualquier dato o dependencia de terceros usados en el entrenamiento.
- Codigo custom: la carga requiere `trust_remote_code=True`; conviene auditar `_qovaryx_decoder.py`, `configuration_qovaryx.py` y `modeling_qovaryx.py` antes de habilitarlo.
- Incompatibilidad de versiones: la v2 no es compatible a nivel de checkpoint con la v1.
- Advertencia financiera: los clasificadores entrenados sobre esta arquitectura no constituyen una senal de trading ni una ventaja de inversion sin cumplir el umbral de preparacion declarado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Version v2: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Version v3 experimental (1B): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Revision archivada: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base/tree/ba5e223b949079dca6a30e99f19b61185c7fac23
- Notas de version de la familia: https://jehorizon.com/research/qovaryx-scratch-bases/
- Papers de investigacion: https://jehorizon.com/research/
- Resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Notas publicas de investigacion: https://github.com/thron-j/qovaryx-ai-research
- Coleccion de Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Registro de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx (rebalanceador ETF): https://jehorizon.com/qovaryx/
- Metodologia del producto: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparacion para trading: https://jehorizon.com/research/trading-readiness-bar/
- Informacion de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
