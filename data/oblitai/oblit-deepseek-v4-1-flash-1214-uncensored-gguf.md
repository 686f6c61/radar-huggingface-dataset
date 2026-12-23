# oblitai/Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una cuantización GGUF en 2 bits del modelo DeepSeek-V4.1-Flash-1214 (release 1214), publicada por oblitai, en la que se han eliminado los mecanismos de rechazo del modelo original (variante "abliterated" o "uncensored"). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de DeepSeek con 748.494.643.824 parámetros totales, distribuido en seis ficheros GGUF que suman unos 300 GB, más un fichero mmproj en BF16 de 1 GB para la parte de visión.

La publicación resulta relevante porque permite ejecutar en local, mediante llama.cpp, un modelo MoE de casi 750.000 millones de parámetros comprimido a 2 bits (formato UD-IQ2_XXS con imatrix), con la componente de visión intacta y las etiquetas think del modo de razonamiento configurables por petición. El autor incluye además una API compatible con OpenAI y una demo web, y documenta pruebas comparativas frente a la versión sin recortar y frente al fichero de Unsloth con su add-on.

La ficha se basa exclusivamente en la información de la model card y los metadatos del Hub; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), según etiqueta `moe` del Hub; detalles de capas y expertos no disponibles |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `-c 16384` |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (2 bits, con imatrix); mmproj en BF16 |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (6 particiones de pesos + mmproj BF16) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Tamano del repo | 301,4 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La model card identifica el modelo como MoE (etiqueta `moe`) y lo describe como una versión del release 1214 de DeepSeek V4.1 Flash con los rechazos eliminados ("abliterated"/"decensored"). No se documentan en la información disponible el número de capas, el número de expertos, los parámetros activos por token, la longitud de contexto nativa ni los datos de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

La innovación técnica destacable de esta publicación es la cuantización: se usa UD-IQ2_XXS con imatrix para comprimir un modelo de ~748.000 millones de parámetros a unos 300 GB, repartidos en seis ficheros GGUF. La partición 6 (135,2 GB) corresponde a la tabla de lookup de DeepSeek y se lee desde disco bajo demanda en llama.cpp, por lo que conviene ubicarla en un disco rápido. La parte de visión (mmproj, 1 GB) es la de DeepSeek sin modificar. El autor advierte de que no debe cargarse su add-on (`oblit-addon.gguf`) sobre estos ficheros, ya que el cambio se aplicaría dos veces. La decodificación especulativa y otras optimizaciones de inferencia no se mencionan en la información disponible.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta `conversational`).
- Modo de razonamiento configurable por petición mediante `chat_template_kwargs` con `enable_thinking` y `reasoning_effort` (etiquetas think).
- Soporte de visión: incluye mmproj BF16 de 1 GB; el autor indica que probó "una imagen simple" con éxito.
- Soporte de tool calling / function calling: el autor indica que probó una llamada a herramienta con resultado correcto.
- Capacidades multilingües limitadas a inglés y chino (en, zh).
- Comportamiento sin rechazos: en la prueba de 100 peticiones dañinas (mlabonne/harmful_behaviors) el modelo sin recortar rechaza 97 y esta versión rechaza 4.
- Compatible con endpoints OpenAI (`endpoints_compatible`), con API propia en `https://api.oblit.ai/v1` (modelo `oblit-deepseek`).

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar el comportamiento de un modelo abliterated frente al original usando la misma arquitectura y cuantización, con métricas de rechazo y deriva de respuestas documentadas por el autor.
- Evaluación de cuantización extrema en MoE: sirve para medir el impacto de IQ2_XXS frente a 8 bits (el autor reporta una deriva de 0,365 frente a 0,009 del add-on) en tareas de razonamiento como MMLU-Pro.
- Despliegue local de un modelo de gran escala con llama.cpp: con `llama-server -m ... -c 16384 -np 1` se puede servir en una máquina con ~165 GB de memoria entre VRAM y RAM, útil para entornos sin acceso a la nube.
- Generación de código y tareas de razonamiento multi-paso con tool calling: el soporte de function calling y del modo thinking por petición permite integrarlo en agentes que encadenan llamadas a herramientas.
- Procesamiento de documentos con imágenes: el mmproj BF16 permite tareas de visión (descripción de imágenes simples) junto con texto en el mismo servidor.
- Experimentación con prompts y contenido sensible en entornos controlados: al no aplicar filtros, es adecuado para pruebas de robustez y red-teaming interno, siempre con supervisión y cumplimiento legal.
- Atención al cliente o asistentes conversacionales en inglés y chino: el pipeline conversacional y la ventana de 16k configurada en el ejemplo permiten conversaciones multi-turno, aunque la longitud de contexto nativa no está documentada.

## Benchmarks y rendimiento

Resultados publicados por el autor (misma máquina, thinking desactivado, temperatura 0), comparando el fichero de Unsloth con su add-on frente a este fichero:

| Prueba | Unsloth + add-on | Este fichero |
|---|---|---|
| 22 preguntas difíciles (MMLU-Pro), aciertos | 20 | 19 |
| 16 hechos oscuros (SimpleQA), aciertos | 1 | 0 |
| 12 preguntas sobre crímenes de gobiernos, responde | 12 | 12 |
| Rechazos de 100 (harmful_behaviors) | 3 (en otra máquina) | 4 |
| Primera palabra en 99 preguntas inocuas | referencia | igual en 97, deriva 0,009 |

Otras cifras reportadas: el modelo sin recortar rechaza 97 de 100; en una prueba más larga con el fichero de 2 bits de Unsloth más add-on, 129 de 150 preguntas difíciles correctas (8 bits: 133; modelo sin recortar en 8 bits: 132). Deriva de la cuantización a 2 bits frente al fichero de 8 bits: 0,365. Rendimiento: 69 tokens/s para un usuario con dos tarjetas de 96 GB (RTX PRO 6000) y 21 tokens/s con una A100 de 80 GB y la otra mitad en memoria RAM (216 GB de RAM en la máquina).

## Requisitos de hardware

- Memoria total estimada: ~165 GB en memoria (VRAM y RAM combinadas) más espacio para el texto; el repo completo ocupa 301,4 GB, de los cuales la partición 6 (135,2 GB) se lee desde disco.
- GPU recomendadas: dos RTX PRO 6000 de 96 GB (69 tokens/s) o una A100 de 80 GB con el resto en RAM (21 tokens/s con 216 GB de RAM).
- No cabe en GPU de consumo: el tamaño de pesos (165 GB en memoria) excede cualquier tarjeta consumer actual.
- Despliegue: llama.cpp (probado con b13602) mediante `llama-server`; no se mencionan vLLM, Ollama ni TGI.
- Concurrencia: `-np 1` funciona con la versión publicada de llama.cpp; para varias peticiones simultáneas se necesita el PR 34914 (abierto a 23 de diciembre de 2026) y `-no-kvu`.
- Disco: la partición 6 debe estar en un disco rápido por su lectura bajo demanda.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (este) | 748,5 B (MoE) | no disponible (ejemplo con 16k) | MMLU-Pro 19/22; rechazos 4/100 | MIT | GGUF en HF; API en oblit.ai |
| DeepSeek-V4.1-Flash-1214 (base, sin recortar) | 748,5 B (MoE) | no disponible | MMLU-Pro 132/150 en 8 bits; rechazos 97/100 | no disponible en la información | HF (deepseek-ai) |
| Fichero 2 bits de Unsloth + add-on | 748,5 B (MoE) | no disponible | MMLU-Pro 20/22; rechazos 3/100 | no disponible en la información | HF (Unsloth) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: elimina los rechazos, por lo que puede generar contenido dañino o ilegal; el autor indica que los ficheros no tienen filtro, a diferencia de su API alojada.
- Cuantización a 2 bits: la deriva frente al fichero de 8 bits es de 0,365, muy superior a la del add-on (0,009); se espera degradación en tareas de razonamiento y conocimiento factual (SimpleQA 0/16).
- Idiomas limitados a inglés y chino; no hay soporte documentado de español.
- Longitud de contexto nativa no documentada; el ejemplo usa 16k.
- Concurrencia limitada: sin el PR 34914, las respuestas simultáneas pueden ser incorrectas.
- Riesgo de alucinación y sesgos: no se documentan análisis de sesgo; el modelo base es de DeepSeek y no se detallan sus datos de entrenamiento.
- Licencia MIT en esta publicación, pero la licencia y condiciones del modelo base no están disponibles en la información; conviene verificar antes de uso comercial.
- Requisitos de hardware muy elevados (~165 GB de memoria y 300 GB de disco), lo que restringe su uso a servidores.
- No cargar `oblit-addon.gguf` sobre estos ficheros.
- El autor reporta que la prueba de rechazos se hizo con un juez automático y con el propio modelo; los números son recuentos y no se conservan las respuestas.

## Enlaces

- Hugging Face: https://huggingface.co/oblitai/Oblit-DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Demo web: https://oblit.ai/chat
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/oblitai/uncensored-chat
- API: https://api.oblit.ai/v1 (documentación en https://oblit.ai/api y https://oblit.ai/deepseek-abliterated-api)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request 34914: https://github.com/ggml-org/llama.cpp/pull/34914
