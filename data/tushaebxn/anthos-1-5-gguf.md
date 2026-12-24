# TushaeBXN/anthos-1.5-GGUF

## Resumen
Anthos 1.5 (8B Vision-Language, GGUF) es una cuantizacion en formato GGUF del modelo base Qwen/Qwen3-VL-8B-Instruct, publicada por TushaeBXN (Brian Tushae Thomas, Anthos Intelligence, Winston-Salem, NC). El objetivo declarado del autor es ofrecer un modelo local de vision-lenguaje con identidad propia integrada en los pesos, orientado a tareas de codigo y vision en entornos de IA local tipo Ollama.

La publicacion incluye tres artefactos: dos cuantizaciones de pesos Q8_0 y Q6_K, y un proyector de vision en BF16 (mmproj) que se debe adjuntar al cargar el modelo para conservar las capacidades multimodales. El autor indica que el post-entrenamiento se realizo mediante LoRA DPO en BF16 con anclaje KL, incorporando la identidad "Anthos 1.5" directamente en los pesos sin necesidad de system prompt.

Es relevante porque propone una distribucion lista para ejecucion local en un repositorio de 1,2 GB por archivo, con licencia Apache 2.0, y con verificaciones de benchmark propias declaradas por el autor. La data disponible no procede de una fuente independiente, por lo que los resultados reportados deben tratarse como autorreportados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-VL (transformer vision-language); no disponible el detalle completo |
| Parametros totales | No disponible (etiqueta nominal de 8B en el nombre del modelo; no verificada) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q6_K; proyector de vision en BF16 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas fichero mmproj GGUF para vision |

## Arquitectura y entrenamiento
El modelo es una derivacion del base_model Qwen/Qwen3-VL-8B-Instruct, un modelo de vision-lenguaje basado en transformer. El autor conserva el proyector de vision en precision BF16 y lo distribuye como archivo mmproj separado, que debe cargarse junto con los pesos del lenguaje mediante `--mmproj` en llama.cpp o mediante una segunda directiva `FROM` en Ollama.

Segun la model card, el post-entrenamiento se realizo con LoRA en BF16 y DPO con anclaje KL, integrando la identidad "Anthos 1.5" en los propios pesos para no requerir system prompt. No se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF adicional o decodificacion especulativa. Las unicas referencias a datos de evaluacion son las pruebas internas del autor, que declara "0 placeholders, 0 false execution claims".

## Capacidades
- Generacion de texto y vision-lenguaje, ya que se mantiene el proyector de vision BF16 verificado sobre capturas de pantalla en vivo.
- Codigo y depuracion (la model card menciona Blind Python y Blind Debugging en sus pruebas).
- Razonamiento multi-turno y ejecucion de tareas con salida determinista segun las pruebas declaradas.
- Uso local con Ollama y llama.cpp mediante GGUF.
- Ejecucion en Apple Silicon con GPU a plena carga (100% GPU segun la model card).
- Capacidades multilingues: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Modo thinking: no disponible (no confirmado en la informacion proporcionada).
- Audio: no disponible.

## Casos de uso
- Asistente de codigo local en una estacion de desarrollo: se ejecuta en Ollama con Q8_0 y, segun el autor, supera pruebas de depuracion de Python sin requerir system prompt, lo que simplifica el pipeline de una sola llamada.
- Analisis de capturas de pantalla en escritorio: el archivo mmproj BF16 permite adjuntar imagenes al prompt y procesar pantallas, documentacion escaneada o interfaces de usuario.
- Automatizacion local de revision de codigo en CI: el modelo cabe en 8-9 GB y puede desplegarse en runners con GPU para tareas de revision y depuracion de bajo coste.
- Prototipado de agentes multimodales offline: el modelo admite entrada de imagen y texto, y su tamano permite ejecutarlo en portatiles Apple Silicon de 16 GB con GPU al 100%.
- Generacion de codigo sobre documentos tecnicos: combinacion de vision para leer diagramas o especificaciones con generacion de codigo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en formato GGUF, no requiere salida a internet, algo relevante para datos confidenciales o codigo propietario.
- Educacion y demostraciones con modelos cuantizados: Q6_K en 6,3 GB facilita ejecutarlo en equipos con menos memoria.

## Benchmarks y rendimiento
Resultados autorreportados por el autor de la model card. No se ha verificado de forma independiente.

| Version | Tareas frozen | Tareas blind | Blind debugging | Otros |
|---|---|---|---|---|
| BF16 referencia | 10/10 (100%) | 17/20 (85%) | 5/5 (100%) | 27/30 (90,0%) total |
| Q8_0 (principal) | 10/10 | 90% Python blind | 80% blind debugging | 30/30 repetibilidad determinista; 100% GPU; 8,9 GB texto / 9,6 GB vision activa |
| Q6_K (eficiencia) | No disponible | No disponible | 5/5 (100%) | 7,6 GB VRAM; 100% GPU; 7,4 s de latencia promedio |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM aproximada: 8,1 GB para Q8_0 y 6,3 GB para Q6_K segun tamano de archivo. El autor indica 8,9 GB en modo texto y 9,6 GB con vision activa para Q8_0, y 7,6 GB de VRAM para Q6_K.
- Compatibilidad en GPU de consumidor: el autor confirma ejecucion al 100% en GPU en Apple Silicon de 16 GB. No se especifican resultados con GPU NVIDIA.
- GPU recomendadas: no disponible en la informacion proporcionada; por memoria, una GPU con 8-10 GB o mas de VRAM es necesaria para Q8_0 y 7-8 GB para Q6_K.
- Mentalidad de despliegue: Ollama (`ollama run hf.co/TushaeBXN/anthos-1.5-GGUF:Q8_0`) y llama.cpp con `--mmproj`. vLLM y TGI no estan confirmados para este repositorio GGUF.
- Latencia y throughput: 7,4 s de latencia promedio en Q6_K segun la model card (hardware no especificado); el resto no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Anthos 1.5 (GGUF, Q8_0/Q6_K) | 8B (denominacion del autor, sin verificar) | No disponible | Autorreportado: 27/30 BF16, 10/10 frozen en Q8_0 | apache-2.0 |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | No disponible | No disponible | Ver licencia del modelo base |
| Qwen2.5-VL-7B-Instruct | 7B | No disponible | No disponible | Ver licencia de Qwen |

No se dispone de datos suficientes para comparar el rendimiento frente a los modelos base o alternativas de la misma categoría.

## Limitaciones y advertencias
- Modelo derivado de un base_model; su licencia apache-2.0 declarada en el repo deberia verificarse frente a las condiciones del modelo base Qwen3-VL.
- Los resultados de benchmark son autorreportados y no se han reproducido de forma independiente.
- El contexto, los idiomas y las capacidades de tool calling no estan documentados; no conviene asumirlos en produccion sin pruebas.
- La model card no especifica el hardware de referencia para los tiempos de latencia, lo que limita la comparacion.
- El repositorio tiene 0 descargas y 0 likes, y la actualizacion fue inmediata tras la creacion; la madurez del proyecto no esta demostrada.
- Riesgo de alucinacion no cuantificado; las pruebas del autor no cubren sesgos ni dominios fuera de codigo y vision basica.
- El requisito de cargar el archivo mmproj BF16 es obligatorio para mantener capacidades de vision; omitirlo degrada el modelo a texto.

## Enlaces
- Hugging Face: https://huggingface.co/TushaeBXN/anthos-1.5-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Qwen (organizacion): https://huggingface.co/Qwen
