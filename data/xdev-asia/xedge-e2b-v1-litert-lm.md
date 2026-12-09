# xdev-asia/xedge-e2b-v1-litert-lm

## Resumen

xEdge E2B v1 es un ajuste fino (fine-tune) de google/gemma-4-E2B-it orientado a la llamada de herramientas (tool calling) en dispositivos moviles, desarrollado por xdev-asia. El modelo esta empaquetado como archivo `.litertlm` para ejecutarse con LiteRT-LM, el runtime de Google AI Edge para inferencia en dispositivo. Su proposito concreto es acertar la herramienta correcta en el primer intento sin recurrir al modo de razonamiento (thinking mode), que en un telefono resulta demasiado lento.

El ajuste se realizo mediante un adaptador LoRA de rango 16 sobre las proyecciones de atencion del modelo de lenguaje, con 5,4 millones de parametros entrenables, usando 2.960 conversaciones sinteticas en vietnamita (95%) e ingles (5%). El modelo base es un Gemma 4 de la variante E2B, con torres de vision y audio que permanecen intactas tras el ajuste.

Es relevante por dos motivos: demuestra un flujo completo de especializacion de un modelo any-to-any para agentes locales en movil, y publica junto al modelo los scripts de generacion de datos, entrenamiento y conversion. No obstante, el propio autor lo marca como experimental: el archivo no se ha validado en dispositivo y las metricas publicadas corresponden a los pesos sin cuantizar, no al archivo de 4 bits distribuido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, vision y audio) derivado de Gemma 4 E2B; ajuste LoRA sobre proyecciones de atencion |
| Parametros totales | no disponible (base Gemma 4 E2B; adaptador LoRA de 5,4 M parametros entrenables) |
| Parametros activos | no disponible |
| Longitud de contexto | 4096 tokens por defecto (KV cache de 8195; longitudes de prefill de 128 y 1024) |
| Tipos de cuantizacion | 4 bits por bloques con receta `dynamic_wi4b32_afp32`; adaptador LoRA en PEFT sin cuantizar |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), safetensors y adaptador LoRA PEFT en el repositorio |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E2B, un transformer multimodal con codificadores de vision y audio. El ajuste aplica un LoRA de rango 16 (alpha 32, dropout 0,05) exclusivamente sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje, dejando intactas las torres de vision y audio. El entrenamiento uso 2.960 conversaciones sinteticas del dataset xdev-asia/xedge-tool-calls-vi en formato de tool call de Gemma 4, con la funcion de perdida aplicada solo a las respuestas y llamadas a herramientas del modelo.

Se ejecutaron 185 pasos de optimizador con lotes de 8 conversaciones (media epoca), tasa de aprendizaje 2e-4 con decaimiento coseno, en bfloat16 sobre Apple MPS, durante 2 horas y 27 minutos en un MacBook M3 Max con 36 GB de RAM. La perdida de validacion sobre 40 conversaciones reservadas bajo de 0,35 en el paso 25 a 0,057 al final. El archivo `.litertlm` se genero con `litert-torch-nightly` 0.11.0.dev20261205 e incluye el modelo de texto con prefill/decode, los codificadores de vision y audio, y pesos cuantizados con la receta de 4 bits por bloques.

## Capacidades

- Llamada de herramientas (tool calling) para 15 herramientas de la aplicacion xEdge: notas, recordatorios, tareas, calendario, busqueda de documentos, calculadora y graficos.
- Seleccion de herramienta y argumentos en el primer intento sin modo de razonamiento, optimizado para latencia en movil.
- Generacion de texto y conversacion multi-turno heredada del modelo base.
- Entrada multimodal de imagen y audio conservada del modelo base (no evaluada tras el ajuste).
- Capacidades multilingues limitadas a vietnamita e ingles.
- Formato de llamada a herramientas compatible con el esquema de Gemma 4.

## Casos de uso

- Asistentes de productividad en movil: el modelo traduce peticiones en vietnamita a llamadas concretas sobre notas, recordatorios y tareas, con latencia baja al evitar el modo de razonamiento.
- Gestion de calendario por voz o texto: interpreta expresiones temporales en vietnamita y genera la llamada de creacion de evento con fecha y hora.
- Busqueda documental local: enrutado de consultas del usuario hacia la herramienta de busqueda de documentos con los argumentos de filtrado adecuados.
- Calculadora y generacion de graficos: deteccion de peticiones de calculo o visualizacion y emision de la llamada correspondiente con los datos de entrada.
- Agentes locales sin conexion: despliegue en dispositivo con LiteRT-LM para escenarios donde no se puede enviar datos a la nube.
- Prototipado de pipelines de tool calling: el adaptador LoRA y los scripts publicados sirven de plantilla para especializar Gemma 4 en otros conjuntos de herramientas.

## Benchmarks y rendimiento

Evaluacion sobre 61 peticiones en vietnamita e ingles contra 15 herramientas, decodificacion greedy, una ejecucion por caso, pesos sin cuantizar en un MacBook (2026-12-06). Un caso se considera correcto si la primera llamada nombra la herramienta correcta con los argumentos correctos, o si no se llama a ninguna herramienta cuando no procede.

| Modelo | Herramienta correcta | Herramienta y argumentos correctos | Tiempo para 61 casos |
|---|---|---|---|
| Gemma 4 E2B original | 42 / 61 (69%) | 41 / 61 (67%) | 71 s |
| Gemma 4 E2B original, thinking activado | 58 / 61 (95%) | 57 / 61 (93%) | 509 s |
| xEdge E2B v1 | 61 / 61 (100%) | 59 / 61 (97%) | 60 s |

Los dos fallos corresponden a la lectura de "2 trieu 4" como 2.000.000 en lugar de 2.400.000 y a la generacion de un titulo de recordatorio en vietnamita para una peticion en ingles.

## Requisitos de hardware

- Inferencia en dispositivo mediante LiteRT-LM; el archivo `.litertlm` ocupa 3,12 GB, por lo que requiere un dispositivo movil con al menos ese espacio de almacenamiento y memoria disponible para el runtime.
- No se especifican GPU de escritorio compatibles; el runtime objetivo es LiteRT-LM en Android y plataformas equivalentes.
- El entrenamiento se realizo en un MacBook M3 Max con 36 GB de RAM usando Apple MPS.
- No se publican cifras de latencia ni throughput en dispositivo; el autor indica que el archivo no se ha validado en un telefono.
- Opciones de despliegue: LiteRT-LM (unico runtime soportado por el formato distribuido); el adaptador LoRA puede cargarse sobre Gemma 4 E2B con PEFT para otros entornos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xEdge E2B v1 | Base Gemma 4 E2B + LoRA 5,4 M | 4096 | Tool calling en vietnamita, on-device | Apache-2.0 | `.litertlm` 3,12 GB + LoRA |
| litert-community/gemma-4-E2B-it-litert-lm | Gemma 4 E2B | no disponible | Modelo base multimodal on-device | Apache-2.0 | `.litertlm` 2,59 GB (esquema mixto 2/4/8 bits) |
| google/gemma-4-E2B-it | Gemma 4 E2B | no disponible | Modelo base multimodal | Apache-2.0 | Pesos originales |

El build oficial de litert-community ocupa menos espacio (2,59 GB frente a 3,12 GB) gracias a un esquema de cuantizacion mixto 2/4/8 bits que esta conversion no emplea. No se dispone de datos de benchmarks comparativos con otros modelos especializados en tool calling para vietnamita.

## Limitaciones y advertencias

- Estado experimental: el archivo `.litertlm` se genero e inspecciono, pero no se ha validado en dispositivo.
- Las metricas publicadas corresponden a los pesos sin cuantizar, no al archivo de 4 bits distribuido; el rendimiento real del archivo cuantizado puede diferir.
- El conjunto de test no es independiente del de entrenamiento: los datos se generaron para las mismas 15 herramientas y los generadores se escribieron tras analizar los fallos del modelo base. El 97% debe tratarse como cota superior hasta validarlo con peticiones nuevas.
- La evaluacion consta de 61 casos y una sola ejecucion; diferencias de pocos puntos son ruido estadistico.
- Solo se midio seleccion de herramienta y argumentos; no se evaluo calidad de chat general, entrada de imagen o audio, ni comportamiento con otros conjuntos de herramientas.
- Cobertura linguistica limitada a vietnamita e ingles; el ajuste puede haber degradado capacidades del modelo base en otros idiomas o tareas.
- Sin datos publicados sobre sesgos ni tasas de alucinacion.
- Licencia Apache-2.0, sin restricciones adicionales conocidas para uso comercial, aunque el modelo base Gemma 4 puede estar sujeto a sus propios terminos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xdev-asia/xedge-e2b-v1-litert-lm
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/xdev-asia/xedge-tool-calls-vi
- Repositorio con scripts de datos, entrenamiento y conversion: https://github.com/xdev-asia/xedge-model
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Build oficial del modelo base para LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
