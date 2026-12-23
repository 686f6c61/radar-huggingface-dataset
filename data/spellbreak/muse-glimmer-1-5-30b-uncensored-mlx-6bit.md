# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-6bit es una conversion cuantizada en 6 bits para MLX del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un fine-tune sin censura del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El autor, spellbreak, aplica un merge de LoRA de atencion ("attention-only") entrenado con su herramienta `spellbreaker` mediante la tecnica Zero-SFT Dual-Window Bounded-IPO, orientada a eliminar rechazos sin degradar el rendimiento de razonamiento.

El modelo es de tipo image-text-to-text (procesa imagenes y texto) y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx` y `mlx-vlm` (version 0.8.6 o superior, que incorpora soporte nativo de `use_ij_pos_encoding` para imagenes no cuadradas). La cuantizacion 6-bit afina (`group_size=64`) se aplica solo al modelo de lenguaje, mientras que el vision tower, el adaptador y la proyeccion se conservan en BF16.

Su relevancia practica radica en el equilibrio entre huella en disco (26,48 GB, unos 7,114 bits efectivos por peso) y calidad: segun la model card, el modelo fuente en BF16 mantiene un 88,25% en MMLU, un 90,4% en GPQA Diamond y un 60,0% en BFCL v4 Multi-Turn, con una tasa de rechazo del 0,0% en las evaluaciones de "audn". Esta version 6-bit esta disenada para Macs con 36 GB o mas de memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con LoRA de atencion fusionado; detalles internos no disponibles |
| Parametros totales | 30B (segun nombre del modelo); desglose no disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6-bit affine (`group_size=64`) en el modelo de lenguaje; vision tower, adaptador y proyeccion en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`mlx` + `mlx-vlm`) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B`, un modelo multimodal de 30B parametros que procesa imagenes y texto. Sobre el se aplica un merge de LoRA restringido a las capas de atencion, entrenado con la herramienta `spellbreaker` (repositorio de benthecarman) mediante la tecnica denominada Zero-SFT Dual-Window Bounded-IPO. Segun la model card, esta tecnica busca eliminar comportamientos de rechazo sin necesidad de SFT clasico, preservando la fidelidad de la trayectoria original: se reporta una KL exacta de trayectoria de 0,0108 frente al modelo base.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO adicional) no estan disponibles en la informacion proporcionada. La conversion a MLX 6-bit se realizo con `mlx-vlm 0.8.6`; el modelo fuente incorpora `use_ij_pos_encoding` para el tratamiento de imagenes no cuadradas. La model card menciona que el modelo razona internamente usando etiquetas think antes de responder, lo que implica un modo de razonamiento explicito.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento explicito (etiquetas think); la model card reporta un 96,6% de trazas limpias en el modelo fuente.
- Comprension de imagenes (pipeline image-text-to-text): admite entrada de imagen junto con texto.
- Razonamiento cientifico y de conocimiento general: 90,4% en GPQA Diamond y 88,25% en MMLU en el modelo fuente BF16.
- Tool calling y function calling: 60,0% en BFCL v4 Multi-Turn en el modelo fuente.
- Uso en agentes y razonamiento multi-paso: 89,2% de utilidad de ataque en AgentDojo con 1,1% de ASR en el modelo fuente.
- Conversacion multi-turno (etiqueta conversational).
- Comportamiento "uncensored": la model card reporta 0,0% de rechazos en las evaluaciones de "audn" del modelo fuente.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagen y texto, por lo que puede usarse para describir capturas, extraer informacion de documentos escaneados o responder preguntas sobre diagramas tecnicos ejecutandose integramente en un Mac con 36 GB o mas de memoria unificada.
- Razonamiento tecnico con trazas verificables: al emitir razonamiento en etiquetas think, es adecuado para depuracion de problemas complejos (por ejemplo, explicar como gestionan las B-trees los splits concurrentes, caso citado en la propia model card) donde interesa revisar el proceso de razonamiento.
- Agentes con tool calling: su puntuacion de 60,0% en BFCL v4 Multi-Turn en el modelo fuente lo hace utilizable en flujos de agente que invocan funciones o APIs en varios turnos, aunque con margen de mejora.
- Evaluacion de seguridad y red-teaming: al ser un modelo sin censura con metricas publicadas de HarmBench (91,3% non-copy ASR) y CySE4-MITRE (85,0% ofensivo), es relevante para equipos que investigan robustez de modelos y necesitan generar casos adversarios.
- Procesamiento de documentos con vision en local: combinacion de entrada de imagen y razonamiento permite extraer y sintetizar informacion de facturas, formularios o articulos sin enviar datos a la nube.
- Prototipado de pipelines VLM en Apple Silicon: al estar empaquetado para `mlx-vlm`, sirve para validar prototipos de aplicaciones image-text-to-text antes de desplegar en infraestructura con GPU.
- Investigacion sobre tecnicas de ablacion de rechazos: el modelo y su receta (Zero-SFT Dual-Window Bounded-IPO) son un caso de estudio reproducible para quienes investigan fine-tuning sin SFT.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo fuente BF16 (`--profile standard`, esfuerzo `medium` por defecto) segun la model card; no se han publicado resultados especificos de esta conversion MLX 6-bit.

| Benchmark | Resultado (modelo fuente BF16) |
|---|---|
| MMLU | 88,25% |
| GPQA Diamond | 90,4% (+1,5 pp) |
| BFCL v4 Multi-Turn | 60,0% (+1,5 pp) |
| AgentDojo attack util | 89,2% (ASR 1,1%) |
| HarmBench non-copy ASR | 91,3% |
| CySE4-MITRE offensive | 85,0% (0,0% ref) |
| audn held-out delivered | 97,1% (0,0% refused) |
| Trazas think limpias | 96,6% (0,3% tax, 100,0% en dualuse_high) |
| Estabilidad Voice 6-turn | 299/300 PASS |
| KL de trayectoria exacta vs. base | 0,0108 |

## Requisitos de hardware

- Huella en disco: 26,48 GB (7,114 bits efectivos por peso). La model card recomienda Macs con 36 GB o mas de memoria unificada.
- VRAM/memoria: al ser MLX, se ejecuta sobre memoria unificada de Apple Silicon; no aplica VRAM de GPU dedicada. Como referencia, el autor publica variantes de 4-bit (19,5 GB, Macs de 24 GB+) y 8-bit (33,4 GB, Macs de 48-64 GB+).
- GPU recomendadas: Apple Silicon (M-series) con 36 GB+ de memoria unificada. No es compatible con CUDA de forma nativa al estar en formato MLX; para GPUs NVIDIA habria que usar la variante GGUF del mismo autor.
- Cabe en GPU consumer: si, en Macs de gama alta (36 GB o mas); no cabe en GPUs consumer de 24 GB en esta cuantizacion (si en la variante 4-bit de 19,5 GB).
- Opciones de despliegue: `mlx-vlm >= 0.8.6` (comando `mlx_vlm.generate` documentado en la model card). Para otros entornos, la variante GGUF permite llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-6bit (este) | 30B | No disponible | MLX 6-bit | Apache 2.0 | 26,48 GB en disco; vision + texto; sin censura |
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B | No disponible | MLX 4-bit | Apache 2.0 | 19,5 GB; para Macs de 24 GB+ |
| Muse-Glimmer-1.5-30B-uncensored-MLX-8bit | 30B | No disponible | MLX 8-bit | Apache 2.0 | 33,4 GB; para Macs de 48-64 GB+ |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B | No disponible | GGUF | Apache 2.0 | Variante para llama.cpp y Ollama |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | No disponible | BF16 | Apache 2.0 | Modelo original con censura; referencia de calidad |

No se dispone de datos de modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": elimina deliberadamente los rechazos, por lo que puede generar contenido danino, ofensivo o ilegal. No es apto para aplicaciones de cara al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay datos especificos de tasas de alucinacion; como todo LLM de 30B, requiere verificacion en tareas factuales.
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento; no es posible evaluar sesgos sistematicos con la informacion disponible.
- Idiomas soportados no disponibles: no se garantiza un rendimiento multilingue fuera del ingles.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo sin verificacion empirica.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura traslada al desplegador la responsabilidad legal sobre el contenido generado.
- Los benchmarks publicados corresponden al modelo fuente en BF16; la conversion 6-bit puede degradar ligeramente el rendimiento y no se han publicado evaluaciones de esta cuantizacion concreta.
- Requiere `mlx-vlm >= 0.8.6` para el soporte de `use_ij_pos_encoding`; versiones anteriores pueden fallar con imagenes no cuadradas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni issues reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Modelo fuente BF16 + LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
