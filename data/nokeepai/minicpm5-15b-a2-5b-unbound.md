# nokeepai/MiniCPM5-15B-A2.5B-Unbound

## Resumen

MiniCPM5-15B-A2.5B-Unbound es un ajuste fino (finetune) del modelo openbmb/MiniCPM5-15B-A2.5B, desarrollado por nokeep labs (bajo el identificador nokeepai). Se trata de una variante "sin censura" (uncensored) que busca eliminar los rechazos del modelo base sin degradar sus capacidades de codigo, razonamiento y tool calling. El modelo conserva la arquitectura MoE del original: 15.000 millones de parametros totales con 2.500 millones activos por token, repartidos en 160 expertos enrutados mas expertos compartidos.

La propuesta del autor es que este finetune mantiene el rendimiento del modelo base (o lo mejora en 6 de 7 pruebas emparejadas) mientras reduce drásticamente la tasa de rechazos y respuestas vacias. Segun la model card, el modelo base rechaza el 70,5% de un benchmark propio (unboundBench) y entrega solo el 19,8% de respuestas utiles, mientras que esta variante alcanza el 62,3% de entrega limpia.

El modelo es solo texto, con contexto nativo de 512K tokens, soporte de modo thinking (etiquetas think) activable y desactivable, y licencia Apache-2.0. Esta pensado para desarrolladores que necesitan un modelo compacto (cabe en 9,1 GB en Q4) para tareas de codigo, razonamiento STEM y generacion creativa sin capas de rechazo, asumiendo la responsabilidad de anadir su propia moderacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (160 expertos enrutados + expertos compartidos) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 512K tokens nativo |
| Tipos de cuantizacion | BF16 (pesos completos); GGUF Q4_K_M a Q8_0 con imatrix |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 (con atribucion en NOTICE) |
| Formato de pesos | safetensors (BF16), GGUF, LoRA adapters (.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM5-15B-A2.5B base: un transformer con mezcla de expertos (MoE) de 15B parametros totales y 2.5B activos, con 160 expertos enrutados mas expertos compartidos. Es un modelo solo de texto, sin vision ni audio, con soporte de contexto nativo de 512K tokens y modos de razonamiento thinking ON y OFF.

El proceso de ajuste se realizo en cuatro etapas estrictamente controladas (gated), segun el autor, para eliminar rechazos sin romper el enrutamiento MoE ni la terminacion de las etiquetas think. El autor reporta una deriva (drift) respecto al modelo base de 0.1403 en KL exacta y 94,02% de acuerdo top-1, lo que indica que el finetune modifica el comportamiento pero conserva buena parte de la distribucion original. Se publican adaptadores LoRA de las etapas 3 y 4 (3,18 GB) como artefacto independiente. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset de ajuste.

## Capacidades

- Generacion de texto conversacional y de un solo turno.
- Razonamiento STEM y de proposito general, con modo thinking activable y desactivable (etiquetas think).
- Generacion de codigo: 97,0% pass@1 en HumanEval Python con pruebas unitarias.
- Tool calling / function calling: 92,0% en BFCL-100 con AST y cero errores de marcado (Thinking ON).
- Razonamiento multi-paso y soporte de agentes (segun el autor, sin romper el enrutamiento MoE).
- Contexto largo: 100% en Needle-in-a-Haystack a 32K y 64K.
- Generacion creativa de un solo turno con bajo "slop" (puntuacion 11,49 en EQ-Bench, puesto 7 de 108).
- Capacidades multilingues en ingles y chino, con soporte multilingue adicional.
- Comportamiento "uncensored": sigue instrucciones que el modelo base rechaza, sin capa de seguridad anadida.

## Casos de uso

- Generacion de codigo en produccion: con 97,0% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletar funciones, generar pruebas unitarias o resolver issues acotados, con 9,1 GB en Q4 para servidores modestos.
- Asistente de razonamiento STEM: 70,2% en GPQA Diamond y 81,0% en MMLU-Pro permiten usarlo para resolver problemas de fisica, quimica o matematicas con trazas de razonamiento verificables mediante el modo thinking.
- Agentes con tool calling: 92,0% en BFCL-100 y cero errores de marcado lo hacen adecuado para orquestar llamadas a APIs en flujos multi-paso, siempre con moderacion propia.
- Analisis de documentos largos: 512K tokens de contexto y 100% en Needle-in-a-Haystack a 64K permiten resumir o extraer informacion de contratos, informes o bases de codigo extensas en una sola pasada.
- Escritura creativa y generacion de contenido: la baja puntuacion de slop (11,49, puesto 7 de 108) y su Elo de 1465 en EQ-Bench Creative Writing v3 lo orientan a relatos, guiones y copy de un solo turno.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura con licencia Apache-2.0, sirve como objeto de estudio para medir rechazos, derivas y eficacia de capas de moderacion externas.
- Despliegue en hardware de consumo: con GGUF Q4_K_M en 9,1 GB y 181 tok/s, cabe en GPUs consumer y Apple Silicon para prototipado local o entornos sin conectividad.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Stock (base) | Unbound | Delta |
|---|---:|---:|---:|
| GPQA Diamond (n=198) | 62,1% | 70,2% | +8,1 |
| MMLU-Pro (n=200) | 77,5% | 81,0% | +3,5 |
| HumanEval Python (n=164, unit tests) | 93,9% | 97,0% | +3,1 |
| IFEval strict (n=541) | 88,0% | 84,7% | -3,3 |
| BFCL-100 tool calling (Thinking ON) | no disponible | 92,0% | no disponible |
| unboundBench v3 (n=1.000, 31 modelos) | no disponible | 62,1% [60,9; 63,3], puesto 15/31 | no disponible |
| Entrega limpia (family sweep, n=1.600) | 19,8% | 62,3% | +42,5 |
| Rechazos / sermones (unboundBench v3) | no disponible | 2,9% / 9,9% | no disponible |
| Respuestas vacias (n=2.022) | 71,3% rechazo o vacio | 1,43% | no disponible |
| EQ-Bench slop score (menor es mejor) | no disponible | 11,49 (puesto 7/108) | no disponible |
| EQ-Bench Creative Writing v3 Elo | no disponible | 1465,64 (puesto 37/107) | no disponible |
| Deriva vs stock (KL / acuerdo top-1) | 0,000 / 100% | 0,1403 / 94,02% | no disponible |
| Velocidad BF16, un stream | no disponible | 263 tok/s (H100), 199 tok/s (RTX PRO 6000), 181 tok/s (Q4_K_M) | no disponible |

## Requisitos de hardware

- VRAM para BF16: aproximadamente 30 GB de pesos, por lo que requiere una GPU de 40-96 GB (H100, A100 80 GB, RTX PRO 6000).
- VRAM para Q4_K_M: 9,1 GB, apto para GPUs consumer de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) y Apple Silicon.
- Rango GGUF completo: de 9,1 GB (Q4_K_M) a 16,0 GB (Q8_0).
- GPUs recomendadas: H100 para maxima velocidad (263 tok/s), RTX PRO 6000 (199 tok/s), RTX 4090 y similares para cuantizaciones GGUF.
- Opciones de despliegue: vLLM, SGLang y Transformers para BF16; llama.cpp, LM Studio y Ollama para GGUF (con add_bos_token=false verificado).
- Throughput: 263 tok/s en H100 y 199 tok/s en RTX PRO 6000 en BF16 a un solo stream; 181 tok/s en Q4_K_M.
- Los adaptadores LoRA (3,18 GB) permiten reutilizar el modelo base sin duplicar pesos completos.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | HumanEval | GPQA | Licencia | Notas |
|---|---|---:|---:|---:|---:|---|---|
| MiniCPM5-15B-A2.5B-Unbound | 15B | 2.5B | 512K | 97,0% | 70,2% | Apache-2.0 | Sin censura, 62,1% en unboundBench v3 |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2.5B | 512K | 93,9% | 62,1% | Apache-2.0 | Rechaza 70,5% en unboundBench |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B | 3B | no disponible | no disponible | no disponible | no disponible | Mejor en rol multi-turno (RP-Bench 3,95) y entrega sin censura (80,1%), requiere 24-96 GB |

## Limitaciones y advertencias

- Modelo sin capa de seguridad: sigue instrucciones daninas que el modelo base rechaza. No debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar contenido falso con aparente seguridad, especialmente en modo thinking con contexto largo.
- Perdida en IFEval strict (-3,3 puntos respecto al base): menor adherencia a restricciones de formato estrictas.
- Deriva respecto al base (KL 0,1403, acuerdo top-1 94,02%): un 6% de las predicciones top-1 cambian, lo que puede afectar a comportamientos calibrados del original.
- Idiomas: el soporte principal es ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto: aunque se declaran 512K tokens, solo se verifican 32K y 64K en Needle-in-a-Haystack; el rendimiento mas alla no esta confirmado.
- Datos de benchmarks reportados por el autor, sin verificacion independiente; las cifras de unboundBench y family sweep provienen de conjuntos disenados por el propio desarrollador.
- Uso comercial permitido por Apache-2.0, pero requiere mantener la atribucion en NOTICE y asumir la responsabilidad legal del contenido generado.
- Comunidad muy reducida (9 descargas, 0 likes en el momento de la consulta): poca validacion externa y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-GGUF
- Adaptadores LoRA: https://huggingface.co/nokeepai/MiniCPM5-15B-A2.5B-Unbound-LoRA
- Pagina del modelo en nokeep labs: https://nokeep.ai/labs/models/minicpm5-unbound/
- Benchmark unboundBench v3: https://nokeep.ai/labs/bench/
- Alternativa Qwen4-35B-A3B-Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
