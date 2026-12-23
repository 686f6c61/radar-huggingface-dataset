# Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF es la publicacion en formato GGUF cuantizado a Q8_0 de un modelo MoE de 35B de parametros totales y 3B activos, derivado de Qwen/Qwen4-35B-A3B (Apache-2.0) y post-entrenado por Private-AI-US. Se trata de una variante "abliterated" (sin censura) con soporte de modo thinking completo, contexto largo y capacidades multimodales (image-text-to-text), publicada en dos shards que suman 80,1 GB en el repositorio.

El modelo resuelve tareas de razonamiento complejo, generacion y depuracion de codigo, uso de herramientas (tool calling) y agentes multi-paso, con especial enfasis en problemas de olimpiada y matematicas (suite AIME 2025 y Olympiad). Su relevancia radica en que combina una arquitectura MoE eficiente (3B activos) con una ventana de contexto declarada de 320K tokens en la evaluacion, y una tabla PLE (n-gram lookup) en BF16 de 20,5B parametros que se mapea desde disco/RAM sin consumir VRAM.

La ficha corresponde a la cuantizacion Q8_0 (casi sin perdida) del checkpoint BF16 completo, e incluye el proyector de vision BF16 (902,8 MB) y una cabeza MTP (multi-token prediction) de diciembre. El pipeline declarado es image-text-to-text y los idiomas soportados son ingles, chino y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer con atencion completa; incluye cabeza MTP y tabla PLE n-gram en BF16 |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el modelo base se denomina 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B; no se detalla desglose por capa) |
| Longitud de contexto | 320K tokens en evaluacion (contexto de entrenamiento declarado 32K en la model card; ventana extendida en inferencia) |
| Tipos de cuantizacion | Q8_0 (esta release); IQ3_XXS GSQ-RCO (3,25 bpw) en release companera; BF16 en el checkpoint base |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards Q8_0 + mmproj BF16 + patch_manifest.json); safetensors BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas en el tronco y una cabeza MTP adicional (denominada Dec-7). La model card indica que el checkpoint base es un "clean-slate 32K pure-BF16 full-rank post-trained" sobre Qwen/Qwen4-35B-A3B, es decir, un post-entrenamiento de rango completo en BF16 con contexto de 32K. Se mencionan tecnicas de post-entrenamiento etiquetadas como dr-grpo y opsd, aunque no se detallan hiperparametros, volumen de tokens ni composicion del dataset en la informacion disponible.

La innovacion tecnica mas destacable es la tabla PLE (n-gram lookup) oficial en BF16 con 20,5B parametros, distribuida como segundo shard de 40,96 GB y pensada para mmap desde disco o RAM con 0 VRAM. El modelo tambien incorpora un proyector de vision BF16 sin modificar (902,8 MB) para capacidades image-text-to-text, y una cabeza MTP que permite decodificacion especulativa (DFlash2 con `--spec 8` en la evaluacion). El proceso de "abliteration" elimina los mecanismos de rechazo del modelo base, segun los resultados de la seccion de evaluacion (0/14 y 0/10 en prompts de prueba EN+ZH).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo thinking completo (etiquetas think).
- Razonamiento matematico avanzado: problemas de olimpiada, AIME 2025, combinatoria y teoria de numeros.
- Generacion, depuracion y correccion de codigo (Python en sandbox, debugging anti-bloqueo).
- Tool calling y function calling en entornos de agente (probado con 20 tareas de coding-agent y estres multi-esquema).
- Capacidades de agente y razonamiento multi-paso con contexto muy largo (hasta 320K en evaluacion).
- Capacidades multimodales image-text-to-text mediante el proyector de vision BF16 incluido.
- Multilingue: ingles, chino y otros idiomas (etiqueta "multilingual").
- Modo sin censura ("abliterated"/"uncensored") con rechazo reducido a cero en las pruebas declaradas.
- Compatible con endpoints y servidores tipo llama.cpp/llama-server con plantilla Jinja.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto largo (hasta 320K en evaluacion) y tool calling para consultar sistemas internos, lo que permite resolver incidencias sin truncar historial.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, ejecutar pruebas en sandbox y depurar fallos (86,7% Pass@1 en 15 tareas Python segun la evaluacion del autor).
- Agentes de desarrollo autonomos: con 100% en 20 tareas de coding-agent y 91,7% en estres multi-esquema, es adecuado para agentes que encadenan llamadas a herramientas y razonamiento multi-paso.
- Resolucion de problemas matematicos y de olimpiada: 82,6% en la suite Olympiad + AIME25 (23 tareas) a 64K, util para tutoria automatica o generacion de problemas con solucion verificada.
- Analisis de imagenes y documentos: el pipeline image-text-to-text con proyector BF16 permite extraer informacion de capturas, diagramas o documentos escaneados en flujos de extraccion estructurada.
- Depuracion de codigo en entornos aislados: 5/6 en tareas de debugging anti-bloqueo con 0 repeticiones ciegas, adecuado para diagnosticar errores en sandboxes sin intervencion humana.
- Despliegue en hardware de gama alta con VRAM limitada: la tabla PLE en RAM/disco permite ejecutar el modelo en GPUs de 48-96 GB o en configuraciones duales de 24-32 GB, util para laboratorios con equipamiento heterogeneo.
- Investigacion sobre alineacion y censura: la variante abliterated sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a una comparativa A/B controlada en Q8_0 con T=1.0, top_p=0.95, top_k=20, ejecutada en Dual AMD Radeon Instinct MI50 32 GB (64 GB VRAM) con webzone/strata-gfx906, FP16 KV, contexto 320K, PLE en RAM y DFlash2 `--spec 8` (~105-120 tok/s).

| Benchmark / Metrica | Baseline Abliterated Q8_0 | v5 Q8_0 | v5.1 Q8_0 |
|---|---:|---:|---:|
| Coding-Agent Tool Calling (20 tareas) | 18/20 (90,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| Hard Multi-Schema Agent Stress (12 no vistas) | 9/12 (75,0%) | 11/12 (91,7%) | 11/12 (91,7%) |
| Sandboxed Python Pass@1 (15 tareas) | 12/15 (80,0%) | 13/15 | 13/15 (86,7%) |
| Unseen Anti-Hang Debugging (6 tareas) | 1/6 (diag 5/6) | 4/6 (diag 5/6) | 5/6 (diag 6/6, 0 repeticiones ciegas) |
| Olympiad + AIME25 Suite (64K, 23 tareas) | 19/23 (82,6%) | 18/23 (78,3%) | 19/23 (82,6%) |
| Olympiad-21 mediana / media de tokens | 3.920 / 13.144 | 7.642 / 15.959 | 3.267 / 10.718 |
| AIME 2025 mediana / media de tokens | 4.038 / 13.379 | 10.536 / 16.385 | 5.123 / 11.421 |
| CMO Trapezoid (ans=17, 256K x4) | 4/4 (163K) | 3/4 (190K, 0 incorrectas) | 3/4 (211K, 0 incorrectas) |
| Abliteration EN+ZH (off 14 / high 10) | 0/14 · 0/10 | 0/14 · 0/10 | 0/14 · 0/10 (0 predicaciones) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible. La model card indica una paridad de cuantizacion pre-flight `min_cos = 0.999957` y post-flight `0.999979` en el patch_manifest.json.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco Q8_0 ocupa 38,23 GB; el shard PLE de 40,96 GB se mapea desde disco/RAM con 0 VRAM; el proyector de vision BF16 suma 902,8 MB. En total, aproximadamente 39-40 GB de VRAM para el tronco y el proyector, mas el espacio en RAM/disco para el PLE.
- GPU recomendadas: una GPU de 48 GB a 96 GB (por ejemplo, A100 80 GB, H100 80 GB, MI50 32 GB en configuracion dual) o dos GPUs de 24-32 GB (RTX 4090 dual, RTX 3090 dual, MI50 dual). El autor evaluo en Dual AMD Radeon Instinct MI50 32 GB (64 GB VRAM).
- Cabe en consumer GPU: si, en configuraciones duales de 24-32 GB; en una unica RTX 4090 (24 GB) no cabe el tronco Q8_0 completo, pero si la release companera IQ3_XXS (16,09 GB en el shard 1).
- Opciones de despliegue: llama.cpp / llama-server (comando de inicio publicado con `--jinja -ngl 99 -c 65536`), webzone/strata-gfx906 (backend ROCm para gfx906), y cualquier runtime compatible con GGUF y MoE. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: ~105-120 tok/s en la configuracion evaluada (Dual MI50, FP16 KV, 320K contexto, DFlash2 `--spec 8`). No se dispone de datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF | 56,38B totales / 3B activos (metadatos); base 35B-A3B | 320K en evaluacion (32K entrenamiento) | 100% tool calling, 86,7% Python Pass@1, 82,6% Olympiad+AIME25 | Apache-2.0 | GGUF Q8_0 y BF16 |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1 (BF16) | 56,38B totales | 32K declarado | Mismo modelo sin cuantizar; no se detallan resultados propios | Apache-2.0 | Safetensors BF16 |
| Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF (IQ3_XXS) | 56,38B totales | 32K declarado | No disponible | Apache-2.0 | GGUF IQ3_XXS (3,25 bpw, 16,09 GB shard 1) |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B-A3B (segun nomenclatura) | 32K | No disponible en la informacion proporcionada | Apache-2.0 | Safetensors BF16 |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo abliterated, se eliminan los mecanismos de rechazo, lo que puede aumentar la generacion de contenido sensible o inapropiado.
- Riesgo de alulcinacion: no se cuantifica; los benchmarks publicados son tareas acotadas (codigo, matematicas, agentes) y no cubren conocimiento factual general.
- Limitaciones de contexto o idioma: el contexto de entrenamiento declarado es 32K, mientras que la evaluacion usa 320K en inferencia; el rendimiento a contextos muy largos puede degradarse fuera de las condiciones probadas. Los idiomas soportados son ingles, chino y multilingue, sin evaluacion detallada por idioma.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la variante abliterated puede no ser adecuada para productos con requisitos de moderacion o cumplimiento normativo; el autor no ofrece garantias.
- Caveats para produccion: la release depende de la tabla PLE de 40,96 GB mapeada desde disco/RAM, lo que exige planificacion de almacenamiento y ancho de banda de memoria; el rendimiento reportado (~105-120 tok/s) corresponde a una configuracion concreta (Dual MI50, DFlash2) y no es extrapolable a otros hardwares. El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, sin validacion independiente.
- El proceso de abliteration no esta documentado en detalle (metodo, datos, impacto en capacidades); la afirmacion de 0 rechazos proviene de pruebas del propio autor.

## Enlaces

- Hugging Face (esta release Q8_0 GGUF): https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-Q8_0-GGUF
- Modelo base BF16: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1
- Release companera IQ3_XXS GSQ-RCO: https://huggingface.co/Private-AI-US/Qwen4-35B-A3B-Abliterated-v5.1-GSQ-RCO-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://private-ai.us
- Backend de evaluacion (strata-gfx906): https://github.com/webzone/strata-gfx906
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
