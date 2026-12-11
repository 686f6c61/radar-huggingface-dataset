# yusufpapurcu/Bilge-gemma3-27b-translate-mlx-4bit

## Resumen

Bilge-gemma3-27b-translate-mlx-4bit es una cuantizacion comunitaria en 4 bits para MLX del modelo BILGEM-AI/Bilge-gemma3-27b-translate, desarrollado por TUBITAK BILGEM a partir de google/gemma-3-27b-pt. El modelo base es un derivado de Gemma 3 especializado en traduccion bidireccional turco-ingles, y esta version concreta ha sido convertida por el usuario yusufpapurcu para su ejecucion en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en que combina tres elementos: un modelo de 27.009 millones de parametros (27,4B segun la model card), una tarea acotada y bien definida como es la traduccion tr-en, y un formato de pesos cuantizado que reduce el repositorio a 15,2 GB, lo que lo hace viable en equipos con memoria unificada de gama alta. La cuantizacion affine de 4 bits con group_size 64 arroja aproximadamente 4,501 bits por peso.

Al tratarse de una conversion de terceros, no esta respaldada oficialmente por TUBITAK, TUBITAK BILGEM ni Google, y hereda las obligaciones de la licencia Gemma junto con los terminos adicionales de BILGEM. No se han publicado resultados de benchmarks ni datos de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma3ForConditionalGeneration / gemma3) |
| Parametros totales | 27.009.346.304 (27,4B segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits affine, group_size 64, ~4,501 bits/peso |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | gemma (Gemma Terms of Use + terminos adicionales TUBITAK Bilge) |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 3 en su variante de 27B, implementada como Gemma3ForConditionalGeneration, lo que implica un transformer decoder-only con capacidad multimodal segun la clase de generacion condicional. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados, ni si hubo fases de RLHF o DPO; esa informacion corresponderia al modelo base BILGEM-AI/Bilge-gemma3-27b-translate y no se incluye en la documentacion disponible.

La innovacion tecnica de esta version concreta es la cuantizacion: se aplico mlx_lm.convert con cuantizacion affine de 4 bits y grupo de 64, generando pesos de aproximadamente 4,501 bits por parametro. El proceso se realizo con mlx-lm 0.32.2 y mlx 0.32.5. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Traduccion bidireccional turco-ingles, que es la tarea declarada del modelo base.
- Generacion de texto conversacional con plantilla de chat (apply_chat_template).
- Soporte de mensajes de sistema y de usuario en el formato de chat de Gemma.
- Capacidad multimodal heredada de la clase Gemma3ForConditionalGeneration, aunque no se documenta su uso en esta cuantizacion.
- Ejecucion en Apple Silicon mediante mlx-lm.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modos de razonamiento extendido.

## Casos de uso

- Traduccion de documentacion tecnica tr-en: el modelo recibe un segmento y devuelve la traduccion sin explicaciones adicionales, tal como muestra el ejemplo de la model card, lo que encaja en pipelines de localizacion automatizada.
- Traduccion inversa en-ingles para contenidos turcos: al ser bidireccional, permite procesar articulos, correos o notas en ambos sentidos con el mismo modelo.
- Preprocesamiento de corpus multilingues: util para normalizar textos turcos antes de alimentar otros sistemas de NLP, aprovechando su especializacion en el par tr-en.
- Asistencia a traductores en local: al ejecutarse con MLX en Apple Silicon y ocupar 15,2 GB en disco, permite traduccion asistida sin conexion en estaciones de trabajo Mac.
- Traduccion de interfaz y microcopy: para cadenas cortas de aplicaciones que necesitan pasar de turco a ingles o viceversa con un modelo unico y formato de chat controlado.
- Prototipado de asistentes bilingues: el soporte de mensajes de sistema y de turnos de conversacion permite construir un asistente que traduzca o responda en el idioma del usuario dentro del par tr-en.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 15,2 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas el espacio para el contexto y el runtime de MLX; en la practica, conviene disponer de 18-24 GB libres.
- Plataforma objetivo: Apple Silicon exclusivamente, ya que el formato es MLX y la libreria de carga es mlx-lm.
- GPU recomendadas: no aplica a GPU NVIDIA/AMD en este formato; para CUDA habria que usar el modelo base en safetensors o convertirlo a otro formato.
- Cabe en consumer hardware de Apple: equipos con 24 GB o mas de memoria unificada (por ejemplo, Mac con chip M-series de gama alta) pueden alojarlo; con 16 GB es ajustado y probablemente no quepa con contexto util.
- Opciones de despliegue: mlx-lm (pip install mlx-lm). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-gemma3-27b-translate-mlx-4bit (este) | 27,0B | no disponible | MLX 4 bits | gemma + terminos Bilge | Hugging Face, comunidad |
| BILGEM-AI/Bilge-gemma3-27b-translate (base) | ~27,4B | no disponible | safetensors | gemma + terminos Bilge | Hugging Face, oficial |
| google/gemma-3-27b-pt (origen) | ~27B | no disponible | safetensors | gemma | Hugging Face, oficial |

La comparativa se limita al linaje del propio modelo porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada. La diferencia principal entre las tres variantes es el formato y el nivel de cuantizacion: el original y el base en safetensors completos, y esta version en 4 bits MLX para Apple Silicon.

## Limitaciones y advertencias

- Modelo especializado en traduccion tr-en: no debe esperarse un rendimiento generalista equiparable a Gemma 3 sin ajuste, ni cobertura de otros idiomas.
- Conversion de terceros no oficial: no esta respaldada por TUBITAK, TUBITAK BILGEM ni Google, y puede contener desviaciones respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente fuera del dominio de traduccion.
- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo base en casos limite; no se aportan metricas que cuantifiquen esa perdida.
- Restricciones de licencia: se aplican las Gemma Terms of Use, la Gemma Prohibited Use Policy, los terminos adicionales de TUBITAK Bilge y la politica de marca; es obligatorio revisar estas condiciones antes de cualquier uso comercial.
- Dependencia de Apple Silicon: el formato MLX no es portable directamente a GPU NVIDIA ni a entornos de servidor convencionales.
- Sin datos publicados de sesgos, contexto maximo ni benchmarks; la evaluacion en produccion requerira pruebas propias.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-gemma3-27b-translate-mlx-4bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-gemma3-27b-translate
- Licencia Bilge: https://bilge.gov.tr/license
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
