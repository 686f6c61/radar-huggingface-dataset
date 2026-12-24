# SZLHOLDINGS/salad-ring-v2

## Resumen

salad-ring-v2 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B, orientado a generacion de texto. El repositorio contiene unicamente los pesos del adaptador en formato safetensors, distribuidos en los subdirectorios `checkpoint-200/` y `final/`, con un tamano total de 1,2 GB. La model card lo etiqueta como artefacto historico ya superado por una linea posterior del mismo autor.

El modelo no aporta arquitectura propia: hereda la del transformer Qwen3-1.7B (decodificador denso de 1,7 mil millones de parametros) y aplica un ajuste fino de bajo rango mediante PEFT. El unico registro de inferencia publicado es una generacion de prueba ejecutada en CPU el 8 de diciembre de 2026, cuyo resultado fue la cadena "operational" precedida de etiquetas think vacias.

Su relevancia practica es muy limitada: cero descargas, cero likes y ausencia de benchmarks o datos de entrenamiento. Resulta util principalmente como ejemplo de adaptador PEFT con subcarpetas y como referencia interna de trazabilidad del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-1.7B) con adaptador PEFT/LoRA |
| Parametros totales | 1,7B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la del modelo base Qwen3-1.7B no se detalla) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT, subcarpetas `checkpoint-200/` y `final/`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador de bajo rango (PEFT) montado sobre Qwen/Qwen3-1.7B. No se publica informacion sobre el rango LoRA, los modulos objetivo, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card solo indica que fue entrenado dentro del "estate" de SZLHOLDINGS y que fue auditado el 6 de diciembre de 2026 (147 ficheros en el repositorio, 41 ficheros de pesos, 0 descargas en el momento de la auditoria).

Como innovacion tecnica, lo unico documentado es la organizacion del repositorio: el adaptador no esta en la raiz, sino en subcarpetas, y debe cargarse indicando `subfolder="final"` o `subfolder="checkpoint-200"` con `PeftModel.from_pretrained`. La model card contiene ademas una inconsistencia: una seccion posterior sugiere cargar el modelo base `Qwen/Qwen3.5-9B`, mientras que el metadato `base_model` y el quickstart verificaron `Qwen/Qwen3-1.7B`. Debe prevalecer el id registrado en `adapter_config.json`.

## Capacidades

- Generacion de texto autocorregresiva mediante el modelo base Qwen3-1.7B.
- Modo de razonamiento con etiquetas think, aunque la unica muestra publicada devuelve etiquetas think vacias seguidas de la palabra "operational".
- Capacidades multilingues y de codigo: no disponibles de forma especifica para este adaptador (dependen del modelo base, no documentadas aqui).
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de adaptadores PEFT en pipelines de transformers: el repositorio sirve como ejemplo funcional de carga con subcarpeta (`subfolder="final"`) y de integracion con `PeftModel`, util para depurar cargadores propios.
- Verificacion de infraestructura de inferencia: el quickstart se ejecuto en CPU con `bfloat16` y produjo una generacion valida, por lo que puede usarse como prueba de humo (smoke test) de entornos sin GPU.
- Reproduccion de trazabilidad interna: la model card documenta recibos de auditoria y escaneo de secretos, adecuado para organizaciones que necesitan registrar procedencia de artefactos.
- Ajuste fino incremental sobre Qwen3-1.7B: al ser un adaptador LoRA, puede combinarse o sustituirse por otros adaptadores en el mismo base sin duplicar los 1,7B de parametros.
- Prototipado de bajo coste en memoria: cargar base + adaptador en CPU o en una GPU consumer permite experimentar con generacion de texto sin infraestructura dedicada.
- Docencia y formacion en PEFT: el caso ilustra los errores tipicos de estructura de repositorio (pesos fuera de la raiz) y de coherencia entre `base_model` y la documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un modelo denso de 1,7B en `bfloat16` requiere del orden de 3,4 GB solo para pesos, mas memoria para el adaptador y la cache KV (estimacion no publicada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU consumer: el modelo base de 1,7B es compatible con GPU consumer de 8 GB o mas en `bfloat16`; el quickstart del autor se ejecuto en CPU, lo que confirma viabilidad sin GPU.
- Opciones de despliegue: transformers + peft (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT en safetensors no hay GGUF publicado.
- Latencia y throughput: no disponibles. Unica evidencia: generacion completada en CPU con recibo de 2026-12-08T03:08:31Z.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-ring-v2 (adaptador sobre Qwen3-1.7B) | 1,7B base + adaptador | no disponible | sin benchmarks | apache-2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | no disponible | no disponible en esta ficha | modelo publico de referencia |
| Otros adaptadores PEFT sobre Qwen3-1.7B | variable | variable | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Estado declarado por el autor: artefacto historico y superado ("historical/superseded frontier artifact"); no se recomienda para uso en produccion.
- Cero descargas y cero likes: no existe validacion externa de calidad.
- La unica salida publicada ("operational" con etiquetas think vacias) sugiere un ajuste muy limitado o de proposito interno; no hay evidencia de calidad en tareas reales.
- Inconsistencia documental: una seccion de la model card referencia `Qwen/Qwen3.5-9B` como base, frente a `Qwen/Qwen3-1.7B` en los metadatos y el quickstart; verificar `adapter_config.json` antes de cargar.
- Los pesos no estan en la raiz del repositorio: una carga sin `subfolder` falla.
- Riesgo de alucinacion: no evaluado ni documentado.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue del adaptador.
- Licencia apache-2.0 declarada, pero las condiciones del modelo base deben verificarse por separado antes de uso comercial.
- Los resultados de busqueda web asociados a la consulta (Alcohol Monitoring Systems / SCRAM Systems) no guardan relacion con este modelo y no aportan informacion tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-ring-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Registros de auditoria citados por el autor: https://huggingface.co/SZLHOLDINGS/wave-logs
- Codigo fuente del autor: https://github.com/szl-holdings
