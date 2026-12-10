# zephel01/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen4-35B-A3B-ja-clean, un ajuste fino orientado a la limpieza linguistica del japones desarrollado por Skillbridge Inc. (satost112). El modelo base original es Qwen4-35B-A3B, de Alibaba Cloud / Qwen Team, una arquitectura Mixture of Experts (MoE) con 35 mil millones de parametros totales y 3 mil millones activos por token. La variante ja-clean corrige un problema concreto: las respuestas en japones del modelo original mezclaban caracteres chinos simplificados, hangul coreano y fragmentos de palabras en ingles.

Este repositorio, publicado por zephel01, ofrece siete cuantizaciones de baja precision (desde UD-IQ1_M hasta UD-IQ4_XS) pensadas para equipos con memoria limitada, como Macs con 16 o 24 GB de RAM unificada o GPUs de consumo. La construccion se realiza mediante la herramienta Abyss: se parte de las cuantizaciones de unsloth y se sobrescriben 17 tensores especificos (capa de salida, atencion de las capas 35 y 39, y las proyecciones z y de salida de las capas delta-net 34, 36, 37 y 38) con pesos Q8_0 reentrenados por ja-clean. El resto de tensores, incluidos los expertos, se mantienen byte a byte identicos a los de unsloth.

El modelo es relevante para desarrolladores que necesitan inferencia local de un MoE de 35B en japones con contexto de 16K tokens y sin contaminacion de caracteres de otros idiomas, en hardware de gama alta de consumo. La licencia Apache 2.0 permite uso comercial. Requiere una version reciente de llama.cpp con soporte para `qwen4exp` y `--ple`, y un fichero engram externo de 11,52 GB que no se incluye en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas delta-net (hibrida) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 16384 tokens (valor de ejemplo en la documentacion de llama.cpp; el maximo nativo no se especifica) |
| Tipos de cuantizacion | UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS (mas engram IQ4_NL externo) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos ficheros por cuantizacion |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros totales y 3B activos, e incorpora capas delta-net, un mecanismo de atencion lineal o estado recurrente que aparece en las capas 34, 36, 37 y 38 segun los tensores sobrescritos en este repositorio. La variante ja-clean de satost112 reentrena 17 tensores especificos sobre el modelo original para reducir la mezcla de caracteres no japoneses en las respuestas, manteniendo intactos los pesos de los expertos y del resto de la red. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica principal de esta distribucion es el metodo de cuantizacion por superposicion: se toman las cuantizaciones ya existentes de unsloth y se sustituyen selectivamente los tensores reentrenados por ja-clean en precision Q8_0, evitando recuantizar el modelo completo. Ademas, el modelo requiere un fichero engram externo (tabla n-gram de 11,52 GB en formato IQ4_NL) que actua como memoria de recuperacion y debe cargarse por separado mediante el flag `--ple`. El autor indica que el modelo usa etiquetas think para el modo de razonamiento, desactivable mediante `chat_template_kwargs` con `enable_thinking: false`.

## Capacidades

- Generacion de texto en japones e ingles con reduccion drastica de caracteres chinos simplificados, hangul y fragmentos de ingles incrustados (segun la evaluacion del autor, del 35,0% al 0,3-1,7% de contaminacion en la metrica de caracteres chinos).
- Razonamiento con modo de pensamiento activable o desactivable mediante etiquetas think.
- Capacidad de responder en idiomas distintos del japones cuando se solicita explicitamente (27 de 27 casos en la evaluacion del autor con la mayoria de cuantizaciones).
- Arquitectura MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Soporte de contexto de hasta 16384 tokens en la configuracion de ejemplo de llama.cpp.
- Compatibilidad con llama.cpp mediante `llama-server`, con soporte de plantilla Jinja (`--jinja`).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso en la informacion proporcionada.

## Casos de uso

- Generacion de contenido en japones para publicacion: el ajuste ja-clean elimina practicamente la aparicion de caracteres chinos simplificados y hangul, lo que lo hace adecuado para articulos, documentacion y material de marketing en japones que no puede permitirse errores tipograficos entre idiomas.
- Asistencia conversacional local en japones: con cuantizaciones IQ2_XXS o IQ2_M (12-15 GB) se puede desplegar en una GPU de 16 GB o un Mac de 24 GB, gestionando conversaciones multi-turno con contexto de 16K tokens.
- Traduccion y localizacion japones-ingles: el modelo mantiene capacidad de responder en ingles cuando se le solicita, util para pipelines de traduccion con control de idioma de salida.
- Procesamiento de documentos largos en japones: los 16384 tokens de contexto permiten resumir o extraer informacion de contratos, informes o articulos tecnicos sin truncar.
- Despliegue en hardware de consumo para prototipado: las cuantizaciones IQ1_M (11,17 GB) e IQ2_XXS (12,14 GB) permiten ejecutar un MoE de 35B en Macs de 16 GB de RAM unificada, aunque IQ1_M degrada notablemente la calidad.
- Generacion de codigo y texto tecnico bilingue: el modelo base Qwen4 tiene capacidades de codigo; la variante ja-clean las conserva en los tensores no sobrescritos, util para documentacion tecnica bilingue japones-ingles.
- Investigacion sobre cuantizacion selectiva: el repositorio sirve como referencia reproducible del metodo de superposicion de tensores con Abyss (`tools/q4_overlay.py`), util para estudiar el impacto de cuantizar solo capas especificas.

## Benchmarks y rendimiento

El autor publica una evaluacion propia centrada en la contaminacion de caracteres, no en calidad general. Se ejecuto en llama.cpp (commit `0bc838c`, 2026-12-10) sobre una RTX 5090, con modo sin pensamiento y muestreo temperature 0.7, top_p 0.8, top_k 20, presence penalty 1.5. El conjunto son 300 preguntas en japones y 27 preguntas que solicitan respuesta en idioma extranjero, puntuadas con el script de Skillbridge.

| Modelo / cuantizacion | Caracteres chinos simplificados | Hangul | Fragmentos de ingles | Respuesta en idioma extranjero (27) |
|---|---|---|---|---|
| Qwen4-35B-A3B original (unsloth UD-IQ2_XXS) | 105 / 300 (35,0%) | 7 (2,3%) | 51 (17,0%) | 27 / 27 |
| ja-clean UD-IQ1_M | 2 (0,7%) | 0 | 5 (1,7%) | 26 / 27 |
| ja-clean UD-IQ2_XXS | 1 (0,3%) | 1 (0,3%) | 9 (3,0%) | 27 / 27 |
| ja-clean UD-IQ2_M | 2 (0,7%) | 1 (0,3%) | 6 (2,0%) | 26 / 27 |
| ja-clean UD-Q2_K_XL | 5 (1,7%) | 1 (0,3%) | 6 (2,0%) | 27 / 27 |
| ja-clean UD-IQ3_XXS | 3 (1,0%) | 1 (0,3%) | 7 (2,3%) | 27 / 27 |
| ja-clean UD-Q3_K_XL | 1 (0,3%) | 0 | 9 (3,0%) | 27 / 27 |
| ja-clean UD-IQ4_XS | 2 (0,7%) | 0 | 9 (3,0%) | 26 / 27 |

Notas del autor: las diferencias entre cuantizaciones (1-5 preguntas) tienen intervalos de confianza del 95% solapados, por lo que no son significativas. El unico fallo en las 26/27 corresponde a peticiones de chino en caracteres simplificados respondidas con caracteres tradicionales o japoneses (por ejemplo, "塞翁失馬", "没関係"), atribuible a que ja-clean empuja hacia evitar caracteres chinos. La evaluacion mide solo mezcla de caracteres, no calidad del texto. Rendimiento: aproximadamente 90 tok/s con IQ2_XXS en RTX 5090 con una peticion corta en japones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: IQ1_M 11,17 GB (16 GB Mac, calidad muy degradada), IQ2_XXS 12,14 GB (16 GB GPU o Mac), IQ2_M 15,34 GB (16 GB GPU al limite, 24 GB Mac), Q2_K_XL 16,32 GB (24 GB GPU o Mac), IQ3_XXS 17,36 GB (24 GB GPU o Mac), Q3_K_XL 19,48 GB (24 GB GPU, 32 GB Mac), IQ4_XS 20,68 GB (24-32 GB GPU, 32 GB Mac).
- Requisito adicional: el fichero engram externo de 11,52 GB (IQ4_NL) debe sumarse a los requisitos anteriores; en Windows/Linux se coloca en RAM (se recomiendan unos 16 GB libres) y en Mac se carga con `-ot per_layer_token_embd=CPU` fuera del limite de GPU pero dentro de la RAM total.
- GPU recomendadas: RTX 5090 (verificado por el autor, ~90 tok/s con IQ2_XXS), GPUs de 24 GB como RTX 4090 o RTX 3090 para cuantizaciones IQ3/IQ4; GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) para IQ2_XXS.
- Cabe en GPU de consumo: si, en RTX 4090/5090 y en GPUs de 16 GB con cuantizaciones bajas. En Mac con memoria unificada de 16, 24 o 32 GB segun cuantizacion.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de `qwen4exp` y `--ple`, y la herramienta Abyss (`--model qwen4-35b-ja`). No se documenta soporte en vLLM, TGI ni Ollama.
- En Mac, el limite por defecto de memoria de GPU es aproximadamente 2/3 de la RAM; se puede ampliar con `sudo sysctl iogpu.wired_limit_mb=13000` (ejemplo para 16 GB con IQ2_XXS, se revierte al reiniciar).
- Latencia y throughput: ~90 tok/s en RTX 5090 con IQ2_XXS, una peticion, texto corto en japones. El rendimiento en Mac no ha sido verificado por el autor. Si el engram no cabe en RAM, se lee desde disco y la inferencia se ralentiza considerablemente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-ja-clean-GGUF (este) | 35B MoE / 3B activos | 16K (config. de ejemplo) | ja, en | Apache 2.0 | GGUF (7 cuantizaciones) | Ajuste anti-mezcla de caracteres, requiere engram externo |
| Qwen4-35B-A3B (original, Alibaba) | 35B MoE / 3B activos | no disponible | multilingue | Apache 2.0 | safetensors, GGUF (via unsloth) | Base sin ajuste; 35,0% de contaminacion en japones segun el autor |
| Qwen4-35B-A3B-ja-clean (satost112) | 35B MoE / 3B activos | no disponible | ja, en | Apache 2.0 | safetensors | Version completa sin cuantizar del ajuste; requiere mas memoria |
| unsloth/Qwen4-35B-A3B-GGUF | 35B MoE / 3B activos | no disponible | multilingue | Apache 2.0 | GGUF | Cuantizaciones de referencia; fuente de los tensores no sobrescritos y del engram |

No se dispone de datos de benchmarks estandar para comparar rendimiento de calidad entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada mide unicamente la mezcla de caracteres, no la calidad, coherencia ni correccion factual del texto generado.
- La cuantizacion IQ1_M degrada notablemente la calidad segun el propio autor; solo debe usarse cuando ninguna otra cuantizacion quepa en memoria.
- El ajuste ja-clean empuja al modelo a evitar caracteres chinos, lo que provoca errores cuando se solicita explicitamente chino simplificado (responde con caracteres tradicionales o japoneses en 1 de 27 casos).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El modelo esta orientado a japones e ingles; el rendimiento en otros idiomas no esta evaluado y puede degradarse.
- Requiere una version reciente de llama.cpp con soporte de `qwen4exp` y `--ple`; versiones antiguas no funcionaran.
- El fichero engram de 11,52 GB no se incluye en el repositorio y debe descargarse por separado desde unsloth; sin el, el modelo no funciona correctamente.
- El rendimiento en Mac no ha sido verificado por el autor; solo hay datos de RTX 5090.
- La ventana de contexto de 16384 tokens es el valor de ejemplo en la documentacion; el maximo nativo del modelo base no se especifica y ampliarlo puede aumentar el consumo de memoria.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los ficheros LICENSE y NOTICE y respetarse las atribuciones a Qwen Team, Skillbridge Inc. y unsloth.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base (ajuste ja-clean): https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Cuantizaciones de referencia (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Herramienta Abyss: https://github.com/zephel01/Abyss
- Issues de Abyss (reporte de fallos): https://github.com/zephel01/Abyss/issues
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card)
