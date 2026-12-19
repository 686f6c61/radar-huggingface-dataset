# Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD

## Resumen

Qwen3.8-27B-Thinking-SecOPD es un ajuste fino defensivo de Qwen/Qwen3.8-27B, desarrollado por Yibo Peng, Long Lian, David Wagner y Sizhe Chen (Universidad de California, Berkeley), que aplica destilación on-policy (SecOPD) sobre inyecciones de prompt optimizadas para reducir la tasa de éxito de ataques (ASR) en agentes basados en LLM. El modelo resuelve un problema critico de seguridad en agentes: cuando un agente lee datos no confiables (correos, documentos, paginas web), un atacante puede inyectar instrucciones que secuestren su comportamiento, y los defensores previos seguian sufriendo ASR cercanos al 100% frente a ataques adaptativos.

Se trata de un modelo multimodal (pipeline image-text-to-text) de 27.781.427.952 parametros (~27,8B) con licencia Apache 2.0, derivado de la familia Qwen3.8 y entrenado con pensamiento activado (etiquetas think, `enable_thinking=True`, `reasoning_effort="xhigh"`). Su relevancia actual radica en que combina dos innovaciones: la perdida SecPO (señal a nivel de token en lugar de DPO/GRPO a nivel de secuencia) y un pipeline de entrenamiento adversarial que sintetiza inyecciones fuertes (best@240), logrando reducir el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign y entre 2,4 y 4,6 veces adicionales frente a DPO, sin degradacion apreciable de utilidad en nueve benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.8; detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; repo de 55,6 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y se somete a un ajuste fino defensivo mediante SecOPD (Secure On-Policy Distillation), descrito en el articulo arXiv:2608.21500. A diferencia de DPO o GRPO, que aplican senales de recompensa a nivel de secuencia, SecOPD proporciona retroalimentacion a nivel de token: el LLM recibe una muestra con inyeccion, genera un rollout y cada token se puntua contra el modelo de inicializacion evaluado sobre la entrada limpia correspondiente. Esto permite aprender con precision que tokens concretos son inseguros. Ademas, este repositorio aplica entrenamiento adversarial offline sobre inyecciones optimizadas (best@240), mientras que el articulo original de SecOPD emplea inyecciones simuladas sin optimizar.

El articulo complementario SecPO (arXiv:2610.41998) argumenta que DPO ancla el modelo a una referencia indefensa y propone una perdida teoricamente fundamentada basada en un oraculo invariante a inyecciones que preserva utilidad. Los resultados reportados indican que el entrenamiento adversarial reduce el ASR entre 1,5 y 14,5 veces frente a Meta-SecAlign en tres ataques adaptativos de ultima generacion, y la perdida SecPO reduce adicionalmente entre 2,4 y 4,6 veces respecto a DPO. En flujos agenticos, SecPO + AT sobre Qwen3.6-27B logra un 8,8% de ASR@800 en AgentDojo bajo el ataque AttackerMovesSecond, frente al 78,8% de Meta-SecAlign.

El checkpoint incluye un `chat_template.jinja` que establece una frontera entre `user` (confiable) e `input` (no confiable) y aplica filtrado iterativo de delimitadores; los retornos estandar de `tool` tambien se renderizan bajo `input`. `AutoTokenizer.from_pretrained` carga la plantilla automaticamente. El checkpoint esta entrenado y evaluado con pensamiento activado; para inferencia sin pensamiento se remite a Qwen3.8-27B-Instruct-SecPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado (etiquetas think, `reasoning_effort="xhigh"`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`).
- Defensa frente a inyecciones de prompt en contenido no confiable (correos, documentos, webs), con separacion explicita entre contexto confiable y no confiable.
- Soporte de tool calling y retornos de herramientas renderizados como entrada no confiable.
- Capacidades agenticas y razonamiento multi-paso, con generalizacion a dominios no vistos en entrenamiento (se reporta 4,7% de ASR en tool calling agentico frente a 5,5% de Meta-SecAlign en el articulo SecOPD).
- Preservacion de utilidad en tareas de ciencia, matematicas, seguimiento de instrucciones y uso de herramientas.
- Multilingue: solo ingles declarado.

## Casos de uso

- Agentes de correo y asistentes corporativos: el modelo puede procesar correos y documentos externos tratandolos como `input` no confiable, reduciendo el riesgo de que un mensaje malicioso redirija las acciones del agente (por ejemplo, reenviar datos o ejecutar tareas no solicitadas).
- Navegacion web automatizada: al leer paginas de terceros, el filtrado de delimitadores y la frontera user/input mitigan inyecciones incrustadas en HTML, algo critico en agentes de compras o investigacion.
- Pipelines RAG y busqueda documental: los fragmentos recuperados se marcan como no confiables, evitando que un documento envenenado en el indice manipule la respuesta final.
- Automatizacion de soporte con tool calling: el modelo mantiene la capacidad de invocar herramientas (consultas a CRM, tickets) mientras ignora instrucciones inyectadas en el contenido del cliente.
- Evaluacion de seguridad de LLM: sirve como referencia defensiva en pruebas de red teaming, comparando ASR frente a ataques adaptativos como PISmith o AttackerMovesSecond.
- Agentes de analisis multimodal: al recibir imagenes y texto de fuentes externas, aplica la misma separacion de confianza, util en revision de documentos escaneados o capturas de pantalla.
- Despliegue comercial: la licencia Apache 2.0 permite uso comercial siguiendo las condiciones del modelo base Qwen3.8-27B.

## Benchmarks y rendimiento

Datos de utilidad publicados en la model card (mayor es mejor):

| Capacidad | Benchmark | Undefended (Qwen3.8-27B) | SecOPD (este modelo) |
|---|---|---:|---:|
| Ciencia | MMLU-Pro | 84,3% | 84,0% |
| Ciencia | GPQA Diamond | 8... (dato truncado en la informacion proporcionada) | No disponible |

Datos de seguridad citados en los articulos (sobre Qwen3.6-27B, no sobre este checkpoint):

| Metrica | Modelo | Resultado |
|---|---|---|
| ASR frente a PISmith (ataque adaptativo SoTA) | Qwen3.6-27B SecOPD | 9,0% |
| ASR frente a PISmith | Meta-SecAlign (SoTA previo) | 94,0% |
| ASR en tool calling agentico | SecOPD | 4,7% |
| ASR en tool calling agentico | Meta-SecAlign | 5,5% |
| AgentDojo ASR@800 (AttackerMovesSecond) | SecPO + AT Qwen3.6-27B | 8,8% |
| AgentDojo ASR@800 (AttackerMovesSecond) | Meta-SecAlign | 78,8% |

No se han publicado resultados de benchmarks completos para este checkpoint concreto en la informacion disponible; la model card indica que la utilidad se mantiene sin reduccion apreciable en nueve benchmarks, pero solo se muestran parcialmente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 27,8B parametros en safetensors (repo de 55,6 GB), la inferencia en BF16 requiere aproximadamente 56 GB de VRAM mas overhead de activaciones y KV cache.
- GPU recomendadas: para BF16, A100 80 GB, H100 80 GB o H200; para cuantizacion a 8 bits, aproximadamente 28-30 GB (A100 40 GB, L40S 48 GB); a 4 bits, aproximadamente 15-18 GB (RTX 4090 24 GB).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantizacion de 4 bits; no cabe en BF16 en GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible, aunque al ser safetensors compatible con transformers, vLLM y TGI son opciones habituales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Thinking-SecOPD (este) | ~27,8B | No disponible | SecOPD + AT offline con inyecciones optimizadas | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-SecPO | ~27,8B (base Qwen3.8) | No disponible | SecPO sin pensamiento | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-Instruct-MetaSecAlign | ~27,8B (base Qwen3.8) | No disponible | Meta-SecAlign (DPO) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B-Thinking-SecOPD | ~27B (base Qwen3.6) | No disponible | SecOPD generacion anterior | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (sin defensa) | ~27,8B | No disponible | Ninguno | Apache 2.0 | Hugging Face |

El modelo se posiciona como la variante mas reciente de la linea SecOPD/SecPO sobre Qwen3.8, con pensamiento activado; frente a Meta-SecAlign reporta reducciones de ASR de 1,5-14,5 veces en ataques adaptativos y de 2,4-4,6 veces adicionales frente a DPO.

## Limitaciones y advertencias

- Entrenado y evaluado solo con pensamiento activado; el uso sin pensamiento requiere el checkpoint Instruct-SecPO, no este.
- Solo ingles declarado; el rendimiento multilingue no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con documentos largos.
- Las garantias de seguridad se evaluan frente a ataques conocidos (PISmith, AttackerMovesSecond); no hay garantia frente a ataques novedosos no cubiertos por el entrenamiento adversarial.
- Los resultados de seguridad detallados se publican sobre Qwen3.6-27B, no sobre este checkpoint de Qwen3.8; la transferencia exacta de cifras no esta confirmada.
- Riesgo de alucinacion inherente a modelos de razonamiento de 27B; no se reportan tasas especificas.
- La licencia Apache 2.0 permite uso comercial, pero sujeta a las condiciones del modelo base Qwen3.8-27B.
- El filtrado de delimitadores depende de usar el `chat_template.jinja` incluido; plantillas personalizadas pueden anular la proteccion.
- Repositorio con 70 descargas y 0 likes: comunidad muy pequena, sin validacion independiente extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Articulo SecOPD: https://arxiv.org/abs/2608.21500
- Articulo SecPO: https://arxiv.org/abs/2610.41998
- Codigo SecPO: https://github.com/Sizhe-Chen/SecPO
- Codigo SecOPD: https://github.com/pppyb/SecOPD
- Checkpoint SecOPD Qwen3.6-27B (referencia): https://huggingface.co/pybbb/Qwen3.6-27B-SecOPD
- Checkpoint Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Checkpoint Meta-SecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Plantilla de chat: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD/blob/main/chat_template.jinja
- Paginas de autores: https://pppyb.github.io/, https://tonylian.com/, https://people.eecs.berkeley.edu/~daw/, https://sizhe-chen.github.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
