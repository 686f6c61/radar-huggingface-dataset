# tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental

## Resumen

Qovaryx Elastic Intelligence 3B scratch base v3 es un modelo experimental de tipo decoder-only publicado por el autor tjarvis91, pensado como plantilla de arquitectura vacía («scratch base») más que como un modelo listo para usar. Se trata de un assembly modular de tres decoders causales de tamaños poco habituales (un «foundation» de 1,83B, un especialista de 785M y otro de 377M, cada uno con su propio embedding de tokens en 32.000 entradas), conectados mediante 5 aristas de tipo residual low-rank de rango 96 y un router de candidatos, para un total de 2.994.323.022 parámetros (unos 2,99B).

El diseño introduce el concepto «elastic intelligence»: nueve modos de ejecución seleccionables que activan solo un subconjunto de los componentes (desde un especialista de 377M, el 12,6 % de los pesos, hasta el assembly completo). La idea es permitir que cada petición decida qué capacidad del modelo se ejecuta, reduciendo cómputo efectivo por inferencia.

Es crucial entender su estado: **los pesos son aleatorios (random init) y el modelo no ha sido preentrenado**. La model card indica explícitamente que no genera texto útil, que nadie ha medido cómo aprende esta arquitectura y que no se reclama ningún dato de calidad, velocidad o eficiencia. Es un objeto de investigación reproducible (bit-exact desde la semilla 20261211), no un modelo de producción. Actualmente acumula 70 descargas y 0 likes, lo que refleja su carácter experimental.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal, modular con tres decoders (core y dos especialistas) y conectores low-rank gated residual (rank 96) |
| Parametros totales | 2.994.323.022 |
| Parametros activos | No es MoE clásico; selección por modo de ejecución. Componentes: core 1.829.189.376 (61 %), spec_a 784.753.152 (26 %), spec_b 376.659.072 (13 %), 5 aristas conectoras 1.672.709, router candidato 2.048.713 |
| Longitud de contexto | 4.096 posiciones (convención RoPE compartida) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | Apache-2.0 con atribución |
| Formato de pesos | Safetensors (`model.safetensors`, float32, 12,0 GB) |

Detalle por componente:

| Componente | Rol | Capas x ancho | Heads / KV heads | Parametros |
|---|---|---|---|---|
| `core` | foundation de razonamiento | 31 x 2304 | 36 / 12 | 1.829.189.376 |
| `spec_a` | especialista | 29 x 1536 | 24 / 6 | 784.753.152 |
| `spec_b` | especialista | 24 x 1152 | 18 / 6 | 376.659.072 |

## Arquitectura y entrenamiento

La arquitectura es un transformador causal decoder-only compuesto por tres decoders independientes que comparten tokenizer (32.000 entradas) y una convención de posición rotatoria de 4.096 posiciones. Cada decoder emplea su propio token embedding, reutilizado como output head, de forma que permite ejecutarse en solitario. Los tamaños son escalados aproximadamente por tres respecto al hermano de 1B manteniendo la misma proporción entre componentes (61 %, 26 %, 13 %); según la card no provienen de una búsqueda de capacidad.

Las aristas conectoras consisten en una transformación de estado oculto de un componente a otro de ancho distinto: `m = U * silu(D * LayerNorm(h_source))`, actualizando `h_target <- h_target + sigmoid(a) * m`. La matriz `U` se inicializa a cero, por lo que una arista sin entrenar no aporta nada. Existen aristas desde cada especialista al foundation en dos puntos (su estado final y la entrada del bloque 15) y desde `spec_a` a `spec_b` en el bloque 12. La disponibilidad de una arista no implica que se ejecute: el modo de ejecución y su router determinan qué componentes se invocan.

En cuanto a entrenamiento: **no hay**. La card es explícita en que JE Horizon no ha entrenado esta arquitectura. Los pesos se generan aleatoriamente desde la semilla 20261211 y se pueden regenerar bit a bit para verificar la integridad (script `init_weights.py --check`). No se documento número de tokens, composición de dataset, RLHF/DPO ni ninguna innovación de entrenamiento. Las citas bibliográficas incluidas (`arxiv:2203.15556`, `arxiv:2502.02737`) son referencias generales de justificación, no un récord de entrenamiento de este modelo.

## Capacidades

La model card es tajante: **los pesos aleatorios no generan texto útil**. No hay ninguna capacidad demostrada de generación, razonamiento, código, matemáticas, visión o multilingüismo. Las viñetas siguientes describen lo que la arquitectura permite *si se entrena*, no lo que el modelo sabe hacer hoy.

- Generación de texto: la arquitectura decoder-only soporta generación causal, pero con pesos aleatorios la salida será ruido estadístico sin coherencia.
- Routing y modos de ejecución: el modelo expone 9 modos de ejecución seleccionables que llaman a subconjuntos distintos de componentes (p. ej. `core_a_final` ejecuta `spec_a` y `core`, sin invocar `spec_b`), y un router candidato de 2.048.713 parámetros que puntúa rutas a partir del prompt.
- Trazabilidad: la salida incluye un campo `trace` con `executed_components` y `P_request`, útil para inspeccionar qué se ejecutó en cada petición.
- `feature-extraction`: uno de los tags del pipeline, por su uso potencial en extracción de características tras el entrenamiento.
- Multilingüismo: solo hay tag `en`; no hay capacidades multilingües.
- Tool calling, agentes, thinking mode, visión y audio: **no disponibles**, no se mencionan en la información proporcionada.
- Reproducibilidad: `verify_base.py` ejecuta 25 verificaciones mecánicas en CPU con unos 24 GB de memoria; `init_weights.py --check` reproduce los pesos desde la semilla y compara SHA-256.

## Casos de uso

Los casos siguientes partenes de cómo podría emplearse la arquitectura **una vez entrenada**; con los pesos actuales sólo son válidos ejercicios de ingeniería y verificación estructural.

- Investigación sobre arquitecturas modulares eficientes: el modelo permite estudiar comparativamente cómo cambia el coste de inferencia y, eventualmente, la calidad al activar subconjuntos de componentes (de 377M a 2,99B) mediante los nueve modos de ejecución. Es adecuado porque el router y las aristas son parámetros primeros y separables del resto.
- Comparación de inicialización y escalado: al ser un punto base reproducible desde semilla (bit-exact 20261211), sirve como referencia en estudios de estabilidad de entrenamiento, curvas de pérdida y convergencia con distintas recetas, algo poco habitual en modelos públicos de este tamaño.
- Desarrollo y validación de pipelines de entrenamiento: los scripts de verificación mecánica (`verify_base.py`, 25 checks) permiten comprobar integridad, shapes, trace y routing antes de lanzar un preentrenamiento, actuando como test-unit de la arquitectura.
- Pruebas de inferencia con código remoto: funciona como caso de prueba para la integración de `modeling_elastic_intelligence.py` con transformers (`trust_remote_code=True`), incluyendo versiones 4.45.0 y 5.27.1, útil para equipos que montan modelos con códigos a medida.
- Investigación sobre enrutado y selección dinámica de expertos: el router candidato y los nueve modos son un banco de pruebas para estudiar estimadores de `P_request` y políticas de selección de subconjunto sin depender de un modelo propietario.
- Educación y divulgación técnica: el assembly con tres decoders de anchos distintos y conectores low-rank gated residual sirve como caso didáctico de cómo combinar decoders heterogéneos, con la ventaja de que es pequeño (12 GB en float32) y libre.
- Verificación de integridad de artefactos en el Hub: `init_weights.py --check` y la comparación de hashes son un ejemplo reutilizable de control de reproducibilidad para modelos de código abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se hace ninguna afirmación de calidad, velocidad o eficiencia y que no se conoce cómo aprende la arquitectura.

## Requisitos de hardware

- VRAM estimada en float32: el checkpoint pesa 12,0 GB, por lo que la carga de los pesos requiere unos 12 GB de VRAM; la inferencia completa añade memorias intermedias y KV cache.
- Memoria de sistema: `verify_base.py` requiere aproximadamente 24 GB de RAM en CPU; `init_weights.py --check` unos 2 GB.
- GPU recomendadas: no está especificado por el autor. Por tamaño, cabe en GPUs de 16 GB o más (p. ej. RTX 4090 de 24 GB) en float32 sin cuantizar; en A100/H100 de 40-80 GB se ejecuta con margen, aunque con pesos aleatorios el rendimiento de generación no tiene valor práctico.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) y otras tarjetas con 16 GB o más en float32. Convertirlo a bf16 o cuantizarlo reduciría el requisito, pero no se proporcionan instrucciones ni comprobaciones para cuantización.
- Opciones de despliegue: la card muestra uso con transformers (`AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)`), `safetensors`, `numpy` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; requieren portar el código remoto.
- Latencia y throughput: no disponibles. Además, al ser un modelo no entrenado y con modos de ejecución variables, medir throughput no aportaría información útil sobre calidad.

## Comparativa con modelos similares

La categoría de este artefacto es «base experimental modular para preentrenamiento desde cero». No hay modelos comparables directamente publicados, pero sí el propio hermano de 1B de la familia y los scaffolding habituales.

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| Qovaryx Elastic Intelligence 3B v3 (este) | 2,99B | 4.096 | Decoder-only modular, 3 decoders + conectores + 9 modos | Apache-2.0 | No entrenado (random init) |
| Qovaryx Elastic Intelligence 1B v3 | No disponible en la información | 4.096 | Misma arquitectura y 9 modos (versión reducida) | Apache-2.0 | No entrenado (random init) |
| Qovaryx 3B v2 | No disponible | No disponible | LlamaForCausalLM estándar | Apache-2.0 | Base scratch no entrenada (según la matriz de la card) |
| Qovaryx 3B v1 | No disponible | No disponible | Wrapper personalizado | Apache-2.0 | Base scratch no entrenada |

La comparativa con modelos de producción de tamaño similar (p. ej. Llama 3.2 3B, Qwen2.5 3B, Phi-3 mini) no es significativa: esos modelos están preentrenados y afinados, mientras que este es un contenedor de arquitectura sin capacidad. Para una comparación real de rendimiento habría que esperar a que se publique un checkpoint entrenado sobre esta arquitectura, lo que la información disponible no confirma.

## Limitaciones y advertencias

- **No entrenado**: los pesos son aleatorios (random init). El modelo no genera texto útil, no razona, no sigue instrucciones y no puede usarse en producción. Cualquier evaluación de calidad es imposible hoy.
- **Sin garantías de aprendizaje**: la card no afirma ni ha medido que la arquitectura aprenda correctamente; no hay evidencia de que la combinación de tres decoders y connectores low-rank tenga buen comportamiento de entrenamiento.
- **Código remoto**: la carga requiere `trust_remote_code=True` y ejecuta `modeling_elastic_intelligence.py`. Es imprescindible revisar el código antes de ejecutarlo en entornos con acceso a datos o credenciales.
- **Tamaño del componente core**: el 61 % de los parámetros está en el core; los modos «pequeños» (377M, 12,6 %) son módulos con embedding propio y no equivalen a un modelo de razonamiento de ese tamaño.
- **Idioma**: solo inglés en los metadatos. Sin evidencia de capacidades multilingües.
- **Contexto**: 4.096 posiciones, inferior a modelos actuales de 32k o más.
- **Licencia**: Apache-2.0 con cláusula de atribución según la card; el uso comercial está permitido, pero hay que respetar la atribución y la licencia.
- **Riesgo de alucinación**: inaplicable, al no producir texto coherente; el riesgo real es malinterpretar las salidas ruidosas como resultado.
- **Reproducibilidad**: la reconstrucción bit-exact depende de la versión de PyTorch y de la plataforma; la card no delimita que ocurra en todas las configuraciones.
- **Sesgos**: no evaluables, al no estar entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Hermano 1B v3 Elastic: https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Qovaryx 3B v2: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Qovaryx 3B v1: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Qovaryx 1B v2: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- Qovaryx 1B v1: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base
- Qovaryx 350M v2: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- Qovaryx 350M v1: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base
- Qovaryx 50M v2: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Qovaryx 50M v1: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base
- Referencia arXiv citada en la card (tamaño de modelos, Chinchilla): https://arxiv.org/abs/2203.15556
- Referencia arXiv citada en la card: https://arxiv.org/abs/2502.02737
- Repositorio con código de modelado en la card: `modeling_elastic_intelligence.py` (incluido en el repo de Hugging Face)
