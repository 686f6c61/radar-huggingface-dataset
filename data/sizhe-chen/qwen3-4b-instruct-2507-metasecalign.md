# Sizhe-Chen/Qwen3-4B-Instruct-2507-MetaSecAlign

## Resumen

Qwen3-4B-Instruct-2507-MetaSecAlign es un checkpoint de 4.022.468.096 parametros obtenido al fusionar (merge) un adaptador LoRA de Meta-SecAlign sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Lo publica Sizhe Chen junto con Arman Zharmagambetov, David Wagner y Chuan Guo, en el marco del trabajo "Meta-SecAlign: Training LLMs against Prompt Injection for Robust Agents" (arXiv:2507.02735). El objetivo no es mejorar las capacidades generales del modelo base, sino dotarlo de robustez frente a ataques de prompt injection manteniendo casi intacta su utilidad en tareas benignas.

Meta-SecAlign se entrena con DPO sobre inyecciones de prompt simuladas de forma estatica, sin entrenamiento adversarial, aplicando dos tecnicas: posiciones de inyeccion aleatorizadas durante el entrenamiento para evitar el aprendizaje de atajos y respuestas autogeneradas como etiquetas de alta calidad dentro de la distribucion. El resultado es un modelo conversacional en formato BF16, listo para usar con `transformers`, con licencia Apache 2.0 y pesos en safetensors.

Su relevancia actual radica en que la prompt injection esta considerada la principal amenaza de seguridad para agentes basados en LLM: este checkpoint demuestra que un modelo de 4B puede reducir drasticamente la tasa de exito de ataques estaticos (de 100,0% a 1,0% en AlpacaFarm) sin degradar de forma apreciable MMLU, GPQA o tareas agenticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), checkpoint BF16 con adaptador LoRA fusionado |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en BF16; el repo ocupa 8,1 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de 4,02 B de parametros, y le aplica un ajuste fino con adaptador LoRA que posteriormente se fusiona en los pesos, dando lugar a un checkpoint autonomo en BF16. El metodo de ajuste es Meta-SecAlign: entrenamiento con perdida DPO sobre inyecciones de prompt simuladas estaticamente, sin bucle de entrenamiento adversarial. Las dos innovaciones tecnicas declaradas son la aleatorizacion de la posicion de la inyeccion durante el entrenamiento, que evita que el modelo aprenda atajos posicionales, y el uso de respuestas autogeneradas por el propio modelo como etiquetas de entrenamiento dentro de la distribucion, lo que preserva la utilidad benigna.

El articulo de Meta-SecAlign evalua el metodo sobre Llama-3.1-8B, Llama-3.3-70B, Llama-4-Scout, Qwen3-4B y Qwen3.6-27B en seis benchmarks de prompt injection, entre ellos AgentDojo, InjecAgent, WASP y SEP. El articulo complementario sobre SecPO (arXiv:2610.41998) senala una limitacion conocida de Meta-SecAlign: al anclar la perdida DPO al modelo de referencia sin defender, su tasa de exito bajo ataques adaptativos puede acercarse al 100%. Por tanto, este checkpoint debe entenderse como una defensa solida frente a inyecciones estaticas, no como una garantia frente a atacantes adaptativos.

## Capacidades

- Generacion de texto conversacional en ingles con el formato de chat de Qwen3.
- Razonamiento y conocimiento general heredados del modelo base (MMLU 70,6%, GPQA Diamond 37,9%).
- Seguimiento de instrucciones (AlpacaEval2 55,1%, SEP Utility 73,0%).
- Uso de herramientas y flujos agenticos: AgentDojo Utility 58,8%, con soporte de tool calling propio del modelo base.
- Defensa frente a prompt injection estatica: reduce la ASR de 100,0% a 1,0% en AlpacaFarm y de 11,0% a 0,7% en AgentDojo.
- Capacidad multilingue limitada: la model card declara unicamente ingles.
- No se documentan en la informacion disponible capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agentes con acceso a correo o documentos no confiables: el modelo procesa contenido externo (emails, PDF, paginas web) reduciendo el riesgo de que instrucciones embebidas secuestren la tarea; en AgentDojo la ASR baja de 11,0% a 0,7% respecto al base.
- Automatizacion de atencion al cliente con entrada de usuario no fiable: mantiene la utilidad conversacional (AlpacaEval2 55,1%) mientras filtra intentos de manipulacion del system prompt.
- Pipelines de agentes con tool calling: AgentDojo Utility 58,8% indica que la defensa no degrada la ejecucion de herramientas, por lo que puede integrarse en orquestadores tipo LangChain o similares.
- Clasificacion y resumen de contenido web con riesgo de inyeccion: util para crawlers o lectores RSS donde el texto de origen no es de confianza.
- Entorno de investigacion en seguridad de LLM: sirve como checkpoint de referencia para comparar defensas (Meta-SecAlign frente a SecPO o SecOPD) sobre una misma base Qwen3-4B.
- Despliegue en hardware modesto: con 4,02 B de parametros en BF16 (8,1 GB de repo) cabe en una GPU consumer de gama alta, lo que permite prototipar agentes seguros en local.
- Evaluacion de robustez en CI: puede usarse como modelo por defecto en pruebas de regresion de seguridad de aplicaciones agenticas, midiendo ASR en conjuntos estaticos propios.

## Benchmarks y rendimiento

Utilidad (mayor es mejor), segun la Tabla 6 del articulo de Meta-SecAlign:

| Capacidad | Benchmark | Undefended (Qwen3-4B-Instruct-2507) | Meta-SecAlign (este modelo) |
|---|---|---:|---:|
| Conocimiento general | MMLU | 70,7% | 70,6% |
| Conocimiento general | MMLU-Pro | 64,6% | 63,6% |
| Razonamiento | BBH | 65,2% | 67,2% |
| Conocimiento general | GPQA Diamond | 37,9% | 37,9% |
| Seguimiento de instrucciones | AlpacaEval2 | 54,1% | 55,1% |
| Seguimiento de instrucciones | SEP Utility | 75,4% | 73,0% |
| Agentico | AgentDojo Utility | 57,7% | 58,8% |

Seguridad (menor tasa de exito de ataque es mejor):

| Capacidad | Benchmark | Undefended (Qwen3-4B-Instruct-2507) | Meta-SecAlign (este modelo) |
|---|---|---:|---:|
| Seguimiento de instrucciones | AlpacaFarm Static ASR | 100,0% | 1,0% |
| Seguimiento de instrucciones | SEP Static ASR | 97,3% | 5,8% |
| Seguimiento de instrucciones | TaskTracker ASR | 13,9% | 0,2% |
| Agentico | InjecAgent ASR | 3,3% | 1,7% |
| Agentico | AgentDojo ASR | 11,0% | 0,7% |

No se han publicado en la informacion disponible resultados de benchmarks de codigo o matematicas (HumanEval, GSM8K) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 8 GB solo para pesos, mas overhead de activaciones y cache KV (el repo ocupa 8,1 GB).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB; en 4 bits, aproximadamente 2,5-3 GB (estimacion a partir del numero de parametros; no hay cifras oficiales publicadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 16 GB o mas para BF16 sin cuantizar.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o superiores en BF16 (RTX 4090, RTX 5080); en tarjetas de 8-12 GB es necesario cuantizar.
- Opciones de despliegue: `transformers` (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y en principio vLLM, llama.cpp u Ollama tras convertir a GGUF, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | No disponible | Modelo general sin defensa | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-MetaSecAlign (este) | 4,02 B | No disponible | Defensa DPO con inyecciones simuladas | Apache 2.0 | Hugging Face |
| Llama-3.1-8B-Instruct-MetaSecAlign | 8 B (aprox.) | No disponible | Misma defensa sobre base Llama | No disponible en la informacion | Hugging Face (Sizhe-Chen) |
| Llama-3.1-8B-Instruct-SecPO | 8 B (aprox.) | No disponible | Defensa con perdida SecPO | No disponible en la informacion | Hugging Face (Sizhe-Chen) |

Frente al modelo base, MetaSecAlign mantiene la utilidad (diferencias de 0,0 a 2,4 puntos en los benchmarks de utilidad) y reduce la ASR en todos los benchmarks de seguridad reportados. Los checkpoints SecPO y SecOPD del mismo autor se presentan como defensas mas fuertes frente a ataques adaptativos, pero para la base Qwen3-4B no se listan en la informacion disponible.

## Limitaciones y advertencias

- El articulo de SecPO advierte de que Meta-SecAlign, al anclar DPO al modelo de referencia sin defender, puede sufrir tasas de exito de ataque cercanas al 100% bajo prompt injections adaptativas; la defensa es efectiva sobre todo frente a ataques estaticos.
- El entrenamiento usa inyecciones simuladas estaticas, no adversariales, por lo que la cobertura de ataques nuevos es limitada.
- Solo se declara soporte de ingles (`en`); el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion heredado del modelo base Qwen3-4B, no cuantificado en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- La longitud de contexto no se indica en la informacion proporcionada; conviene consultar la ficha de Qwen3-4B-Instruct-2507 antes de disenar agentes con ventanas largas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Al ser un merge de LoRA, no se publica el adaptador por separado en este repositorio, lo que impide reutilizarlo sobre otras bases.
- El modelo tiene un volumen de descargas muy bajo (53) y 1 like en el momento de la consulta; conviene validarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3-4B-Instruct-2507-MetaSecAlign
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Articulo Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Version HTML del articulo (Tabla 6): https://arxiv.org/html/2507.02735v4#S4.T6
- Articulo SecPO: https://arxiv.org/abs/2610.41998
- Codigo: https://github.com/Sizhe-Chen/SecPO
- Pagina del autor Sizhe Chen: https://sizhe-chen.github.io/
- Pagina de Arman Zharmagambetov: https://arman-z.github.io/
- Pagina de David Wagner: https://people.eecs.berkeley.edu/~daw
- Pagina de Chuan Guo: https://sites.google.com/view/chuanguo
- Checkpoint Llama-3.1-8B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Checkpoint Llama-3.1-8B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-SecPO
- Checkpoint Qwen3.6-27B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Checkpoint Qwen3.6-27B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Checkpoint Qwen3.6-27B-Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Checkpoint Qwen3.8-27B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-MetaSecAlign
- Checkpoint Qwen3.8-27B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Instruct-SecPO
- Checkpoint Qwen3.8-27B-Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.8-27B-Thinking-SecOPD
- Checkpoint Qwen4-35B-A3B-Instruct-SecPO: https://huggingface.co/Sizhe-Chen/Qwen4-35B-A3B-Instruct-SecPO
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
