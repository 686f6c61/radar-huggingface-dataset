# zhiyi-ime/zhiyi-ime-translator-v5

## Resumen

Zhiyi translation model V5-Preview-0.5B (zhiyi-mt-v5-preview) es un modelo de traduccion offline disenado especificamente para el metodo de entrada (IME) Zhiyi. Desarrollado por zhiyi-ime, traduce candidatos de IME y frases mientras el usuario escribe, entre chino, ingles, japones, coreano, frances, aleman, espanol, ruso y vietnamita, e incorpora una cabeza de etiquetado morfologico (part-of-speech) para el candidato. El modelo se integra en Zhiyi IME desde el 15 de noviembre de 2026 (manifest de traductor 8, mostrado como "v5" en Ajustes).

Arquitectonicamente es un transformer causal Qwen3 (`Qwen3ForCausalLM`) de 20 capas, hidden size 1024, embeddings de entrada atados a la capa de salida y 470.202.368 parametros reales (safetensors). Deriva del modelo base NiuTrans/LMT-60-0.6B, al que se le han eliminado 8 de sus 28 capas (se conservan las 0-6, 10, 11, 16-23 y 25-27). La novedad principal de V5-Preview es que la traduccion de un candidato continua el texto previo: en lugar de traducir el candidato como si estuviera aislado, el modelo produce las palabras que usaria una traduccion del texto completo, respetando sujeto, persona, numero y tiempo verbal del contexto.

El modelo es relevante porque aborda un problema practico poco cubierto: la traduccion en tiempo real de candidatos de IME con coherencia contextual, en un tamano (470M parametros) que permite inferencia local eficiente y despliegue en consumer hardware. Se distribuye bajo licencia Apache 2.0, con pesos en safetensors (float32) y GGUF (Q4_K_M), y esta pensado para integrarse en pipelines de teclados y herramientas de escritura multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer causal, 20 capas, hidden size 1024, embeddings atados |
| Parametros totales | 470.202.368 (470M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible como ventana formal; en entrenamiento se usan los ultimos 80 caracteres del texto previo al cursor |
| Tipos de cuantizacion | float32 (safetensors); GGUF Q4_K_M (con y sin cabeza POS) |
| Idiomas soportados | zh, en, ja, ko, fr, de, es, ru, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso basado en Qwen3, con 20 capas, hidden size 1024 y 470M parametros. Parte de NiuTrans/LMT-60-0.6B, al que se le eliminaron 8 de sus 28 capas (se conservan 0-6, 10, 11, 16-23, 25-27), manteniendo la misma estructura, tamano y velocidad que las versiones v3, v4, v4-1026 y v4-1113-RL. Incorpora una cabeza de part-of-speech separada (`pos_head/`, 10 MB) para etiquetar el candidato.

El entrenamiento parte del modelo promediado desde el que arranco el RL de v4-1113-RL y consta de dos fases. Primero, una pasada sobre 363.859 pares: 203.859 candidatos con su texto precedente real (candidatos de IME en chino, palabras de los otros ocho idiomas, texto chino, japones y coreano con otros idiomas mezclados), traducidos a todos los demas idiomas como continuacion del contexto por Qwen3.8-27B, de los cuales 42.651 son conversiones erroneas (juzgadas por Qwen3.8-27B) traducidas caracter a caracter; mas 160.000 pares de los datos de v4-1113-RL (frases, candidatos sin contexto, palabras ambiguas) para no olvidar capacidades previas. Segundo, aprendizaje por refuerzo con GRPO (una pasada sobre 16.800 elementos) usando la recompensa basada solo en reglas de v4-1113-RL (idioma objetivo detectado por GlotLID, numeros y nombres en alfabeto latino conservados, significado anotado de palabras ambiguas, sin copia, repeticion ni respuestas demasiado largas) y dos comprobaciones nuevas para candidatos en contexto: la mayuscula de la primera letra y la puntuacion final de la continuacion del profesor, y que no se copie ningun nombre del contexto que no aparezca ni en el candidato ni en la traduccion del profesor. No se emplea ninguna metrica de calidad aprendida en la recompensa. Las fuentes de texto incluyen SkyPile-150B, LCCC, C4, mC4, FineWeb-2, la Wikipedia en cantonés y Tatoeba.

## Capacidades

- Traduccion de candidatos de IME y frases entre nueve idiomas (zh, en, ja, ko, fr, de, es, ru, vi), con continuacion contextual del texto previo al cursor.
- Coherencia gramatical contextual: sujeto, persona, numero y tiempo verbal siguen el contexto (por ejemplo, 她昨天|买了一本书 -> "bought a book"; 他每天都|跑步 -> "runs").
- Traduccion de conversiones erroneas (caracteres incorrectos que suenan igual) tal como se escribieron, sin sustituirlas por una suposicion basada en el contexto.
- Etiquetado morfologico (part-of-speech) del candidato mediante cabeza dedicada (`pos_head/`).
- Traduccion sin contexto cuando se omite la linea `Context:`, comportandose como versiones anteriores.
- Traduccion cruzada entre idiomas: el contexto puede estar en un idioma distinto al del candidato.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo especializado en traduccion).
- Capacidades multilingues: nueve idiomas de origen y destino.
- Capacidad especial: continuacion de texto con control de mayuscula inicial y puntuacion final.

## Casos de uso

- Metodos de entrada multilingues: integracion en Zhiyi IME para traducir candidatos en tiempo real mientras el usuario escribe, aprovechando que el modelo usa los ultimos 80 caracteres del contexto para decidir la forma de la traduccion.
- Traduccion asistida durante la escritura: continuacion contextual de frases en chats o documentos, donde el modelo produce la forma verbal y el tiempo correctos segun el texto previo (por ejemplo, "thinking of you" tras "他一直在|").
- Herramientas de correccion y etiquetado: uso de la cabeza de part-of-speech para anotar morfologicamente candidatos y alimentar correctores o sugeridores en editores de texto.
- Aplicaciones de escritura offline: despliegue local en dispositivos con recursos limitados gracias a los 470M parametros y a la version GGUF Q4_K_M (322-332 MB), sin dependencia de red.
- Traduccion de conversaciones multilingues: soporte de nueve idiomas con contexto cruzado, util en clientes de mensajeria que mezclan idiomas en una misma conversacion.
- Procesamiento de texto cantonés y chino con mezcla de idiomas: entrenado con la Wikipedia en cantonés y con textos chinos, japoneses y coreanos con otros idiomas mezclados, adecuado para corpus heterogeneos.
- Investigacion en traduccion contextual de unidades cortas: el modelo sirve como referencia para estudiar continuacion de contexto en traduccion de candidatos y el efecto del RL con recompensas basadas en reglas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float32 ocupa aproximadamente 1,9 GB (470M parametros x 4 bytes); en bfloat16 se reduce a unos 0,94 GB. La version GGUF Q4_K_M ocupa 322 MB (sin cabeza POS) y 332 MB (con cabeza POS).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU mediante llama.cpp.
- Cabe en consumer GPU: si, en practicamente todas las GPU con al menos 2 GB de VRAM en float32 y menos de 1 GB en Q4_K_M.
- Opciones de despliegue: transformers (4.56 o superior para `dtype=`; versiones anteriores usan `torch_dtype=`), llama.cpp (para los GGUF), y llama-server parcheado para las etiquetas POS del archivo `-pos.gguf`. Text generation inference (TGI) figura entre las etiquetas del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-ime-translator-v5 | 470M | 80 caracteres de contexto en entrenamiento | 9 | Apache 2.0 | Hugging Face, GGUF |
| NiuTrans/LMT-60-0.6B (modelo base) | 0.6B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (profesor usado en entrenamiento) | 27B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con un unico prompt (el de v4-1113-RL, palabra por palabra); otros prompts funcionan mucho peor, lo que limita su uso fuera de la plantilla prevista.
- El contexto se limita a los ultimos 80 caracteres del texto previo al cursor, tal como se entreno; contextos mas largos no se aprovechan.
- El contexto decide la forma de la traduccion aunque el mensaje de sistema indique "solo para elegir el significado"; esto puede producir formas no deseadas si el contexto es ambiguo.
- Las conversiones erroneas se traducen tal como se escribieron, por lo que el resultado puede parecer incorrecto; es un comportamiento intencionado, no un fallo.
- Riesgo de alucinacion en palabras ambiguas o fuera de dominio; la recompensa del RL se basa solo en reglas y no en una metrica de calidad aprendida.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo especializado en traduccion.
- La cabeza de part-of-speech solo esta disponible en el archivo `-pos.gguf` con llama-server parcheado o via `pos_head/` en transformers; las builds de llama.cpp que no conocen las claves `zhiyi.pos_head.*` las ignoran.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales sobre los datos de entrenamiento (SkyPile-150B, LCCC, C4, mC4, FineWeb-2, Wikipedia en cantonés, Tatoeba).
- El modelo esta pensado para Zhiyi IME; su integracion en otros productos requiere adaptar el prompt y validar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ime-translator-v5
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B
- Qwen (profesor): https://huggingface.co/Qwen
- GlotLID: https://huggingface.co/cis-lmu/glotlid
- Zhiyi IME (GitHub): https://github.com/dd1000001000/zhiyi_ime
- Release translator-v5-preview: https://github.com/dd1000001000/zhiyi_models/releases/tag/translator-v5-preview
