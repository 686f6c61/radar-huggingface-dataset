# Thox-ai/Thox-Sera

## Resumen

Thox-Sera es una configuración de persona ("persona configuration") publicada por Thox-ai sobre los pesos de Qwen/Qwen3-8B. No se trata de un modelo entrenado desde cero ni de un fine-tuning con nuevos pesos: el repositorio empaqueta un Modelfile, un manifiesto y un "Knowledge Pack" (v0.1) que definen el perfil de Sera, una persona digital sintética con rol de "compliance judge" especializada en cumplimiento normativo, privacidad, revisión de afirmaciones comerciales y revisión de licencias. Los pesos son los de Qwen3-8B, byte a byte idénticos al modelo base fijado.

El modelo se distribuye principalmente como GGUF cuantizado Q4_K_M (5,23 GB) para ejecución local con llama.cpp y Ollama, con soporte declarado para dispositivos THOX (ThoxMini y ThoxClip, placa Allwinner A733 con 12 GB de RAM) y una ventana de contexto configurada de 32.768 tokens. Su propuesta diferencial es "local-first" y orientada a privacidad: la persona y su base de conocimiento se aplican mediante configuración y prompt de sistema, no mediante reentrenamiento, lo que permite auditar exactamente qué pesos se ejecutan.

Es relevante ahora porque ejemplifica una categoría emergente: modelos de persona empaquetados sobre pesos abiertos con licencia Apache 2.0, pensados para despliegue en dispositivo y para tareas de revisión con trazabilidad. La model card advierte explícitamente de que el repositorio de Hugging Face contiene solo el empaquetado, y de que la build ejecutable se publica en Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B; no se detalla en la informacion disponible) |
| Parametros totales | 8B (modelo base Qwen/Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado para dispositivos THOX) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado, 5,23 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / Ollama); pesos base en safetensors en el repositorio de Qwen |

Datos adicionales del empaquetado: fichero `thox-sera:latest` de 5.225.374.496 bytes (5,23 GB), SHA256 `a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f`. Pico de RAM medido en dispositivo: 10.028 MB. Comparte fichero de pesos con `Thox-ai/thoxmeshgroup-federated-8b`. El tamano del repositorio en Hugging Face figura como 0.0 GB.

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de 8.000 millones de parámetros con modo de razonamiento (etiquetas think) y soporte de function calling nativo. Thox-ai no aporta detalles adicionales sobre la arquitectura interna en la información disponible.

Lo relevante de Thox-Sera es que no hay entrenamiento propio: la model card indica que THOX "configuró" los pesos, no los entrenó, y que los pesos son los de Qwen3-8B "byte-identical to the pinned base". La personalización se aplica mediante tres capas de configuración: un Modelfile, un perfil de persona (prompt de sistema con rol, estilo de trabajo y restricciones) y un Knowledge Pack v0.1 con entradas de conocimiento de THOX. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO, porque no los hay a nivel de este empaquetado.

La evaluación publicada se ejecutó con el prompt de persona de la página reemplazado por un prompt de sistema plano, de modo que los resultados miden los pesos, la plantilla y los ajustes, no el efecto de la persona.

## Capacidades

- Generación de texto en inglés con razonamiento explícito mediante etiquetas think (modo "thinking on" en la evaluación).
- Razonamiento matemático: resolución de problemas de aritmética de varios pasos (GSM8K) y matemáticas de nivel escolar avanzado (MATH niveles 1 a 4).
- Razonamiento de sentido común y conocimiento científico a nivel de bachillerato (ARC-Challenge).
- Function calling / tool calling nativo: emisión de llamadas a herramientas en formato estructurado.
- Discriminación de herramienta: capacidad de no emitir llamada cuando ninguna herramienta ofrecida es aplicable.
- Agentes y razonamiento multi-paso: la combinación de thinking mode y tool calling permite cadenas de razonamiento con invocación de herramientas intermedias.
- Rol de persona: responde "in role" como Sera, jueza de cumplimiento, con especialización declarada en compliance, privacidad, revisión de afirmaciones y revisión de licencias.
- Grounding en conocimiento suministrado: cuando se le facilitan entradas del Knowledge Pack, fundamenta los hechos de THOX en ellas.
- Negativa a confirmar estado de sistemas en vivo que no puede observar.
- Multilingüe: no disponible; la model card declara únicamente inglés.
- Visión y audio: no soportados (pipeline text-generation).

## Casos de uso

- Revisión de cumplimiento normativo y privacidad en local: el modelo se ejecuta en dispositivo con Ollama y una ventana de 32.768 tokens, de modo que se pueden cargar políticas, contratos o avisos de privacidad completos y obtener un análisis sin enviar datos a terceros. Es adecuado porque el empaquetado es "local-first" y el pico de RAM medido (10.028 MB) cabe en hardware de 12 GB.
- Revisión de licencias de dependencias y contenidos: con el rol de compliance judge y el Knowledge Pack, el modelo puede revisar textos de licencias y señalar obligaciones o incompatibilidades, apoyándose en las entradas de conocimiento suministradas en lugar de inventar términos.
- Revisión de afirmaciones comerciales (claims review): útil para contrastar copy de marketing contra políticas internas cargadas en el contexto, con la ventaja de que el modelo declina confirmar estado de sistemas que no ve.
- Asistente de atención interna con function calling: los resultados de tool calling (100% de llamadas nativas emitidas sobre 146 prompts, 100% de no-llamada cuando ninguna herramienta aplica) lo hacen apto para orquestar consultas a APIs internas mediante herramientas, aunque la tasa de coincidencia exacta (52,7%) obliga a validar argumentos en el cliente.
- Automatización de tareas matemáticas y de cálculo en flujos internos: con 89,3% en GSM8K y 73,3% en MATH niveles 1 a 4, sirve para presupuestos, estimaciones y comprobaciones aritméticas de complejidad media, siempre con verificación posterior.
- Despliegue en dispositivos THOX (ThoxMini, ThoxClip): el empaquetado está probado en Ollama 0.40.17 sobre Allwinner A733 con 12 GB, lo que permite integrar la persona en hardware dedicado con contexto de 32.768 tokens.
- Evaluación de configuraciones de persona frente a pesos base: al separar pesos de configuración, es un caso de uso válido para investigar cuánto del comportamiento observado proviene del prompt de sistema y cuánto de los pesos, reejecutando la evaluación THOX estándar con y sin perfil.

## Benchmarks y rendimiento

Evaluación estándar THOX ejecutada el 2026-12-03 sobre el modelo publicado en Ollama, 150 ítems por conjunto, Ollama 0.40.17, thinking activado, semilla por ítem y prompt de sistema plano. La columna "Base" figura como "not measured" en todos los casos.

| Test | Base (Qwen3-8B) | Thox-Sera |
|---|---|---|
| GSM8K accuracy | no medido | 89,3% |
| MATH L1-4 accuracy | no medido | 73,3% |
| ARC-Challenge accuracy | no medido | 92,7% |
| Tool calls: llamada nativa emitida | no medido | 100,0% |
| Tool calls: coincidencia exacta | no medido | 52,7% |
| No emitir llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K mediana de tokens de respuesta | no medido | 1.032 |
| MATH mediana de tokens de respuesta | no medido | 1.826 |
| ARC mediana de tokens de respuesta | no medido | 525 |

Notas de lectura publicadas por el autor: conjuntos pequeños (margen de ±4 puntos a 150 ítems y ±7 a 50), medidos en un solo PC, por lo que diferencias pequeñas deben tratarse como empates. El conjunto de function calling consta de 146 prompts retenidos y el de no-llamada de 100 preguntas. No hay mediciones de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

Rendimiento de inferencia declarado (de la tarjeta anterior, no re-medido para esta página): 8,11 tok/s en generación long-form sobre CPU, con huella de 6,68 GB, medido el 2026-10-31.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero Q4_K_M ocupa 5,23 GB; el pico de RAM medido en dispositivo es de 10.028 MB con contexto de 32.768 tokens.
- GPU recomendadas: no disponible (la model card no publica requisitos de GPU; las mediciones son en CPU y en dispositivo Allwinner A733).
- Cabe en GPU de consumo: no disponible como dato medido; por tamaño de fichero (5,23 GB) es compatible con GPUs de 8 GB o más en teoría, pero el autor no publica esa medición.
- Dispositivos validados: ThoxMini (Allwinner A733, 12 GB) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB), ambos con Q4_K_M y contexto de 32.768.
- Opciones de despliegue: Ollama (probado en 0.40.17, comando `ollama run Thox-ai/thox-sera`), llama.cpp (formato GGUF). No se documentan despliegues con vLLM ni TGI.
- Latencia y throughput: 8,11 tok/s en long-form sobre CPU (medición del 2026-10-31). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-Sera | 8B (Qwen3-8B) | 32.768 | GSM8K 89,3%, MATH L1-4 73,3%, ARC-C 92,7% | Apache 2.0 | Ollama, GGUF Q4_K_M |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | no medido en la evaluacion THOX | Apache 2.0 | Hugging Face, safetensors |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | no disponible | mismos pesos compartidos (mismo SHA256) | Apache 2.0 | Ollama |

La comparación directa con el base Qwen3-8B no es posible con los datos disponibles: la propia model card indica "base not evaluated yet". Frente a `thoxmeshgroup-federated-8b`, la diferencia es únicamente de nombre, prompt de sistema y ajustes, ya que ambos sirven el mismo fichero de pesos. Otras alternativas de 8B de la misma categoría no se han evaluado en la información disponible.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son Qwen3-8B sin modificar. Cualquier mejora atribuida a la "persona" proviene de configuración y prompt, no de aprendizaje, y puede desaparecer si se sustituye el prompt de sistema (de hecho, la evaluación publicada se hizo con prompt plano).
- El repositorio de Hugging Face contiene solo el empaquetado (Modelfile, manifiesto, Knowledge Pack); la build ejecutable está en Ollama. El tamaño del repo figura como 0.0 GB.
- Solo inglés declarado. No hay soporte multilingüe documentado, lo que es una limitación seria para uso en castellano.
- Tasa de coincidencia exacta en tool calling del 52,7%: aunque emite llamadas nativas en el 100% de los casos, los argumentos no siempre son exactos. En producción es obligatorio validar y sanear los argumentos en el cliente antes de ejecutar herramientas.
- Evaluación con conjuntos pequeños (150 ítems, ±4 puntos de margen) y en un único PC: los números deben interpretarse con cautela y no compararse con benchmarks de mayor escala.
- La columna base está sin medir, por lo que no se puede cuantificar la contribución de la configuración frente a los pesos originales.
- Riesgo de alucinación: como cualquier modelo de 8B, puede generar afirmaciones incorrectas; el empaquetado mitiga parcialmente este riesgo anclando hechos de THOX al Knowledge Pack y declinando confirmar estado de sistemas en vivo, pero no elimina el riesgo en dominios externos.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; aun así, conviene revisar las condiciones de los pesos base de Qwen3-8B y del Knowledge Pack, que no se detallan.
- Claims no re-medidos: la sección de la tarjeta anterior (rendimiento 8,11 tok/s, "Persona checks PASS") no fue re-medida para esta página, según advierte el propio autor.
- El modelo se presenta como "digital human" sintético; en contextos de atención al usuario debe declararse su naturaleza sintética.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/Thox-Sera
- Modelo en Ollama: https://ollama.com/Thox-ai/thox-sera
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Recursos gráficos citados en la model card: https://huggingface.co/Thox-ai/Thox-Sera/resolve/main/assets/thox-sera-badges.png, https://huggingface.co/Thox-ai/Thox-Sera/resolve/main/assets/thox-sera-stack.png, https://huggingface.co/Thox-ai/Thox-Sera/resolve/main/assets/devices.png, https://huggingface.co/Thox-ai/Thox-Sera/resolve/main/assets/thox-sera-accuracy.png, https://huggingface.co/Thox-ai/Thox-Sera/resolve/main/assets/thox-sera-tools.png, https://huggingface.co/Thox-ai/Thox-Sera/resolve/main/assets/thox-sera-tokens.png
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
