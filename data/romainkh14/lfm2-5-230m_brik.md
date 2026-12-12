# romainkh14/LFM2.5-230M_BRIK

## Resumen

LFM2.5-230M_BRIK es la conversión al formato BRIK del modelo LiquidAI/LFM2.5-230M, un modelo de lenguaje de 230 millones de parámetros desarrollado originalmente por Liquid AI. La conversión la firma el usuario romainkh14 y su objetivo es permitir la inferencia del modelo directamente en el navegador del visitante mediante WebGPU, sin servidor de inferencia, sin clave de API y sin coste por token. El archivo resultante ocupa 149 MB en cuantización int4 y se distribuye como un contenedor autodescriptivo que incluye arquitectura, tokenizador y configuración en el propio fichero.

La relevancia de esta ficha no está en el modelo base, sino en la cadena de herramientas: el motor Brimkern implementa kernels WGSL escritos a mano y un formato de pesos pre-cuantizado en el layout exacto que leen los kernels, de modo que no hay des-cuantización en la carga. El modelo se sirve por HTTP Range, se cachea en el navegador y queda reutilizable sin conexión. Fue el modelo por defecto del widget embebible de Brimkern hasta el SDK 0.8.0 y sigue siendo el valor por defecto en móvil.

El modelo base es un transformer híbrido de 14 bloques con convoluciones cortas y atención agrupada, dimensión 1024 y vocabulario de 65 536 tokens. Soporta inglés y francés, y su licencia es la LFM Open License v1.0 de LiquidAI, mientras que el motor Brimkern se distribuye bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: convoluciones cortas + atención agrupada, 14 bloques, d=1024 |
| Parametros totales | 230 M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 con grupo de 32, pre-cuantizado en el layout de los kernels; existe un build de 3 bits (129 MB) que degrada resultados |
| Idiomas soportados | inglés, francés |
| Licencia | LFM Open License v1.0 (pesos); motor Brimkern bajo MIT |
| Formato de pesos | `.brik` (contenedor autodescriptivo con tokenizador embebido) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que combina convoluciones cortas con atención agrupada en 14 bloques, con dimensión de modelo 1024 y vocabulario de 65 536 tokens. La conversión a BRIK parte de los pesos en F16 y aplica una cuantización int4 con grupo de 32, almacenada en el layout exacto que consumen los kernels WGSL del motor Brimkern, lo que elimina el paso de des-cuantización en la carga. El contenedor `.brik` es autodescriptivo: arquitectura, tokenizador y configuración viajan dentro del archivo, y cada capa ocupa un rango HTTP contiguo, lo que habilita carga parcial, reanudación tras una caída y uso offline posterior.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. El autor documenta que 149 MB es el suelo práctico para este modelo: un build de 3 bits (129 MB) baja a 4/6 en las pruebas de documento, y la re-codificación sin pérdida de los valores `Q3_K` con matriz de importancia de unsloth falla los mismos dos casos de forma determinista. La conclusión del autor es que el límite está en bajar de 4 bits, no en la vía para llegar a ello.

## Capacidades

- Generación de texto en inglés y francés.
- Question answering sobre documentos suministrados, con rechazo explícito a responder fuera de los hechos proporcionados (12/12 en la prueba de documento del widget, EN + FR).
- Diálogo multi-turno: 33/33 en la prueba de tres rondas completas.
- Superficie de API pública del SDK: 50/50.
- Inferencia en navegador sobre WebGPU, con caché y funcionamiento offline tras la primera descarga.
- Integración mediante SDK embebible (`Brimkern.embed`) con base de conocimiento declarativa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de atención al cliente embebido en una web: el SDK permite declarar una base de conocimiento con entradas título/cuerpo y el modelo responde solo dentro de esos hechos, con rechazo explícito fuera de ellos. Adecuado porque la prueba de documento EN + FR da 12/12 y el peso del archivo (149 MB) es asumible en una primera visita.
- Respuestas sobre envíos y políticas comerciales: el ejemplo de la model card declara una política de envío gratuito por encima de 50 €; el modelo la cita y no improvisa condiciones no declaradas.
- Widget en móvil: es el valor por defecto de la aplicación en móvil por ser el archivo más pequeño del catálogo que aún lee un documento y se ciñe a él.
- Despliegue sin backend ni coste por token: al ejecutarse en la GPU del visitante vía WebGPU, no hay servidor de inferencia ni clave de API, lo que elimina el coste variable por generación.
- Escenarios con requisitos de privacidad: el prompt y la generación permanecen en la máquina del usuario, sin envío a servidor, lo que encaja en entornos donde no se pueden exportar datos.
- Uso offline tras la primera carga: el archivo se cachea en el navegador y queda reutilizable sin conexión, útil en quioscos, ferias o entornos con conectividad intermitente.
- Prototipado rápido de asistentes documentales: el snippet de integración son dos etiquetas de script y una llamada a `Brimkern.embed`, con descarga de pesos solo si el visitante abre el widget.
- Evaluación comparativa de modelos pequeños en navegador: sirve como referencia de 230 M frente al Qwen3-0.6B Shop EN/FR (290 MB, Apache-2.0) que es el nuevo valor por defecto del SDK desde 0.8.0.

## Benchmarks y rendimiento

Mediciones del autor en Chrome sobre portátil Apple Silicon, build de producción, con bancos reproducibles en `scripts/e2e/` del repositorio Brimkern:

| Metrica | Resultado |
|---|---|
| Decodificación | ~158 tok/s |
| Prefill | 2 289 tok/s |
| Q&A sobre documento del widget (`sdk-rag.mjs`, EN + FR) | 12/12, incluye rechazo fuera de los hechos |
| Diálogo sobre 3 rondas completas (`sdk-dialogue.mjs`) | 33/33 |
| Superficie de API pública (`sdk-api.mjs`) | 50/50 |
| Build de 3 bits (129 MB) en los mismos bancos de documento | 4/6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo pesa 149 MB en int4, por lo que el peso de los pesos es reducido y el consumo dominante será el de las activaciones y el contexto.
- GPU: requiere un navegador con soporte de WebGPU. Las mediciones se hicieron en un portátil Apple Silicon; no se documentan pruebas en GPU de escritorio.
- GPU de consumo: no hay lista de modelos verificados; la ejecución es en el navegador del visitante, no en hardware controlado por el despliegue.
- Despliegue: motor Brimkern con kernels WGSL, servido por HTTP Range y cacheado por el navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ~158 tok/s de decodificación y 2 289 tok/s de prefill en el entorno medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-230M_BRIK | 230 M | no disponible | `.brik` int4, 149 MB | LFM Open License v1.0 | Motor Brimkern (MIT); 12/12 en Q&A de documento; valor por defecto en móvil |
| Qwen3-0.6B Shop EN/FR BRIK | 0,6 B | no disponible | `.brik`, 290 MB | Apache-2.0 | Valor por defecto del SDK desde 0.8.0; puntúa más alto en los mismos bancos según el autor |
| LiquidAI/LFM2.5-230M | 230 M | no disponible | safetensors (F16) | LFM Open License v1.0 | Modelo base original, sin conversión a BRIK |

## Limitaciones y advertencias

- Solo inglés y francés; no hay soporte declarado de castellano.
- El modelo está optimizado para ceñirse a los hechos suministrados y rechazar respuestas fuera de ellos; esto limita su utilidad como asistente generalista.
- Con 230 M de parámetros, la capacidad de razonamiento y de conocimiento factual abierto es reducida; no se han publicado benchmarks estándar que la cuantifiquen.
- Riesgo de alucinación no cuantificado en la información disponible; el diseño del widget mitiga el caso de Q&A documental, no el de conversación abierta.
- Bajar de 4 bits degrada la calidad de forma medible: el build de 3 bits cae a 4/6 en los bancos de documento.
- La licencia de los pesos es la LFM Open License v1.0, no una licencia permisiva tipo Apache o MIT; hay que revisar sus términos antes de uso comercial. El motor Brimkern sí es MIT.
- El rendimiento medido corresponde a un único entorno (Chrome, Apple Silicon); no hay datos de otras GPU ni de otros navegadores.
- El formato `.brik` y el motor Brimkern son específicos de este ecosistema; no hay soporte documentado en los runners de inferencia habituales.
- El modelo ya no es el valor por defecto del widget desde el SDK 0.8.0; sigue disponible como opción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/romainkh14/LFM2.5-230M_BRIK
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-230M/blob/main/LICENSE
- Demo en un clic: https://brimkern.com/chat?model=romainkh14/LFM2.5-230M_BRIK
- Motor Brimkern: https://brimkern.com
- SDK: https://brimkern.com/sdk.js
- Repositorio Brimkern: https://github.com/RomainKH/Brimkern
- Bancos reproducibles: https://github.com/RomainKH/Brimkern/tree/main/scripts/e2e
- Especificación del formato BRIK: https://github.com/RomainKH/Brimkern/blob/main/BRIK_FORMAT.md
- Alternativa Qwen3-0.6B Shop EN/FR BRIK: https://huggingface.co/romainkh14/Qwen3-0.6B-Shop-ENFR_BRIK
