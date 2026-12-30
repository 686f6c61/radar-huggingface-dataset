# tjarvis91/qovaryx-350m-scratch-base

## Resumen

Qovaryx 350M scratch base es un checkpoint de investigacion de tipo decoder-only con pesos inicializados de forma aleatoria, publicado por el usuario tjarvis91 en el marco del proyecto JE Horizon. No es un modelo entrenado: se trata de un sustrato de inicializacion aleatoria (n = 0 evaluaciones de tarea) pensado para experimentos de preentrenamiento desde cero, acompanado de un tokenizador BPE y de un wrapper personalizado de Transformers (`QovaryxForCausalLM`).

El modelo define una configuracion concreta: anchura de 1024, 24 capas de decoder, 16 cabezas de atencion, anchura de feed-forward de 2816 y vocabulario de 20.242 tokens, con una longitud maxima de secuencia configurada de 2.048 tokens. La cifra de 350M del nombre es una etiqueta de familia, no un resultado de benchmark ni una medicion de rendimiento.

Su relevancia es metodologica: sirve como punto de partida reproducible para estudiar dinamicas de entrenamiento, inicializacion y escalado en arquitecturas decoder-only de ~350M de parametros. El autor recomienda la version v2 en formato safetensors con `LlamaForCausalLM` estandar para nuevas ejecuciones, y advierte de que este artefacto no ejecuta ninguna tarea util hasta que se entrene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, clase personalizada `QovaryxForCausalLM` |
| Parametros totales | ~350M (etiqueta de familia; anchura 1024, 24 capas, FFN 2816, vocab 20.242) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud maxima configurada) |
| Tipos de cuantizacion | No disponible (el repo publica `pytorch_model.bin` sin variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se publican safetensors ni GGUF en esta revision |
| Cabezas de atencion | 16 |
| Vocabulario | 20.242 tokens (tokenizador BPE incluido) |
| Estado de los pesos | Inicializacion aleatoria, sin entrenar |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atencion causal definido en codigo propio (`_qovaryx_decoder.py`, `configuration_qovaryx.py`, `modeling_qovaryx.py`), con anchura 1024, 24 capas, 16 cabezas de atencion y FFN de 2816, lo que sitúa el modelo en la escala de ~350M de parametros. La model card indica que los mecanismos arquitectonicos opcionales requieren codigo, configuracion y entrenamiento compatibles, y que su mera presencia no acredita rendimiento aprendido.

No hay datos de entrenamiento: los pesos se inicializan aleatoriamente (random-init, scratch-base) y no han recibido ninguna fase de preentrenamiento supervisado, RLHF ni DPO. El repositorio incluye `train_quickstart.py` como referencia de entrenamiento, pero el autor declara explicitamente que no reclama ningun resultado de tarea para estos pesos y que los resultados de especialistas Q-* entrenados por separado no deben atribuirse a este checkpoint. La carga exige `trust_remote_code=True` para ejecutar el codigo Python incluido.

## Capacidades

- Generacion de texto: nominal, por la cabecera causal y el tokenizador BPE, pero sin aprendizaje; la salida de pesos aleatorios no es texto coherente.
- Tokenizacion BPE con 20.242 entradas, utilizable como base para pipelines de preentrenamiento en ingles.
- Infraestructura de entrenamiento: configuracion, wrapper y script `train_quickstart.py` para iniciar iteraciones desde cero.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no; solo ingles.
- Capacidades especiales (modo de razonamiento, vision, audio, decoding especulativo): no disponible.

## Casos de uso

- Investigacion de inicializacion de pesos: comparar esquemas de inicializacion (Xavier, Kaiming, escalado de residuales) sobre una arquitectura fija de 24 capas y anchura 1024 antes de lanzar un preentrenamiento a escala.
- Estudio de estabilidad del entrenamiento: usar la configuracion fija para medir gradientes, normas de peso y perdida inicial en las primeras miles de iteraciones, con el script `train_quickstart.py` como punto de partida.
- Ablaciones de curriculum de longitud de secuencia: la ventana de 2.048 tokens permite disenar experimentos sobre el efecto de secuencias cortas frente a largas durante el preentrenamiento.
- Linea base de tokenizador: emplear el BPE de 20.242 tokens para medir fertilidad de tokenizacion en corpus tecnicos ingleses y comparar con tokenizadores de referencia.
- Benchmark de infraestructura de entrenamiento: medir throughput, uso de memoria y tiempo por paso en un modelo de ~350M con dimensiones conocidas (1024/24/16/2816) para dimensionar clústeres.
- Reproducibilidad de liberaciones: servir como referencia historica versionada (revision `f2264c9c1fa5`) para documentar cambios de arquitectura entre las versiones v1, v2 y v3 del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` del repositorio declara una lista de resultados vacia y el autor indica explicitamente que no se reclama ningun resultado de rendimiento en tarea para estos pesos aleatorios.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,4 GB en FP32 (0,7 GB de pesos del repo en tamanio de fichero) y ~0,7 GB en FP16/BF16, mas la cache KV para 2.048 tokens y 24 capas. Los calculos exactos dependen de la implementacion del wrapper.
- GPU recomendadas: cualquier GPU con >= 2 GB de VRAM para FP16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son de sobra para la inferencia, y el cuello de botella real es el entrenamiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna; el autor no certifica ningun ajuste especifico de memoria GPU ni soporte universal en CPU.
- Opciones de despliegue: carga mediante `AutoConfig` y `AutoModelForCausalLM` con `trust_remote_code=True`. La model card marca `inference: false` y no hay artefactos GGUF para llama.cpp ni Ollama. vLLM y TGI no estan soportados de forma directa al no existir integracion documentada para `QovaryxForCausalLM`.
- Latencia y throughput: no disponibles; el autor aclara que la configuracion no describe throughput medido ni compatibilidad de hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| qovaryx-350m-scratch-base (v1) | ~350M | 2.048 | Ingles | Apache-2.0 | Sin entrenar (random-init) |
| qovaryx-350m-scratch-base-v2 | ~350M | No disponible | Ingles | Apache-2.0 | Wrapper `LlamaForCausalLM`, safetensors; recomendado para nuevas ejecuciones |
| qovaryx-50m-scratch-base | ~50M | No disponible | Ingles | Apache-2.0 | Scratch-base de menor escala |
| qovaryx-1b-scratch-base | ~1B | No disponible | Ingles | Apache-2.0 | Scratch-base de mayor escala |

Comparacion con modelos entrenados de ~350M (Pythia-410M, GPT-2 Medium, Amber): no disponible en la informacion proporcionada, ya que este checkpoint no tiene pesos entrenados y compararlo por calidad de salida no seria una comparacion valida.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no puede generar texto coherente ni resolver tareas hasta ser entrenado. Cualquier evaluacion de calidad sobre este checkpoint carece de sentido.
- `n = 0` evaluaciones de tarea: no existe intervalo de confianza aplicable a pesos no entrenados.
- Solo ingles; la ventana de contexto maxima configurada es de 2.048 tokens, insuficiente para casos de uso con contexto largo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del repositorio; debe revisarse antes de habilitarlo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor advierte de revisar por separado el codigo suministrado y las dependencias o datos de terceros.
- El autor advierte de que "clasificacion no equivale a senal de trading" y que cualquier clasificador entrenado sobre esta arquitectura no constituye una senal de inversion sin cumplir su umbral de readiness previamente declarado.
- No hay certificacion de ajuste a memoria GPU, soporte CPU universal ni calidad de backends opcionales; las afirmaciones historicas sobre cognicion de frontera o ajuste generico de hardware fueron retiradas por el autor.
- Los repositorios scratch-base no demuestran que un especialista Q-* concreto se haya entrenado a partir de estos pesos exactos.
- No se publican safetensors ni GGUF en esta revision; para nuevas ejecuciones el autor recomienda v2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Revision archivada citada: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base/tree/f2264c9c1fa5d158707887df3a6b8a3749b80f41
- Version recomendada v2: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- Variante 50M v1: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Variante 50M v2: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Variante 1B v1: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Variante 1B v2: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- Variante 1B v3 Elastic (experimental): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Variante 3B v1: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Variante 3B v2: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Variante 3B v3 Elastic (experimental): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Coleccion de investigacion en Hugging Face: https://huggingface.co/collections/Qovaryx/je-horizon-research-6b1c996092de2f0b69077b48
- Articulos de investigacion de JE Horizon: https://jehorizon.com/research/
- Repositorio de resumenes y citas en GitHub: https://github.com/jarvist0254/research
- Umbral de readiness de trading: https://jehorizon.com/research/trading-readiness-bar/
- Producto Qovaryx en Microsoft Store (no relacionado con este checkpoint): https://jehorizon.com/qovaryx/ y metodologia en https://jehorizon.com/qovaryx/methodology/
- Ficheros incluidos en el repo (config y wrappers): `config.json`, `_qovaryx_decoder.py`, `configuration_qovaryx.py`, `modeling_qovaryx.py`, `train_quickstart.py`
