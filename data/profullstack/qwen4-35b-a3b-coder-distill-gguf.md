# profullstack/Qwen4-35B-A3B-Coder-Distill-GGUF

## Resumen

Qwen4-35B-A3B-Coder-Distill-GGUF es un repositorio de cuantizacion GGUF publicado por el usuario profullstack que empaqueta en un unico archivo el fine-tune de codigo `banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF` (cuantizacion Q4_K_M) sobre el modelo base `Qwen/Qwen4-35B-A3B`. El objetivo principal no es entrenar un modelo nuevo, sino resolver un problema de empaquetado: el GGUF upstream se distribuye sin la tabla de embeddings por capa n-gram (`per_layer_token_embd.weight`, tambien llamada tabla "engram" o PLE) que Qwen4 espera cargar desde un segundo archivo mediante `--ple` en llama.cpp, algo que Ollama no soporta. Este repositorio reinserta esa tabla en formato Q5_0, tomada del blob oficial `qwen4:35b-a3b-q4_K_M` de Ollama, para producir un GGUF autocontenido ejecutable directamente con `ollama run`.

El modelo subyacente es un mixture-of-experts (MoE) de 35B parametros totales y aproximadamente 3B activos, con arquitectura `qwen4exp` y una ventana de contexto que la model card no explicita. El fine-tune se realizo con una LoRA de rango 32 en precision BF16 sobre modulos de atencion, GatedDeltaNet y expertos compartidos, con los routers congelados, entrenada durante una epoca sobre 400 trayectorias de codigo y depuracion de hasta 4.096 tokens. Es relevante ahora porque permite desplegar un modelo de codigo MoE de 35B en Ollama sin necesidad de gestionar archivos auxiliares, aunque se trata de un modelo experimental sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con GatedDeltaNet (identificador de arquitectura GGUF: `qwen4exp`) |
| Parametros totales | 35B (56.376.690.560 parametros segun metadatos del Hub para los pesos completos) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (tensores base) y Q5_0 (tabla `per_layer_token_embd.weight`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico autocontenido para Ollama) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un mixture-of-experts con 35B parametros totales y aproximadamente 3B activos, que combina mecanismos de atencion con modulos GatedDeltaNet y expertos compartidos. Una particularidad de Qwen4 es su tabla de embeddings por capa n-gram (`per_layer_token_embd.weight`), una tabla PLE que en llama.cpp se carga desde un archivo separado mediante la opcion `--ple`. El fine-tune upstream no modifica esa tabla.

El fine-tune de codigo se realizo con una LoRA de rango 32 en BF16 aplicada sobre los modulos de atencion, GatedDeltaNet y expertos compartidos, manteniendo los routers congelados. Se entreno durante una epoca sobre 400 trayectorias de codigo y depuracion con una longitud maxima de 4.096 tokens, y se fusiono en el backbone GGUF de Unsloth. Segun la model card upstream, las trazas de entrenamiento se recogieron de un modelo asistente propietario. Este repositorio no reentrena ni evalua el modelo: copia byte a byte los 911 tensores, metadatos y plantilla de chat del Q4_K_M upstream (revision `d08636e`) y anade la tabla PLE en Q5_0 procedente del blob oficial de Ollama, de modo que la lista de tensores y formas coincide con el `qwen4:35b-a3b-q4_K_M` oficial. No incluye proyector de vision, por lo que es un modelo solo de texto.

## Capacidades

- Generacion de texto y codigo, con enfasis en tareas de programacion y depuracion segun el dataset de fine-tune.
- Razonamiento multi-paso y conversaciones multi-turno (etiqueta `conversational` en el Hub).
- Tool calling mediante el formato nativo `<tool_call>` de Qwen4.
- Soporte de agentes y function calling a traves del formato nativo de herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin capacidades de vision, audio ni modo de razonamiento explicito documentado.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el ecosistema Ollama.

## Casos de uso

- Asistente de codigo en local con Ollama: el archivo unico permite ejecutar `ollama run hf.co/profullstack/Qwen4-35B-A3B-Coder-Distill-GGUF:Q4_K_M` sin configurar archivos PLE adicionales, ideal para entornos de desarrollo donde no se puede usar llama.cpp con `--ple`.
- Depuracion de codigo en pipelines de CI/CD: el modelo esta ajustado sobre trayectorias de depuracion y puede integrarse como paso de revision automatica de errores en pull requests mediante su soporte de tool calling.
- Generacion de codigo asistida en IDE: con aproximadamente 3B parametros activos, la inferencia MoE es mas ligera que la de un modelo denso de 35B, lo que reduce la latencia en autocompletado y sugerencias.
- Agentes de programacion con function calling: el formato nativo `<tool_call>` permite conectar el modelo a herramientas como ejecutores de tests, linters o APIs de repositorios.
- Despliegue en nodos de proveedor Infernet/c0mpute: la model card indica que los nodos con 48 GB o mas de VRAM sirven este modelo, encajando en infraestructura de inferencia distribuida.
- Prototipado de asistentes conversacionales tecnicos: la plantilla de chat incluida y la etiqueta `conversational` permiten montar un chatbot de soporte tecnico sobre Ollama sin ajuste adicional.
- Evaluacion experimental de modelos MoE de codigo: util para investigadores que quieran comparar el fine-tune frente al Qwen4 base en tareas de programacion, dado que comparte arquitectura y cuantizacion con el modelo oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card upstream indica explicitamente que no publica benchmarks y que el modelo debe tratarse como experimental.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 36 GB para los pesos en Q4_K_M, mas overhead de contexto y KV cache; la model card indica que Infernet solo lo carga en nodos GPU con 48 GB o mas de VRAM.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB o cualquier GPU con 48 GB o mas de VRAM.
- No cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) en Q4_K_M completo; requeriria cuantizaciones mas agresivas no publicadas en este repositorio.
- Opciones de despliegue: Ollama 0.40.21 o superior (metodo principal documentado), llama.cpp (con soporte de la arquitectura `qwen4exp` y carga de PLE), y nodos Infernet/c0mpute.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Coder-Distill-GGUF (este) | 35B totales, ~3B activos | No disponible | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Pesos en Hugging Face |
| banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF (upstream) | 35B totales, ~3B activos | No disponible | Apache-2.0 | GGUF en Hugging Face, requiere `--ple` en llama.cpp |
| qwen4:35b-a3b-q4_K_M (Ollama oficial) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Ollama, sin fine-tune de codigo |

La diferencia clave frente al upstream es el empaquetado de la tabla PLE en el mismo archivo, que habilita Ollama; frente al modelo oficial de Ollama, incorpora el fine-tune de codigo y depuracion. El rendimiento comparado no esta disponible porque ninguno de los modelos publica benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin benchmarks publicados; no hay evidencia cuantitativa de su calidad frente al base.
- El fine-tune se entreno con solo 400 trayectorias de hasta 4.096 tokens, lo que limita la cobertura de tareas y la longitud de contexto efectiva en codigo.
- Las trazas de entrenamiento provienen de un modelo asistente propietario segun el upstream; las implicaciones de licencia de esas trazas no estan cubiertas por este repositorio.
- No es un modelo oficial de Anthropic, Alibaba Qwen ni Ollama; la model card declara explicitamente que no esta afiliado ni respaldado por esas entidades.
- Solo texto: no incluye proyector de vision.
- Longitud de contexto no disponible, lo que dificulta planificar tareas de repositorios grandes.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingue fuera del ingles.
- Requiere Ollama 0.40.21 o superior y alrededor de 36 GB de pesos, lo que excluye GPUs de consumo de 24 GB.
- Riesgo de alucinacion en codigo no evaluado; conviene validar las salidas con tests antes de integrarlas en produccion.
- La licencia Apache-2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento upstream introduce incertidumbre que conviene revisar antes de un despliegue comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/profullstack/Qwen4-35B-A3B-Coder-Distill-GGUF
- Fine-tune upstream: https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- c0mpute: https://c0mpute.com
- Infernet: https://infernetprotocol.com
