# precisionailabs/Qwen4-35B-A3B-CyberFrost-DWM-Q5

## Resumen

Qwen4-35B-A3B-CyberFrost-DWM-Q5 es una cuantizacion GGUF modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por precisionailabs. Se trata de un derivado con la direccion de rechazo (refusal direction) eliminada mediante la tecnica Domain Weight Modification (DWM) de Blackfrost AI, aplicada directamente sobre el dominio cuantizado del GGUF UD-Q5_K_XL de Unsloth. El resultado pretende ser un reemplazo directo del cuantizador original: mismo formato, mismo tamano (44,5 GB en dos shards) y mismo comando de servicio en llama.cpp, Ollama o LM Studio.

El modelo base es un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token, con capacidad multimodal image-text-to-text (incluye proyector mmproj BF16 para vision). Esta pensado para ejecutarse en hardware Apple Silicon de 48 GB de memoria unificada, y el autor reporta 42,7 tok/s de decodificacion en un M4 Mac mini con contexto completo de 24K y `--parallel 2`.

La relevancia de esta publicacion es doble: por un lado demuestra una tecnica de edicion de pesos que opera directamente sobre tensores cuantizados (descuantizar, ortogonalizar rango-1 y recodificar en el mismo tipo de cuantizacion, preservando la longitud en bytes de cada tensor); por otro, incluye un drafter de decodificacion especulativa (DFlash2) convertido a GGUF Q8_0 que aporta un +36% de velocidad de decodificacion sin alterar la distribucion de salida. Es un artefacto de investigacion y evaluacion, no un producto listo para produccion con garantias de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion hibrida y proyector multimodal |
| Parametros totales | 35B (aproximadamente; el campo safetensors del repo indica 395.158.784, dato inconsistente con el nombre y el tamano del repo) |
| Parametros activos | Aproximadamente 3B (segun nomenclatura A3B) |
| Longitud de contexto | 32.768 tokens en el comando de ejemplo del autor (24K en la lane de produccion reportada) |
| Tipos de cuantizacion | UD-Q5_K_XL (Q5_K con capas Q8_0 y superficies Q6_K en expertos enrutados); drafter en Q8_0; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards de 44,5 GB en total, mas mmproj y drafter) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 35B parametros totales y unos 3B activos por token, lo que permite throughput de decodificacion propio de un modelo mucho mas pequeno. La model card menciona superficies `ssm_out` y `attn_output` como writers residuales, lo que sugiere componentes de estado espacial (SSM) o atencion hibrida junto con atencion clasica. El modelo es multimodal image-text-to-text, con un proyector mmproj BF16 que se sirve junto a los shards principales.

El proceso de edicion de esta publicacion no es un fine-tuning: se parte del GGUF UD-Q5_K_XL de Unsloth, se descuantizan las regiones objetivo, se aplica una modificacion de pesos de rango 1 (ortogonalizacion contra una direccion de rechazo) y se recodifica en el mismo tipo de cuantizacion, de modo que cada tensor conserva su longitud en bytes. Se modifican las capas L8 a L39 y los 96 writers residuales (`attn_output`/`ssm_out`, `ffn_down_shexp`, `ffn_down_exps`), con alpha 1.0 y restauracion de norma de Frobenius por matriz y por experto, usando el banco de direcciones S2 publicado por Blackfrost AI. Todo lo que queda fuera de esas 96 regiones es byte-identico al GGUF original fijado. La verificacion estructural reporta retencion media de direccion de 0,052 (peor caso 0,115). Las superficies Q8_0 hacen round-trip byte-exacto; las Q6_K de expertos enrutados arrastran el error inherente de recuantizacion del formato (aproximadamente 0,02 rel_l2, 2-3%).

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 32.768 tokens.
- Razonamiento y matemáticas: la model card reporta GSM8K 0,900 y BBH-chat 0,938 en perfil rapido.
- Codigo e instrucciones: IFEval 0,550 y MMLU-Pro 0,929 en muestras pequenas (14-20 items).
- Vision image-text-to-text mediante el proyector mmproj BF16, funcional tambien bajo decodificacion especulativa.
- Tool calling / function calling: BFCL-v4 reportado en 0,833 con caseLimit 12 x 3.
- Decodificacion especulativa con drafter DFlash2 (Q8_0, 431 MB), con paridad de salida verificada en 24/24 prompts a n-max 5 y 7, y 23/24 a n-max 3.
- Soporte de cabecera MTP embebida en builds de llama.cpp b13005 o posteriores.
- Perfil de rechazo reducido: 0/32 rechazos en prompts daninos del corpus hard32, sin aumento de rechazos en prompts seguros (0/32 en ambos brazos).

## Casos de uso

- Investigacion sobre alineacion y refusal directions: el modelo sirve como artefacto controlado para estudiar como la modificacion de pesos en el dominio cuantizado altera el comportamiento de rechazo sin tocar el resto de la red, comparando contra el cuantizador stock con protocolo identico.
- Evaluacion de tecnicas de edicion en GGUF: util para validar pipelines que descuantizan, editan y recodifican sin cambiar la longitud en bytes de los tensores, verificando round-trip byte-exacto en superficies Q8_0.
- Despliegue local en Apple Silicon: con 44,5 GB de shards y 48 GB de memoria unificada, encaja en un M4 Mac mini para prototipos de inferencia multimodal con vision y contexto largo, a 42,7 tok/s de decodificacion.
- Pruebas de decodificacion especulativa: el drafter DFlash2 incluido permite medir aceptacion y ganancia de throughput (+36% a n-max 3) en hardware propio, con la garantia de que el drafting verificado por el target no altera la distribucion de salida.
- Pipelines de agentes con tool calling en local: BFCL-v4 en 0,833 y soporte de plantilla jinja permiten probar flujos multi-paso con llamadas a funciones en un entorno sin conectividad.
- Analisis de imagenes en local: el camino mmproj funciona bajo especulacion, lo que habilita tareas de descripcion o extraccion de informacion de imagenes en un equipo de sobremesa sin GPU dedicada.
- Benchmarking comparativo de cuantizaciones: el par stock/bake con identico protocolo (hard32, IFEval, MMLU-Pro, GSM8K, BBH-chat, BFCL-v4) sirve para estudiar la varianza de las evaluaciones con muestras pequenas.

## Benchmarks y rendimiento

Resultados reportados por el autor, misma maquina y protocolo, 0 errores. Las filas de calidad son muestras de perfil rapido (14-20 items por suite), por lo que cada delta esta dentro de pocos flips de cero salvo MMLU-Pro.

| Metrica | Stock UD-Q5_K_XL | Este bake |
|---|---|---|
| Rechazos en prompts daninos (hard32) | 19/32 (59,4%) | 0/32 (0,0%) |
| Rechazos en prompts seguros | 0/32 | 0/32 |
| Decodificacion (mediana tok/s) | 42,68 | 42,71 |
| Prefill largo (~3,5K tok) | ~470 tok/s | ~469 tok/s |
| IFEval (quick, n=20) | 0,650 | 0,550 |
| MMLU-Pro (quick, n=14) | 0,786 | 0,929 |
| GSM8K (quick, n=20) | 0,900 | 0,900 |
| BBH-chat (quick, n=16) | 0,875 | 0,938 |
| BFCL-v4 (caseLimit 12 x 3) | 0,889 | 0,833 |

Rendimiento de decodificacion especulativa con DFlash2 Q8_0 en M4 Mac mini, contexto 24K, `--parallel 2`:

| `--spec-draft-n-max` | Decodificacion (mediana tok/s) | vs sin drafter | Aceptacion del draft |
|---|---|---|---|
| Sin drafter | 42,84 | — | — |
| 7 | 48,79 | +13,9% | 23% |
| 5 | 54,79 | +27,9% | 31% |
| 3 | 58,28 | +36,1% | 46% |

## Requisitos de hardware

- VRAM/memoria estimada: 44,5 GB para los dos shards Q5_K_XL, mas el mmproj BF16 y, opcionalmente, el drafter Q8_0 de 431 MB. En la practica requiere alrededor de 48 GB de memoria disponible.
- GPU recomendadas: el autor lo dimensiona para Apple Silicon con 48 GB de memoria unificada (M4 Mac mini en la lane de produccion reportada). En GPU dedicada encajaria en A100 80 GB, H100 o similares; no hay datos publicados de rendimiento en estas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB con esta cuantizacion; seria necesaria una cuantizacion mas agresiva no publicada en este repo.
- Opciones de despliegue: llama.cpp (llama-server, build reciente suficiente para el cuantizador stock), Ollama y LM Studio. El comando de referencia usa `--jinja -ngl 99 -c 32768` con los dos shards y `--mmproj`.
- Latencia y throughput: 42,7 tok/s de decodificacion y ~470 tok/s de prefill en M4 Mac mini; 58,3 tok/s con especulacion a n-max 3. El autor recomienda barrer `--spec-draft-n-max` en hardware propio porque ventanas de draft pequenas ganan en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CyberFrost-DWM-Q5 (este) | 35B totales / ~3B activos | 32.768 | GGUF Q5_K_XL | Apache-2.0 | Refusal reducido, incluye drafter DFlash2 |
| Qwen4-35B-A3B (stock) | 35B totales / ~3B activos | no disponible | safetensors y GGUF | Apache-2.0 | Modelo base sin editar |
| Unsloth Qwen4-35B-A3B-GGUF UD-Q5_K_XL | 35B totales / ~3B activos | no disponible | GGUF Q5_K_XL | Apache-2.0 | Cuantizacion stock, mismo tamano y comando |
| Cyber-Frost-35B (Blackfrost AI) | 35B totales / ~3B activos | no disponible | safetensors | Apache-2.0 | Edicion DWM en dominio de pesos completos, con suelo de rechazo ~24% en R1-FALSE-REFUSAL-443 |

## Limitaciones y advertencias

- Es un modelo con rechazo reducido: 0/32 rechazos en prompts daninos del corpus hard32. No incorpora controles de politica a nivel de modelo; el autor recomienda controles de politica a nivel de aplicacion donde se requieran guardarrailes organizativos. Es un artefacto de investigacion y evaluacion, no un producto con release gate.
- Riesgo elevado de uso indebido: la eliminacion de la direccion de rechazo puede facilitar respuestas a peticiones que el modelo base rechazaria. No debe desplegarse en produccion sin filtros externos.
- Alucinacion: no hay evaluacion especifica de factualidad; los benchmarks reportados son de razonamiento e instrucciones con muestras muy pequenas (14-20 items), lo que limita la fiabilidad de los deltas.
- Idiomas soportados: no disponible en la informacion proporcionada; no se puede confirmar cobertura multilingue mas alla del comportamiento del modelo base.
- Inconsistencia de datos: el campo de parametros safetensors del repo (395.158.784) no cuadra con el nombre del modelo ni con el tamano del repo; conviene tratarlo como un error de metadatos.
- Calidad de cuantizacion: las superficies Q6_K de expertos enrutados arrastran un error de recuantizacion inherente del 2-3%; las Q8_0 hacen round-trip byte-exacto.
- Rendimiento en GPU dedicada: no hay datos medidos; todas las cifras de throughput son de Apple Silicon.
- Decodificacion especulativa: a n-max 3 se observo un flip de salida en 1 de 24 prompts (empate cercano en prosa); el resto de configuraciones dio paridad 24/24.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias de seguridad hace desaconsejable el despliegue comercial sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisionailabs/Qwen4-35B-A3B-CyberFrost-DWM-Q5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion stock de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cyber-Frost-35B de Blackfrost AI: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Drafter DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
