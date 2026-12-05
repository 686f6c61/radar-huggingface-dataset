# openamer-max/openamer-max-desktop-adapter

## Resumen

OpenAmer-Max-desktop-adapter es un adaptador LoRA de tipo PEFT publicado por el desarrollador independiente Amer Sacirovic bajo el identificador openamer-max. Se entrena sobre el modelo base Qwen/Qwen2.5-14B-Instruct y forma parte de la familia OpenAmer-Max, concretamente del nivel "desktop" (14,70B). Su proposito es dotar al asistente local OpenAmer de un comportamiento orientado a producto y conversacion en un entorno de escritorio, con enfasis en aleman y bosnio y en un enfoque local-first sin dependencia de la nube.

El adaptador no es directamente ejecutable: debe fusionarse con el modelo base Qwen2.5-14B-Instruct y despues convertirse a GGUF para su despliegue. El repositorio ocupa 0,6 GB y la version ya convertida se distribuye por separado como Q4_K_M de 8,4 GB. La relevancia actual radica en que ejemplifica el patron de adaptadores ligeros sobre modelos abiertos de 14B para asistentes de escritorio con privacidad por diseno, aunque con una validacion muy acotada (un unico conjunto de 45 casos).

La informacion disponible es escasa: no hay datos de composicion del dataset de entrenamiento, numero de tokens, procesos de RLHF/DPO ni resultados de benchmarks estandar como MMLU o HumanEval. La unica metrica publicada es un test interno de preguntas de producto con 44/45 aciertos (97,8 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-14B-Instruct |
| Parametros totales | 14,70B (modelo base); el adaptador LoRA anade un subconjunto reducido de parametros entrenables (no cuantificado en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-14B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado como modelo fusionado aparte (8,4 GB); el adaptador en si se distribuye en safetensors |
| Idiomas soportados | de (aleman), bs (bosnio); la model card menciona 185 idiomas para el conjunto de la familia, no verificado para este adaptador |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en la version fusionada openamer-max-desktop |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre los modulos v_proj, k_proj, up_proj, gate_proj, q_proj, o_proj y down_proj del modelo base Qwen2.5-14B-Instruct. Esta cobertura amplia de modulos (atencion y MLP) indica un ajuste fino relativamente agresivo orientado a modificar tanto la representacion de atencion como las proyecciones feed-forward. El modelo base es un transformer decoder-only de la familia Qwen2.5, con licencia Apache-2.0.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El flujo de despliegue documentado consiste en fusionar el adaptador con la base mediante merge_and_unload, convertir a f16 y cuantizar con llama-quantize a Q4_K_M.

## Capacidades

- Generacion de texto conversacional orientada a asistencia de escritorio.
- Respuesta a preguntas de producto (unico ambito medido, con 44/45 en el conjunto interno).
- Soporte multilingue limitado declarado a aleman y bosnio.
- Integracion con el asistente OpenAmer, que anade 126 herramientas, interfaz de escritorio, entrada de voz y control de navegador (estas capacidades pertenecen a la aplicacion, no al adaptador).
- Ejecucion local sin nube ni API key cuando se usa con Ollama y el modelo convertido.
- No se documentan capacidades de tool calling nativo, agentes multi-paso, vision ni modo de razonamiento extendido para este adaptador concreto.

## Casos de uso

- Asistente de escritorio local para usuarios de habla alemana o bosnia: el adaptador, fusionado con Qwen2.5-14B-Instruct y cuantizado a Q4_K_M, permite ejecutar un asistente conversacional en un equipo de sobremesa sin enviar datos a la nube, lo que encaja con el enfoque local-first del proyecto.
- Atencion al cliente sobre catalogo de productos: el conjunto de evaluacion de preguntas de producto sugiere un ajuste especifico para responder consultas cerradas sobre inventario o caracteristicas, adecuado para bots de preventa internos.
- Despliegue en entornos con requisitos de privacidad: al no requerir API externa, sirve para organizaciones que no pueden usar servicios en la nube para conversaciones con datos sensibles.
- Prototipado rapido de asistentes verticales: al ser un LoRA de 0,6 GB sobre una base abierta, permite iterar sobre el comportamiento conversacional sin reentrenar el modelo completo.
- Integracion en la aplicacion OpenAmer para Windows: el adaptador es el motor del nivel desktop del asistente, por lo que su uso principal es dentro de esa aplicacion con las 126 herramientas integradas.
- Base para ajustes posteriores en aleman o bosnio: el adaptador puede servir como punto de partida para especializaciones adicionales en esos idiomas sobre el mismo modelo base.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Preguntas de producto, conjunto congelado de 45 casos | 44/45 (97,8 %) | Metrica interna del autor; conjunto publicado como openamer-max-benchmark |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica cifra procede de un conjunto propio de 45 casos, sin comparacion con modelos de referencia ni intervalo de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo fusionado en Q4_K_M ocupa 8,4 GB en disco; en GPU se requiere espacio adicional para el contexto y el runtime, por lo que se recomienda al menos 10-12 GB de VRAM para esa cuantizacion.
- En f16 el modelo base de 14,70B requiere aproximadamente 28-30 GB de VRAM, fuera del alcance de GPUs de consumo.
- GPU recomendadas: A100 40GB o H100 para f16; RTX 4090 (24 GB) para Q4_K_M o Q5 con contexto moderado; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizaciones mas agresivas (Q3/Q4), en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para la version fusionada en safetensors; el adaptador PEFT se carga con transformers y peft.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenAmer-Max-desktop-adapter | 14,70B (base) + LoRA r32 | no disponible | Apache-2.0 | safetensors (PEFT) + GGUF Q4_K_M | Adaptador especifico para asistente de escritorio en de/bs |
| Qwen2.5-14B-Instruct (base) | 14,70B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Modelo generalista sin ajuste de producto |
| Adaptadores LoRA comunitarios sobre Qwen2.5-14B | 14,70B (base) | no disponible | variable | safetensors | Sin benchmarks publicados comparables |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- El adaptador no es ejecutable por si solo: requiere fusion con Qwen2.5-14B-Instruct y conversion a GGUF.
- La unica evaluacion publicada es un conjunto interno de 45 casos, sin validacion externa ni comparacion con lineas base; el 97,8 % no es extrapolable a otros dominios.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos, cobertura linguistica real o riesgo de sobreajuste.
- Idiomas declarados limitados a aleman y bosnio; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct, no mitigado de forma documentada.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el proyecto se financia por donaciones.
- La model card incluye enlaces de descarga de un ejecutable de Windows y un QR de PayPal; conviene verificar la procedencia antes de ejecutar binarios de terceros.
- No hay informacion sobre contexto maximo efectivo tras el ajuste ni sobre degradacion con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openamer-max/openamer-max-desktop-adapter
- Modelo fusionado en GGUF: https://huggingface.co/openamer-max/openamer-max-desktop
- Dataset de benchmark: https://huggingface.co/datasets/openamer-max/openamer-max-benchmark
- Repositorio de scripts de evaluacion: https://github.com/openamer-max/models
- Repositorio del proyecto OpenAmer: https://github.com/openamer/openamer
- Descarga del instalador de Windows: https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
