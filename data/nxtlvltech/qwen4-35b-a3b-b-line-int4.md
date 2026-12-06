# nxtlvltech/Qwen4-35B-A3B-B-Line-int4

## Resumen

Qwen4-35B-A3B-B-Line-int4 es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Qwen, preparada por nxtlvltech para su ejecución en tarjetas gráficas Intel Arc Pro B70 y B65 con arquitectura Battlemage. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales, orientado a tareas multimodales de imagen-texto a texto. Esta versión comprime los expertos enrutados a int4 con grupo de 128 y simetría, mientras mantiene el resto del trunk en BF16 sobre disco, convirtiendo las matrices densas grandes a int8 en tiempo de carga.

La relevancia de esta ficha es doble. Por un lado, documenta una cuantización agresiva de un MoE grande con métricas de calidad explícitas (KL de 0,061 frente a BF16, 91,6 % de coincidencia en el token top-1). Por otro, introduce una restricción de despliegue muy concreta: el modelo solo funciona con el motor B-Line, un port y conjunto de parches sobre el motor Xenithium de Niluthon, y no carga en transformers, vLLM, SGLang ni llama.cpp. Es, por tanto, un artefacto especializado para hardware Intel Arc, no un modelo de propósito general.

El repositorio ocupa unos 45,1 GB e incluye los expertos enrutados, el trunk, la tabla de embeddings por capa (Engram, 20,5B parámetros en int8) y una capa MTP opcional como drafter. No incluye los packs nativos de expertos para dos tarjetas ni el drafter DFlash2 de RadixArk, que debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, proyecciones Gated DeltaNet, shared expert, hyper-connection mixers y torre de visión |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | Hasta 1M tokens en configuración de 2 tarjetas con drafter; 192K en 1 tarjeta según pruebas del autor |
| Tipos de cuantizacion | Expertos enrutados int4 g128 simétrico RTN; trunk denso BF16 en disco convertido a int8 por fila en carga; tabla Engram int8 por fila con escala fp32; capa MTP int4 g128 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (expertos `experts-L00..L39`, trunk `trunk-00/01`, Engram `ple-int8-00..07`, MTP en `runtime/mtp-int4-vhead/`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, según los ficheros de esta cuantización. Incorpora proyecciones Gated DeltaNet, un shared expert, mezcladores de hyper-conexión y una torre de visión que habilita el pipeline image-text-to-text. La cuantización de nxtlvltech aplica round-to-nearest sin datos de calibración sobre los expertos enrutados, mientras que las matrices densas grandes (atención, proyecciones, shared expert, lm_head) se mantienen en BF16 sobre disco y se convierten a int8 por fila en el momento de la carga. El router, las puertas, las convoluciones y las normas permanecen en BF16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO, ya que la model card de esta cuantización no los detalla. La innovación técnica destacable es el uso de la capa MTP propia del modelo como drafter opcional para decodificación especulativa, así como la compatibilidad con el drafter externo DFlash2 de RadixArk. El autor reporta que una variante con grupo 16 y rotación lograba menor KL (0,040) pero no mejoraba la calidad de respuesta y era un 14 % más lenta, por lo que se sirve la variante g128.

## Capacidades

- Generación de texto y razonamiento multimodal imagen-texto a texto, según el pipeline declarado.
- Procesamiento de imágenes y vídeo, con ajustes de generación y visión incluidos en los ficheros de configuración.
- Soporte de contexto largo: hasta 1M tokens en configuración de dos tarjetas con drafter.
- Decodificación especulativa mediante la capa MTP del propio modelo o el drafter DFlash2 de RadixArk.
- Cuantización de caché KV a int8 o int4, según la configuración de servicio de B-Line.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con Intel Arc Pro B70 o B65: el modelo está empaquetado específicamente para estas tarjetas de 32 GB, lo que permite ejecutar un MoE de 35B en hardware Intel de gama profesional con 1 o 2 tarjetas.
- Procesamiento de documentos largos con visión: la ventana de hasta 1M tokens en configuración de dos tarjetas permite analizar expedientes, informes o contratos extensos que combinan texto e imágenes en una sola pasada.
- Análisis de vídeo y streams de imágenes: la torre de visión y los ajustes de vídeo incluidos habilitan tareas de descripción, resumen o extracción de información sobre contenido audiovisual.
- Servicio multiusuario en local: con 16 slots y un throughput medido de 1.122 tok/s totales en dos tarjetas, es adecuado para equipos pequeños que necesiten un asistente interno sin depender de la nube.
- Evaluación de cuantizaciones en hardware Intel: sirve como referencia reproducible para medir el impacto de int4 g128 frente a BF16 en un MoE grande, gracias a las métricas de KL y coincidencia top-1 publicadas.
- Investigación en decodificación especulativa: la inclusión de la capa MTP y la compatibilidad con DFlash2 permiten experimentar con drafters y medir aceleraciones (439-443 tok/s con drafter frente a 186 tok/s sin él en dos tarjetas).
- Prototipado de asistentes con contexto muy largo: útil para tareas de recuperación y resumen sobre corpus extensos donde 192K tokens en una sola tarjeta ya cubren la mayoría de casos.

## Benchmarks y rendimiento

Calidad frente a BF16 sobre 5.464 tokens de texto de chat reservado (perplejidad BF16 de 4,30):

| Metrica | Este build |
|---|---|
| KL a BF16 (media) | 0,061 |
| Mismo token top que BF16 | 91,6 % |
| B-Line question bank | 261 / 315 |
| B-Line coding set | 89 / 108 |

Rendimiento medido el 4 de diciembre de 2026 en Arc Pro B70 con compute-runtime 26.44, 16 slots, contexto de 1M, visión activada, caché KV int8/int4 y drafter DFlash2:

| Escenario | 2 tarjetas | 1 tarjeta |
|---|---|---|
| 1 usuario | 439-443 tok/s | 334 tok/s |
| 16 usuarios simultáneos (total) | 1.122 tok/s | 773 tok/s |
| Prompt más largo probado | 1M tokens | 192K tokens |
| Sin drafter, 1 usuario | 186 tok/s | 141 tok/s |

Con la capa MTP en lugar de DFlash2 se midieron 285 tok/s para 1 usuario en dos tarjetas.

## Requisitos de hardware

- VRAM: el repositorio ocupa unos 45,1 GB; se recomienda 1 o 2 tarjetas Intel Arc Pro B70 o B65 de 32 GB.
- GPU compatibles: exclusivamente Intel Arc Pro B70 y B65 (Battlemage). No se soportan GPU NVIDIA ni AMD según la model card.
- RAM de host: aproximadamente 30 GB libres, ya que la tabla Engram de 21,1 GB se mantiene en RAM.
- Runtime: Intel compute-runtime 26.44, instalado por el instalador de B-Line.
- Motor de inferencia: B-Line desde el commit `8c9e28b` (4 de diciembre de 2026) o posterior; main actual en `53f1f00` (5 de diciembre de 2026).
- No es compatible con transformers, vLLM, SGLang ni llama.cpp.
- Throughput y latencia: ver tabla de benchmarks; 439-443 tok/s para un usuario en dos tarjetas con drafter, 334 tok/s en una tarjeta.
- Los packs nativos de expertos para dos tarjetas (16,6 GB) no están incluidos y deben generarse con `build/xenithium-bake pack-native` (unos 14 segundos) para acelerar el arranque en 20-30 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int4 (este) | 35B totales, ~3B activos | Hasta 1M (2 tarjetas) | Apache-2.0 | Hugging Face, solo motor B-Line | Cuantización int4 para Intel Arc Pro B70/B65 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | Apache-2.0 | Hugging Face | Pesos originales en BF16, compatible con motores estándar |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No publicada | Hugging Face | Drafter para decodificación especulativa, no es un modelo completo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo carga con el motor B-Line; no funciona en transformers, vLLM, SGLang ni llama.cpp, lo que limita su portabilidad.
- Requiere hardware Intel Arc Pro B70 o B65; no se ha validado en otras GPU.
- La cuantización int4 de los expertos introduce una divergencia medible frente a BF16 (KL 0,061, 91,6 % de coincidencia top-1), con posible degradación en tareas sensibles a la precisión.
- El drafter DFlash2 no se incluye y su licencia no ha sido publicada por RadixArk, lo que puede afectar al uso comercial de la configuración acelerada.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base en esta model card.
- La licencia Apache-2.0 se hereda del modelo base; el autor indica que B-Line no está respaldado por Niluthon ni por Qwen.
- El proceso de reconstrucción con round-to-nearest no ha sido re-ejecutado para confirmar la reproducibilidad bit a bit de los ficheros.
- El contexto de 1M tokens solo se ha probado en configuración de dos tarjetas; en una sola tarjeta el máximo verificado es de 192K tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Documentación de cuantización de B-Line: https://github.com/nxtlvlyt/b-line/blob/main/docs/qwen4-quant.md
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
