# sachin-uel/retail-cleaner-llama3.2-3b-gguf

## Resumen

`retail-cleaner-llama3.2-3b-gguf` es un ajuste fino (fine-tuning) del modelo Llama 3.2 3B Instruct de Meta, publicado por el usuario de Hugging Face `sachin-uel` y distribuido en formato GGUF para su uso con llama.cpp y Ollama. El nombre sugiere un propósito de limpieza o normalizacion de datos de retail, aunque la model card no documenta explicitamente el dataset ni la tarea exacta de entrenamiento.

El modelo cuenta con 3.212.749.888 parametros en sus pesos completos y un repositorio de 2,0 GB, lo que encaja con una cuantizacion Q4_K_M del checkpoint original de 3B. Se ha entrenado y convertido usando Unsloth, una herramienta que acelera el fine-tuning y la exportacion a GGUF. La model card indica que se ajusto el comportamiento del token BOS para compatibilidad con GGUF.

Su relevancia radica en que permite desplegar un modelo de 3B ajustado en hardware de consumo mediante llama.cpp u Ollama, con una unica variante publicada (Q4_K_M) y un Modelfile de Ollama incluido. No obstante, la ausencia de documentacion sobre datos de entrenamiento, licencia, idiomas y benchmarks limita seriamente su evaluacion para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B: no confirmada en la model card) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado: `Llama-3.2-3B-Instruct.Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3.2, aunque la model card no detalla configuracion de capas, dimensiones ni cabezas. El fine-tuning y la conversion a GGUF se realizaron con Unsloth, que segun la propia card permitio un entrenamiento 2 veces mas rapido.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni hiperparametros del ajuste. El unico detalle tecnico explicito es que se ajusto el comportamiento del token BOS para garantizar compatibilidad con GGUF. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del Hub y su base Llama 3.2 3B Instruct.
- Uso mediante llama.cpp con la opcion `--jinja` para plantillas de chat.
- Despliegue sencillo en Ollama gracias al Modelfile incluido en el repositorio.
- Compatibilidad con endpoints compatibles (etiqueta `endpoints_compatible`).
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Tool calling, function calling y modo agente: no documentados explicitamente; heredados potencialmente de Llama 3.2 3B Instruct, pero no confirmados para este ajuste.
- Capacidades de vision o audio: no disponibles (el modelo es de texto; la referencia a `llama-mtmd-cli` en la card es plantilla generica de Unsloth, no implica multimodalidad).

## Casos de uso

- Limpieza y normalizacion de datos de retail: el nombre del modelo sugiere su uso para depurar registros de productos, categorias o descripciones; se desplegaria en local con llama.cpp procesando lotes de texto y aplicando prompts de normalizacion.
- Procesamiento por lotes en local sin GPU dedicada: al ser un GGUF Q4_K_M de 3B, puede ejecutarse en CPU con llama.cpp para tareas de reescritura o clasificacion de texto a bajo coste.
- Prototipado rapido con Ollama: el Modelfile incluido permite levantar un servidor local en minutos para experimentar con prompts conversacionales sobre datos de retail.
- Asistente conversacional interno de bajo consumo: integrable mediante `llama-cli` o la API de Ollama en herramientas internas donde no se requiere gran precision.
- Filtrado y reformateo de catalogos: uso como paso de preprocesado en pipelines de ingestion de datos antes de cargarlos en un sistema de gestion de inventario.
- Evaluacion comparativa de fine-tunes de 3B: util como referencia para medir el efecto de ajustes especificos de dominio frente al Llama 3.2 3B Instruct base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2-2,5 GB con la cuantizacion Q4_K_M publicada (tamano del repo: 2,0 GB), mas overhead de contexto KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema; tambien A100/H100 si se busca throughput alto.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -hf sachin-uel/retail-cleaner-llama3.2-3b-gguf --jinja`), Ollama (Modelfile incluido), y potencialmente cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| retail-cleaner-llama3.2-3b-gguf | 3,21B | no disponible | GGUF | no disponible | Fine-tune de Llama 3.2 3B con Unsloth, solo Q4_K_M |
| Llama 3.2 3B Instruct (Meta) | 3,21B | 128K (segun Meta) | safetensors, GGUF | Llama 3.2 Community License | Modelo base; documentacion y benchmarks publicos |
| Qwen2.5 3B Instruct | 3,09B | 32K | safetensors, GGUF | Apache 2.0 (variantes) | Alternativa de tamano similar con soporte multilingue documentado |

La comparativa se limita a datos conocidos de los modelos base; no hay benchmarks publicados para este fine-tune concreto que permitan medir su rendimiento frente a ellos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; los derechos derivados de Llama 3.2 dependen de la licencia comunitaria de Meta, pero no se explicita en la card.
- Sin documentacion de datos de entrenamiento: se desconoce el dataset, el dominio exacto y el posible sesgo introducido por el ajuste.
- Riesgo de alucinacion: inherente a un modelo de 3B; mayor en tareas de dominio especifico sin evaluacion publicada.
- Idiomas no documentados: no se garantiza el soporte multilingue del ajuste.
- Contexto no confirmado: aunque Llama 3.2 3B soporta contextos largos, la card no verifica que el fine-tune los preserve.
- Repositorio sin descargas ni likes y creado recientemente: no hay evidencia de uso en comunidad ni validacion externa.
- El ajuste del token BOS puede alterar el comportamiento esperado respecto al modelo original.
- Unica cuantizacion publicada (Q4_K_M): no hay opciones de mayor precision (Q8, FP16) para evaluar perdida de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/sachin-uel/retail-cleaner-llama3.2-3b-gguf
- Unsloth (repositorio): https://github.com/unslothai/unsloth
