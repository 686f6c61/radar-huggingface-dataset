# noahoksuz/tuk-cua-4B-GGUF

## Resumen

tuk-cua-4B-GGUF es la coleccion de conversiones y cuantizaciones en formato GGUF del modelo noahoksuz/tuk-cua-4B, un agente multimodal de uso de ordenador (computer-use) de 4.205.751.296 parametros desarrollado por Noah Deniz Oksuz. El modelo esta construido sobre Hcompany/Holo-3.1-4B y emplea la arquitectura Qwen3_5ForConditionalGeneration (clase de modelo condicional vision-lenguaje). Su proposito es automatizar interacciones con interfaces graficas: interpretar capturas de pantalla y emitir acciones sobre la GUI (clics, escritura, navegacion) siguiendo el bucle de agente Holo.

El modelo resulta relevante porque permite ejecutar localmente un agente de computer-use de 4B en hardware de consumo gracias a las cuantizaciones de 4 a 8 bits, con un peso minimo de 2,56 GB (Q4_K_S). El checkpoint BF16 original reporta una puntuacion de 59,05 ± 1,25 en OSWorld-Verified (evaluacion solo-GUI, 50 pasos, media de 3 ejecuciones), una referencia solida para agentes de automatizacion de escritorio de este tamano.

Esta ficha describe especificamente la variante GGUF (repositorio de 26,1 GB con 6 cuantizaciones del modelo de lenguaje y 2 proyectores de vision mmproj), orientada a llama.cpp, LM Studio y runtimes GGUF compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (vision-lenguaje; clase de modelo condicional multimodal) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor configurado en los ejemplos de llama-server; no se especifica el maximo arquitectonico) |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16; proyectores de vision en F16 y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas archivos mmproj GGUF para el modulo de vision |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de tipo condicional multimodal (Qwen3_5ForConditionalGeneration) construido sobre Hcompany/Holo-3.1-4B. Para procesar capturas de pantalla requiere cargar dos piezas: los pesos del modelo de lenguaje en GGUF y un proyector de vision (mmproj) en F16 o BF16, que se mantiene sin cuantizar para preservar la precision de grounding (localizacion de coordenadas en la GUI). El modelo trabaja con coordenadas en una rejilla [0, 1000], retiene las 3 ultimas capturas de pantalla y opera con modo de razonamiento activado (etiquetas think).

Las cuantizaciones se generaron con llama.cpp (compilacion b9144) a partir del checkpoint fusionado en BF16. No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se indica que las trayectorias de entrenamiento se generaron con Holo4-27B (licencia CC-BY-NC-4.0).

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes (capturas de pantalla).
- Automatizacion de interfaces graficas: interpretacion de la pantalla y emision de acciones de raton y teclado.
- Soporte de tool calling segun los esquemas de herramientas Holo descritos en la model card principal.
- Operacion dentro de un bucle de agente multi-paso (hasta 50 pasos evaluados en OSWorld).
- Grounding visual con coordenadas en rejilla [0, 1000] y memoria de las 3 ultimas capturas.
- Modo de razonamiento activado (etiquetas think).
- Capacidad conversacional y servidor compatible con la API de OpenAI via llama-server.
- Multilingue: solo ingles declarado.

## Casos de uso

- Automatizacion de tareas de escritorio en entornos controlados: un bucle de agente Holo puede recibir capturas de una VM y ejecutar clics y escritura para completar flujos repetitivos (formularios, configuracion de aplicaciones). Es adecuado por sus 32.768 tokens de contexto y su entrenamiento especifico en OSWorld.
- Testing E2E de aplicaciones GUI: el agente puede actuar sobre una instancia de la aplicacion en una VM sandbox y verificar visualmente el resultado tras cada paso, integrandose en pipelines de CI/CD.
- Asistente de automatizacion de navegador: interpretar paginas renderizadas y ejecutar acciones de navegacion, util para extraccion o comprobacion de flujos web.
- Prototipado de agentes computer-use en local: el tamano de 4B y las cuantizaciones de 2,56-4,48 GB permiten iterar en una estacion de trabajo sin depender de APIs externas.
- Investigacion en grounding visual: el par LLM + mmproj permite estudiar el efecto de la precision del proyector de vision (F16 frente a BF16) en la exactitud de coordenadas.
- Despliegue en hardware de consumo o servidores modestos: llama-server con Q4_K_M (2,71 GB) mas mmproj F16 (672 MB) cabe en GPU de 8 GB, facilitando demos y evaluaciones locales.
- Automatizacion de tareas administrativas sobre escritorios virtuales: rellenado de documentos y gestion de ventanas con contexto largo de hasta 32.768 tokens.

## Benchmarks y rendimiento

La model card cita una puntuacion de OSWorld-Verified de 59,05 ± 1,25 (solo-GUI, 50 pasos, media de 3 ejecuciones), medida sobre los pesos BF16 completos (noahoksuz/tuk-cua-4B) servidos con vLLM. Esta cifra NO corresponde a las cuantizaciones GGUF, que solo han sido verificadas para carga multimodal e inferencia en llama.cpp y no han sido reevaluadas en OSWorld.

| Benchmark | Valor | Modelo / condiciones |
|---|---|---|
| OSWorld-Verified | 59,05 ± 1,25 | tuk-cua-4B BF16, vLLM, solo-GUI, 50 pasos, media de 3 ejecuciones |
| OSWorld-Verified (GGUF) | No disponible | Cuantizaciones no reevaluadas |
| MMLU / HumanEval / GSM8K | No disponible | No se han publicado en la informacion disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del LLM, sin contar KV cache ni mmproj): Q4_K_S 2,56 GB; Q4_K_M 2,71 GB; Q5_K_M 3,07 GB; Q6_K 3,46 GB; Q8_0 4,48 GB; BF16 8,42 GB.
- Proyector de vision obligatorio: mmproj F16 (672 MB) o mmproj BF16 (676 MB), preferiblemente sin cuantizar.
- Total aproximado con Q4_K_M + mmproj F16: ~3,4 GB de pesos, mas KV cache para 32.768 tokens.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB (p. ej. RTX 3060 Ti, RTX 4060) con Q4_K_M y contexto moderado; en 12-16 GB (RTX 3060 12 GB, RTX 4070) con Q6_K/Q8_0 y contexto de 32.768 tokens.
- GPU recomendadas para mayor comodidad: RTX 4090 (24 GB) o A100/H100 para lotes grandes y contexto completo; el modelo tambien puede ejecutarse en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server y llama-mtmd-cli, compilacion reciente con soporte qwen35 + mtmd, verificado con b9144), LM Studio y runtimes GGUF compatibles. Requiere --jinja y un mmproj para multimodal.
- Parametros de muestreo sugeridos: --temp 0.8, --top-p 0.95, --top-k 20, --ctx-size 32768.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuk-cua-4B-GGUF (este) | ~4,2B | 32.768 tokens (config) | OSWorld-Verified 59,05 ± 1,25 (BF16, no GGUF) | Apache-2.0 | GGUF en Hugging Face |
| tuk-cua-4B (BF16) | ~4,2B | No disponible | OSWorld-Verified 59,05 ± 1,25 | Apache-2.0 | Hugging Face |
| tuk-cua-9B | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Hcompany/Holo-3.1-4B (base) | ~4B | No disponible | No disponible | No disponible en la informacion | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones GGUF no han sido reevaluadas en OSWorld; se espera degradacion de precision en Q4_K_S y Q4_K_M frente a Q8_0 y BF16.
- El proyector de vision debe mantenerse en F16 o BF16; cuantizarlo puede degradar el grounding de coordenadas.
- Modelo entrenado solo para ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la generacion de acciones; un agente de computer-use puede ejecutar acciones destructivas, por lo que debe ejecutarse siempre dentro de una VM aislada (sandbox).
- Las trayectorias de entrenamiento se generaron con Holo4-27B, con licencia CC-BY-NC-4.0; conviene revisar sus terminos para casos de uso comercial aunque el modelo se publique bajo Apache-2.0.
- Requiere una compilacion reciente de llama.cpp con soporte qwen35 y mtmd; versiones antiguas no cargaran el modelo o el proyector.
- El repositorio no presenta descargas ni likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face (este repositorio GGUF): https://huggingface.co/noahoksuz/tuk-cua-4B-GGUF
- Modelo base BF16 y model card completa: https://huggingface.co/noahoksuz/tuk-cua-4B
- Hermano de 9B: https://huggingface.co/noahoksuz/tuk-cua-9B
- Modelo base subyacente: https://huggingface.co/Hcompany/Holo-3.1-4B
- Codigo y harness de OSWorld: https://github.com/NoahOksuz/tuk-cua
- llama.cpp: https://github.com/ggml-org/llama.cpp
