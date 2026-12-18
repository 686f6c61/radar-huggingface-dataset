# staccs/flint-v1.1-Qwencoin

## Resumen
staccs/flint-v1.1-Qwencoin es un checkpoint derivado de RecursiveSI/flint-v1.1, publicado por el usuario staccs en Hugging Face bajo la etiqueta "open bake". El autor lo describe explicitamente como un "bake abierto" y aclara que no es Qwencoin ni Leanify: el circuito que supuestamente debia incorporar no esta probado en los pesos de este commit. La model card funciona mas como una lista de tareas pendientes y una puerta de validacion (gate) que como una ficha de capacidades.

El repositorio ocupa 82,6 GB y contiene pesos en safetensors bfloat16 (74,11 GiB repartidos en 15 ficheros) con 39.785.287.456 parametros totales segun los metadatos del Hub. La familia declarada es FlintForCausalLM (model_type: flint), pero no se documenta arquitectura interna, datos de entrenamiento ni contexto. El propio autor reconoce que no se ha ejecutado una carga completa con el loader estandar y que la fila critica del gate (forward-reads-circuit) falla.

Su relevancia es limitada y de caracter experimental: sirve como ejemplo de publicacion de pesos sin validacion tecnica completa, y advierte a desarrolladores e investigadores de que un repositorio en Hugging Face no garantiza que el modelo funcione ni que las afirmaciones de su model card esten respaldadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlintForCausalLM (model_type: flint); arquitectura interna no disponible |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | solo safetensors bfloat16; no hay GGUF ni cuantizaciones en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 74,11 GiB en 15 ficheros; tamano total del repo 82,6 GB |

## Arquitectura y entrenamiento
La model card identifica la familia como FlintForCausalLM (model_type: flint) y menciona que el modelo base es RecursiveSI/flint-v1.1. No se aportan datos sobre el numero de capas, dimensiones, tipo de atencion, composicion del dataset, numero de tokens de entrenamiento ni si se aplico RLHF o DPO. Tampoco se documenta el proceso de "bake" mas alla de referencias a componentes denominados SHA-256, QWork/1 y Leanify/1, cuyo contenido tensorial no se describe ni se verifica.

El autor indica que el checkpoint se construyo sin conversion aprobada de esta familia y que no se ha ejecutado una carga completa con el loader estandar (no existe STOCK-LOAD.json). La fila `forward-reads-circuit` del gate figura como fallida porque el checkpoint no contiene un mapa de pesos y "una construccion que no produjo tensores no es un bake". Se menciona tambien un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.

## Capacidades
- Generacion de texto: el pipeline declarado es text-generation, pero no hay evidencia de que el checkpoint cargue o genere correctamente.
- Razonamiento, codigo, matematicas, vision o audio: no disponible; no se documentan capacidades especificas.
- Tool calling: la model card menciona un "tool slot" nativo con sintaxis qwen_hermes/qwen_hermes_json (`<tool_call>{"name":...,"arguments":...}</tool_call>`), pero el propio autor lo lista como trabajo pendiente (`tool-slot`), no como capacidad operativa.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no disponible; los idiomas no estan declarados.
- Modo thinking: no disponible; no hay plantilla de chat upstream ("Chat template: none upstream").
- Capacidades especiales declaradas pero no verificadas: ejecucion de SHA-256, QWork/1 y Leanify/1 dentro del modelo; todas figuran como pendientes o fallidas en el gate.

## Casos de uso
- Auditoria de repositorios de modelos: util como caso practico para ensenar a distinguir una model card con afirmaciones no verificadas de un checkpoint realmente validado. El gate publico del autor permite revisar fila por fila que pruebas faltan.
- Estudio de publicaciones "open bake": permite analizar el patron de repositorios que se publican antes de superar sus propias pruebas de conformidad, con ficheros de conformidad ausentes (SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json, NODE-CONFORMANCE.json).
- Pruebas de infraestructura de carga: con 74,11 GiB en bfloat16, el checkpoint puede servir para probar pipelines de descarga, verificacion de integridad y carga en nodos con 128 GB de memoria unificada (Strix Halo), aunque no hay evidencia de generacion correcta.
- Investigacion sobre integracion de kernels en pesos: el trabajo pendiente describe como colocar tensores de circuitos en una ruta residual no enrutada de un MoE, lo que puede interesar a quien estudie tecnicas de "baking" de funciones en modelos.
- Base para experimentos de tool calling: si se completara el `tool-slot`, el modelo emitiria llamadas en sintaxis qwen_hermes; hoy es solo un objetivo declarado, no una capacidad utilizable.
- Referencia negativa en formacion: sirve para ilustrar por que no deben desplegarse en produccion checkpoints sin pruebas de carga completas ni resultados de benchmarks.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 74,33 GiB en bfloat16 (pesos 74,11 GiB mas overhead); no hay versiones cuantizadas en el repositorio.
- GPU de 24 GB (por ejemplo, RTX 4090): no cabe, segun la propia tabla del autor.
- GPU de 36 GB: no cabe.
- Memoria unificada de 128 GB (Strix Halo): el autor indica que si cabe.
- GPU de datacenter (A100 80 GB, H100 80 GB): no se confirma en la informacion; con 74,33 GiB el margen en 80 GB es muy ajustado y no hay datos de latencia ni throughput.
- Opciones de despliegue: transformers y vLLM con safetensors, segun la model card. No hay GGUF ni soporte documentado para llama.cpp u Ollama.
- ROCm, MLX y MPS (TensorFold): anunciados como "coming", con PRs abiertos y sin ningun token generado desde ningun checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado documentado | Disponibilidad |
|---|---|---|---|---|---|
| staccs/flint-v1.1-Qwencoin | 39,79 B | no disponible | apache-2.0 | Gate con filas pendientes y fallidas; sin carga completa verificada | Hugging Face, safetensors bfloat16 |
| RecursiveSI/flint-v1.1 (base) | no disponible | no disponible | no disponible | Modelo base declarado; el autor lo referencia como metadatos remotos sin bytes locales para comparar | Hugging Face |
| Alternativas de ~40 B | no disponible | no disponible | no disponible | No se identifican comparables fiables en la informacion proporcionada | no disponible |

No se dispone de datos suficientes para comparar rendimiento con modelos de la misma categoria; la informacion disponible no incluye benchmarks ni especificaciones de contexto.

## Limitaciones y advertencias
- El propio autor declara que el circuito no esta probado en los pesos de este commit y que la fila `forward-reads-circuit` del gate falla.
- No existe evidencia de que el checkpoint cargue correctamente con el loader estandar (sin STOCK-LOAD.json) ni de que genere texto; no hay plantilla de chat upstream.
- No hay ficheros de conformidad (SHA256, LEANIFY, NODE) ni manifiesto de circuitos; el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- Las afirmaciones de la model card anterior (circuitos generados, SHA-256 o Leanify en los pesos) estan retiradas para este commit.
- Riesgo de alucinacion y sesgos: no se han documentado, pero la ausencia de evaluacion impide descartarlos.
- Idiomas y contexto: no disponibles, lo que impide planificar su uso multilingue o con ventanas largas.
- Licencia apache-2.0 en el repositorio, con la advertencia del autor de que se preservan los terminos de la licencia upstream, cuyo texto no aparece completo en la informacion disponible.
- No apto para produccion: no hay benchmarks, no hay pruebas de carga y el tamano en bfloat16 exige hardware de al menos 128 GB de memoria unificada o GPUs de gran capacidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/staccs/flint-v1.1-Qwencoin
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Sitio del autor (radio y reproductor): https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Nota: los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas (BoardGameGeek, sticcy.cc, Amazon) y no guardan relacion con este modelo.
