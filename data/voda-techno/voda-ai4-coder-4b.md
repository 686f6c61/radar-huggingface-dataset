# VoDa-Techno/VoDa-AI4-Coder-4b

## Resumen

VoDa-AI4-Coder-4b es un modelo de lenguaje especializado en generación y edición de código, publicado por VoDa-Techno bajo licencia Apache 2.0. Se distribuye principalmente en formato GGUF para su uso con Ollama y está afinado a partir de un modelo base de 4b (cuya identidad exacta no se especifica en la información disponible) mediante un *harness* propio denominado "deepseek-harness". El modelo se presenta como una variante "Lite" optimizada para velocidad, con un perfil de generación que evita los tokens de razonamiento intermedio ("thinking") para reducir latencia.

El modelo está orientado a tareas de programación reales: escritura, revisión y corrección de proyectos, uso de herramientas en modo agente (sistema de ficheros, terminal, navegador, búsqueda web) y contextos largos. Su segundo eje diferencial es el soporte nativo de ruso técnico, con respuestas y comentarios en ruso sin interpolaciones en inglés.

Es relevante por su propuesta de compromiso entre tamaño reducido (apto para hardware de consumo), velocidad de respuesta declarada (un 30% más rápido que su base según el autor) y capacidades de agente, en un segmento donde la mayoría de alternativas de código de calidad son mucho más grandes. Los datos de benchmarks publicados por el autor son limitados y de verificación interna, no comparables con suites estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalle específico no disponible) |
| Parámetros totales | 333.514.240 (según safetensors; el autor lo comercializa como "4b") |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (niveles concretos no especificados) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 3,3 GB; safetensors referenciado en metadatos) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de tratarse de un transformer decoder-only para generación de texto. El autor indica que el modelo ha sido "muy reforzado" mediante un proceso de *fine-tuning* propio sobre un modelo base de 4b, con un *harness* denominado "deepseek-harness" y un perfil de coder que incluye un system prompt propio, una plantilla de chat específica y parámetros de generación preajustados (temperature 0.1, top_p 0.9, repeat_penalty 1.05).

No se especifican el volumen de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o similar. La innovación declarada por el autor no es arquitectónica sino de perfilado: eliminación de los tokens de "razonamiento" intermedios para reducir latencia y un ajuste específico del comportamiento en ruso técnico. Tampoco se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación y edición de código en Python, JavaScript/TypeScript, Go, Rust, Java, C#, SQL y shell.
- Comprensión de estructura de proyecto (no solo fragmentos aislados), según el autor.
- Tool calling / function calling para agentes: acceso a ficheros, terminal, navegador y búsqueda web.
- Ejecución de tareas agénticas multi-paso orientadas a completar el objetivo en lugar de describirlo.
- Respuestas en ruso técnico sin interpolaciones en inglés (principal diferencial declarado).
- Generación de JSON válido (1/1 en la prueba interna del autor).
- Modo sin razonamiento intermedio ("think:false") para respuestas directas y de menor latencia.
- Capacidades matemáticas y de conocimiento general limitadas según las pruebas internas del autor (7/12 en matemáticas/ruso/cultura para la variante 9b).
- No se declaran capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistente de código en local para desarrolladores con GPU de consumo: el tamaño reducido (333M parámetros reales, repo GGUF de 3,3 GB) permite ejecutarlo en un PC convencional con Ollama, cubriendo autocompletado, explicación de fragmentos y generación de tests.
- Agente de terminal y sistema de ficheros: el soporte declarado de tool calling para terminal y ficheros lo hace adecuado para tareas de refactorización guiada, búsqueda en el árbol de proyecto y ejecución de comandos con verificación de resultados.
- Generación de código en pipelines de CI/CD: su perfil de baja latencia (1,5 s de media en las pruebas del autor frente a 2,1 s de la base) y su capacidad de producir JSON válido permiten integrarlo en pasos automatizados de generación de parches o validación de esquemas.
- Soporte técnico en ruso: atención a desarrolladores rusohablantes con explicaciones y comentarios en ruso nativo, evitando traducciones automáticas, en foros, documentación interna o asistentes de IDE.
- Generación de consultas SQL y explicación de esquemas: cubre SQL entre sus lenguajes objetivo y puede generar consultas a partir de descripciones en ruso o inglés, con salida estructurada en JSON.
- Prototipado rápido de scripts y utilidades CLI: para tareas de automatización de shell, parseo de ficheros o generación de boilerplate en proyectos pequeños, donde la latencia importa más que el razonamiento profundo.
- Revisión de código en entornos con recursos limitados: al no requerir GPU de datacenter, puede desplegarse en estaciones de trabajo de desarrollo o en servidores modestos para revisiones automáticas de pull requests.

## Benchmarks y rendimiento

El autor publica dos conjuntos de mediciones internas, no comparables con suites estándar (MMLU, HumanEval, GSM8K). Se reproducen tal cual, sin verificación independiente:

Prueba de 6 tareas (Python, SQL, depuración, explicación, JSON, resumen), mismo hardware, `think:false`:

| Modelo | Tiempo medio | Código en bloque | Respuesta en ruso | JSON válido |
|---|---|---|---|---|
| Base 4b | 2152 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 4b | 1523 ms | 2/2 | 5/5 | 1/1 |
| Base 9b | 7076 ms | 2/2 | 4/5 | 1/1 |
| VoDa-AI4-Lite 9b | 5067 ms | 2/2 | 4/5 | 1/1 |

"VoDa AI Test" (17 tareas con autoverificación; el autor solo publica resultados de las variantes 9b y 27b, no de la 4b):

| Modelo | Programación | Matemáticas/ruso/cultura | Total |
|---|---|---|---|
| qwen3.8:27b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Coder 9b | 4/5 | 7/12 | 11/17 |
| VoDa-AI4-Lite 9b | 3/5 | 5/12 | 8/17 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de la variante 4b en el test de 17 tareas no están disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 333M parámetros reales, una cuantización Q4 rondaría los 0,2-0,3 GB de pesos; el repo GGUF de 3,3 GB sugiere que se distribuyen varias cuantizaciones o una de alta precisión junto con metadatos.
- GPU recomendadas: no especificadas. Por tamaño, cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU.
- Opciones de despliegue: Ollama (método oficial documentado por el autor: `ollama run beebosofficial/VoDa-AI4-Coder:4b`). No se documentan otros runners (vLLM, llama.cpp directo, TGI), aunque el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput: el autor reporta 1523 ms de media en su batería de 6 tareas con `think:false`, frente a 2152 ms de la base 4b. No se publican tokens/s ni throughput en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoDa-AI4-Coder-4b | 333M (nominal 4b) | no disponible | 1523 ms en prueba interna; sin benchmarks estándar | Apache 2.0 | Hugging Face, Ollama |
| Base 4b (sin identificar) | ~4b | no disponible | 2152 ms en la misma prueba; 4/5 en ruso | no disponible | no disponible |
| VoDa-AI4-Coder-9b (misma familia) | ~9b | no disponible | 11/17 en test interno del autor | Apache 2.0 | Hugging Face, Ollama |
| qwen3.8:27b (referencia del autor) | 27b | no disponible | 11/17 en test interno del autor | no disponible | no disponible |

La comparación con modelos de código de referencia del sector (Qwen2.5-Coder, DeepSeek-Coder, CodeLlama) no está disponible en la información proporcionada, ya que el autor no publica resultados en benchmarks estándar que permitan una comparación directa.

## Limitaciones y advertencias

- Los benchmarks publicados son internos, de muestra pequeña (6 y 17 tareas) y no han sido verificados de forma independiente; no deben tomarse como indicativos de rendimiento en suites estándar.
- El tamaño real declarado en safetensors (333M parámetros) no coincide con la denominación comercial "4b"; conviene verificar la naturaleza exacta de los pesos antes de asumir capacidades propias de un modelo de 4B.
- No se documenta la longitud de contexto soportada, lo que impide planificar su uso en tareas de contexto largo pese a que el autor lo menciona como fortaleza.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será deficiente.
- El modo sin razonamiento intermedio reduce latencia pero limita la profundidad en tareas de razonamiento complejo; las pruebas internas muestran resultados flojos en matemáticas y conocimiento general (7/12 en la variante 9b).
- Riesgo de alucinación en APIs, librerías y sintaxis no vistas en entrenamiento; no se documenta ningún proceso de verificación o RLHF que lo mitigue.
- No se detalla la composición del dataset de entrenamiento ni los sesgos conocidos; al estar afinado para ruso técnico, puede presentar sesgos lingüísticos y culturales derivados de esa orientación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente no se identifica, lo que impide confirmar que la cadena de licencias sea limpia para producción.
- El modelo tiene 0 likes y una adopción limitada (2818 descargas); no hay evidencia de uso en producción ni auditorías de terceros.
- La fecha de creación del repositorio (2026-11-24) es posterior a la fecha actual, lo que conviene tener en cuenta al evaluar la madurez y el soporte del proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4-Coder-4b
- Ejecución vía Ollama: `ollama run beebosofficial/VoDa-AI4-Coder:4b`
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos del modelo.
