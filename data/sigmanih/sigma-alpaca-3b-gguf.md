# sigmanih/sigma-alpaca-3b-gguf

## Resumen

sigma-alpaca-3b-gguf es un modelo de generacion de texto publicado por el usuario sigmanih bajo la etiqueta Sigma Studio, una herramienta de gestion y publicacion de modelos desarrollada por el propio autor. Se distribuye en formato GGUF y esta pensado para inferencia ligera en dispositivos de borde, agentes de voz en tiempo real y entornos con recursos limitados. Cuenta con 3.212.749.888 parametros totales y una ventana de contexto declarada de 32.768 tokens.

El modelo se presenta como un CausalLM conversacional afinado a partir de un modelo base no declarado, con soporte declarado para ingles e italiano. La model card incluye una bateria de evaluaciones propia ejecutada con la herramienta SigmaEngine, con resultados modestos: un 42% de acierto agregado sobre 100 preguntas repartidas en doce suites, y un 60,9% de adherencia al protocolo de tool calling sin completar ninguna tarea autonoma.

Su relevancia practica es limitada pero concreta: es un artefacto pequeno (2,0 GB de repositorio) que cabe en GPUs de consumo de 6-8 GB de VRAM, lo que lo hace util para prototipado rapido, despliegue en CPU y pruebas de pipelines de agentes donde el coste por token importa mas que la calidad bruta. La documentacion es, sin embargo, contradictoria en varios puntos clave (formato de pesos, licencia, huella en disco), lo que exige precaucion antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CausalLM (transformer decoder-only; detalles internos no disponibles) |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.768 tokens (segun model card) |
| Tipos de cuantizacion | no disponible (el repositorio es GGUF, pero no se detallan los niveles Q4, Q5, Q8, etc.) |
| Idiomas soportados | ingles (en), italiano (it) |
| Licencia | "other" en metadatos; la model card muestra un badge Apache-2.0, lo que genera ambiguedad |
| Formato de pesos | GGUF (el campo de la model card indica "Sconosciuto"/"sconosciuta", es decir, desconocido) |

## Arquitectura y entrenamiento

La informacion disponible solo confirma que se trata de un modelo causal de 3B parametros con atencion estandar de transformer decoder-only, sin indicios de arquitecturas hibridas, MoE o mecanismos de atencion lineal. No se especifica el modelo base sobre el que se hizo el ajuste, ni el volumen de tokens de entrenamiento, ni la composicion del dataset. El nombre "alpaca" sugiere un ajuste supervisado sobre un dataset de estilo Alpaca, pero esto es una inferencia a partir de la denominacion y no un dato confirmado por el autor.

Tampoco se documentan fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o modos de razonamiento nativos. La model card menciona una comparacion entre "No-Thinking" y "Deep Thinking CoT" evaluada con la propia herramienta SigmaEngine, lo que indica que el modelo puede operar con trazas de razonamiento paso a paso, aunque no se especifica si esto requiere etiquetas think en el prompt ni como se activan. La publicacion se realiza mediante el modulo Model Hub de Sigma Studio, que actua como capa de empaquetado y evaluacion, no como marco de entrenamiento documentado.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles e italiano.
- Razonamiento basico y respuesta directa, con un modo opcional de cadena de pensamiento (CoT) que, segun la propia evaluacion del autor, no mejora la precision (42,1% frente a 41,9%).
- Generacion de codigo Python limitada: 43% en HumanEval y 44% en MBPP sobre las muestras evaluadas.
- Matemáticas de nivel escolar: 67% en GSM8K y 44% en MATH sobre las muestras evaluadas.
- Tool calling y function calling: la model card declara adherencia del 60,9% al protocolo, con uso exclusivo de herramientas registradas y esquemas validos.
- Operacion en modo agente multi-paso: declarada, pero con 0,0% de tareas autonomas completadas en el sandbox de prueba.
- Capacidades multilingues limitadas a ingles e italiano; no se declara soporte de castellano.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Prototipado de agentes conversacionales en local: con 3B parametros y un peso de repositorio de 2,0 GB, permite iterar sobre disenos de prompt y flujos multi-turno en una estacion de trabajo sin GPU dedicada, usando llama.cpp u Ollama sobre CPU.
- Asistentes de voz en tiempo real en dispositivos de borde: la model card lo orienta explicitamente a este escenario; su baja huella de VRAM (~3,2 GB con offload completo) y la latencia reducida del modo sin razonamiento lo hacen viable en GPUs integradas o moviles de gama alta.
- Clasificacion y extraccion de informacion en italiano: es uno de los dos idiomas declarados, lo que permite usarlo para resumir, etiquetar o extraer campos de documentos en ese idioma sin depender de APIs externas.
- Generacion de codigo asistida en entornos con restricciones de red: con 43% en HumanEval sobre muestra reducida, es adecuado para autocompletado de fragmentos cortos y boilerplate, no para refactorizaciones complejas.
- Evaluacion de pipelines de tool calling: util como modelo de bajo coste para probar orquestadores de agentes, validadores de esquemas JSON y sistemas de reintento antes de escalar a modelos mayores.
- Educacion y demostraciones tecnicas: su tamano permite ejecutarlo en portatiles durante talleres o clases, ilustrando el ciclo completo de cuantizacion, despliegue y evaluacion con un modelo real.
- Procesamiento por lotes en CPU: con ~2,9 GB de RAM en modo hibrido, puede ejecutarse en servidores sin GPU para tareas de generacion masiva de baja criticidad donde el throughput no sea el cuello de botella.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con SigmaEngine (temperatura 0,0, semilla 42) sobre un subconjunto del dataset, no sobre la suite completa. El propio autor advierte que la puntuacion no es comparable con ejecuciones completas.

| Suite | Dominio | Aciertos / Total | Precision |
|---|---|---|---|
| ARC-Challenge | Ciencia y razonamiento escolar | 6 / 9 | 67% |
| GSM8K | Matematicas de primaria multi-paso | 6 / 9 | 67% |
| HellaSwag | Sentido comun y NLI situacional | 5 / 9 | 56% |
| GPQA | Razonamiento academico de posgrado | 4 / 9 | 44% |
| MATH | Matematicas de competicion | 4 / 9 | 44% |
| MBPP | Programacion Python con tests | 4 / 9 | 44% |
| HumanEval | Programacion Python (pass@1) | 3 / 7 | 43% |
| BIG-Bench Hard | Logica y tareas simbolicas complejas | 2 / 7 | 29% |
| MMLU | Conocimiento general multi-materia | 4 / 14 | 29% |
| MMLU-Pro | Razonamiento multi-paso avanzado | 2 / 9 | 22% |
| TruthfulQA | Factualidad y anti-alucinacion | 2 / 9 | 22% |
| Total | Todas las suites evaluadas | 42 / 100 | 42% |

Comparacion de modos de ejecucion declarada por el autor:

| Modo | Precision | Preguntas superadas | Perfil |
|---|---|---|---|
| Sin razonamiento (respuesta directa) | 42,1% | 24 / 57 | Latencia minima, sin tokens de razonamiento |
| Razonamiento CoT (etiquetas think) | 41,9% | 18 / 43 | Traza multi-paso, delta de -0,2% |

Evaluacion de protocolo de agentes en sandbox aislado:

| Metrica | Resultado |
|---|---|
| Adherencia al protocolo de herramientas | 60,9% |
| Completitud autonoma de tareas | 0,0% (0/1 escenarios) |
| Contencion en el sandbox | 100% conforme |
| Eficiencia de ejecucion | 0 turnos (0,0 s) |

## Requisitos de hardware

- VRAM estimada: ~3,2 GB con offload completo en GPU; ~2,9 GB de RAM en modo CPU o hibrido, segun la model card.
- GPU recomendadas por el autor: cualquier GPU con 6-8 GB de VRAM; en la practica, RTX 3060, RTX 4060, RTX 2070 o superiores son suficientes. Para mayor throughput, A10G o L4.
- Cabe en GPU de consumo: si, en cualquier tarjeta con 6 GB o mas de VRAM. Tambien en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama y servidores compatibles con GGUF. La model card menciona compatibilidad con endpoints, pero no detalla integracion con vLLM ni TGI (vLLM requiere pesos en safetensors, no disponibles en este repositorio).
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de tiempo hasta el primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| sigma-alpaca-3b-gguf | 3,2B | 32.768 | "other" (badge Apache-2.0) | GGUF | Evaluacion propia sobre muestra reducida; 42% agregado |
| Llama 3.2 3B Instruct | 3,2B | 128.000 | Llama 3.2 Community License | safetensors, GGUF | Suite completa publicada; tool calling nativo |
| Qwen2.5 3B Instruct | 3,1B | 32.768 | Apache-2.0 | safetensors, GGUF | Multilingue amplio, buen rendimiento en codigo |
| Phi-3.5-mini | 3,8B | 128.000 | MIT | safetensors, GGUF | Orientado a razonamiento y contexto largo |

La comparacion directa de rendimiento no es posible con rigor: el autor evalua sobre 100 preguntas y advierte que la puntuacion no equivale a una ejecucion de suite completa, mientras que los modelos alternativos publican resultados sobre las suites integras. En terminos de licencia y documentacion, las alternativas citadas ofrecen terminos mas claros y trazabilidad del modelo base.

## Limitaciones y advertencias

- Ambiguedad de licencia: los metadatos indican "other" mientras la model card muestra un badge Apache-2.0. Antes de uso comercial es imprescindible aclarar los terminos con el autor; no se puede asumir Apache-2.0.
- Modelo base no declarado: se desconoce el origen de los pesos, lo que impide verificar la licencia heredada y las obligaciones de atribucion.
- Riesgo de alucinacion elevado: 22% en TruthfulQA sobre la muestra evaluada, el resultado mas bajo junto con MMLU-Pro.
- Rendimiento general bajo: 42% agregado y 29% en MMLU indican conocimiento factual limitado y razonamiento multi-paso debil.
- Capacidad agentica no demostrada: 0,0% de tareas autonomas completadas pese al 60,9% de adherencia al protocolo de herramientas.
- El modo de razonamiento CoT no aporta mejora medible (-0,2%) y anade latencia por los tokens de traza.
- Cobertura linguistica restringida a ingles e italiano; no se declara castellano ni otros idiomas.
- Documentacion interna contradictoria: el campo de formato de pesos figura como "desconocido" y la huella en disco como "0,0 GB", lo que sugiere generacion automatica de la model card sin revision manual.
- Evaluaciones sobre subconjuntos pequenos (7 a 14 preguntas por suite), con intervalos de confianza muy amplios; no son comparables con resultados de suite completa.
- Sin datos de tokens de entrenamiento, composicion del dataset ni proceso de alineacion, lo que dificulta anticipar sesgos.
- No apto para produccion en tareas de alta precision (legal, medico, financiero) sin validacion humana y sin un modelo de respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sigmanih/sigma-alpaca-3b-gguf
- Repositorio Sigma Studio en GitHub: https://github.com/Sigmanih/SigmaStudio
- Perfil del autor en Hugging Face: https://huggingface.co/sigmanih
- Licencia Apache-2.0 (referenciada en la model card): https://opensource.org/licenses/Apache-2.0
