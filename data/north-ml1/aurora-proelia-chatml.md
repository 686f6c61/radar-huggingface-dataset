# North-ML1/Aurora-Proelia-ChatML

## Resumen

Aurora Proelia ChatML es un modelo de lenguaje experimental de 207 millones de parámetros (221.278.208 según los pesos en safetensors) publicado por North-ML1. Se trata de una variante del checkpoint Aurora Proelia, reentrenada mediante SFT sobre una superficie ChatML convencional basada en roles, de modo que las aplicaciones pueden enviar turnos de sistema, usuario y asistente en un formato estándar. El modelo original empleaba el esquema nativo `Question:` / `Answer:`.

La relevancia de esta variante es acotada y muy específica: el autor documenta que el checkpoint base tendía a repetir el prompt ChatML en lugar de responder, y que este ajuste de 2.048 actualizaciones efectivas de SFT consigue que el modelo responda a prompts ordinarios de identidad y de Python dentro del formato de roles. No se trata de un modelo de conocimiento general nuevo, sino de un trabajo de adaptación de interfaz sobre un modelo de investigación de pequeño tamaño.

Arquitectura propietaria denominada Aurora, con runtime nativo propio y un adaptador de código remoto para Transformers. El modelo está pensado como release público de investigación de North ML, con licencia restringida, sin benchmarks oficiales de leaderboard y con capacidad limitada a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aurora (arquitectura personalizada, requiere `trust_remote_code`); transformer, detalles no disponibles |
| Parametros totales | 221.278.208 (etiquetado como 207M por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors, 0,4 GB) |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (sin licencia open source concedida; derechos reservados por el propietario del repositorio) |
| Formato de pesos | safetensors, con código de runtime propio (`aurora`) y adaptador de código remoto para Transformers |

## Arquitectura y entrenamiento

El modelo es un checkpoint Aurora personalizado, no un transformer estándar de Hugging Face. El repositorio incluye un runtime nativo Aurora y un adaptador de código remoto que permite cargarlo mediante `AutoTokenizer` y `AutoModelForCausalLM` con `trust_remote_code=True`. No se han publicado detalles sobre el número de capas, dimensiones ocultas, mecanismo de atención ni composición del corpus de preentrenamiento.

El ajuste realizado consiste en 2.048 actualizaciones efectivas de SFT sobre un corpus ChatML con enmascaramiento de respuestas (answer-masked), partiendo del candidato Aurora ya publicado. El objetivo declarado del autor es enseñar la superficie de entrada/salida del formato de roles, no inyectar conocimiento nuevo. El formato de inferencia es ChatML estándar con los tokens especiales de inicio y fin de turno (`<|im_start|>` y `<|im_end|>`), y el system prompt de referencia identifica al asistente como "Ember Proelia". No se documenta RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés dentro del formato ChatML de roles (system, user, assistant).
- Respuesta a prompts ordinarios de identidad y a preguntas simples como "What is Python?" a través del formato de roles, que es la mejora principal frente al checkpoint base.
- Seguimiento de un system prompt para fijar tono y estilo de respuesta directa y concisa.
- Compatibilidad con el ecosistema Transformers mediante `apply_chat_template` y `generate`.
- Ejecución mediante un script de inferencia local (`inference.py`) con modo de prompt único o chat interactivo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés.
- Razonamiento aritmético y manejo de incertidumbre: explícitamente débiles según el autor.

## Casos de uso

- Pruebas de integración de pipelines conversacionales: sirve para validar el cableado de plantillas ChatML, tokens especiales y enmascaramiento de turnos en una aplicación antes de migrar a un modelo mayor, gracias a su tamaño reducido y a su formato de roles estándar.
- Prototipado de asistentes con system prompt: permite experimentar con instrucciones de sistema que fijan tono y concisión en un modelo de 0,4 GB, adecuado para iterar rápido en local.
- Docencia y demostración de SFT de formato: el par de checkpoints (base y ChatML) y los ficheros de benchmarks permiten ilustrar cómo un ajuste de superficie cambia el comportamiento de un modelo pequeño sin alterar su conocimiento.
- Evaluación de runtimes personalizados: útil para probar el runtime nativo Aurora y el adaptador de código remoto de Transformers en entornos controlados antes de adoptar arquitecturas no estándar.
- Generación de respuestas cortas y directas en inglés para tareas de relleno o plantillas, donde la precisión factual no es crítica y se aporta contexto mediante recuperación.
- Base para experimentos de investigación sobre formatos de prompt: al ser un modelo pequeño y con pesos abiertos en safetensors, es viable reentrenarlo o ajustarlo en hardware modesto para estudiar efectos de formato.

## Benchmarks y rendimiento

Datos publicados por el autor sobre mini-slices de datasets públicos de Hugging Face, no evaluaciones oficiales de leaderboard:

| Benchmark | Aurora publicado | Candidato ChatML |
|---|---:|---:|
| MMLU (57 preguntas) | 14/57 · 24,6 % | 16/57 · 28,1 % |
| ARC-Challenge (50 preguntas) | 13/50 · 26,0 % | 15/50 · 30,0 % |
| HellaSwag (50 preguntas) | 19/50 · 38,0 % | 19/50 · 38,0 % |
| GSM8K (50 preguntas) | 1/50 · 2,0 % | 0/50 · 0,0 % |

Los resultados completos están en `benchmarks.json`, `regression_comparison.json` y `chatml_smoke.json` del repositorio. No hay datos de latencia ni throughput publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,4 GB en safetensors; en precisión original cabe holgadamente en cualquier GPU consumer con 4 GB o más. En cuantizaciones de 8 o 4 bits el requisito sería inferior a 1 GB, aunque no se publican ficheros GGUF ni cuantizaciones listas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también CPU para pruebas puntuales dado el tamaño.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: runtime nativo Aurora incluido en el repositorio (`inference.py`), o Transformers con `trust_remote_code=True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura personalizada, estos motores probablemente no lo soporten sin trabajo adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aurora-Proelia-ChatML | 221 M | no disponible | other (derechos reservados) | safetensors + código remoto | Variante ChatML de un modelo de investigación; benchmarks muy limitados |
| Aurora-Proelia (base) | 207 M (aprox.) | no disponible | other | safetensors + runtime nativo | Checkpoint original con formato `Question:` / `Answer:`; tiende a repetir prompts ChatML |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens (según model card pública) | Apache 2.0 | safetensors, GGUF | Alternativa open source con soporte amplio en llama.cpp y Ollama |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens (según model card pública) | Apache 2.0 | safetensors, GGUF | Mayor capacidad y contexto, con tool calling documentado |

La comparación con modelos de la misma franja de tamaño queda limitada porque las especificaciones de contexto y cuantización de Aurora no están publicadas y su licencia no permite uso comercial sin acuerdo.

## Limitaciones y advertencias

- Razonamiento aritmético y multi-paso poco fiable: 0 % en GSM8K sobre 50 preguntas en esta variante.
- Manejo de incertidumbre y preguntas especializadas sin contexto: débiles según el propio autor.
- Riesgo alto de alucinación en hechos actuales o conocimiento factual; se recomienda aportar contexto de recuperación y verificar respuestas.
- Solo inglés; no hay soporte multilingüe documentado.
- Seguimiento de instrucciones complejas limitado por el tamaño y por el alcance del ajuste, que solo enseña la superficie de formato.
- Licencia `other` sin concesión open source: el uso comercial requiere acuerdo con el propietario del repositorio.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse antes de usarlo en entornos no confiables.
- Arquitectura no estándar: sin soporte previsible en motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) y sin cuantizaciones publicadas.
- Los benchmarks son mini-slices de 50 a 57 preguntas, con alta varianza; no deben interpretarse como evaluaciones de leaderboard.
- Modelo de investigación con 16 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Aurora-Proelia-ChatML
- Checkpoint base Aurora Proelia: https://huggingface.co/North-ML1/Aurora-Proelia
- Organización North ML en Hugging Face: https://huggingface.co/North-ML1
- Ficheros de evaluación en el repositorio: `benchmarks.json`, `regression_comparison.json`, `chatml_smoke.json`
- Script de inferencia local: `inference.py` (incluido en el repositorio)
- Paper, blog o demo adicionales: no disponibles
