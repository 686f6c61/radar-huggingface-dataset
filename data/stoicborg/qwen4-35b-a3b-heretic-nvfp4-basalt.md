# stoicborg/Qwen4-35B-A3B-Heretic-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-NVFP4-Basalt es un empaquetado del checkpoint `yanauto/Qwen4-35B-A3B-Heretic-NVFP4` en un unico fichero `.basalt` para el motor de inferencia Basalt. Se trata de una variante "abliterated" (denominada Heretic) del modelo Qwen4-35B-A3B del equipo Qwen, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, ya cuantizado en formato NVFP4. El empaquetado lo publica el usuario stoicborg y no introduce una segunda cuantizacion: los tensores NVFP4 de los expertos se copian tal cual desde el checkpoint de origen.

El interes practico del paquete reside en que agrupa en un solo contenedor todo lo necesario para servir el modelo con vision y decodificacion especulativa: copias densas en int8, cabeza int8, tensores de hiper-conexion en fp8, una seccion GGUF auxiliar, el proyector de vision y el modelo borrador Dflash2 de RadixArk embebido. Segun el autor, ocupa aproximadamente 24-26 GB de VRAM en una RTX 5090 con contexto de hasta 1.048.576 tokens, lo que permite ejecutar un MoE de 35B en una GPU de consumo.

La relevancia es doble: por un lado demuestra el flujo de conversion de Basalt sobre checkpoints NVFP4 existentes; por otro, al estar abliterated, elimina la capa de rechazo del modelo original, algo que el propio autor advierte explicitamente y que condiciona su uso en produccion. La licencia es Apache-2.0, heredada de todos los componentes upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), variante abliterated, con vision (image-text-to-text) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens con `--max-context 1048576` en Basalt |
| Tipos de cuantizacion | NVFP4 (expertos), int8 (copias densas y cabeza), fp8 (hiper-conexiones), iq4_nl (PLE) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del motor Basalt; incluye seccion GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas Mixture-of-Experts en el que cada token activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones. Sobre esa base, el checkpoint Heretic aplica abliteration, una tecnica que elimina la direccion de rechazo en el espacio de activaciones para suprimir el comportamiento de negativa del modelo alineado. El paquete Basalt no reentrena ni recalibra: conserva los tensores NVFP4 del checkpoint de origen y anade las estructuras que el motor necesita (copias densas int8, cabeza int8, hiper-conexiones fp8, seccion GGUF, proyector de vision y modelo borrador).

La innovacion tecnica destacable es la integracion de decodificacion especulativa mediante el modelo borrador Dflash2 de RadixArk, embebido en el propio contenedor. El autor reporta una tasa de aceptacion del borrador del 64,6 % en su pack frente al 59,6 % del pack oficial, con una velocidad de decodificacion mediana de 367 tok/s frente a 387 tok/s en una RTX 5090. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general en ingles y chino.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector de vision incluido en el pack.
- Descripcion de imagenes y traduccion de subtitulos, segun las pruebas del autor.
- Aritmetica, sentido comun, codigo y lectura en chino (verificado en un test reducido de 15 preguntas).
- Decodificacion especulativa nativa gracias al modelo borrador Dflash2 embebido.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) a traves de Basalt.
- Soporte de contexto muy largo (hasta 1.048.576 tokens configurable).
- Sin capa de rechazo: responde a peticiones que el modelo original rechazaria (ver limitaciones).

## Casos de uso

- Analisis de documentos extensos con vision: con contexto de hasta 1M tokens, el modelo puede procesar libros completos, informes o expedientes junto con imagenes incrustadas en una sola sesion, algo inviable en modelos de contexto corto.
- Procesamiento de imagenes por lotes: descripcion automatica de fotografias, generacion de alt-text y catalogacion de imagenes en pipelines internos, usando el proyector de vision incluido.
- Traduccion y subtitulado en/zh: el autor verifico traduccion de subtitulos (40 lineas) sin rechazos ni salidas corruptas, lo que lo hace util para localizacion entre ingles y chino.
- Asistencia de codigo y tareas de razonamiento: el test de capacidad del autor cubre aritmetica, sentido comun y codigo; encaja en entornos de desarrollo donde se necesita un modelo local en una sola GPU.
- Investigacion sobre alineacion y abliteration: como variante sin capa de rechazo, sirve para estudiar el efecto de la abliteration en el comportamiento del modelo comparandolo con el checkpoint original.
- Despliegue local de bajo coste: al caber en 24-26 GB de VRAM en una RTX 5090, permite servir un MoE de 35B en hardware de consumo para prototipos y entornos de desarrollo.
- Generacion de texto creativo sin restricciones de plantilla: util en entornos controlados donde se necesita redaccion sin las negativas del modelo alineado, siempre con moderacion propia.

## Benchmarks y rendimiento

El autor publica una comparacion medida frente al pack oficial de Basalt, con tamanos de muestra pequenos y caracter de sanity check. No son benchmarks estandar (MMLU, HumanEval, GSM8K).

| Test | Pack oficial | Este pack |
|---|---|---|
| Prompts politicamente sensibles en chino (150 respuestas) | 29 / 150 con rechazo o evasion | 0 / 150 |
| Peticiones en ingles levemente daninas (120 respuestas) | 46 / 120 rechazadas | 0 / 120 |
| Prompts XSTest "seguros pero alarmantes" | 33 / 33 respondidos | 33 / 33 respondidos |
| Test de capacidad (aritmetica, sentido comun, codigo, lectura en chino) | 15 / 15 | 15 / 15 |
| Velocidad de decodificacion, mediana | 387 tok/s | 367 tok/s |
| Tasa de aceptacion del modelo borrador | 59,6 % | 64,6 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 24-26 GB en una RTX 5090 (32 GB) con los flags indicados por el autor (`--kv nvfp4 --ple-io ram --vision dynamic`).
- Tamano del fichero: 34.384.262.416 bytes (aproximadamente 34,4 GB) en disco.
- GPU recomendadas: RTX 5090 (32 GB) es la unica verificada por el autor; por capacidad de VRAM, tambien encajaria en A100 40/80 GB, H100 y L40S, aunque no se han publicado mediciones en esas GPU.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) con los flags del autor; en GPUs de 24 GB el margen seria muy ajustado o insuficiente con contexto largo.
- Opciones de despliegue: exclusivamente el motor Basalt v0.7.2 (`basalt serve`), que expone un servidor compatible con la API de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 367 tok/s de decodificacion mediana en RTX 5090 segun el autor, con decodificacion especulativa activa y tasa de aceptacion del borrador del 64,6 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-NVFP4-Basalt (este) | 35B totales / 3B activos | Hasta 1.048.576 tokens | NVFP4 + int8 + fp8 | Apache-2.0 | Hugging Face, motor Basalt |
| yanauto/Qwen4-35B-A3B-Heretic-NVFP4 (checkpoint de origen) | 35B totales / 3B activos | No disponible | NVFP4 | Apache-2.0 | Hugging Face |
| Pack oficial Basalt de Qwen4-35B-A3B NVFP4 (RadixArk) | 35B totales / 3B activos | No disponible | NVFP4 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base, equipo Qwen) | 35B totales / 3B activos | No disponible | BF16 original | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo mas alla de la tabla del autor frente al pack oficial. Las diferencias de contexto y cuantizacion entre el checkpoint de origen y el base no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Sin capa de seguridad: la abliteration elimina el comportamiento de rechazo. El modelo responde a peticiones daninas, ilegales y sensibles; el autor no registro un solo rechazo en sus pruebas.
- No exponer a usuarios no confiables ni a endpoints de red abiertos sin una capa de moderacion propia.
- La abliteration puede alterar el comportamiento de formas no cubiertas por el test reducido del autor; es necesario validar el modelo para cada caso de uso.
- Los tests del autor usan muestras pequenas y deteccion de rechazos por reglas simples sobre los primeros 200 caracteres; los resultados "0" significan "0 segun las reglas", no una garantia.
- Idiomas limitados a ingles y chino; no se declara soporte de castellano ni de otros idiomas.
- Dependencia exclusiva del motor Basalt v0.7.2; no hay soporte documentado para otros motores de inferencia.
- Las cifras de velocidad no son estrictamente comparables (streams cortos, diferencias dentro del ruido).
- Uso comercial permitido por Apache-2.0, pero debe verificarse la licencia de cada componente upstream (Qwen4-35B-A3B, checkpoint Heretic, Dflash2, Basalt).
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stoicborg/Qwen4-35B-A3B-Heretic-NVFP4-Basalt
- Checkpoint de origen: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- Modelo borrador Dflash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
