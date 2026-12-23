# WindyTranslate/translate-ko-de

## Resumen

`WindyTranslate/translate-ko-de` es un modelo de traduccion automatica neuronal (NMT) para el par coreano-aleman (`ko` a `de`), publicado por Windstorm Labs dentro de su catalogo abierto de modelos. Se trata de un ajuste fino mediante LoRA de `Helsinki-NLP/opus-mt-ko-de`, un modelo base de la familia Marian/OPUS-MT, con los pesos de la LoRA fusionados directamente en los pesos originales del modelo. El resultado es un checkpoint de transformers en formato safetensors, listo para cargar con `AutoModelForSeq2SeqLM`.

El modelo tiene 76.016.829 parametros totales y un tamano de repositorio de aproximadamente 0,3 GB. Es un modelo encoder-decoder de proposito especifico: solo traduce en una direccion, de coreano a aleman, y no esta pensado para generacion general ni para conversacion. Su relevancia practica es la de un traductor ligero y desplegable en hardware modesto, con licencia Apache 2.0 y una evaluacion de cribado publicada (chrF++ 36,67 y BLEU 11,79 sobre FLORES-200 dev, 48 frases).

La ficha describe un modelo pequeno y especializado; las cifras de calidad deben interpretarse como una puntuacion de cribado del propio autor, no como un resultado de publicacion revisado por pares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | 76.016.829 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio; el autor indica que otras builds (incluida CTranslate2 INT8) no estan incluidas |
| Idiomas soportados | coreano (origen) y aleman (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); el autor menciona que existen builds alternativas no incluidas |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, heredado de `Helsinki-NLP/opus-mt-ko-de`. Sobre esa base, Windstorm Labs aplico un ajuste fino con LoRA entrenado sobre datos de corpus paralelo y fusiono la LoRA en los pesos del modelo base. Segun la model card, el metodo se denomina `windy-hallmark`, se modificaron 36 de 254 tensores y el delta absoluto maximo de pesos fue de 7,183e-05, verificado tensor a tensor contra el original el 26 de julio de 2026. El autor aclara que la comparacion es a nivel de tensor y no de fichero, porque safetensors y `.bin` de PyTorch producen hashes distintos aunque los tensores sean identicos.

No se detalla el volumen de tokens de entrenamiento, la composicion del corpus paralelo, ni si se aplicaron tecnicas de RLHF o DPO (en un modelo de traduccion seq2seq no es lo habitual). Tampoco se describe ninguna innovacion tecnica adicional como decodificacion especulativa o atencion lineal. El modelo base Marian es conocido por su eficiencia en inferencia y por su uso extendido en pipelines de traduccion con CTranslate2.

## Capacidades

- Traduccion automatica de coreano a aleman en una unica direccion (`ko` a `de`).
- Generacion de texto condicionada a la tarea de traduccion (pipeline `translation`, `text2text-generation`).
- Carga directa con `transformers` mediante `AutoTokenizer` y `AutoModelForSeq2SeqLM`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No dispone de soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al par coreano-aleman; no hay evidencia de traduccion a otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica coreana a aleman: el modelo procesa lotes de frases con `padding=True` y permite integrar la traduccion en pipelines de localizacion de manuales o fichas de producto, dado su tamano reducido y su licencia permisiva.
- Localizacion de contenido web o e-commerce: traduccion de descripciones de producto y fichas de catalogo del coreano al aleman en procesos por lotes, con coste de inferencia bajo en CPU o GPU consumer.
- Subtitulado y transcripcion de contenido audiovisual: traduccion de guiones o subtitulos coreanos a aleman como paso intermedio en una cadena de postproduccion, aprovechando que el modelo es ligero y facil de desplegar con CTranslate2.
- Traduccion de correo y comunicaciones internas: en entornos empresariales con equipos en Corea y Alemania, el modelo puede servir como traductor de apoyo en herramientas internas, sin dependencia de APIs externas.
- Preprocesado para analisis de datos: traduccion de reseñas, tickets o comentarios en coreano a aleman antes de aplicar tecnicas de analisis de sentimiento o clasificacion entrenadas en aleman.
- Prototipado e investigacion en NMT: como punto de partida para experimentos de ajuste fino o comparativas de calidad entre variantes de OPUS-MT, gracias a la documentacion de procedencia y a la verificacion tensor a tensor publicada.
- Traduccion integrada en aplicaciones de viaje o atencion al cliente: el autor menciona Windy Traveler como interfaz sin codigo, lo que sugiere uso en escenarios de traduccion puntual para usuarios finales.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (coreano a aleman) | 36,67 | 11,79 | Usable |

El autor indica que la medicion se realizo el 4 de agosto de 2026 y que se trata de una puntuacion de cribado, no de un resultado de publicacion. Las bandas definidas por el autor son: Excellent >= 60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended < 15 (chrF++). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,3 GB de pesos, con overhead adicional de tokenizador y activaciones; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: alrededor de 0,15 GB de pesos, mas overhead de runtime.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer y en equipos sin GPU; el cuello de botella sera el throughput, no la memoria.
- Opciones de despliegue: `transformers` (safetensors incluido en el repositorio), y el autor menciona que existen builds alternativas como CTranslate2 INT8 fuera de este repositorio. No se documenta compatibilidad directa con vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-ko-de | 76,0 M | no disponible | chrF++ 36,67 / BLEU 11,79 (FLORES-200 dev, 48 frases) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-ko-de | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |
| Otros modelos OPUS-MT ko-de | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Una unica direccion de traduccion: coreano a aleman; no traduce en sentido inverso ni a otros idiomas.
- La evaluacion es una puntuacion de cribado sobre 48 frases de FLORES-200 dev, no un resultado de publicacion; la varianza estadistica es alta con esa muestra.
- El autor advierte que la calidad no es monotona con el tamano del modelo ni con la cantidad de ajuste fino aplicado.
- Los pesos difieren del original (36 de 254 tensores modificados, delta maximo 7,183e-05), pero esa verificacion es una declaracion de procedencia, no una garantia de mejora de calidad.
- Riesgo de alucinacion y de traducciones inexactas inherente a un modelo NMT pequeno; no se documentan sesgos especificos.
- No se documentan limitaciones de contexto ni de idioma mas alla del par soportado.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener la atribucion a `Helsinki-NLP/opus-mt-ko-de` segun exige la propia licencia y recuerda la model card.
- Para produccion, conviene validar la calidad en el dominio concreto antes de desplegar, dado que la unica metrica disponible es de cribado.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ko-de
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ko-de
- Catalogo y puntuaciones del autor: https://windytranslate.com/models/translate-ko-de
- Aplicacion sin codigo del autor: https://windytraveler.com
