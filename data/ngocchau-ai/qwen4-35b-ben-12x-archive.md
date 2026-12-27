# ngocchau-ai/Qwen4-35b-BEN-12x-archive

## Resumen

Qwen4-35b-BEN-12x-archive es un artefacto experimental de compresión publicado por el usuario ngocchau-ai en Hugging Face, derivado del modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo entrenado desde cero, sino de una build de cuantización agresiva con un esquema propietario denominado BEN que combina un núcleo comprimido (6,05 GB en 23 partes) con una tabla de búsqueda externa (3,18 GB en 12 partes), sumando 9,24 GB totales.

El autor lo describe explícitamente como un archivo privado de almacenamiento, no como una release, y advierte de que no sustituye a su build anterior de 5.3x (17,43 GB). La build 12x reduce el tamaño casi a la mitad a costa de degradar la perplejidad de 3,19 a 4,12 (un 29 % peor), incumpliendo el límite del 2 % que se había fijado el propio proyecto. Acierta 330 de 353 preguntas frente a las 339 de la build 5.3x.

Su relevancia es limitada y de nicho: sirve como referencia técnica de hasta dónde se puede comprimir un MoE de 35B con parámetros activos de 3B antes de que la calidad se desplome, y documenta un formato de inferencia no estándar que requiere un parche específico de llama.cpp sobre CPU con AVX2, sin soporte de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (transformer con mezcla de expertos); el núcleo denso procede del fichero UD-IQ1_S de Unsloth |
| Parametros totales | 35B (según el modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de ejecución usa `-c 2048` |
| Tipos de cuantizacion | Esquema propietario BEN 12x: núcleo comprimido de 6,05 GB + tabla de búsqueda de 3,18 GB; el núcleo denso parte de UD-IQ1_S (formato IQ1_S, ~1 bit por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF troceado en 35 partes (23 del núcleo + 12 de la tabla `bang.bg`), con fichero `--ple` disperso de 40,96 GB |
| Tamano del repositorio | 9,24 GB |
| Descargas / likes | 0 descargas, 1 like |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parámetros totales con 3B activos. Sobre esa base, el autor aplica una compresión en dos componentes: un núcleo de 6,05 GB (23 partes) que contiene el grafo principal, y una tabla de búsqueda externa `bang.bg` de 3,18 GB (12 partes) que el runtime consulta mediante la variable de entorno `BANG_NEN`. La parte densa del núcleo (unos 1,8 GB: atención, expertos compartidos, capa de salida y resto) no se comprime con BEN, sino que se toma directamente del fichero UD-IQ1_S de Unsloth; las muestras de calibración también se generaron con ese mismo fichero.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni fases de RLHF o DPO: es un proceso de compresión y calibración, no de entrenamiento. Como innovaciones técnicas destacables, el esquema requiere un parche BEN sobre llama.cpp en el commit `5595b906`, ejecución exclusiva en CPU con AVX2 y un fichero `--ple` disperso de 40,96 GB (creado con `truncate` sobre un `vo_dau.bin` de 192 bytes) para evitar ralentizaciones durante la carga.

## Capacidades

- Generación de texto autoregresiva sobre CPU mediante `llama-completion` con el parche BEN.
- Razonamiento y respuesta a preguntas: la build acierta 330 de 353 preguntas en la batería de evaluación del autor.
- Compresión de modelos MoE a menos de 10 GB manteniendo el modelo base intacto en su topología.
- Inferencia sin GPU: funciona en máquinas de 4 núcleos en la nube a 9,4 tokens/s (medido en una build hermana del mismo tamaño).
- No consta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de límites de cuantización: usar el modelo para medir el impacto real de un esquema de compresión de 12x sobre un MoE de 35B comparando perplejidad (4,12 frente a 3,19) y acierto en preguntas, antes de decidir si adoptar un formato propietario en producción.
- Inferencia en servidores CPU sin GPU: en máquinas de 4 núcleos con AVX2 se obtienen 9,4 tokens/s, suficiente para tareas de generación de texto por lotes o resúmenes de baja interactividad donde no hay acelerador disponible.
- Archivo y transporte de modelos: los 35 ficheros suman 9,24 GB y se reconstruyen con `cat` y verificación `sha256sum`, lo que simplifica el almacenamiento de un modelo de 35B en discos o repositorios pequeños.
- Pruebas de formato GGUF con parche: desarrolladores de llama.cpp u otros runtimes pueden usar este modelo como banco de pruebas para validar lecturas de tablas externas (`bang.bg`), ficheros dispersos `--ple` y particionado de GGUF en más de 23 trozos.
- Investigación sobre cuantización extrema IQ1_S: sirve para caracterizar la degradación de calidad de los expertos densos tomados de UD-IQ1_S, separando el efecto del núcleo denso del de la tabla BEN.
- Reproducción de benchmarks de cuantización: con las cifras publicadas (perplejidad 4,12, 330/353 respuestas y los sha256 de ambos ficheros) se puede replicar la medición en otra máquina y comprobar la variabilidad entre sesiones.

## Benchmarks y rendimiento

| Metrica | Build 5.3x | Esta build (12x) | Referencia |
|---|---|---|---|
| Tamano total | 17,43 GB | 9,24 GB | — |
| Preguntas acertadas | 339 / 353 | 330 / 353 | — |
| Perplejidad en texto plano | 3,19 | 4,12 | Núcleo Q4: 3,14 |
| Generación (4 núcleos CPU) | 7,4 tokens/s | 9,4 tokens/s | Medido en build hermana de igual tamaño |

El autor indica que la perplejidad de esta build es un 29 % peor que la de 5.3x y no cumple su límite interno del 2 %. Las cifras proceden de la sesión que generó la build y no se han verificado en otra máquina.

## Requisitos de hardware

- VRAM: el modelo no soporta GPU; se ejecuta íntegramente en CPU (`-ngl 0`).
- CPU: llana.cpp `5595b906` con el parche BEN y soporte AVX2.
- RAM: el núcleo ocupa 6,05 GB y la tabla 3,18 GB, por lo que se necesitan al menos unos 10-12 GB de memoria libre; además, el fichero `--ple` se mapea con 40,96 GB de tamaño lógico aunque disperso.
- Disco: 9,24 GB para los ficheros concatenados más el fichero disperso de 40,96 GB (en Linux, creado con `truncate`; en Windows hay que activar `fsutil sparse setflag` antes de extenderlo o se llenan 41 GB de ceros).
- Despliegue: llama.cpp con el parche BEN del commit `5595b906`; no funciona con llama.cpp estándar ni con vLLM, TGI, Ollama ni otros runtimes sin ese parche.
- Throughput: 9,4 tokens/s en una máquina de 4 núcleos en la nube, medido sobre una build hermana del mismo tamaño. Latencia no disponible.
- GPU recomendadas: no aplica; si se intenta cargar en GPU no hay soporte.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / Ejecucion | Notas de rendimiento |
|---|---|---|---|---|---|
| Este modelo (BEN 12x v2) | 35B totales, 3B activos | No disponible | Apache 2.0 | GGUF BEN, CPU AVX2, llama.cpp con parche | Perplejidad 4,12; 330/353; 9,4 tok/s en CPU de 4 núcleos |
| Build BEN 5.3x (mismo autor) | 35B totales, 3B activos | No disponible | Apache 2.0 | GGUF BEN, CPU AVX2 | 17,43 GB; perplejidad 3,19; 339/353; 7,4 tok/s |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | Apache 2.0 | Safetensors y GGUF estándar | Modelo original; calidad de referencia |
| Unsloth UD-IQ1_S de Qwen4-35B-A3B | 35B totales, 3B activos | No disponible | Apache 2.0 (heredada) | GGUF IQ1_S, compatible con llama.cpp estándar | Fuente del núcleo denso y de las muestras de calibración de este modelo |

## Limitaciones y advertencias

- No es una release oficial: el autor lo etiqueta como experimental y de almacenamiento privado, y avisa de que no sustituye a la build 5.3x.
- Degradación de calidad medida: perplejidad un 29 % superior a la build anterior y fuera del límite del 2 % fijado por el proyecto.
- Alucinaciones: se documenta que el modelo inventa nombres y repite palabras; los resultados en tareas no vistas durante la calibración pueden ser peores que la tabla publicada.
- Medición no replicada: las cifras de perplejidad y acierto provienen de la sesión original; la velocidad se midió en una build hermana del mismo tamaño, no en este modelo.
- Compatibilidad: solo funciona con llama.cpp parcheado en `5595b906`; llama.cpp estándar no puede leer los ficheros.
- Plataforma: requiere CPU con AVX2 y no tiene soporte de GPU.
- Manejo de ficheros: los 35 trozos deben concatenarse con nombres exactos (el núcleo debe terminar en `-00001-of-00002.gguf`) y el fichero disperso de 40,96 GB debe crearse correctamente, con riesgo de ocupar 41 GB en Windows si no se activa el flag sparse.
- Idiomas y contexto: el autor no documenta qué idiomas soporta ni la ventana máxima real, y el ejemplo de ejecución limita a 2.048 tokens.
- Riesgo en producción: el proyecto usa un formato de inferencia no estándar y un modelo personalizado con escasa comunidad (0 descargas, 1 like), sin mantenimiento garantizado.
- Licencia: Apache 2.0, permitida para uso comercial, pero hereda las restricciones del modelo base Qwen/Qwen4-35B-A3B y no hay aviso específico del autor sobre ello.

## Enlaces

- Hugging Face: https://huggingface.co/ngocchau-ai/Qwen4-35B-BEN-12x-archive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero UD-IQ1_S de Unsloth (fuente del núcleo denso): https://huggingface.co/unsloth
- llama.cpp (parche BEN aplicado sobre el commit `5595b906`): https://github.com/ggml-org/llama.cpp
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
