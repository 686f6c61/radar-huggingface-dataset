# zcomputerwiz/dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned

## Resumen

DFlash2 Draft (v2) es un modelo borrador (*draft model*) disenado para decodificacion especulativa sobre el modelo objetivo Muse Glimmer 1.5 30B, en su variante cuantizada GSQ-RCO IQ3_XXS. Lo publica el usuario zcomputerwiz en Hugging Face como un fichero GGUF de 3,2 GB y se entrena especificamente para generar propuestas de tokens rapidas que el modelo objetivo verifica despues. Su proposito no es producir respuestas finales, sino acelerar la inferencia del modelo grande reduciendo el coste por token generado.

La relevancia practica del artefacto esta en su estrategia de cuantizacion mixta y en el ajuste fino directo en 2 bits: las matrices feed-forward se cuantizan con GPTQ a Q2_K y se afinan en ese mismo formato (sin redondeo posterior), mientras que atencion y proyeccion de entrada se mantienen en Q4_K y la convolucion local en Q8_0. La cabeza de salida se recorta a 81.920 de los 202.048 tokens del vocabulario objetivo, lo que reduce el coste de la propuesta a cambio de limitar el vocabulario que el borrador puede sugerir.

El modelo se entrena en una AMD RX 6800 sobre 609.000 tokens generados por el modelo objetivo (transcripciones de agentes tipo Claude Code, SWE-agent y mini-SWE-agent, mas chat general en ingles), con 3 pasadas. El autor reporta unos 8 ms por borrador frente a 11,5 ms de una variante Q4_K y mejoras de aceptacion de entre +0,6 % y +3,6 % frente a la version v1 en textos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador para decodificacion especulativa (draft-dflash2) sobre transformer; matriz feed-forward Q2_K, atencion y proyeccion de entrada Q4_K, convolucion local Q8_0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (limitada por el modelo objetivo y por el prompt de verificacion) |
| Tipos de cuantizacion | Mixta: Q2_K (feed-forward, GPTQ + fine-tuning en 2 bits), Q4_K (atencion y proyeccion de entrada), Q8_0 (convolucion local, desde BF16) |
| Idiomas soportados | Ingles principalmente; el vocabulario recortado cubre el 99,9 % de texto de agentes y codigo y el 99,6 % de ingles general; otros idiomas ven borradores mas cortos |
| Licencia | no disponible |
| Formato de pesos | GGUF (fichero `dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned2.gguf`), tamano del repo 3,2 GB |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que se ejecuta en paralelo al modelo objetivo Muse Glimmer 1.5 30B. Las matrices feed-forward se cuantizaron con GPTQ sobre transcripciones de agentes en ingles y texto general, y despues se ajustaron directamente en formato de 2 bits, sin redondeo posterior; el autor indica que solo el 2,9 % de los niveles de 2 bits resultaron desplazados. La atencion y la proyeccion de entrada se mantienen en Q4_K por su mayor sensibilidad, y la convolucion local se cuantiza a Q8_0 desde BF16 sin perdida medible. La cabeza de salida se recorta a 81.920 de los 202.048 tokens del vocabulario objetivo, copiando la tabla `d2t` del fichero del modelo objetivo.

El entrenamiento consistio en 3 pasadas sobre 609.000 tokens generados por el modelo objetivo, compuestos por transcripciones de agentes en ingles (estilo Claude Code, SWE-agent y mini-SWE-agent) y chats generales en ingles. Se realizo en una AMD RX 6800 el 25 de diciembre de 2026. El objetivo declarado es maximizar la velocidad de borrador (unos 8 ms por borrador frente a 11,5 ms en Q4_K) con una perdida minima de aceptacion. No se menciona el uso de RLHF ni DPO en el proceso.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa: el modelo no responde al usuario final, sino que sugiere tokens que el modelo objetivo verifica.
- Soporte de flujos de agentes: el entrenamiento se centro en transcripciones de agentes (Claude Code, SWE-agent, mini-SWE-agent), por lo que su aceptacion es mayor en ese dominio.
- Chat general en ingles: el vocabulario recortado cubre el 99,6 % del texto general en ingles.
- Generacion de codigo: el vocabulario cubre el 99,9 % del texto de codigo y de agentes.
- Integracion con llama.cpp: requiere la rama `vulkan-muse-dflash2` (commit `77e3c8727` o posterior) y la opcion `--spec-type draft-dflash2`.
- Compatibilidad con la API de endpoints (`endpoints_compatible`), segun los tags del repositorio.
- No dispone de capacidades multimodales, tool calling ni modo de razonamiento propio: esas funciones residen en el modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en servidor con llama.cpp: usar el borrador con el modelo objetivo Muse Glimmer 1.5 30B (IQ3_XXS) para pasar de unos 172 t/s en prompts de agente a traves de la verificacion especulativa en una RX 6800, segun el autor.
- Despliegue en GPU de consumo con Vulkan: la rama Vulkan de llama.cpp y el peso de 3,2 GB permiten montar un servidor local de agentes sobre una AMD RX 6800 u otra GPU de gama media con soporte Vulkan.
- Flujos de programacion agente (Claude Code, SWE-agent, mini-SWE-agent): el entrenamiento esta ajustado a esos patrones, de modo que la aceptacion y la velocidad son mayores en prompts de edicion de repositorios reales.
- Generacion de chat general en ingles: el borrador mantiene una aceptacion equivalente a la v1 en texto general (variacion de -0,4 % a +0,3 %), por lo que sirve para asistentes conversacionales en ingles sin penalizacion apreciable.
- Evaluacion y experimentacion con decodificacion especulativa: los scripts incluidos (`dfs.cpp`, `score.sh`, `pa.py`, `pb.py`, `sweep.py`) permiten reproducir barridos de parametros de borrador y medir aceptacion.
- Investigacion en cuantizacion de 2 bits con fine-tuning directo: la receta GPTQ + ajuste en Q2_K sin redondeo posterior es un caso practico para estudiar cuantizacion extrema en modelos de borrador.
- Procesado de prompts largos en agentes: con prompts de 9.000 tokens el autor reporta unos 88 t/s en servidor, lo que resulta util en tareas de edicion de repositorios con contexto extenso.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Velocidad de borrador (Q2_K-tuned v2) | ~8 ms por borrador (frente a ~11,5 ms en Q4_K) |
| Throughput en servidor (RX 6800), prompts de agente | ~172 t/s (con `p-long 0.5`) |
| Throughput en servidor (RX 6800), prompts generales | ~78 t/s |
| Throughput tras prompt de 9.000 tokens | ~88 t/s |
| Aceptacion frente a v1 en repos reales (4 programas de agente) | +3,6 % (+/- 1,0 %) de velocidad esperada; +0,6 % para Q4_K |
| Aceptacion frente a v1 en configuracion de agente no vista | +0,6 % a +0,8 % (+/- 0,2 %) |
| Aceptacion frente a v1 en textos generales en ingles | -0,4 % a +0,3 % |

El autor advierte que las ganancias en textos reservados (+2,3 % a +3,5 % en textos de agente) estan sesgadas hacia patrones de Claude Code, SWE-agent y mini-SWE-agent por compartir frases comunes con el conjunto de entrenamiento. No se han publicado resultados de benchmarks en la informacion disponible para tareas de calidad como MMLU, HumanEval o GSM8K, porque el borrador no produce respuestas finales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,2 GB; la VRAM efectiva depende de la cuantizacion de las capas (Q2_K, Q4_K y Q8_0) y de la caché KV, que no se detalla. No se dispone de una cifra oficial de VRAM.
- GPU utilizadas en el desarrollo: AMD RX 6800 (16 GB de VRAM), con backend Vulkan.
- GPU recomendadas: cualquier GPU con soporte Vulkan y al menos ~4-6 GB de VRAM libre para el borrador, sumados a la VRAM que requiera el modelo objetivo de 30B en IQ3_XXS (no disponible).
- Cabe en GPU de consumo: si, la RX 6800 es una GPU de consumo y el autor reporta las cifras de throughput sobre ella.
- Opciones de despliegue: llama.cpp en la rama `vulkan-muse-dflash2` (commit `77e3c8727` o posterior), con las opciones `--spec-type draft-dflash2`, `--spec-draft-sampling probabilistic`, `--spec-draft-p-min 0`, `--spec-draft-n-max 15`, `--spec-draft-n-verify 7`, `--spec-draft-p-reach 0.05` y `--spec-draft-p-long 0.45`. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: ~8 ms por borrador y ~172 t/s en prompts de agente, ~78 t/s en prompts generales y ~88 t/s tras un prompt de 9.000 tokens, todo medido en una RX 6800.
- Parametros de muestreo recomendados: `temperature 1.0`, `top-p 0.95`, `top-k 20`, `min-p 0`.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash2 Draft v2 (este modelo) | Borrador especulativo para Muse Glimmer 1.5 30B | Q2_K / Q4_K / Q8_0 mixta | no disponible | ~8 ms/borrador; +3,6 % vs v1 en repos de agente | no disponible | GGUF en Hugging Face, 3,2 GB |
| DFlash2 Q2_K-tuned v1 | Borrador especulativo para el mismo objetivo | Q2_K | no disponible | Referencia base; el v2 mejora +0,6 % a +3,6 % | no disponible | GGUF (citado por el autor) |
| DFlash2 Q4_K | Borrador especulativo para el mismo objetivo | Q4_K | no disponible | ~11,5 ms/borrador; +0,6 % vs v1 en repos de agente | no disponible | GGUF (citado por el autor) |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de vocabulario: el borrador solo puede proponer su subconjunto de 81.920 tokens (99,9 % del texto de agentes y codigo, 99,6 % del ingles general). En otros idiomas los borradores seran mas cortos y la velocidad menor; la precision final no se ve afectada porque el modelo objetivo verifica cada token.
- Sesgo de dominio: las ganancias de velocidad frente al Q2_K original se limitan a flujos de agentes parecidos al conjunto de entrenamiento; en texto general las diferencias caen dentro del ruido de medida (~3 %).
- Dependencia de una rama especifica de llama.cpp (`vulkan-muse-dflash2`, commit `77e3c8727` o posterior): no funciona con versiones principales sin ese soporte.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; hay que consultar al autor antes de desplegarlo en produccion.
- Datos de entrenamiento borrados: los scripts de entrenamiento v2 se incluyen en `scripts/train/`, pero los datos registrados se eliminaron, lo que limita la reproducibilidad.
- Los scripts incluidos requieren editar las rutas antes de ejecutarse.
- Riesgo de alucinacion: el borrador no produce salida final, pero una aceptacion baja en dominios no vistos reduce la velocidad y puede degradar la latencia del servicio.
- El modelo no es un modelo de chat autonomo: no tiene tool calling, modo de razonamiento ni capacidades multimodales propias.
- Tamano de parametros sin verificar: la informacion del repositorio advierte que el recuento de parametros no esta verificado y no debe inferirse de el la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/zcomputerwiz/dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned
- Fichero GGUF citado: `dflash-Muse-Glimmer-1.5-30B-Q2_K-tuned2.gguf` (en el repositorio anterior)
- Rama de llama.cpp: `vulkan-muse-dflash2`, commit `77e3c8727` (no se proporciona URL en la informacion disponible)
- Scripts incluidos en el repositorio: `scripts/` (`gptq.py`, `mix.py`, `sweep.py`, `head.py`, `vcov.py`, `vsel.py`, `vnet*.py`, `ord-3.npy`, `pol4.py`, `dfs.cpp`, `score.sh`, `pa.py`, `pb.py`) y `scripts/train/`
