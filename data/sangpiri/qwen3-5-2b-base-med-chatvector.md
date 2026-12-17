# sangpiri/Qwen3.5-2B-Base-MED-ChatVector

## Resumen

`sangpiri/Qwen3.5-2B-Base-MED-ChatVector` es un modelo multimodal de la familia Qwen3.5, subido al Hub de Hugging Face por el usuario `sangpiri`. Los metadatos del repositorio indican 2.213.241.664 parametros (aproximadamente 2,21 mil millones), un tamano de repositorio de 4,4 GB y el pipeline `image-text-to-text`, lo que apunta a un modelo de lenguaje con capacidad de entrada de imagen y salida de texto. El tag `qwen3_5` confirma la arquitectura base de la que deriva.

El nombre del repositorio sugiere un ajuste fino orientado a dominio medico (`MED`) y una variante conversacional (`ChatVector`), pero la model card del autor es la plantilla autogenerada de Hugging Face sin contenido cumplimentado: no documenta datos de entrenamiento, licencia, idiomas, contexto ni evaluaciones. Toda la informacion tecnica disponible proviene de los metadatos del Hub y de los tags del repositorio.

Su relevancia practica es limitada por ahora: se trata de un checkpoint de investigacion con cero descargas y cero likes, sin ficha tecnica publicada, por lo que cualquier uso en produccion exigiria una evaluacion propia previa. Se incluye aqui como referencia de la familia Qwen3.5 en tamano 2B con modalidad imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 2.213.241.664 (aproximadamente 2,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 4,4 GB |
| Compatibilidad con endpoints | si (`endpoints_compatible`) |

## Arquitectura y entrenamiento

Los tags del repositorio identifican la arquitectura base como `qwen3_5` y el pipeline como `image-text-to-text`, lo que implica un modelo de lenguaje con codificador visual y proyeccion hacia el espacio de tokens del decoder. El numero de parametros (2,21 B) corresponde al total de pesos almacenados en el checkpoint, incluyendo presumiblemente el modulo de vision, aunque la distribucion exacta entre componentes no esta documentada.

No hay informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, la longitud de contexto nativa ni innovaciones tecnicas concretas (atencion lineal, decodificacion especulativa, modo de razonamiento, etc.). El sufijo `MED` del nombre sugiere datos de dominio medico y `ChatVector` sugiere una tecnica de fusion de pesos orientada a conversacion, pero ninguna de las dos cosas esta confirmada en la model card. La model card enlaza la referencia generica `arxiv:1910.09700` (Lacoste et al., calculadora de impacto ambiental), que no describe el modelo.

## Capacidades

- Generacion de texto conversacional segun el tag `conversational`.
- Procesamiento de imagen y texto como entrada (`image-text-to-text`).
- Capacidad multimodal de descripcion o respuesta sobre imagenes: inferida del pipeline, no documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional con entrada de imagen: el pipeline `image-text-to-text` permite construir un asistente que reciba una imagen (por ejemplo, una captura de pantalla o una fotografia de un documento) y responda en texto. Es el uso mas directo que sugiere el repositorio.
- Prototipado de investigacion en dominio medico: el sufijo `MED` apunta a un ajuste orientado a contenido clinico; seria util como base para experimentos de investigacion, siempre que se valide con datos propios antes de cualquier uso real.
- Evaluacion comparativa de la familia Qwen3.5 en tamano 2B: al ser un checkpoint pequeno (2,21 B), sirve como punto de referencia para medir el efecto de tecnicas de fusion de pesos tipo ChatVector frente al modelo base.
- Despliegue en entornos con recursos limitados: con 2,21 B de parametros, el modelo es candidato a inferencia en GPU de consumo (por ejemplo, una RTX 4090 o incluso GPUs de 16 GB en cuantizacion de 8 bits), aunque no se publican recetas de cuantizacion.
- Generacion de codigo: no hay evidencia en la informacion disponible de que el modelo haya sido entrenado para codigo; no se recomienda su uso en ese escenario sin evaluacion previa.
- Atencion al cliente automatizada: tecnicamente posible con el tag `conversational`, pero sin datos de contexto, idiomas ni licencia no es un uso recomendable en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion cumplimentada y los metadatos del Hub no aportan metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 4,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, del orden de 6-8 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2,2-3 GB de pesos; en 4 bits, aproximadamente 1,1-1,5 GB. No se publican checkpoints cuantizados, por lo que habria que generarlos.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para bf16; GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 son suficientes. Para servicio de alto throughput, A100 o H100 estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, con 8 GB o mas en bf16 y con 4-6 GB en cuantizacion de 4-8 bits.
- Opciones de despliegue: `transformers` (libreria declarada en el repo), y presumiblemente vLLM, TGI o llama.cpp si se generan pesos compatibles; no se documenta ninguna receta oficial.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sangpiri/Qwen3.5-2B-Base-MED-ChatVector | 2,21 B | no disponible | imagen-texto | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-VL-3B-Instruct (referencia de la familia Qwen multimodal) | aproximadamente 3,7 B | 32.768 tokens (ampliable) | imagen-texto | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face, ampliamente usado |
| Qwen2-VL-2B-Instruct (referencia de la familia Qwen multimodal) | aproximadamente 2,2 B | 32.768 tokens | imagen-texto | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct (referencia de texto) | 3,2 B | 128.000 tokens | solo texto | Llama 3.2 Community License | Hugging Face |

Los datos de los modelos comparables provienen de documentacion publica conocida; el modelo objeto de esta ficha no publica ni contexto ni licencia, lo que impide una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Model card vacia: no hay informacion sobre datos de entrenamiento, sesgos, evaluaciones ni uso previsto; cualquier afirmacion sobre su calidad es especulativa.
- Licencia no disponible: no se puede asumir uso comercial permitido. Es un bloqueo para produccion hasta que el autor publique terminos.
- Riesgo de alucinacion: desconocido y no medido; en un ajuste de dominio medico (`MED`) el riesgo es especialmente sensible, porque podria generar contenido clinico incorrecto.
- Idiomas no documentados: no se puede garantizar soporte de castellano ni de otros idiomas.
- Longitud de contexto desconocida: no se puede planificar para tareas de contexto largo.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- Sin checkpoints cuantizados publicados: el despliegue en entornos con poca VRAM requerira cuantizar manualmente.
- El tag `arxiv:1910.09700` corresponde a la calculadora de impacto ambiental, no a un paper del modelo; no debe interpretarse como documentacion tecnica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangpiri/Qwen3.5-2B-Base-MED-ChatVector
- Paper referenciado en los tags (Lacoste et al., 2019, calculadora de impacto): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
- No se han encontrado otros enlaces (blog, repositorio, demo) en la informacion disponible.
