# tablinum/Moon-Beam-2-8B-A1B-NVFP4

## Resumen

Moon-Beam 2 · 8B-A1B · NVFP4 GGUF es la cuantización en formato NVFP4 (4 bits nativo de NVIDIA) de Moon-Beam 2, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por tablinum. El modelo completo tiene unos 7.893 millones de parámetros, de los cuales aproximadamente 1.000 millones están activos por token, y una ventana de contexto declarada de 3.145.728 tokens. Esta build concreta ocupa 5,48 GB en un único archivo GGUF, pensada para servirse en GPU NVIDIA mediante una versión de llama.cpp con soporte NVFP4.

El autor presenta el modelo como orientado a conversaciones y razonamiento de muy largo alcance. Su rasgo distintivo no está solo en el modelo, sino en el ecosistema que lo acompaña: un "session ledger" implementado por la herramienta terrabeam, que actúa como proxy delante del servidor y recupera pasajes relevantes en conversaciones de hasta 3M tokens. Según la model card, Moon-Beam 2 por sí solo resuelve 8 de 100 tareas del conjunto Staircase, mientras que con el ledger llega a 77 de 100, y en WorkBench pasa del 27,3 % al 89,6 %.

Es relevante ahora porque plantea una tesis de ingeniería concreta: un modelo pequeño de ~8B parámetros totales (1B activos) puede competir en tareas de contexto extremadamente largo si el "harness" se encarga de la memoria, en lugar de escalar el modelo. Está publicado bajo licencia MIT, lo que facilita su uso comercial y su integración en pipelines propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer de tipo decoder, formato NVFP4 GGUF |
| Parámetros totales | 7.893.392.800 (~7,89B) |
| Parámetros activos | ~1B por token (según la model card) |
| Longitud de contexto | 3.145.728 tokens (declarada); el servidor arranca con 32.768 por defecto, ampliable según la VRAM |
| Tipos de cuantización | NVFP4 (formato de 4 bits de NVIDIA); imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo único de 5,48 GB); el modelo base dispone de pesos completos en safetensors |
| Tamaño del repositorio | 5,5 GB |
| Pipeline | text-generation |
| Librería | gguf |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B |

## Arquitectura y entrenamiento

Moon-Beam 2 es un modelo de mezcla de expertos con 7,89B parámetros totales y aproximadamente 1B activos por token, entrenado por tablinum. La información disponible no detalla el número de expertos, el ratio de expansión, el número de capas ni la dimensión oculta. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. No se ha publicado información sobre innovaciones arquitectónicas concretas más allá de la propia configuración MoE y del formato de cuantización NVFP4.

Lo que sí documenta el autor es el pipeline de entrenamiento de largo contexto: la model card menciona un "Checkpoint 1" que corresponde a Moon-Beam 2 antes del entrenamiento de contexto largo, y los pesos finales incorporan ese entrenamiento adicional. Según el autor, en los pesos finales se repitieron los dos tests de GSM8K y AA-LCR, con puntuaciones dentro del ruido respecto al checkpoint. Además, el modelo se comercializa junto a un sistema externo de memoria de sesión (terrabeam) que no forma parte de los pesos, sino que opera como proxy HTTP y funciona sobre solicitudes de 8.192 caracteres o más. La primera ejecución de terrabeam descarga una librería de referencia de 6,6 GB para preguntas factuales, que puede omitirse con la opción `--no-engram`.

## Capacidades

- Generación de texto en inglés, con modo conversacional.
- Razonamiento matemático y de problemas: el autor reporta resultados en GSM8K, GSM8K-Platinum, MATH-500, AIME (2024, 2025 y 2026), HMMT (febrero 2025 y febrero 2026), IMO-AnswerBench y Humanity's Last Exam.
- Razonamiento multiturno de contexto extremadamente largo hasta 3.145.728 tokens, siempre que la memoria disponible lo permita.
- Recuperación de información en conversaciones largas cuando se combina con el session ledger de terrabeam (tareas Staircase y WorkBench).
- Soporte de etiquetas think para razonamiento interno; el autor recomienda no eliminar el razonamiento durante el servicio (`--keep-reasoning` en el proxy de terrabeam).
- La model card menciona actualizaciones posteriores de la familia (Moon-Beam 1.5) con "single-pass reasoning, swarm y self-check (RalphLoop)", pero no se indica si esas capacidades están presentes en esta build NVFP4 de Moon-Beam 2.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistencia sobre conversaciones de negocio de muy largo alcance: combinando el modelo con el proxy terrabeam (`--ledger auto --format tablinum`), se pueden mantener hilos de trabajo de hasta 3M tokens en los que el ledger localiza el pasaje relevante. El autor reporta 77/100 en Staircase frente a 8/100 sin ledger.
- Tareas de oficina en documentos extensos: en WorkBench (432 tareas en conversaciones de 8K a 256K tokens) el modelo con ledger alcanza el 89,6 % frente al 27,3 % sin él, lo que lo hace adecuado para flujos de análisis documental y atención al cliente con historial largo.
- Resolución de problemas matemáticos y de competición: los resultados en AIME, HMMT e IMO-AnswerBench permiten usarlo como asistente de resolución paso a paso con razonamiento explícito, siempre que se ajuste temperatura y decodificación.
- Servicio local en GPU de consumo NVIDIA: al ocupar 5,48 GB en NVFP4, cabe en tarjetas de gama alta con 8-12 GB de VRAM si se limita el contexto a decenas de miles de tokens; útil para prototipos y desarrollos individuales.
- Evaluación de estrategias de memoria externa: el modelo está pensado explícitamente para medir el efecto de un harness de memoria sobre el rendimiento en tareas largas, por lo que sirve como banco de pruebas de arquitecturas de agente con memoria.
- Integración en entornos con requisitos de licencia permisiva: al ser MIT y estar cuantizado en GGUF, puede desplegarse en infraestructura propia con llama.cpp sin dependencias de proveedores externos.
- Investigación en cuantización NVFP4: el repositorio sirve como referencia reproducible para probar el soporte NVFP4 en builds de llama.cpp (el autor verificó con `mbloop-b2`), útil para ingenieros que evalúan esta ruta de cuantización en Blackwell y generaciones posteriores.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al "Checkpoint 1" de Moon-Beam 2, es decir, los pesos antes del entrenamiento de contexto largo, comparados con Moon-Beam 1. Se muestran a continuación tal como aparecen en la información disponible:

| Benchmark | Moon-Beam 1 | Checkpoint 1 (dos pasadas) |
|---|---|---|
| GSM8K-Platinum | 98,10 % | 97,77 % |
| GSM8K | 95,53 % | 95,38 % |
| MATH-500 | 86,00 % | 87,40 % |
| AIME 2024 | 72,08 % | 75,42 % |
| AIME 2026 | 60,83 % | 64,17 % |
| AIME 2025 | 55,00 % | 60,00 % |
| GPQA Diamond | 54,17 % | 60,86 % |
| HMMT Feb 2025 | 52,92 % | 43,75 % |
| HMMT Feb 2026 | 31,82 % | 34,09 % |
| IMO-AnswerBench | 18,75 % | 32,00 % |
| Humanity's Last Exam | 5,89 % | 6,81 % |

En los pesos finales, con una sola pasada (el modo en que se ejecuta esta build), el autor reporta 95,15 % en GSM8K y 98,18 % en GSM8K-Platinum. Para AA-LCR, el autor indica 35 %, pero la frase queda truncada en la información disponible. El resto de las tablas de medición están en la model card del GGUF.

En tareas de contexto largo:

| Tarea | Sin ledger | Con ledger de terrabeam |
|---|---|---|
| Staircase (100 tareas, 8K a 3M tokens) | 8/100 | 77/100 |
| WorkBench (432 tareas, 8K a 256K tokens) | 27,3 % | 89,6 % |

El desglose de Staircase sin ledger por longitud (de 8K a 3M) es: 2, 2, 1, 0, 1, 0, 0, 0, 1 y 1. Con ledger: 9, 10, 8, 10, 6, 9, 9, 6, 5 y 5. Cuando se entrega directamente el pasaje correcto, el modelo resuelve 99 de 100, lo que el autor interpreta como que la limitación está en la recuperación, no en la lectura.

## Requisitos de hardware

- Tamaño en disco: 5,48 GB para el archivo GGUF NVFP4.
- VRAM estimada para inferencia: no disponible como cifra oficial. El archivo de pesos ocupa unos 5,48 GB, a lo que hay que sumar la caché KV del contexto elegido; el autor indica que el contexto se puede subir "hasta donde permita la memoria de la GPU", con techo en 3.145.728 tokens.
- Contexto por defecto recomendado: 32.768 tokens (`-c 32768`), ampliable.
- GPU recomendadas: no se especifica una lista concreta. El formato NVFP4 es un formato de NVIDIA, y el autor verificó el archivo con la build `mbloop-b2` de llama.cpp, que ofrece un paquete CUDA para Linux x64, por lo que se asume GPU NVIDIA con soporte CUDA.
- GPU de consumo: no se detalla. Por el tamaño del archivo (5,48 GB), cabría en tarjetas NVIDIA con 8 GB o más de VRAM si se limita el contexto, pero el autor no lo confirma.
- Opciones de despliegue: llama.cpp (build `mbloop-b2` o cualquier build que lea NVFP4) mediante `llama-server -m Moon-Beam-2-8B-A1B-NVFP4.gguf -ngl 99 -c 32768 --temp 1.0 --top-p 0.95 --top-k 20`. Opcionalmente, el proxy terrabeam delante del servidor (`terrabeam proxy --upstream http://127.0.0.1:8080 --ledger auto --format tablinum --keep-reasoning`) escuchando en `http://127.0.0.1:8090/v1`. Se indica compatibilidad con endpoints.
- Parámetros de inferencia: el autor advierte explícitamente de no usar decodificación greedy ni temperatura baja, porque ambos pueden causar bucles de repetición en razonamientos largos. Sugiere `--temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponibles.
- Requisito adicional con terrabeam: 6,6 GB de descarga inicial para la librería de referencia (se puede omitir con `--no-engram`). Versión de terrabeam citada: 0.7.5 (25 de diciembre de 2026).

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos de la competencia en la información disponible. La única comparación explícita que aparece es con la versión anterior de la propia familia (Moon-Beam 1) en los benchmarks de matemáticas y razonamiento, recogida en la sección de benchmarks. También se menciona la existencia de Moon-Beam 1.5 (Preview), described como una actualización de razonamiento en una sola pasada, swarm y self-check, con razonamiento un 31 % más corto y GGUFs de 1 bit `Lite-Beam v3` reparados.

| Modelo | Parámetros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Moon-Beam 2 · 8B-A1B · NVFP4 | 7,89B totales, ~1B activos | 3.145.728 | GGUF NVFP4 | MIT |
| Moon-Beam 2 · 8B-A1B (GGUF estándar) | 7,89B totales, ~1B activos | 3.145.728 | GGUF | MIT |
| Moon-Beam 2 · 8B-A1B (pesos completos) | 7,89B totales, ~1B activos | 3.145.728 | safetensors (no confirmado) | MIT |
| Moon-Beam 1.5 · 8B-A1B (Preview) | 8B-A1B | no disponible | GGUF y otros formatos | no disponible |

No se dispone de datos de modelos de terceros con los que comparar de forma fiable dentro de la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara inglés (en); no hay garantía de calidad en español ni en otros idiomas.
- Riesgo de bucles de repetición: el autor advierte que la decodificación greedy o una temperatura baja provocan bucles en razonamientos largos; hay que usar temperatura alta (~1,0) y top-p/top-k ajustados.
- La memoria de largo contexto no está en los pesos: con 3M tokens de ventana, el modelo solo resuelve 8 de 100 tareas de Staircase por sí mismo. Sin el ledger de terrabeam, el rendimiento real en tareas largas cae drásticamente (27,3 % frente a 89,6 % en WorkBench).
- Dependencia de una build no oficial de llama.cpp: el autor verificó el archivo con `mbloop-b2`, no con soporte NVFP4 estándar de llama.cpp. Puede requerir compilación propia o paquetes de terceros.
- Terrabeam es una herramienta externa del mismo autor; el instalador descarga la versión más reciente y un componente adicional de 6,6 GB. Esto introduce una dependencia de red y de mantenimiento externa.
- Riesgo de alucinación: no se documenta explícitamente, pero el autor menciona que el ledger actúa sobre "fact questions" con una librería de referencia, lo que sugiere que las respuestas factuales sin ese apoyo pueden ser menos fiables.
- Benchmarks parciales: la mayoría de resultados publicados corresponden al Checkpoint 1 previo al entrenamiento de contexto largo y, en varios casos, a dos pasadas, mientras que esta build se ejecuta en una sola pasada. El resultado de AA-LCR (35 %) aparece con la frase incompleta en la información disponible.
- Sesgos conocidos: no disponibles.
- Uso comercial: la licencia es MIT, sin restricciones declaradas; no obstante, al tratarse de un modelo de 8B con solo inglés y dependiente de una herramienta de memoria externa, conviene evaluar el rendimiento real en el dominio de producción antes de desplegarlo.
- La model card enlaza a Moon-Beam 1.5 como versión más reciente; esta build NVFP4 corresponde a Moon-Beam 2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- Modelo base (pesos completos): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build GGUF estándar: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- Modelo relacionado (Preview): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Formatos alternativos (Moon-Beam 1.5): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B#available-formats
- Papel: https://tablinum-memory-belongs-to-the-harness.static.hf.space/paper/index.html
- Dataset Staircase: https://huggingface.co/datasets/tablinum/staircase
- Build de llama.cpp con soporte NVFP4 (`mbloop-b2`): https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
- Terrabeam (proxy de session ledger): https://github.com/chadstthomas-svg/terrabeam
- Terrabeam 0.7.5: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
