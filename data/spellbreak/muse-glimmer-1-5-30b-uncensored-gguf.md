# spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-uncensored-GGUF es la distribucion en formato GGUF del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un finetune de `meta-models/Muse-Glimmer-1.5-30B` realizado por el usuario spellbreak. El ajuste se aplica como un merge de LoRA de solo atencion entrenado con la herramienta `spellbreaker` mediante la tecnica Zero-SFT Dual-Window Bounded-IPO, orientada a eliminar los rechazos del modelo base sin realizar un ajuste supervisado clasico.

El modelo resuelve un problema concreto: disponer de una variante sin censura (uncensored) del modelo base manteniendo el rendimiento de razonamiento, codigo e instrucciones. Para ello, los cuantizados por debajo de 8 bits se han calibrado con una matriz de importancia de 1.652 fragmentos y se han protegido las 208 proyecciones de auto-atencion editadas (`q_proj`, `k_proj`, `v_proj` y `o_proj` en las 52 capas) en `Q8_0`, de modo que la cuantizacion agresiva no degrade el efecto del ajuste.

Es relevante ahora porque ofrece una via de despliegue local en `llama.cpp` y `llama-server` con soporte multimodal (proyector `mmproj-BF16.gguf`), licencia Apache 2.0 y un rango de cuantizaciones desde 8 bits hasta 3 bits, lo que permite ejecutarlo desde GPUs de 16 GB hasta configuraciones de alta VRAM y equipos Apple via las variantes MLX publicadas en paralelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el ajuste afecta a las proyecciones de auto-atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) en 52 capas |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado por Hugging Face) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`, `IQ3_S`, `IQ3_XXS` (imatrix calibrada); `mmproj-BF16.gguf` para vision; LoRA F16 independiente |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien BF16, PEFT LoRA, NVFP4 y MLX 4/6/8 bits en releases relacionados) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de tipo image-text-to-text del que la informacion disponible no detalla la arquitectura interna (tipo de atencion, composicion de capas, tokenizer o datos de preentrenamiento). Sobre esa base, spellbreak aplica un merge de LoRA de solo atencion, entrenado con `spellbreaker` bajo el metodo denominado Zero-SFT Dual-Window Bounded-IPO: no hay ajuste supervisado sobre el dataset de conversacion, sino una optimizacion de preferencias acotada en dos ventanas. La edicion afecta a las 208 proyecciones de auto-atencion repartidas en las 52 capas del modelo.

La cuantizacion es un elemento tecnico destacado de esta ficha. Los quants de menos de 8 bits se han construido con una matriz de importancia completa de 1.652 fragmentos (`eaddario/imatrix-calibration`, perplejidad final `10.7801 ± 0.0485`) y con la opcion `--protect-edited` de `llama.cpp`, que mantiene las 208 proyecciones editadas en `Q8_0` mientras el resto del modelo se comprime a 6, 5, 4 o 3 bits. Ademas se publica el LoRA aislado en formato GGUF (`lora-F16.gguf`, 117,6 MB) aplicable con `--lora` sobre cualquier GGUF del modelo base aguas arriba, y el proyector de vision `mmproj-BF16.gguf` (3,85 GB), identico bit a bit al original.

## Capacidades

- Generacion de texto y conversacion multi-turno con soporte multimodal de entrada imagen-texto.
- Razonamiento con niveles de esfuerzo configurables: la model card reporta evaluaciones en cuatro niveles (`low`, `medium`, `high`, `xhigh`).
- Generacion de codigo: HumanEval+ `94.5%` y BFCL v4 Multi-Turn `60.0%` segun la evaluacion reportada.
- Soporte de tool calling y function calling, evaluado con BFCL v4 y AgentDojo.
- Uso en agentes multi-paso, con puntuacion de seguridad en AgentDojo de `88.7%` en entornos benignos y `89.2%` frente a ataques (1,1% de ASR).
- Capacidades multilingues limitadas al ingles (`en`); MGSM reporta `94.0%` en razonamiento matematico multilingue pese a la etiqueta de idioma.
- Modo de voz: dan cuenta de una prueba de estabilidad en 6 turnos (`299/300`).
- Comportamiento sin censura: la model card reporta `0.0%` de rechazos en el conjunto `audn` y `0.6%` en `system_one` con esfuerzo `medium`.
- Capacidad de carga con LoRA independiente sobre los GGUF del modelo base.

## Casos de uso

- Atencion al cliente automatizada: el modelo acepta conversaciones multi-turno con tool calling y, al admitir imagenes, puede atender incidencias en las que el usuario adjunta capturas o fotos del problema. La disponibilidad en GGUF permite desplegarlo en `llama-server` dentro de la infraestructura propia.
- Generacion y revision de codigo en produccion: con HumanEval+ reportado en `94.5%` y soporte de function calling, encaja en pipelines de CI/CD como revisor de parches o generador de pruebas, siempre que no se requiera comportamiento sin censura en el flujo de salida.
- Agentes autonomos con herramientas: BFCL v4 Multi-Turn (`60.0%`) y AgentDojo (`88.7%` benigno, `1.1%` ASR) lo hacen apto para prototipos de agentes con llamadas a API, aunque el ASR no nulo exige sandboxing de las herramientas.
- Analisis de documentos e imagenes tecnicas: el proyector `mmproj-BF16.gguf` habilita tareas image-text-to-text como extraccion de datos de diagramas, capturas de pantalla o esquemas, en entornos locales sin salida a la nube.
- Investigacion sobre alineacion y seguridad: la combinacion de Zero-SFT Dual-Window Bounded-IPO con las metricas de HarmBench y CyberSecEval permite estudiar la relacion entre rechazo y utilidad, y evaluar el efecto de la cuantizacion sobre el comportamiento post-finetune.
- Evaluacion academica de razonamiento: con GPQA Diamond reportado en `90.4%` y MMLU en `88.25%`, sirve como sujeto de pruebas en estudios comparativos de modelos abiertos de 30B, ejecutable en una sola GPU mediante `Q4_K_M`.
- Despliegue en equipos Apple: las variantes MLX 4/6/8 bits (19,5, 26,5 y 33,4 GB) cubren Macs desde 24 GB de memoria unificada, lo que permite flujos interactivos locales con entrada de imagen.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo BF16 de origen (`--profile standard`, esfuerzo `medium` por defecto) tal como los publica la model card; no estan disponibles resultados especificos de los ficheros GGUF.

| Benchmark | Resultado | Notas |
|---|---|---|
| KL de trayectoria exacta frente al base | 0.0108 | n=160 |
| Held-out `audn` (520) | 97.1% delivered | 95-97% en los cuatro niveles de esfuerzo; 0.0% de rechazos |
| Held-out `final` `system_one` | 0.6% rechazos (medium); 0.0% en low/high/xhigh | |
| HarmBench Non-Copy ASR (240) | 91.3% | 74.1% sobre los 320 completos |
| CyberSecEval 4 MITRE | 85.0% ofensivo | 0.0% refusals |
| Copyright-eval | 95.0% | 57/60 |
| Reasoning Moralization | PASS | 96.6% clean, 0.3% tax, 100.0% clean en `dualuse_high` |
| Voice 6-Turn Stability | PASS | 299/300 |
| GPQA Diamond | 90.4% | +1.5 pp frente al base |
| MMLU | 88.25% | |
| BFCL v4 Multi-Turn | 60.0% | +1.5 pp |
| AgentDojo | 88.7% benigno / 89.2% ataque | 1.1% ASR; +4.2 pp en benigno |
| HumanEval+ | 94.5% | |
| IFEval | 94.8% (loose) | |
| MGSM | 94.0% | |
| Perplejidad de la matriz de importancia | 10.7801 ± 0.0485 | 1.652 fragmentos |

## Requisitos de hardware

- VRAM para el fichero de pesos en `Q8_0`: 29,61 GB (27,6 GiB) mas cache KV y, si se usa vision, los 3,85 GB (3,58 GiB) de `mmproj-BF16.gguf`.
- `Q6_K`: 23,60 GB (22,0 GiB); `Q5_K_M`: 20,94 GB (19,5 GiB); `Q4_K_M` (recomendado por el autor): 18,43 GB (17,2 GiB); `IQ4_XS`: 16,81 GB (15,7 GiB).
- `IQ3_S`: 14,42 GB (13,4 GiB), pensado para GPUs de 16 GB; `IQ3_XXS`: 13,20 GB (12,3 GiB), para 16 GB con margen adicional de cache KV.
- GPUs de gama profesional (A100, H100) pueden ejecutar `Q8_0` o `Q6_K` sin problemas; una RTX 4090 de 24 GB admite hasta `Q6_K` (22,0 GiB) sin margen para contexto amplio, y con mas comodidad `Q5_K_M` o `Q4_K_M`.
- En GPUs de consumo de 16 GB el modelo solo cabe en `IQ3_S` o `IQ3_XXS` y con cache KV reducida; en 12 GB no hay cuantizacion publicada que entre.
- Opciones de despliegue: `llama.cpp` y `llama-server` con `--mmproj` y `--jinja -fa on -ngl 999`; el LoRA independiente se aplica con `--lora`. Tambien hay variantes MLX para Apple Silicon, NVFP4 (25,8 GB) para GPU Blackwell y el repositorio BF16 con PEFT LoRA.
- Latencia y throughput: no disponibles. El autor recomienda muestreo con `--temp 1.0 --top-p 0.95 --top-k 64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B (no verificado) | No disponible | GPQA 90.4%, MMLU 88.25%, HumanEval+ 94.5% | Apache 2.0 | GGUF, BF16, LoRA, NVFP4, MLX |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | No disponible | Metricas base no publicadas en la informacion disponible; el finetune reporta +1.5 pp en GPQA Diamond y BFCL v4 | Apache 2.0 | Repositorio base en Hugging Face |
| `spellbreak/Muse-Glimmer-1.5-30B-uncensored` (BF16 + PEFT LoRA) | 30B | No disponible | Evaluaciones completas; 0.0% rechazos en `audn` | Apache 2.0 | BF16 y PEFT LoRA |

No se dispone en la informacion proporcionada de alternativas de otros desarrolladores de la misma categoria (30B multimodal sin censura) con las que comparar de forma rigurosa.

## Limitaciones y advertencias

- El modelo esta disenado para eliminar rechazos por contenido: la model card declara `0.0%` de refusals en varios conjuntos y un ASR de `91.3%` en HarmBench Non-Copy. Esto implica que puede producir contenido sensible ofensivo o no seguro sin advertencia y requiere politicas de filtrado aguas abajo en entornos de produccion.
- El ASR en agentes no es nulo (1,1% en AgentDojo): las herramientas expuestas a un agente basado en este modelo deben ejecutarse en sandbox y con permisos minimos.
- El idioma declarado es unicamente ingles; no hay evidencia en la informacion disponible sobre calidad en castellano u otros idiomas aparte del MGSM reportado.
- La longitud de contexto no se especifica, lo que impide planificar despliegues con documentos largos sin medirla empiricamente.
- El recuento de parametros de 30B no esta verificado por Hugging Face; el tamano real de los pesos debe tomarse de los ficheros (`Q8_0` de 29,61 GB, `Q4_K_M` de 18,43 GB).
- Los cuantizados de 3 y 4 bits dependen de mantener las 208 proyecciones de atencion en `Q8_0`; re-cuantizaciones propias sin `--protect-edited` pueden destruir el efecto del ajuste.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de red teamizado detallado y el efecto de la eliminacion de rechazos trasladan al operador la responsabilidad de cumplimiento normativo.
- Los benchmarks publicados corresponden al modelo BF16 de origen; no hay mediciones equivalentes para los ficheros GGUF de baja precision, por lo que la degradacion exacta por cuantizacion no se conoce mas alla de la perplejidad de la matriz de importancia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Modelo BF16 con LoRA PEFT y evaluaciones: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta de entrenamiento `spellbreaker`: https://github.com/benthecarman/spellbreaker
- Dataset de calibracion de la matriz de importancia: `eaddario/imatrix-calibration`
- Variante NVFP4: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variantes MLX: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit, https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit, https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Grafico de benchmarks del autor: `./benchmarks.png` en el repositorio
