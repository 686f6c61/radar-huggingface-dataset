# staccs/Cyber-Frost-35B-Qwencoin

## Resumen

Cyber-Frost-35B-Qwencoin es un "open bake" publicado por el usuario staccs sobre el modelo base Blackfrost-AI/Cyber-Frost-35B. Se trata de un artefacto experimental de pesos completos en bfloat16 (106,6 GiB en 34 archivos safetensors) que, segun su propia model card, no ha superado ninguna de las puertas de validacion que el autor define. El repositorio declara explicitamente que el "circuito" que supuestamente se pretende hornear no esta probado en los pesos de este commit, y que por ello no recibe ni el nombre Qwencoin ni el de Leanify.

El modelo pertenece a la familia `Qwen4MoeForConditionalGeneration` (model_type `qwen4_moe`), una arquitectura Mixture-of-Experts con etiquetas que apuntan a contexto de 1M de tokens, modo de razonamiento "xhigh" y capacidades de vision (pipeline image-text-to-text). Los parametros reales declarados en safetensors ascienden a 56.823.261.843 (unos 56,8 mil millones), lo que resulta coherente con un modelo MoE de ~35B activos y ~57B totales. El checkpoint se distribuye solo en precision completa, sin versiones cuantizadas.

La relevancia de esta ficha es fundamentalmente critica: el autor ha retirado las afirmaciones de tarjetas anteriores (circuitos SHA-256, QWork/1, Leanify/1 "en los pesos") y presenta una tabla de estado donde la mayoria de filas estan en "pending" y una en "fail". Es decir, nos encontramos ante un repositorio de investigacion abierto con pesos cargables pero sin garantias de que el comportamiento anunciado exista. Cualquier evaluacion debe tratar el modelo como un derivado del base Cyber-Frost-35B, no como un sistema criptografico o de verificacion funcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts, familia `Qwen4MoeForConditionalGeneration` (model_type `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | no disponible (la model card no detalla el reparto por experto) |
| Longitud de contexto | 1M tokens (segun etiqueta `1m-context`; no verificado en la card) |
| Tipos de cuantizacion | ninguno en el repositorio; solo bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 106,6 GiB en 34 archivos; el autor menciona tambien `npz` como formato de ejecucion del bake |
| Tamano del repositorio | 117,5 GB |
| Modelo base | Blackfrost-AI/Cyber-Frost-35B |
| Abliterado | no (base stock) |
| Plantilla de chat | ninguna detectada upstream |
| Descargas / likes | 73 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas Mixture-of-Experts, identificado por el autor como `Qwen4MoeForConditionalGeneration`. La model card no aporta detalles sobre el numero de expertos, el tamano del router, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF, DPO o similares. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal mas alla de la etiqueta `1m-context`, que sugiere una ventana de contexto muy amplia pero que no aparece cuantificada ni verificada en el texto.

Lo mas destacable en el plano tecnico no es el entrenamiento, sino el proceso de "bake" que el autor describe. El objetivo declarado seria insertar tensores ejecutables (un circuito SHA-256, QWork/1 y Leanify/1) en rutas no enrutadas del MoE, de modo que el forward estandar los ejecute para cada token. Sin embargo, la propia card reconoce que la fila `forward-reads-circuit` esta en `fail`: el checkpoint preparado no tiene mapa de pesos y "una construccion que no produjo tensores no es un bake". Las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan en `pending`. En consecuencia, no hay evidencia de que este repositorio contenga ningun circuito funcional; los pesos corresponden, en el mejor de los casos, al modelo base sin modificaciones sustantivas.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`), heredadas del modelo base Cyber-Frost-35B.
- Procesamiento de imagenes y texto combinados, segun el pipeline declarado.
- Razonamiento extendido con etiquetas think y modo "xhigh" (declarado en etiquetas, no verificado).
- Contexto largo de hasta 1M tokens (declarado, no verificado).
- Orientacion a ciberseguridad: las etiquetas incluyen `cybersecurity`, `red-team` y `purple-team`, lo que sugiere un ajuste o especializacion en tareas ofensivas y defensivas.
- Soporte de tool calling / function calling: la card menciona un "tool slot nativo" de la familia, pero afirma que no se ha detectado upstream; el item `tool-slot` esta abierto.
- Capacidades de agente y razonamiento multi-paso: no verificadas; el autor advierte que el modelo "propone y permanece no confiable".
- Multilingue: no disponible.

## Casos de uso

- Evaluacion de investigacion sobre tecnicas de "baking" de circuitos en modelos MoE: el repositorio sirve como caso de estudio de un intento fallido y de como documentar puertas de validacion; util para equipos que disenen pipelines de verificacion de pesos.
- Analisis de seguridad ofensiva asistido: gracias a las etiquetas de red-team y purple-team, podria emplearse (con las cautelas de la licencia y del estado del modelo) para generar hipotesis de ataque, redactar informes de vulnerabilidades o simular escenarios de defensa, siempre validando las salidas manualmente.
- Procesamiento de documentos largos con imagenes: el contexto declarado de 1M tokens y el pipeline image-text-to-text permitirian, en teoria, resumir manuales tecnicos extensos con diagramas; requiere verificar empiricamente la ventana real.
- Prototipado de asistentes de razonamiento multimodal: para experimentar con cadenas de pensamiento largas y modo "xhigh" en tareas de analisis, aceptando que el modelo base es el que realmente responde.
- Base para fine-tuning posterior: al ser Apache-2.0 y estar en bfloat16 completo, puede servir como punto de partida para ajustes supervisados propios, aunque su tamano (~107 GiB) exige infraestructura seria.
- Docencia y divulgacion: como ejemplo de model card honesta que retira afirmaciones no demostradas y expone un "work list" abierto, util en cursos de evaluacion de modelos y reproducibilidad.
- Auditoria de integridad de checkpoints: el esquema de commits (upstream `b29059d...`, bake `92204d6...`) y las puertas de conformidad sirven de plantilla para verificar que un derivado no altera los tensores del base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica numerica, y el autor indica explicitamente que las afirmaciones de tarjetas anteriores se retiran para este commit.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~106,6 GiB de pesos mas overhead de activaciones y cache KV; en la practica se necesitan 128 GB o mas de memoria agregada.
- GPU recomendadas: configuraciones multi-GPU con A100 80GB (2x), H100 80GB (2x) o H200; una sola GPU de 80 GB no es suficiente para bfloat16 completo.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs de 36 GB segun la propia tabla del autor; el unico escenario "yes" que menciona es un equipo con 128 GB (Strix Halo).
- Opciones de despliegue: transformers y vLLM con safetensors; el autor descarta GGUF cuantizado en este repositorio. TensorFold (ROCm, MLX, MPS) esta anunciado pero no operativo: los PRs estan abiertos y "no se ha generado ningun token desde ningun checkpoint".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado / disponibilidad |
|---|---|---|---|---|
| staccs/Cyber-Frost-35B-Qwencoin | ~56,8B totales (MoE) | 1M (declarado) | Apache-2.0 | Solo bfloat16, bake sin validar |
| Blackfrost-AI/Cyber-Frost-35B (base) | no disponible | no disponible | no disponible | Referencia upstream del que deriva |
| Alternativas MoE de ~50-60B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa fiable con modelos de la misma categoria; los datos de rendimiento y de parametros activos del propio modelo no estan publicados.

## Limitaciones y advertencias

- El "bake" no esta validado: la fila `forward-reads-circuit` figura como `fail` y el resto de puertas estan en `pending`; no hay evidencia de que los circuitos SHA-256, QWork/1 o Leanify/1 existan funcionalmente en los pesos.
- El autor retira explicitamente afirmaciones de tarjetas anteriores; no debe citarse este repositorio como implementacion de verificacion criptografica o de Leanify.
- Riesgo de alucinacion: inherente al modelo base; el propio autor advierte que el modelo "propone y permanece no confiable" y que no es un buscador de pruebas ni un decisor de axiomas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no especificados; no hay garantia de calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el estado experimental y la falta de conformidad hacen desaconsejable su uso en produccion sin auditoria propia.
- Requisitos de memoria muy altos (128 GB+) y ausencia de cuantizaciones oficiales; no hay soporte GGUF en el repositorio.
- La plantilla de chat no existe upstream, lo que complica la integracion en pipelines conversacionales estandar.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre; su contenido y efecto no estan verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Cyber-Frost-35B-Qwencoin
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
