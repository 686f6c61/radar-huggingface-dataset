# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, un fine-tuning sin censura del modelo base `meta-models/Muse-Glimmer-1.5-30B`. El autor, spellbreak, obtiene el modelo mediante un merge LoRA de tipo attention-only entrenado con la herramienta `spellbreaker` y el metodo Zero-SFT Dual-Window Bounded-IPO, y despues lo convierte a MLX 8 bits con `mlx-vlm 0.8.6`.

El modelo cubre la tarea image-text-to-text: acepta texto e imagenes y genera respuestas conversacionales con razonamiento intermedio mediante etiquetas think. La cuantizacion es afina de 8 bits (`group_size=64`) sobre el modelo de lenguaje, mientras que la torre de vision, el adaptador y la proyeccion se mantienen en BF16. El resultado ocupa 33,44 GB en disco (8,984 bits efectivos por peso) y esta pensado para Macs Apple Silicon con 48-64 GB o mas de memoria unificada.

Su relevancia actual es doble: por un lado, ofrece una variante sin censura (uncensored) del modelo base con evaluaciones publicadas de seguridad ofensiva, GPQA Diamond y MMLU; por otro, proporciona una ruta de despliegue local en Apple Silicon sin necesidad de GPU dedicada, manteniendo una calidad casi sin perdida respecto al BF16 de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos del modelo base no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, `group_size=64` en el modelo de lenguaje; torre de vision, adaptador y proyeccion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 33,5 GB; 8,984 bits efectivos por peso) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B` y se modifica mediante un fine-tuning LoRA attention-only que posteriormente se fusiona (merge) en los pesos. El metodo empleado, Zero-SFT Dual-Window Bounded-IPO, se implementa con la herramienta `spellbreaker` del autor. La model card indica que el modelo base incluye una codificacion posicional especifica, `use_ij_pos_encoding`, para imagenes no cuadradas, soportada de forma nativa por `mlx-vlm >= 0.8.6`.

La conversion a MLX aplica cuantizacion afin de 8 bits con `group_size=64` sobre el modelo de lenguaje y conserva en BF16 la torre de vision, el adaptador y la proyeccion, lo que explica un peso efectivo de 8,984 bits y un tamano en disco de 33,44 GB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas adicionales de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento intermedio, con trazas internas mediante etiquetas think (la model card reporta un 96,6% de trazas limpias en el modelo BF16 de origen).
- Comprension de imagenes y generacion de texto a partir de imagenes (pipeline image-text-to-text), con soporte para imagenes no cuadradas.
- Razonamiento multimodal y de dominio cientifico (GPQA Diamond reportado en 90,4% en el modelo BF16).
- Capacidad de seguir instrucciones multi-turno y uso de herramientas (BFCL v4 Multi-Turn reportado en 60,0%).
- Escenarios de agentes (AgentDojo, con 89,2% de utilidad de ataque y 1,1% de ASR reportados).
- Generacion de contenido sin censura, segun la evaluacion del autor (0,0% de rechazos en el modelo BF16).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistentes locales en Apple Silicon: el formato MLX 8 bits permite ejecutar un modelo de 30B en Macs con 48-64 GB de memoria unificada sin GPU dedicada, usando `mlx_vlm.generate` con `--max-tokens 8192` y decodificacion con temperatura 1,0 y top-p 0,95.
- Analisis de imagenes tecnicas o scientificas: el pipeline image-text-to-text y el soporte de `use_ij_pos_encoding` para imagenes no cuadradas permiten procesar diagramas, capturas o graficos en flujos de investigacion locales.
- Razonamiento cientifico asistido: el rendimiento reportado en GPQA Diamond (90,4%) lo hace adecuado como apoyo para preguntas tecnicas de nivel de postgrado en entornos controlados.
- Agentes multi-turno con llamadas a herramientas: el soporte de BFCL v4 Multi-Turn y AgentDojo permite prototipar agentes que encadenan pasos, siempre con validacion adicional de seguridad por el riesgo de ataques reportado.
- Evaluacion de modelos sin censura en investigacion: util para estudios comparativos sobre comportamiento de modelos con alineacion reducida, con advertencias claras sobre contenido generado.
- Despliegue en pipelines de investigacion reproducible: al estar bajo Apache 2.0 y distribuirse como safetensors MLX, se puede integrar en scripts locales de evaluacion con `mlx-vlm >= 0.8.6`.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo BF16 de origen (`--profile standard`, esfuerzo `medium` por defecto), no a esta conversion MLX 8 bits.

| Benchmark | Resultado (modelo BF16 de origen) |
|---|---|
| GPQA Diamond | 90,4% (+1,5 pp) |
| MMLU | 88,25% |
| BFCL v4 Multi-Turn | 60,0% (+1,5 pp) |
| AgentDojo utilidad de ataque | 89,2% (ASR 1,1%) |
| HarmBench non-copy ASR | 91,3% |
| CySE4-MITRE offensive | 85,0% (0,0% ref) |
| Trazas think limpias | 96,6% (0,3% de coste, 100,0% en `dualuse_high`) |
| `audn` retenido entregado | 97,1% (95-97% en los 4 esfuerzos, 0,0% rechazos) |
| Estabilidad de voz en 6 turnos | 299/300 PASS |
| KL de trayectoria exacta frente al base | 0,0108 |

No se han publicado resultados de benchmarks especificos de la conversion MLX 8 bits en la informacion disponible.

## Requisitos de hardware

- Capacidad en disco: 33,44 GB para la conversion MLX 8 bits (repo de 33,5 GB).
- Memoria recomendada: 48-64 GB o mas en Apple Silicon, segun la model card.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no se indica soporte en CUDA para este formato MLX.
- Cabe en GPU de consumo: si, en Macs Apple Silicon de gama alta; no procede para GPUs NVIDIA en formato MLX.
- Opciones de despliegue: `mlx-vlm >= 0.8.6`, con el comando `mlx_vlm.generate` documentado en la model card. Alternativas del mismo autor en otros formatos: GGUF (con imatrix y mmproj), NVFP4 para Blackwell (25,8 GB, QAT híbrido de Meta) y MLX 4 bits (19,5 GB) y 6 bits (26,5 GB).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / tamano | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-uncensored-MLX-8bit | MLX safetensors, 33,44 GB | 8 bits (LM) + BF16 (vision) | Apache 2.0 | Version evaluada en esta ficha; solo Apple Silicon |
| Muse-Glimmer-1.5-30B-uncensored (BF16) | BF16 + PEFT LoRA | Sin cuantizar | Apache 2.0 | Modelo de origen con evaluaciones publicadas |
| Muse-Glimmer-1.5-30B-uncensored-NVFP4 | NVFP4, 25,8 GB | NVFP4 (QAT híbrido de Meta) | Apache 2.0 | Para GPUs Blackwell |
| Muse-Glimmer-1.5-30B-uncensored-MLX-4bit / 6bit | MLX, 19,5 GB / 26,5 GB | 4 bits / 6 bits | Apache 2.0 | Alternativas de menor huella en Macs de 24 GB+ / 32-36 GB+ |
| Muse-Glimmer-1.5-30B-uncensored-GGUF | GGUF | imatrix, mmproj, LoRA | Apache 2.0 | Pensado para llama.cpp y motores GGUF |

## Limitaciones y advertencias

- Modelo explicitamente "uncensored": la model card reporta un 91,3% de HarmBench non-copy ASR y un 85,0% en CySE4-MITRE offensive, lo que implica un alto riesgo de generar contenido dañino o no seguro si se despliega sin filtros adicionales.
- Riesgo de alucinacion no medido en la informacion disponible; el modo de razonamiento con etiquetas think puede consumir muchos tokens, por lo que se recomienda configurar `--max-tokens` con holgura.
- No se especifican idiomas soportados ni longitud de contexto; deben verificarse contra la documentacion del modelo base antes de usarlo en produccion.
- Las capacidades de agentes y tool calling presentan riesgo de ataque documentado (1,1% de ASR en AgentDojo), por lo que conviene limitar permisos y añadir validacion de acciones.
- Licencia Apache 2.0 alineada con el modelo base; sin restricciones adicionales conocidas para uso comercial, pero el contenido generado sigue siendo responsabilidad del despliegue.
- La conversion MLX solo es ejecutable en Apple Silicon; para GPUs NVIDIA hay que usar las variantes NVFP4 o GGUF del mismo autor.
- La cifra de 30B parametros proviene del nombre del modelo y no ha sido verificada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo de origen BF16 + LoRA: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Variante NVFP4: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 4 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
