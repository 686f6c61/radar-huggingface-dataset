# RockTheBoat/dinkelwaffeln-1-64-superbpe-tokenmatch-decay

## Resumen

Dinkelwaffeln-1-64-superbpe-tokenmatch-decay es un modelo de lenguaje base de pequeno tamano (63,6 millones de parametros totales) publicado por el usuario RockTheBoat en Hugging Face. Se trata de un modelo de investigacion disenado explicitamente como banco de pruebas para comparar el comportamiento de distintas tokenizaciones sobre texto en polaco, ingles, codigo y matematicas, no como un asistente de proposito general.

La arquitectura es un transformer causal de tipo Llama, con un vocabulario de 65.536 tokens (tokenizador SuperBPE) y una longitud de contexto de entrenamiento de 2.048 tokens. De los 63,6 millones de parametros, 30 millones corresponden a pesos no asociados a embeddings, lo que da una idea del peso que tiene la matriz de embeddings en el total.

El modelo es relevante en el nicho de investigacion sobre tokenizacion multilingue: el autor lo entrena con un esquema de decaimiento de learning rate controlado para que cada actualizacion procese el mismo numero de tokens y posiciones que su equivalente con tokenizacion BPE estandar, permitiendo comparaciones justas entre tokenizadores. Su utilidad practica en produccion es muy limitada; su valor esta en la evaluacion comparativa de BPB (bits per byte) por dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (tipo Llama) |
| Parametros totales | 63.578.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Vocabulario | 65.536 tokens (SuperBPE) |
| Parametros no-embedding | 30.024.192 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer causal de estilo Llama, implementada en la libreria `transformers`. Cuenta con 63,6 millones de parametros totales, de los cuales 30 millones estan fuera de las capas de embedding, y emplea un tokenizador SuperBPE con un vocabulario de 65.536 tokens. El contexto de entrenamiento es de 2.048 tokens.

El entrenamiento se realizo en varias fases. Tras 601 actualizaciones con learning rate constante, el autor reanudo el entrenamiento desde los pesos finales con optimizadores nuevos (Muon y Adam). En esta segunda fase, las primeras 30 actualizaciones incrementaron linealmente el learning rate hasta 0,001, las siguientes 30 lo mantuvieron y las ultimas 140 lo redujeron segun la funcion `1 - sqrt(p)` hasta 0,00005. Cada actualizacion proceso el mismo numero de tokens evaluados y posiciones tras el padding que la actualizacion BPE correspondiente, lo que hace comparables ambas tokenizaciones. En esta etapa el modelo leyo 889.822.682 bytes adicionales. El dataset de validacion pondera al 25% cada dominio: polaco, ingles, codigo y matematicas, con textos de tipo agentico evaluados por separado.

## Capacidades

- Generacion de texto autoregresiva basica en polaco e ingles.
- Modelado de lenguaje sobre codigo y matematicas (evaluado con 25% de peso en validacion).
- Banco de pruebas para comparacion de tokenizadores (SuperBPE frente a BPE) mediante metricas BPB.
- Evaluacion de textos de tipo agentico como dominio separado.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado capacidad de razonamiento multi-paso ni modo thinking.
- No dispone de vision, audio ni otras modalidades.
- Capacidad multilingue limitada a polaco e ingles.

## Casos de uso

- Investigacion sobre tokenizacion multilingue: el modelo sirve para medir el impacto de SuperBPE frente a BPE en terminos de bits por byte sobre polaco, ingles, codigo y matematicas, con un protocolo de entrenamiento equiparado en tokens y posiciones.
- Evaluacion de esquemas de decaimiento de learning rate: la fase documentada (calentamiento lineal, meseta y decaimiento `1 - sqrt(p)`) permite estudiar el efecto de estas schedules en modelos pequenos con presupuesto fijo.
- Reproduccion de experimentos academicos: el repositorio incluye el codigo de entrenamiento y comparacion en GitHub, lo que facilita replicar el pipeline con otros tokenizadores.
- Pruebas de infraestructura de inferencia: al ser un modelo de 0,3 GB, es util para validar pipelines de `transformers`, text-generation-inference o endpoints compatibles antes de escalar a modelos mayores.
- Analisis de sesgos linguisticos en corpus polaco-ingles: permite estudiar como un modelo pequeno distribuye probabilidad entre ambos idiomas en tareas controladas.
- Docencia y formacion: adecuado para explicar el funcionamiento de un transformer causal, el papel de los embeddings y la influencia del tokenizador en la perdida por byte.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni tareas de agente reales, dada su escala y su naturaleza de modelo base de investigacion.

## Benchmarks y rendimiento

El autor reporta unicamente la metrica de validacion en bits por byte (BPB), con contexto de validacion de hasta 1.024 bytes y ventana deslizante de 512 bytes, sobre una sola semilla.

| Metrica | Antes del etapa | Despues del etapa |
|---|---|---|
| BPB medio (pl/en/codigo/matematicas al 25%) | 1,3128 | 1,2392 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,25 GB de pesos, mas overhead de activaciones y KV cache; en la practica cabe en cualquier GPU consumer.
- En fp16/bf16: alrededor de 0,13 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe holgadamente en GPUs de gama baja, integradas y en entornos de CPU.
- Opciones de despliegue: `transformers` (soporte nativo), text-generation-inference (etiqueta `text-generation-inference` en el repo), endpoints compatibles; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo ni de alternativas directamente equiparables en la informacion proporcionada. Como referencia estructural, se puede comparar con otros modelos pequenos de investigacion, pero sin cifras de benchmark verificables:

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Dinkelwaffeln-1-64-superbpe-tokenmatch-decay | 63,6 M | 2.048 | no disponible | Modelo base de investigacion sobre tokenizacion |
| Alternativas comparables | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- Modelo base de 63,6 millones de parametros: su capacidad de generar texto coherente y factual es muy limitada; no debe usarse como asistente.
- Riesgo elevado de alucinacion y de generar contenido sin sentido, especialmente fuera de los dominios de entrenamiento.
- Ventana de contexto de solo 2.048 tokens, insuficiente para tareas de contexto largo.
- Soporte limitado a polaco e ingles; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Licencia no especificada: no se puede asumir uso comercial permitido; es necesario contactar con el autor antes de cualquier uso en produccion.
- Entrenado y evaluado con una sola semilla; los resultados de BPB pueden no ser robustos.
- Sin datos publicados sobre sesgos, filtrado de datos o alineacion (RLHF/DPO no documentados).
- No dispone de benchmarks estandar que permitan compararlo con modelos de proposito general.
- El tokenizador SuperBPE es poco comun y puede no estar soportado por todas las herramientas del ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/dinkelwaffeln-1-64-superbpe-tokenmatch-decay
- Repositorio de codigo y comparacion de modelos: https://github.com/adamo1139/tokenizer-pl-en-4b
- Resultados de evaluacion por dominio: eval_results.json (referenciado en la model card, en el repositorio de Hugging Face)
