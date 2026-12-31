# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es un modelo de lenguaje de 1.720.574.976 parametros (aproximadamente 1,7B) distribuido en formato GGUF por el usuario reaperdoesntknow. Segun la model card, se ha afinado y convertido a GGUF con Unsloth, y las etiquetas del repositorio lo vinculan a la familia Qwen3, a llama.cpp y a un uso orientado a agentes ("Agentic").

El modelo se plantea como una opcion compacta para inferencia local con llama.cpp, con ficheros cuantizados Q4_K_M, Q6_K y Q8_0, lo que permite ejecutarlo en equipos de consumo. El repositorio acumula 4.427 descargas y el identificador incluye la referencia TKD, sin que la model card detalle el procedimiento de entrenamiento ni los datos utilizados.

Es relevante ahora porque los modelos de ~1,7B cuantizados en GGUF habilitan despliegues ligeros en portatiles y edge devices, y la etiqueta "endpoints_compatible" indica que puede servirse desde una API compatible. La informacion disponible es escasa: no consta informacion sobre licencia, idiomas, contexto ni benchmarks, que se indican como "no disponible" a lo largo de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tag "qwen3"); detalles internos no disponibles |
| Parametros totales | 1.720.574.976 (~1,7B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF (ficheros: DualMind-TKD-Agentic-1.7B.Q4_K_M.gguf, .Q6_K.gguf, .Q8_0.gguf) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura. El tag "qwen3" sugiere una base de la familia Qwen3, y el nombre "DualMind" apunta a un posible enfoque de dos modos de razonamiento, aunque no hay documentacion que lo confirme ni que detalle como se implementa. No se indican numero de capas, dimensiones de atencion, tipo de atencion ni si emplea mecanismos adicionales como decodificacion especulativa.

El entrenamiento solo se describe de forma generica: el modelo fue afinado y convertido a GGUF con Unsloth. No consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otra tecnica de alineamiento. El sufijo "TKD" del nombre no se explica en la informacion disponible.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" indica uso orientado a dialogo.
- Uso como agente: el nombre incluye "Agentic", aunque no se detalla el soporte de tool calling ni de razonamiento multi-paso.
- Ejecucion con plantilla de chat Jinja mediante el flag `--jinja` de llama.cpp.
- Inferencia local con llama.cpp: los tres ficheros GGUF permiten diferentes compromisos de tamano y calidad.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere despliegue via API.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento o "thinking": no disponible.
- Vision y audio: no disponibles (la model card menciona llama-mtmd-cli como ejemplo generico para modelos multimodales, pero no afirma que este modelo lo sea).

## Casos de uso

- Inferencia local en portatil: con el fichero Q4_K_M el modelo se ejecuta con llama.cpp en CPU o en GPU integrada, adecuado para pruebas y prototipos sin infraestructura en la nube.
- Asistente conversacional ligero: el tag "conversational" permite integrarlo en un chat de consola o en una interfaz web local usando `llama-cli` con plantilla Jinja.
- Prototipado de agentes: la denominacion "Agentic" lo hace candidato para experimentar con bucles de razonamiento y llamadas a herramientas, aunque el soporte real de tool calling debe verificarse.
- Despliegue en edge devices: al ser un modelo de ~1,7B cuantizado puede ejecutarse en dispositivos con poca VRAM o solo CPU, escenario donde modelos de 7B o mayores no caben.
- Servidor de endpoints compatibles: usando el tag "endpoints_compatible" puede exponerse a traves de un servidor tipo llama-server para integrarlo en aplicaciones existentes.
- Evaluacion comparativa de cuantizaciones: los ficheros Q4_K_M, Q6_K y Q8_0 permiten medir el impacto de la cuantizacion en calidad y velocidad en un mismo modelo.
- Filtrado o generacion de texto de bajo coste: util en pipelines donde la latencia y el coste por token son criticos y no se requiere razonamiento complejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio de 8,7 GB contiene los tres ficheros GGUF. El Q4_K_M ocupa previsiblemente alrededor de 1 GB, el Q6_K aproximadamente 1,4 GB y el Q8_0 alrededor de 1,8 GB; estas cifras son estimaciones por el numero de parametros y no un dato publicado.
- GPU recomendadas: cualquier GPU consumer reciente con al menos 4 GB de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090) permite cargar el modelo completo en Q8_0. En GPUs de datacenter como A100 o H100 cabe holgadamente, aunque no es su caso de uso tipico.
- Cabe en consumer GPU: si, con ficheros Q4_K_M o Q6_K incluso en GPUs de gama de entrada; en Q8_0 requiere entorno a 2-4 GB de VRAM.
- CPU: ejecutable en CPU con llama.cpp, con velocidad de generacion reducida.
- Opciones de despliegue: llama.cpp (`llama-cli -hf reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF --jinja`), servidor llama-server, Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el tag "endpoints_compatible" indica soporte de API.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B-GGUF | ~1,7B | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| Qwen3 sin especificar version base (familia) | Segun version | No disponible | No disponible | No disponible | Publica en Hugging Face |
| Llama-3.2-1B / 3B | 1.240M / 3.210M | Hasta 128K segun version, no verificado aqui | No disponible | Licencia Llama | Publica en Hugging Face |
| Gemma 2 2B | ~2,6B | No disponible | No disponible | Gemma Terms of Use | Publica en Hugging Face |

La comparacion se limita a parametros y disponibilidad porque el repositorio no publica datos de rendimiento ni licencia. Cualquier conclusion sobre calidad frente a los modelos citados queda pendiente de evaluacion independiente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre el dataset ni sobre evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado, pero en un modelo de 1,7B es esperable un riesgo elevado en tareas de razonamiento complejo o conocimiento factual.
- Contexto: no se indica la longitud de ventana, lo que impide planificar casos de uso con entradas largas.
- Idiomas: no se indica el soporte multilingue; no debe asumirse espanol como idioma de calidad.
- Licencia: no disponible. Antes de uso comercial es imprescindible confirmar con el autor, ya que no se define terminos y la base Qwen3 habitualmente tiene su propia licencia que debe respetarse.
- Madurez del repositorio: creado en julio de 2026 y con un solo like frente a 4.427 descargas; el autor no documenta el metodo de entrenamiento ni publica benchmarks.
- Nombre "DualMind" y sufijo "TKD": indican una posible combinacion de modos o tecnicas, pero sin documentacion no puede resolverse que comportamiento activarlas ni si es fiable.
- Produccion: no hay informes de throughput, pruebas de estres, ni verificado soporte real de tool calling; para agentes en produccion se deberia validar con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (mencionado en la model card): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado por la model card): no se incluye enlace explicito en la informacion proporcionada
- Paper, blog o demo: no disponibles
