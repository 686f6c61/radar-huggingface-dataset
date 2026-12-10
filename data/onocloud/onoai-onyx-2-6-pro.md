# onocloud/onoai-onyx-2.6-pro

## Resumen

OnoAI Onyx 2.6 Pro es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por onocloud, un actor orientado a lo que denomina "IA soberana". Se construye mediante ajuste fino supervisado sobre el modelo base unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit, es decir, una variante cuantizada a 4 bits del Qwen2.5-VL-7B-Instruct de Alibaba. El resultado es un modelo de aproximadamente 8.290 millones de parametros en formato safetensors que hereda la arquitectura transformer con vision encoder de la familia Qwen2.5-VL.

El modelo esta especializado en OCR en arabe y en conversacion multimodal, con etiquetas que declaran soporte para arabe e ingles. Su relevancia actual radica en la combinacion de una licencia propia (onocloud-sovereign-license) con acceso restringido, lo que lo situa en el espacio de modelos "soberanos" pensados para despliegues controlados y no para uso abierto general.

La ficha se basa exclusivamente en los metadatos publicados en Hugging Face; no se dispone de model card detallada, datos de entrenamiento ni resultados de benchmarks, por lo que multiples apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), derivada de Qwen2.5-VL |
| Parametros totales | 8.292.166.656 (aprox. 8,29 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en bnb-4bit; pesos publicados en safetensors (precision no especificada) |
| Idiomas soportados | Arabe (ar) e ingles (en) segun tags; el campo de idiomas declara solo "en" |
| Licencia | onocloud-sovereign-license (license:other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,6 GB |
| Modalidad | Imagen + texto a texto (image-text-to-text) |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

El modelo se apoya en Qwen2.5-VL-7B-Instruct, un transformer decoder-only con un encoder visual integrado que procesa imagenes y texto de forma conjunta. La variante base empleada es la version cuantizada a 4 bits publicada por unsloth, lo que reduce el peso del punto de partida y facilita el ajuste fino con recursos limitados. Sobre esa base, onocloud aplica un ajuste fino supervisado (SFT) orientado a conversacion y OCR en arabe, segun indican las etiquetas del repositorio.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla si el ajuste fino congela el encoder visual o entrena el modelo completo. Todos estos extremos deben considerarse no disponibles a partir de la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y arabe.
- Comprension de imagenes y texto combinados (image-text-to-text).
- OCR en arabe, capacidad destacada explicitamente en las etiquetas del modelo.
- Razonamiento visual basico heredado de Qwen2.5-VL (descripcion de imagenes, extraccion de informacion).
- Soporte de conversacion (tag "conversational").
- Capacidades multilingues limitadas a arabe e ingles segun la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Digitalizacion de documentos en arabe: el modelo puede procesar imagenes de formularios, facturas o documentos escaneados y extraer texto mediante OCR en arabe, aprovechando su ajuste especifico para esa tarea.
- Atencion al cliente en arabe e ingles: al ser un modelo conversacional multimodal, puede gestionar dialogos multi-turno y responder a consultas que incluyan capturas de pantalla o imagenes adjuntas.
- Extraccion de datos de imagenes en flujos administrativos: lectura de documentos oficiales, recibos o identificaciones para poblar sistemas internos, usando la capacidad image-text-to-text.
- Asistentes de accesibilidad: descripcion de imagenes y lectura de contenido visual para usuarios araboparlantes, combinando vision y generacion de texto.
- Procesamiento de correspondencia escaneada: clasificacion y resumen de cartas o correos digitalizados en arabe, integrable en pipelines de gestion documental.
- Moderacion y analisis de contenido visual con texto: revision de imagenes que contienen texto en arabe para detectar contenido relevante, apoyandose en OCR y comprension visual.
- Prototipos de IA soberana en despliegues controlados: al estar bajo licencia propia y acceso restringido, encaja en entornos donde se exige control sobre el proveedor y las condiciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aprox. 8,29 mil millones de parametros, en precision bf16/fp16 requiere del orden de 16-17 GB de VRAM solo para pesos; en cuantizacion 8 bits alrededor de 8-9 GB y en 4 bits alrededor de 4-5 GB, mas overhead de KV cache y del encoder visual. Estas cifras son estimaciones tecnicas, no datos publicados por el autor.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX A6000 para despliegues en produccion con contexto amplio.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 y en GPUs de 8-16 GB si se emplean cuantizaciones de 4 u 8 bits.
- Opciones de despliegue: transformers (libreria declarada), y por herencia de la familia Qwen2.5-VL, previsiblemente vLLM, TGI y llama.cpp/GGUF si se generan dichos formatos; no confirmado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| OnoAI Onyx 2.6 Pro | ~8,29 B | No disponible | Imagen+texto | onocloud-sovereign-license | Restringido |
| Qwen2.5-VL-7B-Instruct | ~8,3 B | 128K (segun model card de Qwen) | Imagen+texto | Apache 2.0 (Qwen) | Abierto |
| InternVL2.5-8B | ~8 B | No disponible en esta ficha | Imagen+texto | Licencia propia | Abierto |
| Llama 3.2 11B Vision | ~11 B | 128K (segun model card) | Imagen+texto | Llama license | Abierto |

Nota: los datos de los modelos comparativos se incluyen como referencia de categoria; no se dispone de resultados de benchmarks del modelo de onocloud para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso y distribucion.
- Licencia onocloud-sovereign-license: es una licencia propia distinta de las licencias abiertas habituales; deben revisarse los terminos exactos antes de cualquier uso comercial.
- Idiomas: el soporte declarado se limita a arabe e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: no se ha publicado la longitud de contexto efectiva, lo que dificulta planificar cargas con documentos largos.
- Riesgo de alucinacion: inherente a los modelos generativos; en tareas de OCR y extraccion de datos conviene validar la salida.
- Sesgos: no se dispone de informacion sobre evaluaciones de sesgo o seguridad.
- Base cuantizada a 4 bits: al partir de una variante bnb-4bit, la precision numerica del ajuste puede diferir de la del modelo original en bf16.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Escasa documentacion: la ausencia de model card detallada complica la evaluacion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-onyx-2.6-pro
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-bnb-4bit
- Modelo original de referencia: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
