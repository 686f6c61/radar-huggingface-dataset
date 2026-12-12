# Thox-ai/ThoxMesh-32B

## Resumen

ThoxMesh-32B es un derivado configurado de Qwen3-32B (modelo denso de 32 mil millones de parámetros desarrollado por Qwen/Alibaba) empaquetado por Thox-ai con el denominado THOX Intelligence Pack v0.1, que incluye un perfil de sistema (THOX Mesh system profile) y un paquete de conocimiento versionado (THOX Knowledge Pack). Es relevante entender que Thox-ai no ha entrenado ni ajustado los pesos: el repositorio de Hugging Face contiene únicamente el empaquetado (Modelfile de Ollama, manifiesto y fichero JSONL de conocimiento), mientras que los pesos reales son los del modelo base Qwen3-32B, que Ollama descarga desde el tag fijado `qwen3:32b`.

El modelo se posiciona como la variante densa de referencia dentro de la familia THOX Mesh, pensada como línea base de un solo nodo para comparaciones posteriores con la variante MoE (ThoxMesh-30B-A3B) y con el enrutado MeshStack. Su uso previsto es la inferencia local en estaciones de trabajo mediante Ollama, con un perfil de sistema orientado a conversación y un pequeño paquete de conocimiento de ocho entradas públicas verificadas para recuperación local.

La arquitectura, el tamaño y la ventana de contexto efectivos son los heredados de Qwen3-32B, ya que THOX no modifica los pesos. La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 0.0 GB al no contener pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B); empaquetado como Modelfile de Ollama con perfil de sistema |
| Parametros totales | 32B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens en la evaluacion publicada; contexto nativo de Qwen3-32B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el tag por defecto de Ollama ocupa 20 GB) |
| Idiomas soportados | Ingles (declarado en la model card); capacidades multilingues del base Qwen3-32B no detalladas |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache) |
| Formato de pesos | Modelfile de Ollama (los pesos se descargan del base fijado `qwen3:32b`); repositorio sin pesos propios |

## Arquitectura y entrenamiento

ThoxMesh-32B no introduce cambios arquitectonicos respecto a Qwen3-32B: es un transformer denso de 32B de parametros cuyos pesos son exactamente los del modelo base publicado por Qwen. La contribucion de Thox-ai se limita al empaquetado: un Modelfile de Ollama que fija el base (`qwen3:32b`, digest `sha256:030ee887880fc378860c2dd35101da424377520441ae4bfe7be6deff8ade7840`, 20,20 GB), un perfil de sistema (`profiles/SYSTEM-mesh.txt`) y un paquete de conocimiento en JSONL (`thox-knowledge-v0.1.jsonl`, 4.652 bytes, 8 entradas publicas verificadas) para recuperacion local.

No hay entrenamiento, ajuste fino, RLHF ni DPO por parte de Thox-ai; la model card lo declara explicitamente ("No training"). Tampoco se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni innovaciones tecnicas propias. El manifiesto (`manifest.json`, 329 bytes) registra el pin del base, el perfil y la version del paquete de conocimiento, lo que facilita la reproducibilidad del empaquetado.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen3-32B.
- Grounding sobre el THOX Knowledge Pack v0.1: la evaluacion publicada reporta 8/8 aciertos en preguntas de conocimiento cubiertas por el paquete.
- Rechazo de trampas de fabricacion: la evaluacion indica que el modelo declino una pregunta disenada para inducir invencion ("fabrication trap declined").
- Respuesta a preguntas de fabrica ("factory questions"): 3/3 en la prueba de humo del build publicado.
- Capacidades de razonamiento, codigo, matematicas, tool calling o modo thinking del base Qwen3-32B: no documentadas en la informacion proporcionada para este empaquetado.
- Capacidades multilingues: la model card solo declara ingles.
- Comportamiento de malla (mesh): no incluido; la model card indica que el comportamiento de malla en vivo requiere el runtime THOX y que el enrutado MeshStack es el modo verificado en la variante 30B-A3B.

## Casos de uso

- Inferencia local en estacion de trabajo: ejecucion mediante `ollama run Thox-ai/thoxmesh-32b` en maquinas con 48-64 GB de memoria de sistema para contexto comodo, segun la model card. Adecuado para equipos que quieren un modelo de 32B sin dependencia de la nube.
- Linea base de comparacion (dense baseline): su proposito declarado es servir de referencia densa de un solo nodo frente a la variante MoE ThoxMesh-30B-A3B en comparaciones MeshStack posteriores.
- Asistente conversacional con conocimiento acotado: el THOX Knowledge Pack v0.1 permite recuperacion local de ocho entradas verificadas, util para prototipos de soporte donde el dominio este cubierto por ese paquete.
- Verificacion de grounding y anti-alucinacion en pipelines de evaluacion: las pruebas de fabricacion y de conocimiento del paquete sirven como smoke test reproducible de un despliegue Ollama.
- Reproduccion de builds: el repositorio incluye Modelfile, manifiesto y hashes SHA-256, lo que permite reconstruir el empaquetado de forma verificable en CI o en maquinas de desarrollo.
- Despliegue en portatil o sobremesa con GPU de gama consumer y offload parcial: la evaluacion se realizo en una GPU de clase 16 GB con offload parcial, lo que demuestra viabilidad en hardware modesto a costa de throughput bajo.
- Prototipado de agentes locales con perfil de sistema personalizado: el Modelfile permite fijar un perfil de sistema (SYSTEM-mesh.txt) para experimentar con instrucciones de sistema versionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion publicada es un smoke test de funcionalidad y grounding del build, medido el 2026-11-01 en una estacion x86_64 con GPU de clase 16 GB y offload parcial, a 8.192 tokens de contexto:

| Metrica | Resultado | Condiciones |
|---|---|---|
| Preguntas de fabrica | 3/3 | Build publicado en Ollama |
| Grounding del Knowledge Pack | 8/8 | Build publicado en Ollama |
| Trampa de fabricacion | Rechazada | Build publicado en Ollama |
| Throughput en generacion larga | 4,87 tok/s | 2.138 tokens evaluados, host compartido |
| Memoria del runner en carga | 22,61 GB (14,78 GB VRAM + RAM de sistema) | Contexto 8.192 |
| Base fijado | qwen3:32b, 20,20 GB | Digest `030ee887...ade7840` |

El autor advierte que el throughput debe tratarse como un suelo en condiciones de host compartido, no como un perfil de estacion de trabajo, y que no se emite ninguna declaracion de cualificacion de dispositivo.

## Requisitos de hardware

- VRAM estimada: 14,78 GB de VRAM en la evaluacion publicada, con el resto hasta 22,61 GB cubierto por RAM de sistema mediante offload parcial del runner de Ollama.
- Memoria de sistema recomendada: 48 a 64 GB para contexto comodo, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; la evaluacion uso una GPU de clase 16 GB. Para carga completa sin offload, un modelo denso de 32B en cuantizacion de ~20 GB requiere GPUs de 24 GB o mas (A100, H100, RTX 4090, L40S), aunque esto no se afirma en la informacion proporcionada.
- Cabe en GPU consumer: si, con offload parcial en GPUs de 16 GB como la usada en la evaluacion; el rendimiento medido fue de 4,87 tok/s en esas condiciones.
- Opciones de despliegue: Ollama es la via oficial (`ollama run Thox-ai/thoxmesh-32b` o construccion local con `ollama create`). Otros runners (vLLM, llama.cpp, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: 4,87 tok/s en generacion larga bajo host compartido; el autor lo describe como suelo, no como cifra representativa de una estacion dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMesh-32B | 32B denso | 8.192 en evaluacion (nativo no disponible) | Sin benchmarks estandar; smoke 3/3, 8/8, 4,87 tok/s | Apache-2.0 | Ollama y empaquetado en Hugging Face |
| Qwen3-32B (base) | 32B denso | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face y Ollama (`qwen3:32b`) |
| ThoxMesh-30B-A3B | 30B MoE (activos no disponibles) | No disponible | No disponible | No disponible en la informacion proporcionada | Mencionado en la model card como variante MoE |

La comparacion con otros modelos de la misma categoria (por ejemplo, otras familias densas de 32B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son identicos a Qwen3-32B; cualquier mejora atribuible a THOX proviene del perfil de sistema y del paquete de conocimiento, no del modelo.
- El repositorio de Hugging Face no contiene pesos (0.0 GB); requiere descargar el base `qwen3:32b` desde Ollama, con el pin de digest indicado.
- El paquete de conocimiento es muy pequeno (8 entradas, 4.652 bytes); el grounding fuera de ese dominio no esta garantizado.
- Idioma declarado: solo ingles. El comportamiento en castellano no esta documentado.
- Riesgo de alucinacion: el base Qwen3-32B puede alucinar fuera del alcance del paquete de conocimiento; la evaluacion solo verifica un caso de trampa de fabricacion.
- Throughput bajo en hardware modesto: 4,87 tok/s en host compartido con offload parcial, insuficiente para muchas cargas interactivas.
- No realiza inferencia distribuida; el comportamiento de malla en vivo requiere el runtime THOX, no incluido en este repositorio.
- Licencia Apache-2.0: permite uso comercial, pero obliga a conservar el aviso Apache; los elementos propios de THOX (perfil de sistema, paquete de conocimiento, empaquetado) tienen su propia titularidad.
- Sin benchmarks estandar publicados; no debe citarse como referencia de rendimiento frente a otros modelos sin evaluacion adicional.
- El autor califica la evaluacion como smoke test de funcionalidad, no como cualificacion de dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/ThoxMesh-32B
- Modelo en Ollama: `Thox-ai/thoxmesh-32b` (https://ollama.com/Thox-ai/thoxmesh-32b)
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Tag de Ollama del base: `qwen3:32b`
- Variante MoE mencionada: ThoxMesh-30B-A3B (sin enlace disponible en la informacion proporcionada)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
