# tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit

## Resumen

`tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit` es un checkpoint cuantizado en 6 bits y empaquetado para MLX (el stack de inferencia de Apple Silicon) a partir del modelo comunitario `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3`. El modelo de origen es una variante "abliterated" o "decensored" de la familia Qwen4 MoE, en la que se han eliminado o reducido los mecanismos de rechazo del modelo alineado original; el identificador indica una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token.

La relevancia de esta ficha es acotada y conviene ser explícito: se trata de un derivado de terceros, sin verificación independiente, publicado por un usuario individual (`tuhoiisa`) con cero descargas y cero likes en el momento de la consulta, y con un README que no aporta más metadatos que las etiquetas YAML. No hay model card técnica, no hay descripción del proceso de "abliteration", no hay evaluación de calidad ni avisos de uso responsable. Quien lo evalúe debe tratarlo como un artefacto experimental.

La licencia declarada es Apache 2.0, coherente con la familia Qwen, pero las modificaciones de censura/descensura y la cuantización MLX son obra de terceros y no están respaldadas por el desarrollador original. El uso previsto es generación de texto conversacional en inglés y japonés sobre hardware Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia Qwen4; inferencia vía MLX |
| Parámetros totales | ~35.000 millones (según el identificador; recuento no verificado) |
| Parámetros activos | ~3.000 millones (según el identificador; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6 bits (checkpoint MLX cuantizado) |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`) |

Datos adicionales: tamaño del repositorio 46,1 GB; pipeline `text-generation`; etiquetas `uncensored`, `decensored`, `abliterated`, `heretic`, `moe`, `6-bit`. No se especifica el esquema exacto de cuantización MLX (tamaño de grupo, si cuantiza embeddings o head) ni el número de cabezas de atención o expertos.

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base: un transformer de mezcla de expertos de la familia Qwen4, con un total reportado de ~35B parámetros y ~3B activos por token. Esta relación de esparsidad invertida (unos 3B activos para un cuerpo de 35B) implica que, en inferencia, el coste computacional por token se acerca al de un modelo denso de ~3B, mientras que la capacidad de memoria se acerca a la de un denso de 35B. Esa es la razón de ser de este tipo de modelos: buena calidad de conocimiento con memoria de pesos alta pero cálculo por token moderado.

No hay información disponible sobre los datos de entrenamiento del modelo base Qwen4 (número de tokens, composición del corpus, uso de RLHF/DPO o RL con verificación), ni sobre el proceso concreto de "abliteration" aplicado para producir la variante Herectic/Uncensored. Tampoco se documenta si hubo fine-tuning adicional tras la eliminación de directivas de rechazo, ni qué método se empleó (típicamente ablación de direcciones en el espacio de activaciones o edición de pesos en capas específicas, pero no consta). El único dato de proceso verificable es la posterior cuantización a 6 bits y conversión a formato MLX.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento de dominio general y respuesta a instrucciones, heredado del modelo base Qwen4.
- Generación de código, en la medida en que la familia Qwen4 la proporcione; no hay evaluación específica publicada para esta variante.
- Capacidad de mezcla de expertos con activación selectiva, lo que reduce el coste por token frente a un denso de 35B.
- Comportamiento "uncensored": el modelo está intervenido para reducir rechazos, lo que amplía el espectro de solicitudes que responde, pero también elimina barreras de seguridad.
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Tool calling, function calling, modo thinking o capacidades de visión: no disponible (no se documentan en la información proporcionada).

## Casos de uso

- Prototipos de chat local en Mac con Apple Silicon: el formato MLX y la cuantización de 6 bits permiten cargar un modelo de ~35B totales en equipos con memoria unificada grande (por ejemplo, Mac Studio de 64 GB o más) sin depender de CUDA, usando `mlx_lm.generate` o `mlx_lm.server`.
- Exploración de modelos sin filtros de seguridad en entornos de investigación controlados: útil para estudiar el comportamiento de modelos abliterated, comparar respuestas frente al modelo alineado o auditar qué contenidos emergen cuando se eliminan los rechazos, siempre con supervisión humana y sin exposición a usuarios finales.
- Generación creativa en inglés y japonés: escritura de ficción, guiones o contenido con temáticas que los modelos alineados suelen rechazar (violencia narrativa, personajes moralmente ambiguos), en un entorno editorial con revisión posterior.
- Investigación sobre cuantización: al ser un checkpoint de 6 bits derivado de una variante concreta, sirve como caso de estudio para medir la degradación de calidad introducida por la cuantización MLX frente al modelo base en tareas de inglés y japonés.
- Traducción y asistencia bilingüe inglés-japonés en local: la ventana de contexto no está documentada, por lo que solo es recomendable para documentos cortos hasta validar el límite real del modelo base.
- Evaluación comparativa de arquitecturas MoE esparsas: medir latencia y throughput en MLX de un MoE ~35B/3B frente a densos de 7B-8B para presupuestos de memoria unificada de 32-64 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos de MMLU, HumanEval, GSM8K, MT-Bench ni de evaluación en japonés. Tampoco hay mediciones de latencia o throughput en MLX reportadas por el autor.

## Requisitos de hardware

- El tamaño del repositorio es de 46,1 GB, correspondiente a los pesos cuantizados a 6 bits más el overhead de MLX. La memoria necesaria para cargar el modelo será del orden de ese tamaño más una reserva para activaciones y caché KV, por lo que conviene disponer de más de 50 GB de memoria unificada o VRAM. Cifra orientativa, no verificada por el autor.
- Hardware objetivo: Apple Silicon con memoria unificada alta (Mac Studio M2/M3 Ultra de 64 GB o más, o MacBook Pro M3/M4 Max de 48-64 GB). En Apple Silicon, MLX suele ofrecer mejor rendimiento que backends genéricos.
- No cabe en GPU de consumo convencionales (RTX 4090 de 24 GB, RTX 5090 de 32 GB) sin descuantizar y volver a cuantizar a un formato inferior (GGUF q4/q5), y el checkpoint publicado está en MLX, no en GGUF, por lo que no es directamente utilizable en llama.cpp ni Ollama.
- Opciones de despliegue: `mlx_lm` (CLI y servidor HTTP compatible con la API de OpenAI) y `mlx` directamente. No hay conversión oficial a GGUF, vLLM ni TGI incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit` | ~35B totales, ~3B activos (según ID, no verificado) | No disponible | en, ja | Apache 2.0 (declarada) | Cuantización MLX 6 bits de un derivado abliterated; 0 descargas, 0 likes |
| `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` | ~35B totales, ~3B activos (según ID) | No disponible | en, ja | Apache 2.0 (declarada) | Modelo base sin cuantizar; no disponible en la información proporcionada |
| Modelo Qwen4 MoE original (familia Qwen4) | Según variante | No disponible en la información proporcionada | Multilingüe | Apache 2.0 | Modelo alineado de referencia; sería el término de comparación natural para medir el efecto de la abliteración |
| Modelos abliterated de la familia Qwen3/DeepSeek | Varios | Varios | Mayormente en (algunos multilingües) | Apache 2.0 o MIT según autor | Alternativas en el ecosistema comunitario de modelos sin filtros; no disponible en detalle en la información proporcionada |

La comparación más relevante es contra el modelo base `OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3` y contra el Qwen4 MoE original: sin evaluaciones publicadas, no es posible afirmar cuánto se degrada la calidad por la abliteración ni por la cuantización a 6 bits.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: es un artefacto recién publicado y sin validación comunitaria. Tratarlo como experimental.
- No hay model card técnica: se desconocen la ventana de contexto, el proceso de abliteración, los datos de entrenamiento adicionales y los esquemas exactos de cuantización. Todos esos parámetros son, por tanto, no verificados.
- El modelo está intencionalmente descensurado: puede generar contenido dañino, ilegal en determinadas jurisdicciones, o inapropiado en contextos profesionales. No debe exponerse a usuarios finales sin filtros de entrada y salida propios.
- Riesgo de alucinación: al eliminar los mecanismos de rechazo, el modelo puede responder con seguridad a preguntas sobre las que no tiene información, en lugar de admitir desconocimiento. La abliteración tiende a agravar este comportamiento.
- Sesgos conocidos: no evaluados. Al ser un derivado de Qwen4 en inglés y japonés, se esperan sesgos culturales asociados a la pre-training data del modelo base, pero no hay mediciones.
- Cobertura de idiomas limitada a inglés y japonés según las etiquetas; desaconsejado para español u otros idiomas sin validación.
- Compatibilidad: el checkpoint está en formato MLX y es específico para Apple Silicon. No es directamente funcional en CUDA, llama.cpp, Ollama ni vLLM sin reconversión.
- Licencia: Apache 2.0 declarada por el autor, lo que permite uso comercial y modificación, pero el autor no es el desarrollador original y no ofrece garantías sobre la procedencia o los derechos de los componentes modificados.
- Los pesos cuantizados a 6 bits pueden presentar degradación de perplejidad y de capacidades de razonamiento prolongado frente al modelo sin cuantizar; sin benchmarks publicados no se puede cuantificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/Qwen4-35B-A3B-Uncensored-Heretic-v3-MLX-6bit
- Modelo base: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3
- Librería MLX: no disponible en la información proporcionada (referencia habitual: `ml-explore/mlx-lm` en GitHub)
- Paper, blog o demos del autor: no disponibles en la información proporcionada.
