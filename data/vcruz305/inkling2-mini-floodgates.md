# vcruz305/inkling2-mini-floodgates

## Resumen

Inkling2-mini-floodgates es un adaptador de decodificacion especulativa autocontenida publicado por el usuario vcruz305 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo de lenguaje completo, sino un conjunto de pesos auxiliares (200 MB en BF16) que implementa la tecnica Floodgates descrita en el paper "Looped Models are Fast Multi-Token Predictors" (arXiv:2611.33896, Suleymanzade et al., 2026). El adaptador combina un modulo LoRA, un router MoE y una cabeza Markov-128 factorizada para predecir varios tokens por paso de decodificacion sin mantener una cache KV de borrador adicional.

El objetivo es acelerar la inferencia del modelo base aprovechando su naturaleza de transformer con bucles (looped transformer): en lugar de entrenar un modelo draft independiente, el adaptador reutiliza las capas internas del propio modelo para generar candidatos que luego se verifican. Esto elimina el coste de memoria de una cache KV separada, algo relevante en despliegues con ventanas de contexto largas o en hardware con VRAM limitada.

El repo tiene un tamano de 0,2 GB, licencia MIT, y esta pensado para integrarse en motores de inferencia mediante la guia ENGINE_INTEGRATION.md del repositorio FLoRa. Su relevancia actual radica en que propone una alternativa ligera a los esquemas clasicos de speculative decoding (modelo draft separado) y a Medusa/EAGLE, con la particularidad de que el borrador se apoya en la estructura recurrente del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificacion especulativa sobre transformer con bucles (looped transformer); LoRA + router MoE + cabeza Markov-128 factorizada |
| Parametros totales | No disponible (el adaptador pesa 200 MB en BF16) |
| Parametros activos | No disponible (el adaptador incluye un router MoE, pero no se especifica el numero de expertos ni los parametros activos) |
| Longitud de contexto | No disponible (heredada del modelo base Inkling-2-Mini, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) + JSON de configuracion |

## Arquitectura y entrenamiento

El adaptador se construye sobre un transformer con bucles (looped transformer), en el que las capas se reutilizan varias veces por token. Floodgates explota esa recurrencia para generar predicciones multi-token: un modulo LoRA inyecta capacidad adicional en las capas del modelo base, un router MoE selecciona dinamicamente que expertos intervienen en cada paso de borrador y una cabeza Markov-128 factorizada modela la dependencia entre tokens candidatos. La configuracion publicada corresponde a 24 capas, draft_topk=4 y k=12, con slot0_clean_bidir y un softcap de 30.0 en la cabeza Markov aplicada tras la correccion.

El entrenamiento del adaptador se realiza con el framework FLoRa, que incluye un planificador de roofline para estimar la viabilidad en funcion del hardware (por ejemplo, unified-273gbs). No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un adaptador de decodificacion, lo habitual es entrenamiento supervisado sobre las salidas del modelo base. La innovacion principal es que el borrador no requiere una cache KV propia (0 B extra de draft KV cache), lo que reduce el coste de memoria frente a esquemas con modelo draft separado.

## Capacidades

- Aceleracion de la decodificacion del modelo base Inkling-2-Mini mediante generacion especulativa multi-token.
- Prediccion de varios tokens por paso con verificacion posterior, sin cache KV de borrador adicional.
- Integracion con motores de inferencia a traves de la guia de integracion del repositorio FLoRa.
- Entrenamiento de adaptadores Floodgates sobre otros transformers con bucles o con depth-skip mediante la herramienta FLoRa.
- Planificacion de viabilidad en hardware concreto mediante el comando `flora plan`.
- No implementa por si mismo generacion de texto, razonamiento, codigo, vision ni tool calling: esas capacidades dependen del modelo base sobre el que se aplica.
- Soporte multilingue: no disponible (depende del modelo base).

## Casos de uso

- Aceleracion de inferencia en produccion: aplicar el adaptador sobre Inkling-2-Mini para reducir el numero de pasos de decodificacion necesarios por token generado, manteniendo la misma calidad de salida tras la verificacion.
- Despliegue en VRAM ajustada: al no necesitar cache KV de borrador (0 B extra), permite activar decodificacion especulativa en GPUs donde un modelo draft separado no cabria junto al modelo principal.
- Servicio de chat con contexto largo: la ausencia de cache adicional evita que el coste de memoria del borrador crezca con la ventana de contexto, algo critico en conversaciones multi-turno extensas.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para comparar Floodgates con Medusa, EAGLE o draft models clasicos sobre una misma base.
- Entrenamiento de adaptadores propios: usar FLoRa para generar variantes Floodgates sobre otros transformers con bucles o depth-skip, planificando antes la viabilidad con `flora plan`.
- Integracion en pipelines de inferencia existentes: seguir ENGINE_INTEGRATION.md para conectar el adaptador a un motor compatible y medir el speedup real en el hardware objetivo.
- Evaluacion de roofline: emplear el planificador de FLoRa para estimar throughput y memoria antes de comprometer hardware, especialmente en configuraciones unified-memory.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: aproximadamente 200 MB en BF16, independiente del contexto gracias a los 0 B de draft KV cache.
- VRAM total: la del modelo base Inkling-2-Mini (no especificada en la informacion) mas los 200 MB del adaptador.
- GPU recomendadas: no disponibles en la informacion; el planificador FLoRa incluye un perfil `unified-273gbs` que sugiere despliegues con memoria unificada de clase 273 GB/s de ancho de banda.
- GPU de consumo: no se especifica si cabe en RTX 4090 u otras consumer; depende del modelo base.
- Opciones de despliegue: motores compatibles segun ENGINE_INTEGRATION.md del repositorio FLoRa; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el objetivo del adaptador es reducir el numero de pasos de decodificacion, pero no se aportan cifras de speedup.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-floodgates | Adaptador de decodificacion especulativa (LoRA + MoE router + Markov-128) | 200 MB BF16 | No disponible | MIT | Hugging Face |
| Medusa | Cabezas de decodificacion especulativa | No disponible | No disponible | No disponible | Repositorios de investigacion |
| EAGLE | Decodificacion especulativa con modelo draft ligero | No disponible | No disponible | No disponible | Repositorios de investigacion |
| Modelo draft separado clasico | Decodificacion especulativa con draft model | Depende del draft | Depende del draft | Depende del draft | Variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a la categoria y al enfoque arquitectonico.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base thinkingmachines/Inkling-2-Mini para funcionar.
- Solo es aplicable a transformers con bucles o depth-skip compatibles con el esquema Floodgates; no se garantiza su uso con arquitecturas densas convencionales.
- El repo registra 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia publica de validacion externa.
- No se especifican los idiomas soportados ni el comportamiento multilingue; depende enteramente del modelo base.
- No hay datos publicados de benchmarks, speedup real ni tasas de aceptacion del borrador.
- Riesgo de alucinacion: heredado del modelo base; la verificacion especulativa preserva la distribucion del modelo, pero no corrige sus sesgos.
- La licencia MIT del adaptador no exime de cumplir la licencia del modelo base, que debe verificarse por separado.
- La integracion en motores de inferencia requiere seguir la guia del repositorio FLoRa; no se documenta soporte nativo en frameworks mainstream.
- El paper de referencia tiene fecha de 2026 y puede no estar ampliamente replicado; conviene validar el speedup en el hardware objetivo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/inkling2-mini-floodgates
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio FLoRa (trainer, planificador y documentacion): https://github.com/vcruz305/FLoRa
- Guia de integracion en motores: https://github.com/vcruz305/FLoRa/blob/main/docs/ENGINE_INTEGRATION.md
- Paper: https://arxiv.org/abs/2611.33896
