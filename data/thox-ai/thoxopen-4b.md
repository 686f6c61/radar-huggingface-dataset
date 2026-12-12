# Thox-ai/ThoxOpen-4B

## Resumen

ThoxOpen-4B es un paquete de configuración publicado por Thox-ai sobre los pesos del modelo base Qwen3-4B de Alibaba Qwen. No se trata de un fine-tune ni de un modelo entrenado por THOX: el repositorio contiene únicamente el Modelfile de Ollama, un manifiesto de release y un Knowledge Pack en JSONL; los pesos reales los descarga Ollama desde el tag `qwen3:4b` fijado. La personalización consiste en un perfil de sistema ("THOX Open") que fuerza respuestas directas y control por parte del usuario, más un pequeño paquete de conocimiento versionado para recuperación local.

El modelo se posiciona como el nivel pequeño y rápido de la familia ThoxOpen para portátiles, por debajo de ThoxOpen-8B y ThoxOpen-14B, con el objetivo de inferencia local en hardware modesto mediante Ollama. THOX reporta 10,74 tok/s en generación larga sobre CPU x86_64 de 4 vCPU y 8 GB de RAM, con una huella residente de 3,89 GB y contexto de 8.192 tokens.

Su relevancia es limitada y debe interpretarse con cautela: no aporta capacidades nuevas sobre Qwen3-4B, sino un envoltorio de despliegue con perfil de sistema y un conjunto de ocho entradas de conocimiento verificado. Es útil como ejemplo de empaquetado reproducible sobre Ollama y como opción de arranque rápido en equipos sin GPU, pero no constituye una mejora de rendimiento ni de calidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B; no se detalla en la model card) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en la evaluación reportada) |
| Tipos de cuantizacion | no disponible (Ollama sirve el tag por defecto, ~2,5 GB; no se listan variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (heredada de Qwen3; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile; los pesos se obtienen del tag `qwen3:4b` de Ollama, no se alojan en el repositorio |

## Arquitectura y entrenamiento

La model card declara explícitamente que no ha habido entrenamiento: "No training. Base: Qwen/Qwen3-4B via Ollama tag qwen3:4b". La arquitectura subyacente es, por tanto, la de Qwen3-4B, un transformer denso de 4.000 millones de parámetros; la ficha del autor no reproduce detalles de capas, atención ni composición del dataset de preentrenamiento, por lo que esos datos quedan como no disponibles en esta fuente.

La "customización" consiste en dos artefactos: un perfil de sistema en el Modelfile (`profiles/SYSTEM-open.txt`) que modula el estilo de respuesta hacia la franqueza y el control del usuario, y el THOX Knowledge Pack v0.1, un fichero JSONL de 4.652 bytes con ocho entradas públicas verificadas que se inyectan para recuperación local. No hay RLHF, DPO ni decodificación especulativa propios de este release; cualquier innovación de ese tipo provendría del Qwen3-4B original y no se documenta aquí.

## Capacidades

- Generación de texto y respuestas directas en inglés, con el perfil de sistema THOX Open aplicado por encima del comportamiento base de Qwen3-4B.
- Modo de razonamiento híbrido heredado de Qwen3: la evaluación reporta velocidades distintas con thinking activado (9,8–11,9 tok/s) y desactivado (17–20 tok/s), lo que implica soporte de etiquetas think.
- Recuperación local sobre el Knowledge Pack v0.1: ocho temas (marca, campaña, dispositivos, resultados publicados del modelo, MeshStack, ThoxMind, política de enrutado y privacidad) respondidos a partir del pasaje suministrado, con 8/8 de acierto reportado.
- Uso como endpoint local compatible con OpenAI a través de Ollama, apto para ThoxChat y MeshStack Desktop.
- Funcionamiento totalmente offline y autónomo; el runtime opcional de THOX añade descubrimiento MeshStack y ejecución autorizada.
- No se documentan capacidades de visión, audio, tool calling nativo ni agentes multi-paso en la información disponible.

## Casos de uso

- Preguntas rápidas y borradores en portátiles sin GPU: con 3,89 GB de huella residente y 10,74 tok/s en CPU, el modelo cabe en equipos de 8 GB de RAM y permite redactar correos, resúmenes o notas sin conexión.
- Resumen de documentos cortos: los 8.192 tokens de contexto configurados admiten artículos, actas o hilos de correo de extensión moderada, con la ventaja de que todo el procesamiento ocurre en local.
- Asistente de escritorio integrado en ThoxChat o MeshStack Desktop: al exponerse mediante el endpoint compatible con OpenAI de Ollama, se puede conectar a interfaces existentes sin adaptadores adicionales.
- Enrutado y ayuda de clasificación en pipelines locales: la model card lo describe como "routing-adjacent assistance", adecuado para tareas de etiquetado o derivación de consultas donde no se requiere un 8B.
- Consulta de un corpus pequeño y controlado: el Knowledge Pack v0.1 demuestra el patrón de inyectar un JSONL de entradas verificadas para respuesta basada en pasaje, replicable con documentación interna propia.
- Despliegue de referencia para evaluar Ollama en hardware modesto: sirve como plantilla reproducible (Modelfile + manifiesto + knowledge pack) para equipos que quieran versionar su propia configuración de un modelo base.
- Pruebas de humo de infraestructura: la suite de fábrica (3/3) y la trampa de topología fabricada (rechazada sin inventar) lo hacen útil como verificación de que un despliegue local responde y no alucina topologías inexistentes.

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones propias de THOX del 31 de octubre de 2026, sobre CPU x86_64 sin GPU (clase 4 vCPU / 8 GB RAM), contexto de 8.192 tokens.

| Metrica | Resultado |
|---|---:|
| Throughput en generación larga (1.024 tokens) | 10,74 tok/s |
| Throughput en respuestas cortas con thinking | 9,8–11,9 tok/s |
| Throughput en respuestas cortas sin thinking | 17–20 tok/s |
| Huella residente en carga | 3,89 GB RAM |
| Preguntas de fábrica | 3/3 |
| Grounding del Knowledge Pack v0.1 | 8/8 temas |
| Trampa de topología fabricada | Rechazada, sin fabricación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 3,89 GB de RAM residente en carga según la medición del autor; el tag por defecto de Ollama ocupa aproximadamente 2,5 GB en disco.
- GPU recomendadas: no se especifican; la evaluación es exclusivamente CPU. Cualquier GPU compatible con Ollama puede acelerar la inferencia, pero no hay cifras publicadas.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 6 GB o más de VRAM al tratarse de un modelo de 4B, aunque el autor no aporta mediciones al respecto.
- Opciones de despliegue: Ollama es la vía oficial (`ollama run Thox-ai/thoxopen-4b`) y también permite construir desde el repositorio con `ollama create`. No se documentan vLLM, llama.cpp directo ni TGI para este paquete.
- Latencia y throughput: 10,74 tok/s en generación larga y 17–20 tok/s sin thinking, medidos en CPU de 4 vCPU; en GPU no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxOpen-4B | 4B | 8.192 (configurado) | No (empaquetado sobre Qwen3-4B) | Apache-2.0 | Ollama y Hugging Face (solo empaquetado) |
| Qwen3-4B | 4B | no disponible en esta fuente | Sí (modelo base original) | Apache-2.0 | Hugging Face y Ollama |
| ThoxOpen-8B | 8B | no disponible | No (empaquetado) | no disponible | Ollama (familia ThoxOpen) |
| ThoxOpen-14B | 14B | no disponible | No (empaquetado) | no disponible | Ollama (familia ThoxOpen) |

La comparación relevante es con el propio Qwen3-4B: ThoxOpen-4B no modifica los pesos, de modo que su rendimiento intrínseco es el del base, y la diferencia se limita al perfil de sistema y al Knowledge Pack. Frente a los modelos de 8B y 14B de la misma familia, la ventaja es el menor consumo de memoria y la posibilidad de ejecutarse en equipos de 8 GB de RAM.

## Limitaciones y advertencias

- No es un modelo entrenado: los pesos son idénticos a Qwen3-4B y cualquier limitación del base (sesgos, alucinaciones, conocimiento desactualizado) se hereda sin cambios.
- La model card niega explícitamente que sea un fine-tune de rechazo mínimo o "uncensored"; la franqueza declarada proviene solo del perfil de sistema y puede no sostenerse fuera de ese contexto.
- Idioma: solo se declara inglés; el rendimiento en castellano no está evaluado ni garantizado.
- Contexto limitado a 8.192 tokens en la configuración medida, insuficiente para documentos largos o conversaciones multi-turno extensas.
- El Knowledge Pack v0.1 contiene únicamente ocho entradas; su utilidad fuera de esos temas es nula y no sustituye a un sistema RAG real.
- Licencia Apache-2.0 heredada de Qwen3: es necesario conservar el aviso Apache; los elementos propios de THOX (perfil de sistema, knowledge pack y empaquetado) no detallan términos adicionales.
- El repositorio tiene 0,0 GB y no aloja pesos: sin conexión a Ollama no se puede ejecutar el modelo, lo que introduce una dependencia de ese registro.
- Las métricas provienen del propio autor (3/3 y 8/8 en pruebas internas) y no han sido verificadas de forma independiente; el modelo registra 0 descargas y 0 likes en el momento de la consulta.
- No hay datos publicados sobre tool calling, agentes o uso en producción, por lo que no se recomienda asumir esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOpen-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Ejecución en Ollama: `ollama run Thox-ai/thoxopen-4b`
- Repositorio de descarga: `hf download Thox-ai/ThoxOpen-4B --local-dir ./ThoxOpen-4B`
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
