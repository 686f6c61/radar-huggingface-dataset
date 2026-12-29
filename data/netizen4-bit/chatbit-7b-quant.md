# netizen4-bit/ChatBit-7B-Quant

## Resumen

ChatBit-7B-Quant es una cuantización en formato GGUF del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario netizen4-bit. Se distribuye como artefacto listo para inferencia local con llama.cpp y Ollama, orientado a ejecución en GPU de consumo, en una GPU Tesla T4 gratuita de Google Colab (15 GB de VRAM) y en agentes autónomos que emplean tool calling mediante MCP. El repositorio incluye dos cuantizaciones (Q4_K_M de 4,36 GB y Q8_0 de 7,54 GB) y un Modelfile para Ollama.

El modelo base es un transformer denso de Qwen2.5 en su variante Instruct de 7B, con 7.615.616.512 parámetros según los metadatos del Hub y una ventana de contexto nativa de 32.768 tokens en Qwen2.5. La motivación práctica es disponer de un modelo con razonamiento estructurado, salida en JSON/tablas Markdown y ejecución multidpaso de herramientas dentro de presupuestos de memoria reducidos.

Su relevancia es acotada: no es un modelo entrenado desde cero ni un fine-tuning, sino un empaquetado de cuantizaciones. Es útil como referencia para quien necesite desplegar Qwen2.5-7B-Instruct con Unsloth/llama.cpp y plantillas de Ollama en un entorno local. El repo acumula 59 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador denso (Qwen2.5-7B-Instruct), no MoE |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No declarada en la model card de esta cuantización; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (ampliable en Qwen2.5); la card menciona "16K+ context headroom" en Colab |
| Tipos de cuantizacion | GGUF Q4_K_M (4,36 GB) y Q8_0 (7,54 GB) |
| Idiomas soportados | Inglés (en) y turco (tr) declarados en la ficha del Hub; el modelo base es multilingüe, pero esta ficha solo declara esos dos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp/Ollama); también incluye un Modelfile de Ollama |

## Arquitectura y entrenamiento

La ficha del repositorio corresponde a una cuantización sobre Qwen/Qwen2.5-7B-Instruct, un transformer decodificador denso de 7B parámetros con atención causal y mecanismos estándar de Qwen2.5 (atención con GQA en el modelo base, tokenizador BPE y soporte nativo para YAML/JSON y tool calling estructurado). El proceso de conversión se realizó con Unsloth, según declara el autor en la model card, que además indica el uso del flag `--jinja` en llama.cpp para aplicar plantillas de chat.

No se publica en la información disponible ningún detalle sobre el dataset de entrenamiento original (número de tokens, composición, si hubo RLHF o DPO) ni sobre innovaciones técnicas propias de esta versión. Todos esos datos pertenecen al modelo base Qwen2.5-7B-Instruct y no están documentados en esta ficha. La cuantización no añade entrenamiento; el autor no reporta calibración específica, evaluación de perplejidad ni comparación de degradación entre Q4_K_M y Q8_0.

## Capacidades

- Generación de texto conversacional y salida estructurada (JSON, tablas Markdown) heredada de Qwen2.5-Instruct.
- Razonamiento multidpaso y ejecución de flujos de trabajo con múltiples llamadas a herramientas.
- Tool calling / function calling y uso de herramientas MCP en el ecosistema ALP Terminal descrito por el autor.
- Análisis cuantitativo y síntesis documental: lectura de CSV/PDF y extracción JSON a tabla, según la card.
- Asistencia de código y scripting local, con automatización de terminal Linux/WSL.
- Capacidad multilingüe: declarada como inglés y turco en esta ficha; el modelo base Qwen2.5 soporta más idiomas pero esta tarjeta solo acredita esos dos.
- No se declaran capacidades de visión, audio ni modos de razonamiento explícitos (tipo thinking) en esta versión.

## Casos de uso

- Atención al cliente multi-turno: el modelo admite conversaciones con contexto extenso dentro del margen de memoria de una GPU de 8 GB usando Q4_K_M, siempre que se ajuste la ventana a la VRAM disponible.
- Generación de código y scripting en producción: la plantilla optimizada para llama.cpp/Ollama permite integrarlo en pipelines de ejecución local con tool calling para tareas de terminal y automatización.
- Automatización de terminal Linux/WSL: diseñado ser declarado con el agente ALP Terminal del autor, que expone herramientas con MCP y control de navegador.
- Extracción de información de documentos: se puede usar para convertir CSV/PDF a tabla o JSON siguiendo la plantilla, con cuantización Q8_0 cuando se requiere máxima fidelidad.
- Flujos de investigación B2B/OSINT: el modelo puede orquestar llamadas a herramientas de crawling y navegación en un agente.
- Prototipado en Google Colab: el Q4_K_M cabe en una T4 de 15 GB dejando margen para contextos de 16K+ y herramientas, según la ficha.
- Despliegue local en portátiles con 16 GB de RAM: la cuantización Q4_K_M cabe en memoria RAM sin GPU, lo que permite uso offline en un portátil.

## Benchmarks y rendimiento

El autor no ha publicado resultados de benchmarks en la información disponible. No se reportan MMLU, HumanEval, GSM8K, perplejidad ni comparaciones numéricas entre Q4_K_M y Q8_0 para esta versión. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada: ~6-8 GB para Q4_K_M (4,36 GB en disco) y ~10-12 GB para Q8_0 (7,54 GB en disco), según la tabla del autor.
- GPU recomendadas: Tesla T4 (15 GB, Google Colab gratuito), NVIDIA L4 (23 GB) y GPUs de consumo de 8 GB o más.
- GPUs de consumo: sí, Q4_K_M cabe en una RTX 3060/4060 de 8 GB, en una RTX 4070/4080 y en una RTX 4090 (esta última sobra para Q8_0). El Q8_0 queda justo en 12 GB y desborda en 8 GB.
- Alternativa en CPU: Q4_K_M cabe en 16 GB de RAM para inferencia exclusiva de CPU con llama.cpp, aunque la latencia sería mayor; el autor remite a Chat-bit-1.7B-Quant para equipos antiguos.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... --jinja`), Ollama (con el Modelfile incluido), y el agente ALP Terminal del autor. No se documentan recetas para vLLM ni TGI en esta ficha.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion ofrecida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChatBit-7B-Quant (este) | 7.62B (Qwen2.5-7B-Instruct) | No declarado en la card; 32.768 en el base | Q4_K_M, Q8_0 en GGUF | Apache 2.0 | Hugging Face, 59 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7.62B | 32.768 nativo, ampliable | Safetensors oficiales | Apache 2.0 | Hugging Face, amplia adopción |
| Qwen2.5-7B-Instruct GGUF (bartowski y similares) | 7.62B | Idem base | Q2_K hasta Q8_0 | Apache 2.0 | Repositorios muy usados |
| Chat-bit-1.7B-Quant (mismo autor) | 1.7B | No declarado | GGUF (0,92-1,53 GB) | No declarada en la ficha aportada | Hugging Face |

La comparativa se limita al mismo modelo base y a la variante ligera del autor; no se dispone de datos de rendimiento para establecer diferencias de calidad entre cuantizaciones.

## Limitaciones y advertencias

- No hay evaluación de calidad publicada: se desconoce la degradación real entre Q4_K_M y Q8_0, especialmente en tool calling estricto y visión estructural de JSON.
- Idiomas declarados solo inglés y turco; el comportamiento en castellano no se ha validado en esta ficha y podría depender exclusivamente del modelo base.
- Riesgo de alucinación inherente a un modelo de 7B; la ficha no aporta mecanismos de verificación ni citas verificables.
- Licencia Apache 2.0 en el base y en esta card: permite uso comercial con atribución, pero exige conservar avisos de licencia; el documento de licencia exacto no se incluye en el repo.
- La cuantización Q4_K_M puede reducir la fiabilidad de instrucciones largas y de salida JSON; en producción se recomienda Q8_0 o el modelo en safetensors.
- El autor es un usuario individual (netizen4-bit) y el repositorio tiene 59 descargas y 0 likes; conviene verificar integridad y origen antes de usarlo en producción.
- La ventana de contexto efectiva en Colab depende del presupuesto de VRAM y no de la nativa de 32K; si se supera, la latencia y el uso de memoria crecerán de forma no documentada.
- No se declaran pruebas de seguridad, sesgos ni filtros de contenido asociados a esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/netizen4-bit/ChatBit-7B-Quant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- ALP Terminal (repositorio): https://github.com/netizen4-bit2/alpai
- ALP Terminal (web): https://netizen4-bit2.github.io/alpai/
- Modelo complementario 1.7B: https://huggingface.co/netizen4-bit/Chat-bit-1.7B-Quant
