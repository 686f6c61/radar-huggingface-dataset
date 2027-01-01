# xCloudinfo/DeepSeek-V4.1-Flash-1214-xCloud-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-xCloud (GGUF) es una cuantización en formato GGUF del modelo open-weights DeepSeek-V4.1-Flash-1214, desarrollada por xCloudinfo (云碩科技) con llama.cpp. El modelo base, publicado por DeepSeek, es un transformer MoE de 40 capas con 384 expertos (6 activos por token), entrada de imagen y una ventana de contexto oficial de 1M de tokens. Los pesos oficiales ocupan unos 510 GB, de los cuales unos 200 GB corresponden a una tabla de consulta independiente denominada Engram.

La relevancia de esta ficha radica en que xCloudinfo publica dos niveles de cuantización extrema —IQ1_S (113,5 GB, ejecutable en una única NVIDIA DGX Spark con 121 GB de memoria unificada) e IQ2_XXS (148,6 GB, repartido entre dos DGX Spark vía RPC)— acompañados de un archivo `ple-Q6_K.gguf` de 161,3 GB que se lee bajo demanda desde disco y de una matriz de importancia (imatrix) que permite reproducir o ajustar la cuantización. Con 196.613.849.600 parámetros de pesos completos según los metadatos del Hub, la versión IQ1_S promedia unos 1,65 bits por parámetro e IQ2_XXS unos 2,15 bits, lo que permite ejecutar localmente un modelo de esta escala en hardware de gama DGX Spark, a costa de degradar la precisión.

El interés práctico está en disponer de un modelo multimodal (image-text-to-text) de muy gran escala ejecutable en infraestructura on-premise con memoria unificada, con mediciones reales de latencia, throughput y consumo de memoria publicadas por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 384 expertos, 6 activos por token) con tabla de consulta independiente Engram (ple) y codificador de imagen |
| Parametros totales | 196.613.849.600 |
| Parametros activos | no disponible (participación de 6 de 384 expertos por token; no se publica el recuento exacto de parámetros activos) |
| Longitud de contexto | 1M tokens oficiales del modelo base; el autor ha probado 16K (IQ1_S) y 32K (IQ2_XXS), con prompt más largo real de ~5.000 tokens |
| Tipos de cuantizacion | IQ1_S, IQ2_XXS (expertos); Q5_K (atención y expertos compartidos en IQ1_S); Q6_K (atención, expertos compartidos y tabla ple en IQ2_XXS); MXFP4 en expertos de origen, BF16 en el resto del modelo convertido; imatrix incluida |
| Idiomas soportados | zh, en (etiquetas); el modelo base razona principalmente en chino simplificado |
| Licencia | MIT |
| Formato de pesos | GGUF (shards: 3 para IQ1_S, 4 para IQ2_XXS; mmproj-F16 para visión; ple-Q6_K para la tabla de consulta; imatrix.dat) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de 40 capas, con 384 expertos por capa y routing que activa 6 expertos por token. Incorpora una tabla de consulta independiente llamada Engram (fichero `ple-Q6_K.gguf`), de unos 200 GB en pesos originales, que se lee bajo demanda desde almacenamiento. El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagen y texto como entrada.

La cuantización se ha realizado en llama.cpp con el commit `3eb48dc7e` (2026-12-24): los expertos conservan MXFP4 de origen, el resto se convierte en BF16 y, posteriormente, los expertos se cuantizan a IQ1_S o IQ2_XXS. La imatrix se calculó con 438 segmentos de corpus propio de xCloudinfo, aplicando la plantilla de chat del modelo y una versión Q2_K en dos DGX Spark. Las capas fuera de los expertos representan aproximadamente el 1,4% de los parámetros, pero el autor las mantiene en mayor precisión (Q5_K en IQ1_S, Q6_K en IQ2_XXS) porque afectan a la atención y al routing; los módulos de routing e índices conservan la precisión original. En IQ1_S, las 5 primeras capas `ffn_down_exps` usan IQ2_XXS. El autor menciona además una corrección en `llama-quantize` necesaria para leer la imatrix de `attn_output_a`, que se calcula en 8 grupos.

No se dispone de información sobre dataset de entrenamiento del modelo base, número de tokens, ni sobre procedimientos de RLHF, DPO u otras etapas de alineación.

## Capacidades

- Generación de texto en chino (simplificado y tradicional con matices) e inglés.
- Entrada de imagen: el autor ha verificado que IQ1_S e IQ2_XXS identifican correctamente colores y posiciones en figuras, y leen títulos y cifras de capturas de páginas web en chino.
- Modo de razonamiento configurable mediante `reasoning_effort` y la plantilla de chat (etiqueta `thinking` en `chat_template_kwargs`).
- Uso con llama.cpp y servidor compatible con endpoints OpenAI (`endpoints_compatible`).
- Cuantización preparada para despliegue local en memoria unificada y con soporte de RPC para repartir capas entre máquinas.
- Capacidad declarada de contexto oficial de 1M en el modelo base (no verificada en las cuantizaciones más allá de 16K/32K).
- Soporte de tool calling / function calling: no disponible en la documentación revisada.
- Capacidades de agente o razonamiento multi-paso: no documentadas de forma específica; el modo thinking existe pero el autor recomienda desactivarlo.

## Casos de uso

- Asistente documental on-premise en zonas con requisitos de privacidad: el modelo se ejecuta íntegramente en un DGX Spark con 121 GB de memoria unificada, permitiendo consultas sobre corpus internos sin salida a la nube. La ventana de 16K probada (o 32K en IQ2_XXS) cubre informes extensos combinados con imágenes.
- Análisis de documentos escaneados y capturas: la entrada de imagen y el archivo `mmproj-F16.gguf` permiten extraer títulos, cifras y texto de capturas de pantalla y tablas, algo que el autor ha validado con capturas web en chino.
- Atención al público en chino tradicional: la prueba propia de xCloudinfo con 1.200 preguntas en diez áreas (medicina y fármacos, fiscalidad, información general, marítimo, normativa, servicios públicos, entre otros) muestra un 76,1% de aciertos en IQ1_S y un 82,7% en IQ2_XXS con razonamiento desactivado, lo que lo hace viable para FAQ y triaje controlado.
- Generación de código en entornos cerrados: IQ2_XXS funciona a ~13,8 tokens/s en dos DGX Spark; adecuado para asistencia puntual de programación en entornos aislados donde no se permite la salida a la nube, aunque no hay evaluaciones públicas de HumanEval en la documentación revisada.
- Búsqueda y síntesis sobre bases de conocimiento con imágenes adjuntas: lectura de figuras, tablas y gráficos obtenidos de fuentes internas y resumen mediante la ventana de contexto de 16K a 32K tokens.
- Prototipado e investigación en local para evaluar cuantizaciones IQ1/IQ2 sobre arquitecturas MoE de gran tamaño, dado que se publica la imatrix (1,6 GB) y el parking `SHA256SUMS` para validar integridad.
- Despliegue académico en clúster reducido: con RPC entre dos máquinas se dispone de mayor margen de memoria (más de 40 GB libres por nodo con 32K de contexto repartido en 4 peticiones), útil para laboratorios que quieran evaluar modelos de esta escala sin GPU de gama H100.

## Benchmarks y rendimiento

Los datos publicados proceden de la model card del autor y corresponden al examen propio de xCloudinfo, no a benchmarks públicos estandarizados.

Examen de conocimiento de Taiwán (1.200 preguntas de cuatro opciones, temperatura 0, razonamiento desactivado):

| Área (120 preguntas) | IQ1_S | IQ2_XXS |
|---|---|---|
| Total | 913 (76,1%) | 992 (82,7%) |
| Medicina y fármacos | 96 | 107 |
| Fiscalidad | 99 | 105 |
| Información general | 94 | 103 |
| Marítimo | 96 | 102 |
| Agricultura y medio ambiente | 95 | 102 |
| Terminología y folklore | 95 | 101 |
| Normativa cotidiana | 95 | 100 |
| Servicios públicos | 84 | 99 |
| Aéreo y drones | 79 | 88 |
| Cultura local e historia | 80 | 85 |

Comparativa razonamiento activado vs. desactivado (60 preguntas, límite 4.096 tokens, `reasoning_effort` en `low` = 50/100):

| Versión | Aciertos sin razonar | Aciertos con razonamiento 50 | No finalizadas con razonamiento 50 |
|---|---|---|---|
| IQ1_S | 42 | 44 | 9 |
| IQ2_XXS | 48 | 46 | 2 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, MMMU, etc.) en la información disponible, ni mediciones comparativas con los pesos oficiales sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada: IQ1_S requiere un equipo con ~128 GB de memoria unificada para el modelo (113,5 GB) más `ple-Q6_K.gguf` (161,3 GB en disco, leído bajo demanda con `--lazy-mode on`) y `mmproj-F16` (1 GB) si se usa visión. Con 16K de contexto quedan ~7 GB libres, ~6 GB con el archivo de visión.
- IQ2_XXS: 148,6 GB repartidos entre dos máquinas vía RPC; con 32K de contexto compartido entre 4 peticiones quedan más de 40 GB libres por nodo.
- Almacenamiento: SSD obligatorio para la tabla Engram; los shards completos y la tabla suman ~275 GB (IQ1_S) o ~310 GB (IQ2_XXS) en disco más `mmproj-F16` y `imatrix.dat`.
- GPU recomendadas: el autor ha medido exclusivamente en NVIDIA DGX Spark (GB10, 121 GB de memoria unificada). No hay mediciones publicadas en RTX 4090, A100 ni H100.
- GPU de consumo: no se ha verificado el despliegue en GPU de consumo; las cuantizaciones son de tamaño suficiente como para no caber en tarjetas de 24 GB, aunque es posible plantear offloading mixto a CPU/VRAM con llama.cpp (no medido).
- Opciones de despliegue: `llama-server` de llama.cpp versión `3eb48dc7e` o posterior, con `--shard ple-Q6_K.gguf --lazy-mode on`; para IQ2_XXS, `rpc-server` en la segunda máquina y `--rpc <IP>:50052` en la primera. Es imprescindible `--lazy-mode on` para que la tabla Engram no se cargue entera en memoria, y `--cache-ram 0` en un único DGX Spark.
- Latencia y throughput (medidos por el autor): IQ1_S, generación ~23,7 tokens/s, entrada de prompt (5.228 tokens) ~534 tokens/s, carga ~1 minuto. IQ2_XXS, generación ~13,8 tokens/s, entrada de prompt ~191 tokens/s, carga ~2 minutos. IQ2_XXS es aproximadamente un 40% más lento.

## Comparativa con modelos similares

No se indican en la información disponible modelos comparables del mismo tamaño o de cuantización equivalente. La ficha se limita a recoger lo que el autor documenta:

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (oficial) | ~510 GB pesos (~200 GB Engram) | 1M | no disponible en la documentación revisada | MIT | Hugging Face, deepseek-ai |
| DeepSeek-V4.1-Flash-1214-xCloud IQ1_S | 196.613.849.600 (cuantizado a ~1,65 bits/parám.) | 16K probado / 1M declarado | 76,1% en examen propio de 1.200 preguntas | MIT | Hugging Face, xCloudinfo |
| DeepSeek-V4.1-Flash-1214-xCloud IQ2_XXS | 196.613.849.600 (cuantizado a ~2,15 bits/parám.) | 32K probado / 1M declarado | 82,7% en examen propio de 1.200 preguntas | MIT | Hugging Face, xCloudinfo |

## Limitaciones y advertencias

- Con razonamiento activado (etiqueta `thinking` sin desactivar) el modelo entra a veces en bucles de repetición hasta agotar el presupuesto de tokens; el autor recomienda enviar `{"chat_template_kwargs": {"thinking": false}}`. En IQ1_S ocurrió en 9 de 60 preguntas, en IQ2_XXS en 2 de 60.
- El razonamiento interno se produce mayoritariamente en chino simplificado, incluso cuando se solicita chino tradicional; de forma ocasional el modelo responde también en simplificado.
- Sesgo y postura conocidos: en preguntas relativas a Taiwán, el modelo incorpora planteamientos propios de la posición oficial china; el autor desaconseja su uso directo en servicios orientados a terceros.
- Alucinación: el propio autor identifica que las cuantizaciones IQ1/IQ2 pierden precisión respecto a los pesos oficiales y pide verificar contenido crítico. No hay evaluación cuantitativa de la caída respecto al modelo original.
- Contexto: aunque el modelo base declara 1M, en estas cuantizaciones solo se han probado 16K y 32K con prompt máximo real de ~5.000 tokens; no hay evidencia empírica sobre comportamiento en contextos largos.
- Licencia: MIT con texto adjunto en `LICENSE`. No hay restricciones de uso comercial, pero el autor declina cualquier responsabilidad sobre las salidas y su uso posterior.
- Proveedor: el modelo base procede de DeepSeek (China); el autor recomienda revisar la normativa de contratación y seguridad de la información antes de usarlo en administraciones públicas u organismos regulados.
- Despliegue: `--lazy-mode on` es obligatorio; sin esa opción la tabla Engram (161,3 GB) se carga completa en memoria. RPC no cifra ni autentica, solo apto para redes internas aisladas. Requiere llama.cpp `3eb48dc7e` o posterior (no se ha probado versiones anteriores).
- No se ha verificado funcionamiento en disco mecánico (solo SSD) ni en hardware distinto de las dos DGX Spark del autor.

## Enlaces

- Repositorio Hugging Face de la cuantización: https://huggingface.co/xCloudinfo/DeepSeek-V4.1-Flash-1214-xCloud-GGUF
- Modelo base oficial: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Catálogo de modelos de xCloudinfo: https://hf.co/xCloudinfo
- Fichero de licencia: https://huggingface.co/xCloudinfo/DeepSeek-V4.1-Flash-1214-xCloud-GGUF/blob/main/LICENSE
- Otros enlaces (paper, blog, demo, repositorio de llama.cpp del commit `3eb48dc7e`): no disponibles en la información proporcionada.
