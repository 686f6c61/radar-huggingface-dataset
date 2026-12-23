# Stelath/tern-e2b-coreml

## Resumen

Tern E2B es un modelo de generacion de texto especializado en la limpieza de dictado en ingles sobre Apple Silicon, desarrollado por el usuario Stelath. Su tarea concreta es recibir la transcripcion de un mensaje hablado y devolver el texto que el hablante queria escribir: elimina arranques falsos, muletillas y correcciones abandonadas, conserva repeticiones deliberadas y mantiene las preguntas como preguntas. Es el sucesor solo-texto de Tern 0.8B.

El modelo parte de google/gemma-4-E2B-it de Google DeepMind, cuyos pesos han sido adaptados para el runtime Glide y convertidos a un layout de ejecucion distinto, manteniendo vocabulario, tokenizador y arquitectura originales de Gemma. Se distribuye en dos formatos: paquetes Core ML para Glide (unos 6,14 GB antes de compilacion, con la actualizacion aprendida ya fusionada) y un adaptador LoRA de rango 8 para MLX destinado a pruebas e investigacion.

Su relevancia es practica: cubre un nicho muy concreto (post-procesado de dictado en local, sin nube) con un modelo pequeno, cuantizado a 4 bits y optimizado para Neural Engine, lo que permite ejecutarlo en equipos Apple con recursos modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (siete bloques decodificadores en el layout Core ML: tres con estado y cuatro que comparten claves y valores del tercero) |
| Parametros totales | No disponible (el modelo base es Gemma 4 E2B; el repo ocupa 6,2 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | Cache de 512 posiciones en el runtime Core ML; cada paso procesa 16 posiciones |
| Tipos de cuantizacion | 4 bits empaquetados (filas de 4 bits en `tokens.bin` y `layers.bin`); adaptador MLX de rango 8 sobre base 4-bit |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquetes Core ML (Glide) y adaptador MLX; tablas binarias `tokens.bin` y `layers.bin` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 4 E2B IT, un transformer decodificador. En la conversion a Core ML el modelo se reparte en diez paquetes: una proyeccion, siete bloques decodificadores y dos cabezas de vocabulario. Los tres primeros bloques mantienen estado y los cuatro ultimos comparten claves y valores con el tercero. El host lee filas cuantizadas a 4 bits, calcula las entradas de posicion y mascara, y llama a los paquetes; la CPU gestiona la seleccion de tokens en paralelo al calculo en Neural Engine. El adaptador MLX es un LoRA de rango 8 separado, pensado para pruebas y experimentacion.

Los datos de entrenamiento incluyeron texto publico, transcripciones de habla publicas y dictados sinteticos, con ejemplos emparejados de limites de frase reales frente a pausas. Las dos ultimas etapas de entrenamiento usaron replay para retener habilidades previas. La seleccion del modelo se hizo con ejemplos de desarrollo que tambien informaron el diseno de datos, por lo que las puntuaciones sobre esos ejemplos son diagnosticas y no deben interpretarse como precision esperada en usuarios nuevos. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles orientada a la limpieza de dictado: eliminacion de muletillas, arranques falsos y correcciones abandonadas.
- Conservacion de repeticiones deliberadas y de correcciones explicitas del hablante.
- Normalizacion de puntuacion, mayusculas, numeros y formato.
- Mantenimiento de la intencion: las preguntas se devuelven como preguntas y las peticiones no se ejecutan ni se expanden.
- Soporte de modo de razonamiento desactivable mediante el parametro `enable_thinking=False` en la plantilla de chat de MLX.
- No acepta audio directamente: trabaja solo con texto ya transcrito.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.

## Casos de uso

- Dictado en local sobre macOS: el usuario habla, el sistema transcribe y Tern E2B convierte la transcripcion en texto limpio antes de insertarlo en el editor, todo en el dispositivo sin enviar audio ni texto a la nube.
- Mensajeria y correo: limpiar mensajes dictados en aplicaciones de chat o clientes de correo, eliminando muletillas y corrigiendo puntuacion, gracias a la cache de 512 posiciones que cubre mensajes de longitud media.
- Notas de reunion: post-procesar transcripciones de intervenciones habladas para obtener actas legibles, conservando las correcciones que el hablante hace sobre la marcha.
- Accesibilidad: asistencia a personas con movilidad reducida que dictan en lugar de teclear, con un modelo pequeno que cabe en un portatil Apple y responde con baja latencia.
- Integracion en pipelines de productividad: el adaptador MLX permite probar y ajustar el comportamiento en Python con `mlx-lm` antes de desplegar la version Core ML en una aplicacion nativa.
- Investigacion sobre post-procesado de ASR: el adaptador LoRA de rango 8 sirve como punto de partida para experimentar con limpieza de dictado en otros dominios o estilos.
- Prototipado de asistentes de voz: como etapa intermedia entre un motor de reconocimiento de voz y un generador de respuestas, evitando que el modelo de chat reciba transcripciones sucias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que las puntuaciones sobre los ejemplos de desarrollo son diagnosticas y no deben leerse como precision esperada en usuarios nuevos.

## Requisitos de hardware

- VRAM/almacenamiento: unos 6,14 GB de paquetes Core ML antes de compilacion, mas los archivos del tokenizador y las tablas binarias; el repo completo ocupa 6,2 GB.
- GPU recomendadas: equipos Apple Silicon con Neural Engine (la model card no especifica chips concretos).
- Cabe en hardware de consumo Apple: si, al estar disenado para Neural Engine y CPU en macOS; no se documenta soporte para GPU NVIDIA.
- Opciones de despliegue: runtime Glide con paquetes Core ML (requiere el runner correspondiente y no es intercambiable con instalaciones previas de Qwen); MLX con `mlx-lm 0.32.2` y el adaptador de rango 8 sobre la base `mlx-community/gemma-4-e2b-it-4bit` en la revision fijada.
- Latencia y throughput: no disponibles; cada paso procesa 16 posiciones con cache de 512 posiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tern E2B | No disponible (base Gemma 4 E2B) | 512 posiciones (cache Core ML) | Limpieza de dictado en ingles | Apache 2.0 | Core ML (Glide) y adaptador MLX |
| Tern 0.8B | 0.8B (segun la model card) | No disponible | Limpieza de dictado en ingles | No disponible | Predecesor citado en la model card |
| google/gemma-4-E2B-it | Familia E2B | No disponible | Generacion de texto general | No disponible en la informacion | Hugging Face (modelo base) |
| mlx-community/gemma-4-e2b-it-4bit | Familia E2B | No disponible | Generacion de texto general en MLX | No disponible en la informacion | Hugging Face (base del adaptador) |

## Limitaciones y advertencias

- Solo ingles: no se documenta soporte multilingue.
- No acepta audio directamente; requiere una transcripcion previa.
- Riesgo de errores en numeros, nombres, negacion y mensajes largos: la limpieza puede cambiar un valor, perder una palabra o malinterpretar una correccion.
- La reescritura de prompts es experimental.
- Se recomienda evitar proporcionar texto sensible cercano en el contexto.
- Distintos kernels y cuantizaciones pueden cambiar el resultado decodificado.
- El formato Core ML necesita el runner Glide correspondiente y no puede sustituir pesos en una instalacion antigua de Qwen.
- Las puntuaciones de desarrollo son diagnosticas, no una estimacion de precision real.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Google DeepMind y conviene revisar sus terminos asociados.
- Sesgos conocidos: no se documentan en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Stelath/tern-e2b-coreml
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base MLX 4-bit: https://huggingface.co/mlx-community/gemma-4-e2b-it-4bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
