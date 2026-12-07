# Om22s/alexandria-qwen3-14b-rightsclean-speaker-attribution

## Resumen

Alexandria Qwen3-14B Rights-Clean Speaker Attribution es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-14B, desarrollado por el usuario Om22s dentro del proyecto Alexandria Audiobook. Su unica funcion es resolver la atribucion de hablante en novelas en ingles ya segmentadas por lineas: dado un fragmento de texto y un roster de personajes, el adaptador devuelve un objeto JSON con el indice de entrada y el nombre del hablante asignado. No es un modelo conversacional ni un sistema de diarizacion de audio; es una pieza especializada dentro de un pipeline de produccion de audiolibros.

El adaptador tiene 64.225.280 parametros entrenables (rango 16, alpha 32) y se distribuye en safetensors y como export GGUF f16 para llama.cpp. El modelo base aporta una ventana de contexto de 32k tokens y el adapter se entrena con una longitud maxima de secuencia de 2048. La relevancia actual del release radica en su enfoque de "rights-clean": el autor documenta explicitamente la procedencia y las condiciones de redistribucion de los datos de entrenamiento (PDNC, RiQuA y DraCor), un aspecto poco habitual en adaptadores de nicho.

El resultado medido por el autor es un incremento de precision del 61,7% al 73,4% sobre un fixture de 768 filas pareadas de cuatro libros, con 137 mejoras y 52 regresiones y un p-valor pareado de 5,1e-10. El repositorio queda congelado como referencia de reproducibilidad y ha sido sustituido por Om22s/alexandria-qwen3-attribution.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | 64.225.280 (adaptador); el modelo base Qwen3-14B no se incluye |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32k tokens en el modelo base; 2048 tokens de longitud maxima de secuencia en entrenamiento |
| Tipos de cuantizacion | Export GGUF f16 incluido (rightsclean-attrv1.f16.gguf); el base se evalua en Q4_K_M y bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (adaptador y modelo base) |
| Formato de pesos | safetensors (adaptador LoRA) y GGUF (export f16 para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 y dropout 0.05, aplicado sobre Qwen/Qwen3-14B, un transformer decoder-only de 14 mil millones de parametros. La receta de entrenamiento especifica dos epocas, learning rate 1e-4, longitud maxima de secuencia de 2048 y semilla 20260914. El prompt de entrenamiento es `attrv1`, correspondiente al fichero `default_prompts_attribute.txt` en el commit b02d5950, con sha256 `e5fd22ad62af5bdc…`; el texto del prompt se publica en el repositorio Om22s/alexandria-qwen3-attribution.

Los datos de entrenamiento se seleccionaron tras una revision de derechos y provienen de PDNC (anotaciones de hablante, repositorio sin licencia explicita y con permiso solicitado a los autores), RiQuA (anotaciones publicadas para uso, modificacion y experimentacion) y obras de teatro de DraCor (CC0). No se redistribuye texto de corpus ni anotaciones: solo se publican los pesos y un manifiesto de hashes. La evaluacion se realizo con llama.cpp a temperatura 0, batch 25 y un presupuesto de 4096 tokens, comparando base y adaptador en el mismo servidor con Qwen3-14B Q4_K_M.

## Capacidades

- Atribucion de hablante estructurada: genera un objeto JSON `{"n","speaker"}` por cada entrada de texto proporcionada, con indices y nombres de hablante validables.
- Trabajo con roster: asigna hablantes restringidos al conjunto de personajes facilitado, mas las etiquetas especiales NARRATOR y UNKNOWN.
- Procesamiento por lotes: el prompt de entrenamiento y la evaluacion usan batch 25, lo que permite procesar lineas de novela en bloques.
- Razonamiento desactivado por defecto: la evaluacion se ejecuta con reasoning off, sin modo thinking.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni generacion de texto libre conversacional.
- Multilingue: no disponible; solo se declara y evalua en ingles.

## Casos de uso

- Produccion de audiolibros: asignar automaticamente el hablante a cada linea ya segmentada de una novela en ingles, usando el roster de personajes del libro, para alimentar la sintesis de voz con la voz correcta por personaje.
- Preprocesado de corpus literario: etiquetar dialogos en obras de dominio publico antes de tareas posteriores de analisis narrativo o estilometria, con validacion del JSON de salida.
- Control de calidad en pipelines editoriales: comparar la atribucion automatica con anotaciones humanas en muestras pequenas y detectar lineas ambiguas para revision manual.
- Integracion en llama.cpp: desplegar el export GGUF f16 con `llama-server --lora` junto al base Q4_K_M (unos 9 GB) para entornos con recursos limitados.
- Reproduccion de resultados: usar el fixture de cuatro libros y el prompt `attrv1` para replicar la comparacion base/adaptador y verificar la mejora de 61,7% a 73,4%.
- Filtrado previo a diarizacion: en flujos donde ya existe segmentacion textual pero no etiquetas de hablante, generar una primera atribucion que despues se cruce con metadatos de audio.
- Investigacion sobre adaptadores de nicho: servir como referencia metodologica de evaluacion pareada con p-valor y de documentacion de derechos de datos de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Modelo base | Adaptador | Cambio |
|---|---|---|---|
| Precision en atribucion de hablante (768 filas pareadas, temperatura 0, batch 25) | 61,7% (474/768) | 73,4% (564/768) | +11,7 puntos |
| Filas mejoradas / regresadas | — | — | 137 mejoradas, 52 regresadas |
| Significacion pareada | — | — | p = 5,1e-10 |

El fixture es el "Alexandria four-book product fixture" con prompt por defecto y razonamiento desactivado, evaluado sobre un unico servidor llama.cpp con Qwen3-14B Q4_K_M. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base en bf16: aproximadamente 30 GB, segun la model card.
- VRAM para el base en GGUF Q4_K_M: aproximadamente 9 GB, mas la memoria del adaptador f16 (pequena en comparacion).
- GPU recomendadas: A100 o H100 para bf16; RTX 4090 (24 GB) puede alojar el base en Q4_K_M con holgura, no en bf16.
- Cabe en GPU de consumo con el export GGUF Q4_K_M; en bf16 requiere GPU profesional o multiples GPU.
- Despliegue: llama.cpp (`llama-server --lora`) para el export GGUF; transformers 4.57 + peft 0.18 + torch 2.10 para la carga PEFT en safetensors.
- Contexto de servicio: 32k tokens, una sola ranura (one slot).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alexandria Qwen3-14B Rights-Clean Speaker Attribution | 64,2 M (adaptador) sobre base de 14B | 32k (base) | Atribucion de hablante en novelas | Apache-2.0 | Hugging Face, congelado y sustituido por alexandria-qwen3-attribution |
| Qwen/Qwen3-14B (base sin adaptador) | 14B | 32k | Generacion de texto general | Apache-2.0 | Hugging Face |
| Om22s/alexandria-qwen3-attribution | no disponible | no disponible | Atribucion de hablante (version actual) | no disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento medido solo en el fixture de cuatro libros de Alexandria; puede no generalizar a otros generos, idiomas, prompts o reglas de construccion de roster.
- No realiza diarizacion de audio, sintesis de voz ni conversacion general; su uso fuera del prompt estructurado de atribucion no esta soportado.
- Solo ingles declarado; otros idiomas no estan probados.
- Requiere validacion estricta de la salida: un objeto JSON por entrada, cada indice una sola vez, hablantes del roster mas NARRATOR/UNKNOWN; se deben rechazar respuestas malformadas o incompletas.
- Riesgo de alucinacion heredado del modelo base: puede asignar hablantes fuera del roster o inventar indices si no se valida.
- Las anotaciones PDNC provienen de un repositorio sin licencia explicita; el autor ha solicitado permiso y la licencia de esos datos sigue pendiente de confirmacion, lo que afecta a la seguridad juridica del entrenamiento.
- El repositorio esta congelado y marcado como superseded; no recibe actualizaciones y los pesos son identicos a los de la coleccion actual.
- Las cifras del benchmark estan declaradas por el autor y no verificadas de forma independiente (`verified: false`).
- El adaptador no modifica el comportamiento de seguridad del modelo base y hereda sus sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Om22s/alexandria-qwen3-14b-rightsclean-speaker-attribution
- Version actual: https://huggingface.co/Om22s/alexandria-qwen3-attribution
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio y recetas: https://github.com/on22s/alexandria-audiobook2
- Recetas de evaluacion: https://github.com/on22s/alexandria-audiobook2/blob/main/RECIPES.md
