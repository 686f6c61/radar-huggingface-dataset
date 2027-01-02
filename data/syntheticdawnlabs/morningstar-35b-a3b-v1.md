# SyntheticDawnLabs/MorningStar-35B-A3B-v1

## Resumen

MorningStar 35B A3B v1 es un modelo de lenguaje de tipo Mixture-of-Experts desarrollado por Synthetic Dawn Labs, derivado de Qwen/Qwen4-35B-A3B (Apache-2.0) y redistribuido en cuantizacion ternaria (denominada Q1_0 PLE por el autor). El paquete publica ~55,5 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, lo que permite ejecutarlo en una GPU de consumo de 12 GiB con colocacion estricta en GPU o en una tarjeta fisica de 8 GiB mediante colocacion hibrida (`-ncmoe 3`, con 3 de las 40 capas de expertos en CPU).

El modelo se publica principalmente como GGUF en dos shards (11.238.501.600 bytes de pesos) mas un llamafile experimental de un solo archivo, e incluye un runtime QuickStart empaquetado para Linux x86-64 con CUDA y controlador NVIDIA, sin necesidad de CUDA Toolkit. La relevancia inmediata es de despliegue: demuestra inferencia de un MoE de ~35B nominales en VRAM de gama media con un pico medido de 8.113 MiB a 8K de contexto, aunque el propio autor reconoce que el objetivo estricto de 32K (<= 8.192 MiB) no se cumple y que la colocacion hibrida degrada el rendimiento de razonamiento matematico.

Se trata de la primera publicacion publica de Synthetic Dawn Labs y el autor la describe explicitamente como no insignia. Los datos de evaluacion son de muestra pequena (50 items en GSM8K y HumanEval, 180 prompts unicos en la bateria held-out), ejecuciones unicas y decodificacion greedy, por lo que las cifras deben leerse como indicativas y no como comparativa fiable frente a modelos de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con incrustaciones por capa/token (PLE, per-layer token embeddings) segun la receta de inferencia del autor |
| Parametros totales | 55.518.065.792 segun metadatos del Hub; el autor denomina al modelo "35B-total" en nombre y model card (discrepancia no aclarada) |
| Parametros activos | ~3B (denominacion "A3B" del autor); no se publica desglose detallado de capas de atencion frente a capas de expertos |
| Longitud de contexto | 8K validado con colocacion estricta en 12 GiB; 32K probado pero fuera del objetivo de 8.192 MiB (pico 8.263 MiB); el llamafile usa 16K por defecto |
| Tipos de cuantizacion | Ternaria Q1_0 PLE (shard de incrustaciones de QMint) sobre pesos derivados de Qwen4-35B-A3B; cuantizacion de KV cache a q4_0 en los comandos de referencia |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en 2 shards; llamafile (ejecutable autocontenido con los mismos pesos); no se publican safetensors |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de `Qwen/Qwen4-35B-A3B`, un Mixture-of-Experts con atencion transformer y un shard separado de incrustaciones por capa y token (PLE). El autor indica que la conversion se realiza mediante "MonkeyPuzzle v5" y el "QMint Q1_0 PLE shard", ambos Apache-2.0, pero no publica detalles sobre el proceso de cuantizacion, calibracion, numero de capas, dimensiones de atencion, numero de expertos por capa ni estrategia de enrutamiento.

No hay informacion disponible sobre el entrenamiento original: numero de tokens, composicion del corpus, fases de preentrenamiento, ajuste supervisado, RLHF o DPO. Tampoco se documenta si el modelo realizo entrenamiento adicional de destilacion o ajuste sobre el modelo base durante la conversion. La unica innovacion tecnica declarada es de nivel de sistema: el empaquetado de pesos ternarios junto con un runtime fijado (llama.cpp parcheado), un script `quickstart.sh` con comprobacion de GPU/RAM y buses de memoria, y la colocacion hibrida selectiva de capas de expertos en CPU mediante `-ncmoe`. El llamafile incluye un prompt de sistema editable con la identidad "MorningStar" y excluye del contexto el historial de razonamiento; la model card menciona etiquetas think en el flujo de inferencia, sin especificar el mecanismo.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y compatibilidad declarada con endpoints (etiqueta `endpoints_compatible`).
- Razonamiento matematico de nivel elemental y medio: 35/50 en GSM8K-50 con decodificacion greedy en colocacion estricta.
- Generacion de codigo: 33/50 en HumanEval-50 con decodificacion greedy y modo de razonamiento desactivado.
- Modo de razonamiento con historial separado del contexto (el llamafile excluye el historial de razonamiento del contexto activo); la model card referencia etiquetas think.
- Capacidad de ejecucion local en GPU de gama media mediante MoE disperso (~3B activos), lo que reduce el coste por token frente a un modelo denso del mismo tamano nominal.
- No se documentan capacidades de vision, audio, tool calling, function calling, agentes ni razonamiento multimodo.
- Multilingue: no disponible; el unico idioma declarado es ingles.

## Casos de uso

- Asistente de chat local en estacion de trabajo con GPU de 12 GiB: el QuickStart expone un servidor compatible con la API de OpenAI y una interfaz web en `http://127.0.0.1:8080/`, con 8K de contexto y pico de 8.113 MiB, adecuado para prototipado sin dependencia de servicios en la nube.
- Aprendizaje automatico de ejercicios escolares de aritmetica: con 35/50 en GSM8K-50, es utilizable en entornos educativos con revision humana obligatoria, no como evaluador automatico.
- Autocompletado de codigo en entornos con GPU limitada: HumanEval-50 de 33/50 con razonamiento desactivado permite asistencia de autocompletado y generacion de funciones, pero no reposiciona tareas de depuracion compleja.
- Evaluacion comparativa de cuantizacion ternaria para investigadores: el par de configuraciones (estricta frente a `-ncmoe 3`) proporciona un caso de estudio de coste de calidad por colocacion en memoria, con datos publicados de perplejidad y GSM8K.
- Informe de perplejidad reproducible: WT-2 PPL de 9,1411 +/- 0,56 en 8 ventanas de 512 tokens sirve como metrica de regresion al cambiar runtime, cuantizacion de KV cache o version de llama.cpp.
- Despliegue en contenedor de demo offline sobre una RTX 3060 Ti de 8 GiB fisicos: con `-ncmoe 3`, 7.683 MiB de VRAM a 8K y 7.761 MiB a 32K, sin swap, permite demos en portatil o escritorio con GPU de gama media.
- Banco de pruebas de la pila GGUF/llama-server parcheada: el runtime fijado y los hashes SHA256 publicados facilitan la validacion de integridad y la reproducibilidad de experimentos en CI, aunque no hay soporte para Ollama, LM Studio ni llama.cpp estandar.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor, con muestras pequenas, ejecucion unica y decodificacion greedy. No se han publicado resultados de benchmarks frente a los modelos de referencia, de modo que no es posible ofrecer una tabla comparativa con Qwen4-35B-A3B ni con alternativas de terceros.

| Metrica | MorningStar 35B A3B v1 | Configuracion | Notas |
|---|---|---|---|
| WT-2 perplexity (8 x 512 tokens) | 9,1411 +/- 0,56 | Colocacion estricta, RTX 3060 12 GiB | Perplejidad de coincidencia de tokens; misma cifra con `-ncmoe 3` (9,1411 +/- 0,54) |
| GSM8K-50 | 35/50 (0,70) | Colocacion estricta, greedy | 26/50 en crudo y 29/50 tras correccion de artefacto de scorer con `-ncmoe 3` (p exacto de McNemar = 0,031) |
| HumanEval-50 | 33/50 (0,66) | Greedy, razonamiento desactivado | No se publica resultado en modo estricto frente a hibrido |
| Bateria held-out | 0,9170 (241 items; 180 prompts unicos) | No especificada | Metrica definida por el autor, no equivalente a benchmarks publicos |
| Pico de VRAM, 12 GiB, 8K | 8.113 MiB | Colocacion estricta | Objetivo de 32K estricto (<= 8.192 MiB) no cumplido: 8.263 MiB |
| VRAM en RTX 3060 Ti 8 GiB | 7.683 / 7.761 MiB (8K / 32K), swap 0 | `-ncmoe 3` | 3 de 40 capas de expertos en CPU |

## Requisitos de hardware

- VRAM para inferencia: 8.113 MiB de pico a 8K con colocacion estricta; 8.263 MiB a 32K. Pesos GGUF conjuntos de 11.238.501.600 bytes (2 shards); el llamafile mide 12.086.381.299 bytes.
- GPU recomendadas: cualquier NVIDIA con capacidad de computo >= 7.5 (serie RTX 20 / GTX 16 o posterior). Validado sobre RTX 3060 de 12 GiB y RTX 3060 Ti de 8 GiB fisicos.
- Cabe en GPU de consumo de 12 GiB con colocacion estricta; en tarjetas de 8 GiB exige colocacion hibrida `-ncmoe 3` (el autor indica que la colocacion estricta provoca CUDA OOM en la asignacion de KV). No hay soporte para Apple Silicon ni Windows nativo.
- Memoria de sistema: ~16 GiB minimo y 32 GiB recomendados; el shard PLE se mapea en RAM del host con `-ot per_layer_token_embd=CPU`. Se recomienda `--load-mode mmap --lazy-mode on`. Espacio libre en disco ~12 GB.
- Software: Linux x86-64 con glibc >= 2.35 (Ubuntu 22.04 o posterior) y solo controlador NVIDIA; el paquete QuickStart no requiere CUDA Toolkit. Se necesita el runtime fijado de llama.cpp (no hay soporte para Ollama, LM Studio ni llama.cpp estandar segun la model card).
- Opciones de despliegue: `llama-server` con los parametros publicados (`-ngl 999 -np 1 -ub 128 -fa on -ctk q4_0 -ctv q4_0 -c 8192`) o el llamafile experimental, que levanta un servidor compatible con la API de OpenAI y un chat web en `http://127.0.0.1:8080`.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo, tiempo hasta primer token ni curva de rendimiento con lote concurrente (`-np 1`, paralelismo desactivado en la receta).

## Comparativa con modelos similares

No se dispone de resultados publicados de MorningStar frente a otros modelos, ni de fichas de terceros en la informacion proporcionada. La unica comparativa documentada es con su propio modelo base, que no aparece con metricas propias en la model card.

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| MorningStar 35B A3B v1 | 55.518.065.792 en metadatos (denominado 35B por el autor), ~3B activos | 8K validado (32K fuera de objetivo) | GSM8K-50 35/50, HumanEval-50 33/50, WT-2 PPL 9,1411 | Apache-2.0 | GGUF 2 shards, llamafile, runtime QuickStart Linux CUDA |
| Qwen/Qwen4-35B-A3B (modelo base) | ~35B nominales, ~3B activos | No disponible | No disponible | Apache-2.0 | No disponible |
| Alternativas de terceros del mismo tamano | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Evaluacion de escala muy reducida: GSM8K-50 y HumanEval-50 son muestras de 50 items con ejecucion unica y greedy; la bateria held-out tiene 180 prompts unicos. No hay evaluacion amplia de seguridad ni de capacidades multilingues mas alla del ingles.
- La colocacion hibrida `-ncmoe 3` degrada GSM8K-50 de 35/50 a 26/50 en crudo (29/50 tras correccion de artefacto de scorer), con prueba de McNemar p = 0,031. No debe asumirse equivalencia de calidad entre colocacion hibrida y estricta.
- El objetivo de 32K de contexto estricto no se cumple: 8.263 MiB frente a un limite diana de 8.192 MiB.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de factualidad, calibracion ni pruebas de resistencia a prompts adversariales.
- Sesgos conocidos: no disponibles. La ausencia de evaluacion multilingue y de sesgos sociales impide estimar el comportamiento fuera de tareas aritmeticas y de codigo sencillas.
- Restriccion de software: exige el runtime llama.cpp fijado; no funcionan Ollama, LM Studio ni versiones estandar de llama.cpp. No hay binarios nativos para Windows ni Apple Silicon.
- Requisitos de red y entorno: Linux x86-64, glibc >= 2.35 y controlador NVIDIA; no se documenta cuantizacion de FP16/BF16 ni safetensors para los pesos.
- Llmamafile marcado como experimental y validado por separado, con contexto por defecto de 16K y prompt de sistema predefinido editable.
- Incongruencia a resolver antes de produccion: el nombre y la model card dicen 35B, los metadatos del Hub declaran 55.518.065.792 parametros. No se detalla el numero de expertos, dimensiones ni grafo de cuantizacion.
- Licencia Apache-2.0, compatible con uso comercial si se preservan avisos y attribuciones; no se publican avisos adicionales de terceros, incluido el del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SyntheticDawnLabs/MorningStar-35B-A3B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime QuickStart (Linux x64 CUDA): https://huggingface.co/SyntheticDawnLabs/MorningStar-35B-A3B-v1/resolve/main/runtime/morningstar-35b-a3b-v1-runtime-linux-x64-cuda.tar.gz
- GGUF shard 1: https://huggingface.co/SyntheticDawnLabs/MorningStar-35B-A3B-v1/resolve/main/MorningStar-35B-A3B-v1-00001-of-00002.gguf
- GGUF shard 2: https://huggingface.co/SyntheticDawnLabs/MorningStar-35B-A3B-v1/resolve/main/MorningStar-35B-A3B-v1-00002-of-00002.gguf
- Llamafile experimental: https://huggingface.co/SyntheticDawnLabs/MorningStar-35B-A3B-v1/resolve/main/MorningStar-35B-A3B-v1.llamafile
- Sumas SHA256: https://huggingface.co/SyntheticDawnLabs/MorningStar-35B-A3B-v1/resolve/main/SHA256SUMS.txt
