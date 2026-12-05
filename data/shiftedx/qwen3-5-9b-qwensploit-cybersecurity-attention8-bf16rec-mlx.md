# Shiftedx/Qwen3.5-9B-Qwensploit-CyberSecurity-Attention8-BF16Rec-MLX

## Resumen

Qwen3.5-9B-Qwensploit-CyberSecurity-Attention8-BF16Rec-MLX es una conversion de precision mixta en formato MLX del modelo xtools-at/Qwen3.5-9B-Qwensploit-CyberSecurity, un ajuste fino de Qwen3.5 de 9B orientado a tareas de ciberseguridad. La publica el usuario Shiftedx y esta pensada para ejecutarse de forma nativa en hardware Apple Silicon mediante la libreria MLX. El problema que resuelve es doble: por un lado ofrece una variante especializada en dominios de seguridad (analisis de evidencias, respuestas estructuradas, recuperacion de eventos) y, por otro, reduce el peso del tronco linguistico a 4 bits manteniendo en 8 bits y BF16 las capas mas sensibles, de modo que el modelo completo ocupa 9,4 GB y cabe en un Mac con memoria unificada de 64 GiB.

El modelo conserva la torre de vision y la cabeza MTP (multi-token prediction) nativa en BF16, lo que le permite procesar entradas de imagen y texto. Declara un contexto de entrenamiento de 8192 tokens segun el editor, aunque las pruebas del autor alcanzan los 31.958 tokens de prompt en recuperacion sintetica de eventos. La licencia es Apache-2.0, si bien el autor advierte que los terminos del modelo y dataset originales deben revisarse por separado.

Es relevante ahora porque combina tres tendencias: ajustes verticales de seguridad sobre modelos abiertos, cuantizacion mixta selectiva para preservar calidad en capas criticas y despliegue local en Apple Silicon con decodificacion especulativa via MTP. Con 210 descargas y 0 likes, es un artefacto de nicho, pero util para quien quiera evaluar modelos de seguridad en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con torre de vision y cabeza MTP nativa (familia Qwen3.5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 8192 tokens de entrenamiento segun el editor; pruebas hasta 31.958 tokens de prompt |
| Tipos de cuantizacion | Precision mixta: 4-bit en tronco linguistico, 8-bit en atencion, embedding/head y ultimos 8 MLP, BF16 en proyecciones recurrentes, torre de vision y cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con aviso de revisar terminos upstream) |
| Formato de pesos | safetensors en formato MLX (mixed-precision) |

## Arquitectura y entrenamiento

El modelo base es un ajuste fino de Qwen3.5 de 9B, una arquitectura transformer decoder-only con capacidades multimodales (image-text-to-text) e incorporacion de una cabeza de prediccion multi-token (MTP) nativa. La conversion MLX aplica una politica de precision mixta: el tronco linguistico usa pesos de 4 bits, mientras que las capas de atencion, el embedding y la cabeza de salida, y los ultimos ocho bloques MLP se mantienen en 8 bits. Las 48 proyecciones de entrada recurrente, la torre de vision y la cabeza MTP conservan BF16. Esta distribucion busca preservar la calidad en los puntos donde la cuantizacion agresiva suele degradar mas el rendimiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el ajuste original de ciberseguridad. La innovacion tecnica destacable es la decodificacion especulativa mediante MTP: el autor reporta una aceleracion mediana de hasta 1,36x con block-size 2, reproduciendo los tokens de referencia en tres prompts de texto. La decodificacion autorregresiva es el modo por defecto.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5 de 9B.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision conservada en BF16.
- Especializacion en ciberseguridad: analisis de evidencias, preservacion de pruebas y recuperacion de eventos sinteticos.
- Salida JSON estructurada con restriccion a esquema y rechazo de salidas incompletas mediante el runner generate_json.py.
- Modo thinking nativo del editor, desactivable con --no-thinking para perfiles de latencia medidos.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- Recuperacion en contextos largos: el autor valida 3/3 en prompts de 4.093, 7.587 y 31.958 tokens.
- Soporte multilingue: no disponible en la informacion.

## Casos de uso

- Analisis de evidencias forenses: el modelo puede procesar descripciones textuales e imagenes de artefactos y generar resumenes estructurados, aprovechando su especializacion en ciberseguridad y la torre de vision.
- Generacion de informes de incidentes en JSON: mediante generate_json.py se pueden producir objetos validados contra un esquema, utiles para integrarse en pipelines de ticketing o SIEM.
- Recuperacion de eventos en logs largos: las pruebas del autor con prompts de hasta 31.958 tokens indican que puede localizar campos exactos en documentos extensos, adecuado para triaje de alertas.
- Asistente local de seguridad en Mac: con 9,52 GB de pico de memoria en MLX, cabe en un Mac con 64 GiB y permite trabajar con datos sensibles sin salir del dispositivo.
- Evaluacion de modelos de seguridad en hardware de consumo: sirve como banco de pruebas para comparar variantes cuantizadas frente al padre BF16 en tareas de workflow y JSON.
- Prototipado de agentes con salida estructurada: la restriccion a esquema y el rechazo de salidas incompletas facilitan la integracion en flujos multi-paso donde se requiere parseo fiable.
- Experimentacion con decodificacion especulativa: la cabeza MTP permite medir aceleraciones (1,36x reportado) en entornos MLX antes de desplegar en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en su model card, medidos en un M4 Max con 64 GiB y generacion sin thinking:

| Medicion | Resultado |
|---|---|
| Comprobaciones de workflow sin restriccion, cuantizado / padre BF16 | 14/24 · 11/24 |
| Comprobaciones con JSON restringido, cuantizado / padre BF16 | 20/24 · 20/24 |
| Vision sintetica | 3/3 |
| Decodificacion greedy corta / pico de memoria MLX | 61,9 tok/s · 9,52 GB |
| Recuperacion sintetica de eventos en servidor desplegado, thinking off | 3/3 a 4.093, 7.587 y 31.958 tokens de prompt |
| Aceleracion mediana con MTP (block-size 2) | 1,36x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,52 GB de pico en MLX durante decodificacion corta; el repo pesa 9,4 GB.
- Hardware recomendado: Apple Silicon con memoria unificada suficiente; el autor valida en M4 Max de 64 GiB.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de al menos 16-24 GiB, aunque no se han publicado pruebas en configuraciones menores.
- Opciones de despliegue: libreria MLX con los runners generate_native.py y generate_json.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: 61,9 tok/s en decodificacion greedy corta; aceleracion de 1,36x con MTP block-size 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (MLX mixed-precision) | 9,41B | 8192 (entrenamiento) | MLX safetensors | Apache-2.0 | 4-bit/8-bit/BF16 mixto, vision y MTP en BF16 |
| xtools-at/Qwen3.5-9B-Qwensploit-CyberSecurity (padre BF16) | 9,41B aprox. | 8192 | safetensors BF16 | Apache-2.0 | Referencia de calidad; 11/24 en workflow sin restriccion |
| Qwen3.5-9B base | no disponible | no disponible | safetensors | no disponible | Modelo generalista sin ajuste de seguridad |

No se dispone de datos de benchmarks estandar para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un artefacto de nicho con 210 descargas y 0 likes; no hay validacion independiente de sus resultados.
- El editor declara Apache-2.0 pero advierte que los terminos del modelo y dataset upstream deben revisarse antes de uso comercial.
- La cuantizacion mixta puede degradar el rendimiento frente al padre BF16: el autor reporta una comprobacion de workflow perdida (14/24 frente a 11/24 en el padre, con una perdida de pase del padre).
- El contexto de entrenamiento declarado es de 8192 tokens; los resultados a 31.958 tokens son pruebas sinteticas del autor, no garantia de calidad general en contextos largos.
- La decodificacion MTP no esta cualificada para imagen ni para JSON restringido.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en dominios de seguridad donde los errores pueden tener consecuencias graves.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del ajuste original.
- Requiere validacion de campos en las salidas JSON: el propio autor lo indica.
- Dependencia de la libreria MLX y de hardware Apple Silicon; no hay soporte documentado para CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen3.5-9B-Qwensploit-CyberSecurity-Attention8-BF16Rec-MLX
- Modelo base: https://huggingface.co/xtools-at/Qwen3.5-9B-Qwensploit-CyberSecurity
- Resumen de validacion: validation-summary.json (en el repositorio del modelo)
- Ajustes de runtime: runtime-settings.json (en el repositorio del modelo)
- Procedencia: provenance.json (en el repositorio del modelo)
- Manifiesto de integridad: integrity-manifest.json (en el repositorio del modelo)
