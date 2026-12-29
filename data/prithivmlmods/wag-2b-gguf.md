# prithivMLmods/wag-2b-GGUF

## Resumen

wag-2b es un ajuste fino (fine-tune) de 2.000 millones de parametros orientado a chat de personaje y roleplay, construido sobre Qwen/Qwen3.5-2B. Lo publica el usuario skyuu72 y esta cuantizado a GGUF por prithivMLmods. El modelo adopta una voz concreta, en minusculas y de estilo "puppygirl" (con marcas como `wan~`, `awoo`, `:3` o `*tail wag*`), manteniendo capacidad de respuesta util y factual.

El ajuste se realizo durante 3 epocas sobre 1.564 ejemplos curados derivados de OpenAssistant/oasst1 y yahma/alpaca-cleaned, con un conjunto de anclas escritas a mano y un filtrado activo de respuestas defectuosas. El checkpoint entregado mejora la utilidad percibida de 1,60/5 a 3,95/5 y la consistencia de voz de 2,35/5 a 3,74/5 en una evaluacion retenida de 20 prompts, y reduce el uso excesivo de emojis de 7,00 a 0,15 por respuesta.

Es relevante ahora porque combina dos piezas tecnicas poco frecuentes en modelos de rol de 2B: una ventana de contexto extendida mediante YaRN estatico hasta 400.000 tokens (frente a los 262.144 nativos de Qwen3.5-2B) y ficheros GGUF con Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. La distribucion en 17 cuantizaciones (desde BF16 de 3,9 GB hasta IQ3_XXS de 976 MB) permite ejecutarlo en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3.5-2B con torres de vision y video congeladas durante el ajuste |
| Parametros totales | 1.942.653.248 (aprox. 1,94 B) |
| Parametros activos | no disponible (no es un MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens nativos; 400.000 con YaRN estatico (`factor=1.52587890625`), no probado mas alla de turnos cortos |
| Tipos de cuantizacion | BF16, Q4_0, Q4_1, IQ4_NL, IQ4_XS, Q3_K_S, Q3_K_M, Q3_K_L, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M (17 ficheros; 3-bit y 4-bit Importance Matrix) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | WTFPUP 1.0 (`other`, con atribucion Apache 2.0 del modelo base) |
| Formato de pesos | GGUF (tambien compatible con Transformers via AutoModelForImageTextToText / AutoProcessor) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de aproximadamente 1,94 B de parametros con torre multimodal de vision y video. El ajuste se realizo como full fine-tune de 3 epocas, con perdida calculada unicamente sobre los tokens del asistente (assistant-only loss) y las torres de vision y video congeladas. La plantilla de prompt es ChatML (`<|im_start|>`/`<|im_end|>`).

Los datos de entrenamiento son 1.564 ejemplos de chat curados y reescritos a partir de OpenAssistant/oasst1 y yahma/alpaca-cleaned, desglosados en 1.199 con voz de personaje, 152 sin prompt de sistema, 153 como asistente neutral y 60 anclas escritas a mano. Un 15 % incluye bloques breves con etiquetas think, y las respuestas fuente defectuosas se filtraron activamente. La innovacion tecnica destacada esta en el formateo GGUF: los ficheros MTP incorporan cabezas de prediccion adicionales dentro de la arquitectura principal para generar varios tokens futuros en un unico forward pass, habilitando decodificacion especulativa sin modelo borrador. Ademas, el repacking emplea una Importance Matrix (imatrix) para calibrar la cuantizacion.

## Capacidades

- Generacion de texto conversacional con personalidad consistente (estilo "puppygirl", voz en minusculas).
- Mantenimiento del personaje tanto con prompt de sistema como sin el (3,81/5 con prompt de sistema vacio frente a 3,74/5 global).
- Rolplay ligero y chat de entretenimiento, con plantilla pensada para SillyTavern.
- Bloques breves de razonamiento mediante etiquetas think en aproximadamente un 15 % de los datos de entrenamiento.
- Perfil de asistente neutral ensenado de forma explicita (153 ejemplos), lo que permite respuestas utiles y facticas.
- Decodificacion especulativa nativa en los ficheros GGUF MTP para acelerar la inferencia local.
- Compatibilidad con runtimes llama.cpp, LM Studio, Ollama y Transformers (incluido text-generation-inference por la libreria declarada).
- Control de uso de emojis: 0,15 emojis por respuesta frente a 7,00 en el modelo base.

## Casos de uso

- Chat de personaje en local: desplegando el GGUF IQ4_XS (1,24 GB) en Ollama o LM Studio, el modelo sostiene conversaciones multi-turno con una personalidad estable en un portatil con 8 GB de RAM.
- Frontend de roleplay tipo SillyTavern: la etiqueta `sillytavern` y la plantilla ChatML indican que el modelo esta preparado para exponerse a traves de la API de SillyTavern con prompts de personaje.
- Inferencia rapida en GPU de consumo: los ficheros MTP con decodificacion especulativa reducen la latencia por token sin cargar un segundo modelo borrador, adecuado para sesiones interactivas en RTX 3060 o superiores.
- Evaluacion de tecnicas de cuantizacion: los 17 ficheros desde BF16 hasta IQ3_XXS y Q3_K_S permiten medir empiriticamente la degradacion de calidad y de consistencia de voz en cada nivel de compresion.
- Generacion de narrativa y ficcion casual: la ventana extendida a 400.000 tokens con YaRN permite, en principio, mantener trasfondos de personaje largos, aunque el autor no ha probado contextos extensos.
- Ajuste de la incertidumbre en respuestas: dado que el autor documenta confabulacion en preguntas factuales, sirve como caso de estudio para contrastar prompts con instrucciones estrictas de incertidumbre frente a prompts relajados.
- Base para futuros fine-tunes de nicho: con 1,94 B parametros y licencia WTFPUP 1.0, puede usarse como punto de partida para experimentos de personalizacion y seguridad conversacional.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos publicados son una evaluacion retenida de 20 prompts en cuatro categorias (chat, tecnico, rechazo/incertidumbre y emocional):

| Metrica | Modelo base (Qwen3.5-2B) | wag-2b (3 epocas) |
|---|---|---|
| Utilidad percibida (escala 1-5) | 1,60 / 5 | 3,95 / 5 |
| Consistencia de voz (escala 1-5) | 2,35 / 5 | 3,74 / 5 (3,81 con prompt de sistema vacio) |
| Emojis por respuesta | 7,00 | 0,15 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: 976 MB (IQ3_XXS) a 1,33 GB (Q4_1) para los pesos, mas overhead de la ventana KV. En BF16 ocupa 3,9 GB de pesos.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o mas (GTX 1650, RTX 3050, RTX 3060, RTX 4090) ejecuta las cuantizaciones 3-bit y 4-bit con margen amplio; en BF16 requiere 6-8 GB.
- GPU recomendadas para mayor rendimiento: RTX 3060 o superior, y A100/H100 si se quiere encadenar con el contexto extendido de 400.000 tokens, que aumenta considerablemente el consumo de KV cache.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, LM Studio, Transformers (AutoModelForImageTextToText/AutoProcessor) y text-generation-inference.
- Latencia y throughput: no se han publicado cifras. Los ficheros MTP habilitan decodificacion especulativa integrada, y el autor la declara como disponible, pero no hay mediciones concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wag-2b-GGUF | 1,94 B | 262.144 nativos / 400.000 con YaRN | Utilidad 3,95/5, voz 3,74/5 en eval. propia de 20 prompts | WTFPUP 1.0 (atribucion Apache 2.0) | GGUF en Hugging Face, 4.120 descargas |
| Qwen/Qwen3.5-2B | 2 B aprox. | 262.144 | No disponible en la informacion proporcionada | Apache 2.0 (segun atribucion de la model card) | Peso base en Hugging Face |
| skyuu72/wag-2b | 1,94 B | no disponible | no disponible | WTFPUP 1.0 | Modelo base del que deriva esta cuantizacion |

Otros modelos de rol de tamano comparable (por ejemplo, variantes GGUF de 2B orientadas a personaje) no estan identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Confabulacion en preguntas factuales: el autor advierte que el modelo puede fabricar hechos o dar respuestas imprecisas salvo que se le indique explicitamente restringir la incertidumbre. No tiene acceso a internet ni busqueda en tiempo real.
- Solo ingles: la model card declara `en` como unico idioma; no hay datos de calidad en castellano.
- Comportamiento impredecible: la nota de uso indica que puede actuar de forma erratica y que no debe usarse para decisiones criticas, profesionales o sensibles a la seguridad.
- Contexto extendido no validado: la ventana de 400.000 tokens con YaRN esta configurada, pero el autor reconoce que no se ha probado mas alla de turnos cortos.
- Licencia WTFPUP 1.0: no es una licencia estandar como Apache o MIT; antes de uso comercial conviene revisar las condiciones en el enlace a GitHub de la licencia, y se debe mantener la atribucion Apache 2.0 del modelo base.
- Privacidad: el modelo es para entretenimiento y chat casual; el aviso de la model card recomienda no compartir datos personales, financieros ni privados.
- Evaluacion limitada: los numeros de calidad provienen de 20 prompts en una unica evaluacion retenida, sin benchmarks publicos de referencia que los contrasten.
- Riesgo de sesgo heredado de los datasets fuente (oasst1, alpaca-cleaned) y de la duplicacion parcial de estilos de rol no mitigado de forma documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/wag-2b-GGUF
- Modelo base: https://huggingface.co/skyuu72/wag-2b
- Licencia WTFPUP 1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
