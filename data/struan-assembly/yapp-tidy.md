# struan-assembly/yapp-tidy

## Resumen

Yapp Tidy es un modelo de clasificación de tokens (token classification) especializado en la limpieza de texto dictado. Lo desarrolla struan-assembly como componente del pipeline de Yapp, una aplicación de dictado push-to-talk sin conexión, y se sitúa justo después del reconocedor de voz Parakeet TDT 0.6B v3. Su función es eliminar arranques en falso, palabras repetidas, muletillas y la parte incorrecta de una autocorrección, de modo que el texto final resulte natural sin que el modelo reescriba ni invente contenido.

Técnicamente es un fine-tune de ModernBERT-base (answerdotai/ModernBERT-base) exportado a ONNX con cuantización de bloques de 8 bits, lo que reduce el artefacto a 164 MB y permite inferencia en CPU en torno a 25 ms por dictado. En lugar de generar texto, etiqueta cada palabra como `D` (eliminar) o `K|<punct>|<case>` (conservar, con decisión sobre puntuación y mayúsculas), lo que garantiza que no pueda añadir ni alterar palabras: una propiedad valiosa para aplicaciones de dictado donde la fidelidad al habla es crítica.

Su relevancia actual radica en que resuelve un problema muy concreto (la limpieza de disfluencias en transcripciones ASR) con un modelo pequeño, rápido y desplegable en local, sin dependencia de APIs en la nube. Está entrenado únicamente en inglés y su licencia Apache 2.0 facilita la integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base), cabecera de clasificación de tokens |
| Parámetros totales | no disponible (modelo base ModernBERT-base; el autor no publica el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (hereda la de ModernBERT-base; el autor no la especifica) |
| Tipos de cuantización | pesos cuantizados en bloques de 8 bits (ONNX) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 (datos de entrenamiento SODA: CC BY 4.0) |
| Formato de pesos | ONNX (`tagger.onnx`, 164 MB) |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer, y añade una cabeza de clasificación de tokens. Cada palabra recibe una etiqueta a partir de su primer token: `D` para eliminar o `K|<punct>|<case>`, donde `punct` puede ser `keep`, `none`, `,`, `.` o `?` y `case` puede ser `keep`, `upper` o `lower`. Esta formulación evita por completo la generación libre de texto y acota la salida a operaciones de borrado, puntuación y capitalización sobre las palabras originales.

El entrenamiento consistió en un fine-tune de 2 épocas sobre 500.000 turnos conversacionales del dataset SODA (allenai/soda), a los que se añadieron disfluencias mediante reglas, más aproximadamente 1.300 ejemplos de dictado escritos por un LLM local. No se menciona uso de RLHF ni DPO. La exportación a ONNX con cuantización de bloques de 8 bits es la innovación práctica principal: mantiene el tamaño en 164 MB y permite ejecución en CPU. Además, la aplicación Yapp aplica tres reglas de cautela sobre las probabilidades del modelo (umbral de 0,8 para borrar, condiciones sobre el final de una secuencia borrada y protección de "so" y "well" aislados).

## Capacidades

- Limpieza de texto dictado: elimina arranques en falso, repeticiones, muletillas y la mitad incorrecta de una autocorrección.
- Etiquetado por palabra con decisión de puntuación (mantener, quitar, coma, punto, interrogación) y de capitalización (mantener, mayúscula, minúscula).
- Restricción de fidelidad: no puede añadir ni cambiar palabras, solo borrar o ajustar puntuación y mayúsculas.
- Funcionamiento sobre texto ya puntuado, tal como lo produce un reconocedor de voz.
- Inferencia en CPU rápida (unos 25 ms por dictado con 4 hilos).
- Integración como etapa posterior a un ASR (diseñado para Parakeet TDT 0.6B v3).
- No soporta tool calling, agentes, visión, audio ni razonamiento multi-paso; es un modelo de una sola tarea.
- Multilingüe: no; solo inglés.

## Casos de uso

- Dictado push-to-talk en local: se ejecuta tras el ASR para producir texto limpio sin enviar datos a la nube, adecuado para aplicaciones de privacidad estricta como la propia Yapp.
- Transcripción de reuniones: limpia las intervenciones dictadas o transcritas eliminando repeticiones y muletillas antes de generar actas o resúmenes.
- Entrada de texto en herramientas de accesibilidad: permite a usuarios que dictan obtener texto legible con puntuación y mayúsculas corregidas sin reescritura semántica.
- Preprocesado para pipelines de NLP: reduce ruido en transcripciones antes de enviarlas a modelos de resumen, extracción o búsqueda, mejorando la calidad de la entrada.
- Corrección de autocorrecciones en notas de voz: detecta frases como "no, espera" o "perdón" y conserva solo la versión final, útil en aplicaciones de notas rápidas.
- Edición de subtítulos generados por ASR: ajusta puntuación y mayúsculas y elimina disfluencias manteniendo el texto exacto del hablante, sin reescrituras que alteren el contenido.
- Integración en entornos con CPU únicamente: al ejecutarse en ONNX en unos 25 ms, encaja en portátiles y servidores sin GPU para procesar dictados en tiempo real.

## Benchmarks y rendimiento

| Conjunto de prueba | Líneas | Correctas |
|---|---|---|
| Dictados escritos a mano, no vistos en entrenamiento | 100 | 92 |
| Dictados escritos por LLM, reservados | 60 | 49 |
| Correcciones de una prueba real en portátil | 12 | 12 |

Además, sobre 5 grabaciones reales procesadas con Parakeet, la tasa de error de palabra (WER) es del 1,1 % con y sin Yapp Tidy, lo que indica que no degrada el habla limpia. En velocidad, unos 25 ms por dictado en CPU con 4 hilos sobre un Intel Xeon Gold 6230R; la primera versión midió 30 ms en un Apple M4 y 35 ms en una máquina Windows x64. No se han publicado comparaciones con otros modelos de limpieza de disfluencias.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU.
- Tamaño en disco: 164 MB (`tagger.onnx`) más tokenizer y configuración; el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: no aplica; opcionalmente cualquier GPU compatible con ONNX Runtime, aunque el diseño está pensado para CPU.
- Cabe en cualquier equipo consumer: portátiles, mini-PC y servidores sin GPU.
- Despliegue: ONNX Runtime (ejemplo oficial con `onnxruntime` y `tokenizers`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia: aproximadamente 25 ms por dictado en CPU con 4 hilos (Xeon Gold 6230R); 30 ms en Apple M4 y 35 ms en Windows x64 en la versión anterior de igual tamaño y arquitectura.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Yapp Tidy | Clasificador de tokens sobre ModernBERT-base | 164 MB (ONNX 8 bits) | no disponible | Apache 2.0 | Limpieza de disfluencias sin reescritura |
| Modelos generativos de limpieza (p. ej. fine-tunes de LLM pequeños) | Generación de texto | variable | variable | variable | Pueden reescribir y alucinar contenido |
| ASR con puntuación integrada (p. ej. Whisper) | Generación secuencia a secuencia | variable | variable | variable | Transcribe y puntúa, pero no elimina disfluencias de forma selectiva |

No se dispone de datos de benchmarks comparativos directos con alternativas en la información proporcionada; la comparación anterior es cualitativa.

## Limitaciones y advertencias

- Solo funciona en inglés.
- Espera texto de entrada ya puntuado, como el que produce un ASR; con texto sin puntuar apenas actúa.
- No reescribe la gramática ni reestructura frases; su alcance se limita a borrar y ajustar puntuación y mayúsculas.
- "Like" y "basically" son ambiguos y a veces elimina uno que era intencionado.
- Las métricas de precisión dependen de las reglas de cautela de la aplicación Yapp (umbral de 0,8, condiciones de borrado y protección de "so"/"well"); sin ellas el comportamiento puede diferir.
- Riesgo de borrados erróneos en habla limpia, aunque los datos indican que no degrada el WER en grabaciones reales.
- Licencia Apache 2.0 permite uso comercial; los datos de entrenamiento SODA están bajo CC BY 4.0, lo que conviene verificar según el uso previsto.
- No apto para tareas de generación, razonamiento, código, visión ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/struan-assembly/yapp-tidy
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- ASR asociado: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/soda
- Repositorio de la aplicación Yapp: https://github.com/Struan-Assembly
