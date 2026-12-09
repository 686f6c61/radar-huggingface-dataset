# zhiyi-ime/zhiyi-ime-translator-v5-0.5B

## Resumen

Zhiyi translation model V5-Preview-0.5B (zhiyi-mt-v5-preview) es un modelo de traduccion offline de 470 millones de parametros desarrollado por zhiyi-ime para su integracion en el teclado de entrada Zhiyi IME. Su funcion no es la traduccion de documentos extensos, sino la traduccion instantanea de candidatos de entrada y oraciones mientras el usuario escribe, entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita. Se distribuye bajo licencia Apache 2.0 y esta disponible tanto en formato safetensors como en GGUF cuantizado Q4_K_M.

La innovacion principal de la version V5-Preview es que la traduccion de un candidato se genera como continuacion del texto que lo precede: el modelo adapta sujeto, persona, numero y tiempo verbal al contexto previo en lugar de traducir el candidato como una unidad aislada. Esta caracteristica lo diferencia de su predecesor v4-1113-RL y resulta especialmente relevante para la experiencia de escritura en un IME, donde el contexto inmediato condiciona el significado de cada palabra.

Arquitectura Qwen3 de 20 capas con tamano oculto 1024 y embeddings de entrada atados a la capa de salida, derivada de NiuTrans/LMT-60-0.6B tras eliminar 8 de sus 28 capas. Incluye una cabeza de etiquetado morfologico (part-of-speech) para los candidatos. Su ventana de contexto practica es de 80 caracteres previos al cursor, suficiente para el caso de uso previsto pero muy limitada para otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (Qwen3ForCausalLM), transformer decoder-only |
| Parametros totales | 470.202.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 80 caracteres previos al cursor (contexto de entrenamiento); longitud de contexto nativa del modelo base no disponible |
| Tipos de cuantizacion | float32 (safetensors); Q4_K_M (GGUF) |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M), cabeza POS en safetensors y en metadatos GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con 20 capas, tamano oculto 1024 y embeddings de entrada atados a la capa de salida, lo que da 470M parametros. Se construyo a partir de NiuTrans/LMT-60-0.6B eliminando 8 de sus 28 capas (se conservan las capas 0-6, 10, 11, 16-23 y 25-27), manteniendo la misma estructura, tamano y velocidad que las versiones v3, v4, v4-1026 y v4-1113-RL. Ademas del modelo de lenguaje, incorpora una cabeza de part-of-speech de 10 MB que etiqueta morfologicamente el candidato.

El entrenamiento parte del modelo promediado desde el que arranco el aprendizaje por refuerzo de v4-1113-RL y consta de dos fases. Primero, una pasada sobre 363.859 pares: 203.859 candidatos con su texto precedente real (candidatos de IME chino, palabras de los otros ocho idiomas y texto chino, japones y coreano con otros idiomas mezclados), traducidos a todos los demas idiomas como continuacion del contexto por Qwen3.8-27B, de los cuales 42.651 eran conversiones erroneas traducidas caracter a caracter; mas 160.000 pares de los datos de v4-1113-RL para evitar olvido catastrofico. Despues, aprendizaje por refuerzo con GRPO sobre 16.800 items, usando la recompensa basada en reglas de v4-1113-RL (idioma destino verificado con GlotLID, conservacion de numeros y nombres en alfabeto latino, significado anotado de palabras ambiguas, sin copia, repeticion ni respuestas excesivamente largas) mas dos comprobaciones nuevas para candidatos en contexto: mayuscula inicial y puntuacion final de la continuacion del profesor, y ausencia de nombres copiados del contexto que no aparezcan ni en el candidato ni en la traduccion del profesor. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba.

## Capacidades

- Traduccion de candidatos de IME y oraciones entre nueve idiomas: chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita.
- Traduccion como continuacion del contexto: adapta sujeto, persona, numero y tiempo verbal al texto previo al cursor (por ejemplo, 她昨天|买了一本书 se traduce como "bought a book" y 他每天都|跑步 como "runs").
- Traduccion entre idiomas cruzados: el contexto puede estar en un idioma distinto al del candidato.
- Etiquetado morfologico (part-of-speech) del candidato mediante cabeza dedicada.
- Manejo de conversiones erroneas: los caracteres incorrectos que suenan igual se traducen tal cual, sin sustituirlos por una suposicion del contexto.
- Traduccion sin contexto: si se omite la linea de contexto, traduce el texto de forma autonoma.
- Sin soporte documentado de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Teclado de entrada multilingue (IME): el caso de uso principal; traduce candidatos y oraciones mientras el usuario escribe, con continuidad gramatical respecto al texto previo, lo que permite escribir en un idioma y obtener el equivalente en otro sin salir del campo de texto.
- Traduccion asistida en mensajeria instantanea: al redactar mensajes en chino, japones o coreano con interlocutores que leen ingles, espanol o frances, el modelo ofrece la traduccion del fragmento en curso respetando el tiempo verbal y la persona del mensaje ya escrito.
- Correccion y deteccion de errores de conversion: al traducir literalmente los caracteres erroneos que suenan igual, el usuario percibe que la conversion es incorrecta y puede corregirla antes de enviar, funcionando como senal implicita de calidad.
- Etiquetado morfologico para herramientas linguisticas: la cabeza POS permite anotar el candidato con su categoria gramatical, util para diccionarios, correctores o interfaces de aprendizaje de idiomas.
- Traduccion offline en dispositivos con recursos limitados: con 470M parametros y una cuantizacion Q4_K_M de 322-332 MB, puede ejecutarse en moviles o equipos sin GPU dedicada mediante llama.cpp, sin conexion a red.
- Prototipado de funciones de traduccion en editores de texto o navegadores: la ventana de 80 caracteres y la generacion codiciosa con parada en el token de fin permiten integraciones de baja latencia en campos de formulario y areas de texto.
- Investigacion sobre traduccion condicionada por contexto en modelos pequenos: el modelo sirve como referencia para estudiar como un modelo de menos de 500M parametros puede adaptar forma gramatical al contexto previo mediante RL con recompensas basadas en reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en float32 (470M parametros x 4 bytes) y en torno a 0,3-0,4 GB con la cuantizacion Q4_K_M (322-332 MB de pesos mas overhead de contexto).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o mas, como RTX 3050, RTX 4060 o superiores. En entornos de servidor, A100 o H100 no son necesarias pero funcionarian sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada e incluso en CPU.
- Opciones de despliegue: transformers 4.56 o superior (con `dtype=`; versiones anteriores usan `torch_dtype=`), llama.cpp (GGUF Q4_K_M), llama-server parcheado para las etiquetas POS, text-generation-inference (segun los tags del repositorio) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor indica que mantiene la misma velocidad que las versiones v3, v4, v4-1026 y v4-1113-RL, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5-0.5B | 470M | 80 caracteres previos al cursor | 9 | Apache 2.0 | safetensors, GGUF |
| NiuTrans/LMT-60-0.6B (modelo base) | 0.6B (28 capas) | no disponible | no disponible | no disponible | no disponible |
| v4-1113-RL (version previa de zhiyi-ime) | 470M | 80 caracteres | 9 | Apache 2.0 (presumiblemente) | safetensors, GGUF |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos. La comparativa se limita a parametros, contexto y licencia segun la informacion disponible.

## Limitaciones y advertencias

- Ventana de contexto muy limitada: solo los ultimos 80 caracteres previos al cursor, lo que restringe la coherencia en textos largos o conversaciones con mucho historial.
- Dependencia estricta del prompt de entrenamiento: el modelo fue entrenado con una unica plantilla de prompt y otros formatos funcionan mucho peor; es imprescindible respetar la estructura exacta (system, user, assistant con salto de linea final).
- Generacion codiciosa obligatoria y parada en el token de fin: el uso de otras estrategias de decodificacion puede degradar la calidad.
- Riesgo de alucinacion: como modelo generativo, puede producir traducciones plausibles pero incorrectas, especialmente en palabras ambiguas o contextos poco representados.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con corpus como SkyPile-150B, LCCC, C4, mC4 y FineWeb-2, puede heredar sesgos presentes en esos datos.
- Cobertura limitada a nueve idiomas; no soporta otros idiomas de forma fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base NiuTrans/LMT-60-0.6B, cuya licencia no se detalla en la informacion proporcionada.
- La cabeza POS solo esta disponible en el GGUF `-pos.gguf` con un llama-server parcheado o mediante el directorio `pos_head/` en transformers; el GGUF estandar no la incluye.
- El modelo esta disenado para candidatos de IME, no para traduccion de documentos; su uso fuera de ese dominio puede dar resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5-0.5B
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Repositorio del IME Zhiyi: https://github.com/dd1000001000/zhiyi_ime
- Release translator-v5-preview: https://github.com/dd1000001000/zhiyi_models/releases/tag/translator-v5-preview
- GlotLID (verificacion de idioma): https://huggingface.co/cis-lmu/glotlid
- Qwen (modelo profesor): https://huggingface.co/Qwen
