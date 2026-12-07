# Studio-Research-M1/Qwen4-35B-A3B-Abliterated-oQ4e-MTP-Apple

## Resumen

Qwen4-35B-A3B-Abliterated-oQ4e-MTP-Apple es una cuantizacion MLX de 4 bits mixtos (oQ4e) del checkpoint abliterado de w3joe, derivado a su vez del modelo multimodal Qwen4-35B-A3B de Qwen. La publica Studio-Research-M1 y esta orientada especificamente a equipos Apple Silicon (M1 y M2) con memoria unificada suficiente, habiendose cuantizado y probado en un M1 Max de 64 GB. El objetivo es hacer viable en hardware de consumo un modelo MoE multimodal de gran tamano que en BF16 ocupa 113,65 GB.

El modelo subyacente es un mixture of experts multimodal con 40 capas, 256 expertos enrutados y 8 seleccionados por token. El backbone linguistico ronda los 35B parametros con unos 3B activos por token, e incorpora ademas una tabla de embeddings n-gram de aproximadamente 20,5B parametros, un codificador de vision y una cabeza de prediccion multi-token (MTP). La arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA).

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de esta categoria en un portatil Apple Silicon mediante dos tecnicas clave: cuantizacion de precision mixta oQ4e y offload de la tabla n-gram a SSD en modo mmap. El export final ocupa 35,22 GB (32,80 GiB) repartidos en siete shards SafeTensors, y conserva tanto los pesos de vision como la cabeza MTP embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts multimodal (Qwen4 MoE) con Gated DeltaNet + Qwen Sparse Attention (QSA) |
| Parametros totales | 56.823.261.843 (incluye tabla n-gram de ~20,5B y cabezas) |
| Parametros activos | ~3B por token (backbone linguistico de ~35B) |
| Longitud de contexto | 32.768 tokens (techo usado en los benchmarks del autor) |
| Tipos de cuantizacion | oQ4e (4 bits precision mixta, metadatos y pesos no cuantizados en BF16); oQ6 y oQ8 planificados |
| Idiomas soportados | no disponible (el calibrado uso datos de codigo multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX SafeTensors (7 shards, 35,22 GB / 32,80 GiB) |

Datos adicionales: 40 capas, 256 expertos enrutados, 8 seleccionados por token, libreria `mlx`, pipeline `image-text-to-text`, checkpoint BF16 de origen de 113,65 GB.

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 40 capas y 256 expertos enrutados, de los que se activan 8 por token. El backbone linguistico combina dos mecanismos de atencion: Gated DeltaNet y Qwen Sparse Attention (QSA). Ademas del backbone, el checkpoint completo incluye un codificador de vision (de ahi su pipeline image-text-to-text), una cabeza de prediccion multi-token (MTP) y una tabla de embeddings n-gram de unos 20,5B parametros.

Sobre el entrenamiento original de Qwen4-35B-A3B no se aportan detalles en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). El checkpoint intermedio de w3joe aplica una modificacion de tipo abliteration sobre los pesos originales de Qwen. La cuantizacion oQ4e realizada por Studio-Research-M1 uso calibrado con streaming de capas desde el checkpoint BF16, recogiendo una matriz de importancia sobre datos de codigo multilingue, con una ejecucion adaptativa de 1.024 muestras y un refinamiento final de redondeo que actualizo 722 tensores; el export tardo unos 70 minutos. La innovacion practica destacable es la combinacion de precision mixta oQ4e con offload de la tabla n-gram a SSD y decodificacion especulativa via Lightning MTP, que reduce la memoria activa a unos 21 GiB al cargar.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Generacion de codigo: los benchmarks del autor incluyen tareas de merge de intervalos en Python y diagnostico de errores de dependencias.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text), aunque la inferencia de vision aun no se ha probado segun el autor.
- Tool calling / function calling: supera una prueba de llamada a herramienta con resultado simulado.
- Recuperacion de informacion en contexto largo: resuelve correctamente una consulta sobre un prompt de 18.047 tokens.
- Capacidades multilingues: se prueba prosa en frances; el calibrado uso datos de codigo multilingue.
- Decodificacion especulativa mediante cabeza MTP (Lightning MTP en oMLX).
- Modo de razonamiento configurable (en los benchmarks se uso con reasoning effort desactivado).

## Casos de uso

- Asistencia de codigo en local: el modelo resuelve tareas de edicion y diagnostico de errores en Python; con tool calling puede integrarse en un flujo que proponga comandos y valide resultados en un entorno de desarrollo sobre un Mac.
- Analisis de documentos largos: su ventana de 32.768 tokens y su rendimiento correcto en recuperacion sobre prompts de 18.000 tokens lo hacen apto para resumir o consultar documentacion extensa sin salir del equipo.
- Agentes multi-paso con herramientas: la prueba de tool round trip (llamada mas resultado simulado) valida su uso en pipelines de agentes que encadenan invocaciones a APIs o ejecutables locales.
- Prototipado multimodal: al conservar el codificador de vision, sirve para experimentar con tareas imagen-texto en Apple Silicon, aunque el autor advierte que la inferencia de vision esta pendiente de probar.
- Generacion de texto multilingue: produce prosa en frances e ingles a velocidades de 4-6 segundos por respuesta de 100-150 palabras, util para redaccion asistida en local.
- Desarrollo y evaluacion de tecnicas de cuantizacion: al documentar configuracion oQ4e, offload SSD y MTP, es una referencia practica para quien investigue despliegue eficiente en memoria unificada.
- Entornos con requisitos de privacidad: al ejecutarse integramente en local sobre Apple Silicon, permite procesar datos sensibles sin enviarlos a la nube.

## Benchmarks y rendimiento

Resultados preliminares publicados por el autor, comparando este build (w3joe oQ4e + MTP) con la referencia mlx-community/Qwen4-35B-A3B-oQ4e-mtp, en un M1 Max de 64 GB, contexto de 32.768 tokens, temperatura 0, reasoning off y una sola ejecucion por tarea:

| Prueba | mlx-community oQ4e + MTP | w3joe oQ4e + MTP |
|---|---:|---:|
| Merge de intervalos en Python, extremo a extremo / decodificacion | 7,59 s / 25,7 tok/s | 4,60 s / 50,1 tok/s |
| Error de dependencia, comando propuesto | 0,84 s, valido | 0,85 s, valido |
| Recuperacion desde prompt de 18.047 tokens | 39,38 s, correcto | 37,45 s, correcto |
| Llamada a herramienta y resultado simulado | 3,01 s, superado | 3,12 s, superado |
| Prosa en frances, objetivo 100-120 palabras | 129 palabras / 4,93 s | 151 palabras / 6,01 s |

Comparativa SSD frente a residente (flechas de SSD a residente):

| Metrica | mlx-community | w3joe |
|---|---:|---:|
| Memoria del modelo al cargar (GiB) | 21,14 → 33,05 | 21,01 → 32,90 |
| Primera peticion, incluida carga | 28,41 → 46,63 s | 27,77 → 43,12 s |
| Merge de intervalos en Python | 7,59 → 3,78 s | 4,60 → 3,59 s |
| Error de dependencia | 0,84 → 0,61 s | 0,85 → 0,61 s |
| Prosa en frances | 4,93 → 3,31 s | 6,01 → 3,88 s |
| Recuperacion de 18.047 tokens | 39,38 → 40,26 s | 37,45 → 40,11 s |
| Tool round trip | 3,01 → 2,28 s | 3,12 → 2,38 s |

El autor advierte que la diferencia de velocidad en el prompt de Python es una observacion unica, que la comparacion varia tanto los pesos de origen como la cuantizacion (no aislable) y que los resultados pass/fail fueron identicos en ambos modos. No se midio memoria pico de sesion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 21 GiB de memoria activa al cargar con offload SSD de la tabla n-gram; unos 33 GiB en modo residente.
- Hardware objetivo: Apple Silicon M1 y M2 con memoria unificada suficiente; probado en un M1 Max de 64 GB. El rendimiento en M2 no se ha medido.
- Tamano en disco: 35,22 GB (32,80 GiB) en siete shards SafeTensors.
- Almacenamiento: los benchmarks iniciales usaron un SSD externo; el offload n-gram funciona en modo mmap.
- Despliegue: oMLX 0.8.5 con MTP y SSD N-gram Offload activados para reproducir la configuracion de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, al ser un formato MLX especifico.
- Throughput observado: hasta 50,1 tok/s en decodificacion (merge de intervalos en Python, modo SSD) y tiempos de 0,6-4 s por respuesta corta en modo residente.
- No se dispone de datos de latencia ni throughput para GPUs NVIDIA (A100, H100, RTX 4090) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Studio-Research-M1/Qwen4-35B-A3B-Abliterated-oQ4e-MTP-Apple | ~56,8B totales, ~3B activos | 32.768 (usado en pruebas) | oQ4e MLX | Apache 2.0 | Hugging Face, 221 descargas |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | ~56,8B totales, ~3B activos | 32.768 (usado en pruebas) | oQ4e MLX | Apache 2.0 (presumible) | Hugging Face |
| w3joe/Qwen4-35B-A3B-abliterated | ~56,8B totales, ~3B activos | no disponible | BF16 | Apache 2.0 (presumible) | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~56,8B totales, ~3B activos | no disponible | BF16 original | Apache 2.0 | Hugging Face |

Las diferencias principales entre las variantes MLX son el origen de los pesos (abliterado frente a original), la velocidad medida y el uso de memoria; la licencia Apache 2.0 se mantiene en toda la cadena. No se dispone de datos de benchmarks estandar para comparar rendimiento de calidad entre ellas.

## Limitaciones y advertencias

- Modelo abliterado: la modificacion de pesos elimina mecanismos de rechazo, lo que puede producir respuestas sin filtros de seguridad y aumentar el riesgo en aplicaciones orientadas al publico.
- Riesgo de alucinacion inherente a los modelos generativos; en las pruebas el modelo dio inicialmente una respuesta incorrecta en el merge de intervalos y luego la corrigio, incumpliendo el formato de salida solicitado.
- Inferencia de vision no probada: aunque conserva los pesos del codificador visual, el autor no ha validado su funcionamiento.
- Rendimiento en M2 no medido; los datos provienen de un unico M1 Max de 64 GB y de una sola ejecucion por tarea, sin repeticiones.
- La comparacion con la referencia mlx-community mezcla dos variables (pesos de origen y cuantizacion), por lo que no permite atribuir las diferencias a una sola causa.
- Requiere memoria unificada elevada: en modo residente ronda los 33 GiB, lo que excluye equipos con menos de 48-64 GB.
- Formato MLX especifico: no es directamente utilizable en GPUs NVIDIA ni en stacks como vLLM o TGI sin conversion.
- No se documentan idiomas soportados oficialmente; la evaluacion multilingue se limita a frances e ingles.
- El calibrado de cuantizacion uso datos de codigo multilingue, lo que podria sesgar la precision hacia ese dominio frente a texto general.
- Licencia Apache 2.0 permite uso comercial, pero la cadena de modelos base debe conservar la atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Studio-Research-M1/Qwen4-35B-A3B-Abliterated-oQ4e-MTP-Apple
- Modelo base abliterado (w3joe): https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
- Checkpoint BF16 concreto usado como origen: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated/tree/273158c03e3027c2619d526842d8bbe527875bd9
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia mlx-community con desglose de arquitectura: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
