# zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Python-Repair-v4

## Resumen

Qwen3.5-0.8B-WSP-Naming-Python-Repair-v4 es un checkpoint experimental derivado de Qwen/Qwen3.5-0.8B mediante una tecnica de edicion de pesos sin gradientes denominada weight-space programming (WSP). Lo publica el usuario zzzmahesh en Hugging Face y su proposito concreto es mejorar la reparacion de expresiones Python de una sola linea, tanto en modo de finalizacion directa como dentro de un bucle controlado de lectura, parcheo, ejecucion de tests y reintento.

El modelo conserva la arquitectura y el tamano del base (873.438.784 parametros en BF16, unos 1,8 GB de repositorio) y no anade capas ni modulos nuevos: la modificacion consiste en una matriz regularizada aplicada a `model.language_model.layers.23.mlp.down_proj.weight`. Es relevante como ejemplo reproducible de edicion de pesos supervisada y sin gradientes, con evidencia pareada publicada (prompts, tests, hashes y script de replay), aunque sus resultados son locales, exploratorios y especificos de la tarea evaluada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, derivado de Qwen/Qwen3.5-0.8B); edicion puntual en la capa 23 del MLP |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en BF16; el autor recomienda cargar en la precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica un cambio supervisado y sin gradientes sobre una unica matriz de pesos: `model.language_model.layers.23.mlp.down_proj.weight`. La matriz se ajusta para maximizar margenes de tokens objetivo frente a tokens competidores, con regularizacion ridge. La configuracion seleccionada fue augmentation = True, errors  margen solicitado 9.0, ridge 0.04 y penalizacion de oponente 0.0. El cambio relativo redondeado de la matriz fue del 14,001 %. Las posiciones de lectura tuvieron cambio solicitado cero durante el ajuste.

El estudio uso 32 problemas de soporte, 16 de desarrollo separados y 48 issues held-out, con cuatro renombrados sistematicos de soporte disponibles. Las seis matrices del checkpoint anterior de naming se conservan byte a byte y el shard reconstructido del padre coincide con su SHA-256 publicado. Las muestras se generaron con Transformers 5.22.2 y PyTorch 2.15.0 en CPU sobre Linux. No hay RLHF, DPO ni entrenamiento adicional de la red completa: se trata de una edicion de pesos documentada en `wsp.json`, con checksums de tensores y sin hooks de inferencia ni codigo remoto.

## Capacidades

- Generacion de texto y finalizacion de codigo Python, en particular expresiones de una sola linea.
- Reparacion de codigo en modo directo: recibe el issue, la expresion defectuosa y la cabecera de la funcion, y completa tras `return`.
- Reparacion en modo agente bajo controlador externo: el controlador aporta el nombre de fichero, emite la peticion de inspeccion, ejecuta una herramienta de reparacion Python y reenvia el primer ejemplo fallido.
- Canal nativo de razonamiento acotado a 32 tokens (etiquetas think) antes de la primera edicion, con decodificacion greedy en CPU y un reintento opcional sin razonamiento.
- Salida de expresion sin restricciones, detenida por salto de linea, EOS o un limite de 28 tokens.
- Capacidad multimodal declarada en los tags del Hub (image-text-to-text), heredada del modelo base; no se documenta su uso en esta edicion.
- No se reclama planificacion autonoma de herramientas, trabajo general sobre repositorios, soporte xhigh ni garantias de seguridad.

## Casos de uso

- Reparacion automatica de expresiones Python en pipelines de CI: el modelo completa la linea tras `return` a partir del issue y la expresion defectuosa; en las pruebas del autor resolvio 30/48 issues en finalizacion directa, lo que lo hace adecuado como paso rapido de sugerencia de parche antes de ejecutar la suite de tests.
- Bucle de parcheo con reintento controlado: integrado en un controlador que ejecuta tests y reenvia el primer fallo, el modelo alcanzo 28/48 issues resueltos frente a 20/48 del WSP previo, por lo que encaja en flujos donde un orquestador externo gestiona las llamadas y la ejecucion.
- Generacion de parches iniciales para revision humana: 20/48 issues resueltos con el primer parche, lo que permite usarlo como primer borrador en herramientas de asistencia al desarrollador con validacion posterior.
- Investigacion sobre edicion de pesos: el repositorio incluye `evidence.zip`, `audit.py`, `rescore_public.py`, `comparison.json` y `wsp.json`, lo que permite reproducir el ajuste de la matriz y auditar los cambios tensor a tensor.
- Evaluacion de tecnicas WSP frente a fine-tuning: sirve como referencia metodologica para comparar ediciones de bajo coste en modelos pequenos con presupuesto de computo minimo (decodificacion en CPU).
- Prototipado de asistentes de codigo en entornos sin GPU: al ser un modelo de 0,8B en BF16 y con decodificacion greedy en CPU documentada, es viable en maquinas modestas para tareas acotadas de reparacion.
- Banco de pruebas de robustez: los 48 issues sinteticos con 4 tests visibles y 80 entradas retenidas por tarea permiten montar evaluaciones propias de reparacion de codigo con criterios de tipo de salida exactos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 48 issues sinteticos (cada solve exige los 4 tests visibles y 80 entradas retenidas con tipos de salida exactos):

| Tarea Python | Base original | WSP previo | Export editado | Ganado / perdido frente al WSP previo |
|---|---:|---:|---:|---:|
| Leer, parchear, ejecutar tests y reintentar | 23/48 | 20/48 | 28/48 | 10 / 2 |
| Solo primer parche | 11/48 | 11/48 | 20/48 | 12 / 3 |
| Ultimas 16 operaciones combinadas, tras reintento | 4/16 | 3/16 | 4/16 | 1 / 0 |
| Finalizacion directa sin herramientas | 27/48 | 25/48 | 30/48 | 7 / 2 |

Datos adicionales del autor: probabilidad pareada bilateral a nivel de issue de 0,038574 para el editor y 0,17969 para finalizacion directa; agrupando por 11 familias predefinidas, 0,015625 y 0,3125 respectivamente. El editor pidio un comando de lectura de una linea, abrio 46/48 ficheros, genero 1472 tokens de razonamiento en total y recupero 8 issues adicionales tras un fallo visible (el comparador recupero 9). El modelo editado no resolvio mas tareas en modo agente que en finalizacion directa con los mismos pesos. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,8 GB solo de pesos, mas overhead de activaciones y KV cache; el autor documento ejecucion en CPU con PyTorch 2.15.0, sin requisito de GPU.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente en BF16.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se aportan mediciones.
- Opciones de despliegue: transformers en la precision original y modo evaluacion, sin hooks adicionales ni codigo remoto; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles; la evaluacion del autor uso decodificacion greedy en CPU con topes de 28 tokens por edicion y 32 tokens de razonamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP-Naming-Python-Repair-v4 | 873.438.784 | no disponible | 28/48 agente, 30/48 directo | Apache 2.0 | Hugging Face (22 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 873.438.784 | no disponible | 23/48 agente, 27/48 directo | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-weight-edited (WSP previo) | 873.438.784 | no disponible | 20/48 agente, 25/48 directo | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de 0,8B en la informacion proporcionada; las cifras anteriores son mediciones locales del autor bajo sus propias reglas de puntuacion.

## Limitaciones y advertencias

- Los resultados son mediciones locales y exploratorias: no establecen habilidad general de programacion, fiabilidad financiera ni preservacion en otras cargas de trabajo.
- Las comparativas usan 48 issues sinteticos con patrones de diseno compartidos con el entrenamiento; el modelo puede haber visto patrones similares en el pretraining.
- Reutilizar las matrices del checkpoint de naming no garantiza conservar todas las puntuaciones previas de naming o Python.
- El modelo editado no supero en modo agente a la finalizacion directa con los mismos pesos; la diferencia a nivel de issue cumple un umbral nominal del 5 % antes de ajustar por experimentos multiples.
- La edicion se limita a una matriz de la capa 23; no hay garantia de generalizacion a otros repositorios, lenguajes o tareas de codigo.
- El alcance del modo agente depende por completo del controlador externo: nombre de fichero, peticion de inspeccion, ejecucion de la herramienta y reintento los gestiona el orquestador, no el modelo.
- Riesgo de alucinacion en expresiones generadas: las expresiones registradas son no confiables y el autor recomienda ejecutar el replay en un entorno Linux desechable con libseccomp.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion independiente no implica respaldo de los autores originales de Qwen.
- Se recomienda conservar el checkpoint original para rollback y validar con entradas propias antes de desplegar.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Naming-Python-Repair-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Checkpoint WSP previo (weight-edited): https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Evidencia pareada y herramientas de replay (en el repo): evidence.zip, REPLAY.md, audit.py, rescore_public.py, comparison.json, wsp.json, LICENSE
