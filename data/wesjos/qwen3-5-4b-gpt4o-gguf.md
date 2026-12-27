# wesjos/Qwen3.5-4B-gpt4o-GGUF

## Resumen

Qwen3.5-4B-gpt4o-GGUF es la distribucion en formato GGUF del modelo afinado wesjos/Qwen3.5-4B-gpt4o, una variante de Qwen3.5-4B (familia Qwen3_5ForCausalLM) ajustada mediante DPO con QLoRA para imitar el estilo de respuesta de GPT-4o. El autor, wesjos, publica builds cuantizados listos para llama.cpp, con cuantizaciones Q8_0, Q5_K_M y Q4_K_M y un proyector multimodal F16 para entrada de imagenes.

El problema que aborda es de estilo y concision: segun la model card, las respuestas son aproximadamente la mitad de largas que las del modelo base, con estructura explicita (encabezados y tablas) y decisiones mas directas ante preguntas ambiguas. El ajuste se hizo sobre 2.866 pares de preferencia (2.284 de entrenamiento), con GPT-4o destilado sin cadena de pensamiento como respuesta elegida y una respuesta de un modelo de 70B mas larga como rechazada.

Es relevante porque ofrece un asistente conversacional de tamano 4B (2,42B parametros no visuales declarados por el autor), con soporte multilingue ingles-chino, salidas estructuradas y capacidad de imagen, desplegable en GPU de consumo mediante llama.cpp. La licencia Apache-2.0 heredada de Qwen/Qwen3.5-4B facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion estandar y Gated DeltaNet (8 capas de atencion estandar + 24 capas Gated DeltaNet, 32 capas MLP) |
| Parametros totales | 4.205.751.296 segun metadatos del Hub; la model card declara 2,42B para Qwen3_5ForCausalLM y 32,46M entrenables (1,32%) en el LoRA |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens declarados en el modelo base; el autor recomienda empezar en 4096-8192 en GGUF por consumo de memoria |
| Tipos de cuantizacion | Q8_0 (4,48 GB), Q5_K_M (3,09 GB), Q4_K_M (2,74 GB); proyector mmproj en F16 (0,67 GB) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp; repo de 12,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (clase Qwen3_5ForCausalLM). La arquitectura combina 8 capas de atencion estandar con 24 capas Gated DeltaNet y 32 capas MLP, un esquema hibrido que reduce el coste de atencion a contextos largos. El ajuste se hizo con DPO y QLoRA, sin SFT previo: cuantizacion 4-bit NF4 con doble cuantizacion y computo en bf16, con los parametros visuales y mtp congelados. El LoRA es de alcance completo (r=16, alpha=32, dropout=0,05, bias=none) y cubre q_proj, k_proj, v_proj, o_proj, in_proj_qkv, in_proj_z, in_proj_b, in_proj_a, out_proj, gate_proj, up_proj y down_proj.

Los datos provienen del dataset wesjos/gpt-4o-distill-clean (v4), con 2.866 pares de preferencia: 2.284 de entrenamiento, 291 de validacion y 291 de prueba. En cada par, la respuesta elegida es texto destilado de GPT-4o sin CoT y la rechazada es una respuesta de un modelo de 70B, mas larga de media; no hay fuga de prompt_id entre particiones. Hiperparametros: loss_type=sigmoid, ref_model=None (adaptador de referencia PEFT), adamw_8bit, gradient checkpointing, beta=0,1, learning rate 5e-5 con decaimiento coseno y 3 pasos de calentamiento, 1 epoca (286 pasos), batch efectivo de 8 (4 x acumulacion 2), max_length=1664 (maximo observado 1591, 0% truncado), truncation_mode=keep_start, semilla 42. Se inyecta enable_thinking=False en la plantilla de chat para que el prompt sea prefijo estricto de la respuesta elegida. Entrenamiento de unos 34,5 minutos con 14,26 GB de VRAM pico en una RTX 4090 de 24 GB, con Transformers, TRL 1.15 y PEFT.

## Capacidades

- Generacion de texto conversacional en ingles y chino con estilo conciso y estructurado (encabezados, tablas).
- Salidas estructuradas (tag structured-output en el Hub).
- Entrada de imagenes mediante el proyector multimodal F16 con llama-mtmd-cli o llama-server (pipeline image-text-to-text).
- Modo de razonamiento desactivado por defecto (enable_thinking=False inyectado en la plantilla).
- Compatible con endpoints (endpoints_compatible en el Hub) y con el servidor HTTP de llama.cpp.
- Plantilla Jinja requerida para aplicar correctamente el estilo conversacional (--jinja).

## Casos de uso

- Asistente de terminal o escritorio: con Q4_K_M (2,74 GB) cabe en portatiles con GPU de 4-8 GB y se ejecuta con llama-cli o llama-server, ofreciendo respuestas breves y estructuradas adecuadas para consultas tecnicas rapidas.
- Procesamiento de imagenes en local: con el archivo F16-mmproj se puede hacer descripcion de capturas, extraccion de texto de documentos escaneados o revision de diagramas usando llama-mtmd-cli, sin coste de API.
- Soporte bilingue ingles-chino: el modelo conserva el estilo en ambos idiomas, por lo que sirve para atencion al cliente o documentacion en equipos que trabajan con proveedores chinos.
- Generacion de respuestas estandarizadas: su tendencia a usar encabezados y tablas lo hace apto para resumenes de tickets, informes breves o fichas estructuradas generadas en pipelines automatizados.
- Prototipado de agentes y tool calling: al ser compatible con plantillas de chat y servidores compatibles con OpenAI (endpoints_compatible), se puede conectar a frameworks de orquestacion para pruebas de bajo coste en GPU unica.
- Evaluacion de tecnicas de alineacion: al publicarse el dataset de pares DPO y los hiperparametros, sirve como referencia reproducible para investigar destilacion de estilo con QLoRA en hardware de consumo.
- Clasificacion y extraccion multimodal en entornos con requisitos de privacidad: el despliegue local con llama-server (puerto 8080) evita enviar imagenes a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 3 GB para Q4_K_M, 3,3 GB para Q5_K_M y 4,7 GB para Q8_0, mas cache KV proporcional al contexto; el proyector mmproj anade 0,67 GB si se usa entrada de imagen.
- GPU recomendadas: RTX 4090 de 24 GB (usada en el entrenamiento, con 14,26 GB de pico), A100 y H100 para cargas concurrentes o contextos largos; cualquier GPU consumer con 6 GB o mas puede ejecutar Q4_K_M.
- Cabe en GPU de consumo: si, en GTX 1660/RTX 2060 (6 GB) con Q4_K_M a contextos moderados; en RTX 3060/4060 (8-12 GB) con Q5_K_M o Q8_0 sin problema.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama-mtmd-cli), llama-cpp-python; el repositorio no publica builds para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor recomienda iniciar con contexto de 4096-8192 tokens; el coste de memoria crece con el contexto aunque el modelo base declare 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen3.5-4B-gpt4o-GGUF | 4,21B (2,42B no visuales) | 262.144 declarados; 4096-8192 recomendados en GGUF | DPO/QLoRA sobre Qwen3.5-4B para estilo GPT-4o | Apache-2.0 | GGUF en el Hub |
| Qwen/Qwen3.5-4B | 2,42B (segun la model card del autor) | 262.144 | Modelo base | Apache-2.0 | Pesos safetensors |
| wesjos/Qwen3.5-4B-gpt4o | No disponible | No disponible | Modelo de origen sin cuantizar | Apache-2.0 | Pesos en el Hub |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste es solo de estilo (DPO sin SFT) con 2.284 pares de entrenamiento; no mejora capacidades de razonamiento, matematicas ni codigo respecto al base.
- Riesgo de alucinacion inherente a modelos de 2-4B sin evaluacion publicada; no hay benchmarks que respalden fiabilidad en tareas de conocimiento.
- Solo soporta ingles y chino; no hay datos de calidad en castellano.
- La cuantizacion degrada primero las builds mas pequenas: si Q4_K_M pierde matiz en estructura o tono, el autor recomienda subir a Q5_K_M o Q8_0.
- El estilo depende de aplicar correctamente la plantilla Jinja (--jinja); un prompt sin plantilla puede producir salidas fuera de estilo.
- El modo de pensamiento esta desactivado en el entrenamiento (enable_thinking=False); el comportamiento con razonamiento activado no esta documentado.
- La longitud de contexto efectiva en GGUF esta limitada por la memoria; contextos de 262.144 tokens no son practicables en hardware de consumo.
- Aunque la licencia es Apache-2.0, se hereda del base y el dataset de destilacion de GPT-4o puede acarrear consideraciones legales para uso comercial en algunas jurisdicciones; no hay dictamen del autor al respecto.
- Los metadatos del Hub listan 4,21B parametros totales frente a los 2,42B declarados en la model card para Qwen3_5ForCausalLM; no hay explicacion publicada de la discrepancia.
- Repositorio con 1 like y 3.882 descargas: no existe evidencia de comunidad o validacion independiente.

## Enlaces

- Modelo GGUF: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-GGUF
- Modelo base afinado: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o
- Dataset: https://huggingface.co/datasets/wesjos/gpt-4o-distill-clean
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Demo: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o/resolve/main/demo.jpg
- Repositorio llama.cpp (herramientas usadas): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible
