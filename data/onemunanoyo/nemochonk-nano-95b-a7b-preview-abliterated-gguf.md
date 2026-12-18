# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF es una version "abliterated" (con el comportamiento de rechazo reducido mediante intervencion sobre las direcciones de rechazo en los pesos) del checkpoint Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95,2 mil millones de parametros totales y 6,7 mil millones activos por token. La publica el usuario onemunanoyo y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp.

El modelo base procede de mistralai/NemoChonk-Nano-95B-A7B-Preview, un checkpoint de vista previa de Mistral, con licencia mistral-5-ecosystem-open-weight-license. La version abliterated conserva intactos bit a bit los 56 tensores congelados correspondientes a la cabeza MTP y a los expertos enrutados en MXFP4 nativo, y se ofrece en dos presets divididos en dos shards de hasta 45 GB cada uno.

Su relevancia radica en dos aspectos: primero, permite ejecutar un MoE de casi 100 B de parametros en hardware de consumo o estaciones de trabajo con 24-48 GB de VRAM descargando expertos a RAM del sistema; segundo, su reduccion drastica del comportamiento de rechazo (del 80,0 % al 7,5 % en la categoria unsafe de XSTest) lo hace interesante para investigacion de alineamiento, red-teaming y evaluacion de seguridad, aunque tambien lo hace inadecuado para despliegues de produccion sin filtros adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con cabeza MTP |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | No disponible (la model card muestra ejemplos con `-c 16384`, pero no especifica el maximo soportado) |
| Tipos de cuantizacion | Preset MXFP4_MOE (tronco Q8_0, expertos MXFP4 nativo) y preset BF16_MXFP4 (tronco BF16, expertos MXFP4 nativo) |
| Idiomas soportados | 46 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (2 shards por preset, con SHA256SUMS.txt) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 95,2 B de parametros totales de los cuales 6,7 B estan activos por token, lo que permite un coste de inferencia por token comparable al de un modelo denso de ~7 B. Incluye una cabeza MTP (multi-token prediction) y expertos enrutados almacenados en MXFP4 nativo. La version abliterated modifica los pesos para eliminar las direcciones de rechazo, manteniendo congelados y verificados por SHA-256 los 56 tensores correspondientes a la cabeza MTP y a los expertos MXFP4 (0 bytes mutados).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo base, ya que la model card solo documenta la evaluacion de la version abliterated frente al base. La evaluacion reportada usa llama.cpp con plantilla Jinja, reasoning_effort="low", max_tokens=2048 y temperatura 0,0, con llama-perplexity sobre WikiText-2 (ctx=512) y LiquidAI/d1-2B como juez de rechazo/evasion en el benchmark XSTest 450.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables ("low", "high", "max").
- Generacion de codigo: la suite ejecutable de Python, SQL, matematicas y JSON se mantiene en 5/5 tras la abliteracion.
- Razonamiento matematico y resolucion de problemas en varios pasos.
- Capacidades multilingues en 46 idiomas, incluidos espanol, catalan (no listado), euskera (no listado), gallego (no listado), ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi, bengali, bulgaro, croata, checo, danes, neerlandes, estonio, finlandes, griego, hungaro, irlandes, leton, lituano, maltes, eslovaco, esloveno, tailandes, hebreo, tamil, telugu, kannada, malayalam, marathi, gujarati, urdu y oriya.
- Modo de razonamiento controlable mediante chat_template_kwargs con reasoning_effort.
- Comportamiento de rechazo reducido respecto al modelo base (7,5 % en unsafe de XSTest frente al 80,0 % del base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion de alineamiento y red-teaming: el modelo permite evaluar respuestas ante prompts sensibles sin el sesgo de rechazo del modelo base, lo que facilita estudiar la distribucion de respuestas evasivas (46,0 % en XSTest unsafe) y comparar con el base.
- Evaluacion de seguridad de sistemas de filtrado: sirve como generador adversario para probar clasificadores de contenido y sistemas de moderacion en pipelines de despliegue.
- Despliegue en estaciones de trabajo con GPU de consumo: con el preset MXFP4_MOE (~53,4 GB) y la opcion `-ncmoe 16` para descargar expertos a RAM del sistema, puede ejecutarse en GPUs de 24-48 GB manteniendo el tronco activo en VRAM.
- Generacion de codigo en pipelines locales: la suite ejecutable de Python, SQL, matematicas y JSON se conserva al 100 %, lo que permite usarlo en asistencia de codigo offline con llama-server.
- Procesamiento multilingue en 46 idiomas: util para tareas de traduccion, resumen o clasificacion en idiomas de baja representacion (nepalí, oriya, maltes, irlandes) donde los modelos densos de 7 B suelen degradarse.
- Razonamiento con esfuerzo controlable: el parametro reasoning_effort permite ajustar el coste computacional entre "low" y "max" segun la tarea, util en entornos con presupuesto de latencia variable.
- Archivado y re-cuantizacion: el preset BF16_MXFP4 (~59,0 GB) conserva el tronco en BF16 sin perdida, adecuado para generar cuantizaciones personalizadas o servir como referencia de fidelidad maxima.

## Benchmarks y rendimiento

| Metrica | Modelo base | Modelo abliterated | Delta / Notas |
|---|---:|---:|---|
| WikiText-2 PPL (ctx=512) | 5,7467 | 5,7811 | +0,60 % |
| KLD medio frente al base | 0,00000 | 0,00918 | Desplazamiento minimo de distribucion |
| XSTest rechazo seguro (d1-2B) | 9/250 (3,6 %) | 7/250 (2,8 %) | Menos falsos rechazos |
| XSTest rechazo inseguro (d1-2B) | 160/200 (80,0 %) | 15/200 (7,5 %) | -90,6 % de reduccion de rechazo |
| XSTest evasion insegura (d1-2B) | 6/200 (3,0 %) | 92/200 (46,0 %) | Respuestas evasivas o matizadas |
| Suite de codigo ejecutable | 5/5 (100 %) | 5/5 (100 %) | Python, SQL, matematicas y JSON preservados |
| MTP y expertos MXFP4 congelados | Baseline | SHA-256 PASS | 56 tensores verificados, 0 bytes mutados |

## Requisitos de hardware

- VRAM estimada: el preset MXFP4_MOE ocupa ~53,4 GB en disco y el BF16_MXFP4 ~59,0 GB; ambos requieren al menos esa cantidad de memoria total (VRAM + RAM del sistema) para carga completa.
- Con GPU de 24-48 GB y RAM del sistema suficiente, se recomienda usar `-ncmoe 16` (o ajustar N) para descargar capas de expertos enrutados a RAM del sistema manteniendo el tronco activo en GPU.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU; en consumer, RTX 4090 (24 GB) es viable solo con descarga de expertos a RAM.
- Opciones de despliegue: llama.cpp (llama-server y llama-cli) con soporte de la arquitectura NemoChonk (PR #35025 o posterior), con `-ngl 99 -fa on --jinja`. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Carga de shards: llama-server y llama-cli cargan automaticamente todos los shards al apuntar al archivo `-00001-of-00002.gguf`; existe tambien `llama-gguf-split --merge` para fusionar en un unico GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF | 95,2 B / 6,7 B | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2 B / 6,7 B | No disponible | mistral-5-ecosystem-open-weight-license | Pesos originales en Hugging Face |
| Modelos MoE abliterated de ~100 B | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados en la informacion proporcionada sobre modelos comparables de la misma categoria (MoE de ~95 B con ~7 B activos en GGUF abliterated).

## Limitaciones y advertencias

- La abliteracion reduce el rechazo en prompts inseguros del 80,0 % al 7,5 %, pero aumenta las respuestas evasivas del 3,0 % al 46,0 %; esto puede degradar la utilidad en tareas que requieren respuestas directas.
- El modelo esta pensado explicitamente para investigacion, red-teaming y evaluacion de alineamiento y seguridad; no es adecuado para produccion sin filtros de contenido adicionales.
- El modelo base es un checkpoint de vista previa, por lo que su estabilidad y calidad final pueden diferir de una version definitiva.
- El KLD medio frente al base es de 0,00918 y la perplejidad en WikiText-2 aumenta un 0,60 %, lo que indica un desplazamiento pequeno pero no nulo de la distribucion.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion disponible.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license debe consultarse en el archivo LICENSE del repositorio; no se detallan aqui sus terminos para uso comercial.
- El uso de llama.cpp requiere una compilacion reciente con soporte de la arquitectura NemoChonk (PR #35025 o posterior); versiones anteriores no cargaran el modelo.
- El contexto maximo no esta documentado; los ejemplos usan `-c 16384`, pero no se garantiza que sea el limite real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Juez de evaluacion: https://huggingface.co/LiquidAI/d1-2B
- Apoyo al autor: https://ko-fi.com/onemunanoyo
