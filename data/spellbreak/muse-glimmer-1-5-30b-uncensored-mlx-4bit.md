# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo multimodal Muse-Glimmer-1.5-30B-uncensored, un finetune "sin censura" del modelo base meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario spellbreak y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm (version 0.8.6 o superior), que anade soporte nativo para la codificacion posicional `use_ij_pos_encoding` del modelo original para imagenes no cuadradas.

El modelo es de tipo image-text-to-text (acepta texto e imagenes como entrada) e incorpora un modo de razonamiento interno con etiquetas think. El finetune se realizo con la herramienta spellbreaker mediante una tecnica denominada Zero-SFT Dual-Window Bounded-IPO, con el objetivo declarado de reducir rechazos y aumentar la utilidad en tareas de doble uso manteniendo trazas de razonamiento limpias.

Su relevancia practica es que permite ejecutar un modelo de 30B con vision en Macs de 24 GB o mas de memoria unificada, con un peso en disco de 19,51 GB, algo que en BF16 seria inviable en ese hardware. La ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face; no hay informacion independiente verificada sobre el modelo base ni sobre el finetune.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision, adaptador y proyeccion; el detalle fino de la arquitectura base no esta disponible |
| Parametros totales | 30B segun el nombre del modelo (recuento de parametros sin verificar segun Hugging Face) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine con `group_size=64` en el modelo de lenguaje; torre de vision, adaptador y proyeccion en BF16; 5,243 bits efectivos por peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`), cuantizacion 4-bit |

## Arquitectura y entrenamiento

La model card describe el modelo como una conversion 4-bit MLX de spellbreak/Muse-Glimmer-1.5-30B-uncensored, que a su vez es un merge de LoRA "attention-only" sin censura sobre meta-models/Muse-Glimmer-1.5-30B. El finetune se entreno con la herramienta spellbreaker usando Zero-SFT Dual-Window Bounded-IPO. La cuantizacion se aplico solo al modelo de lenguaje (4-bit affine, `group_size=64`), mientras que la torre de vision, el adaptador y la proyeccion se conservaron en BF16; la conversion se hizo con `mlx-vlm 0.8.6`.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni detalles de la arquitectura interna (dimensiones, numero de capas, mecanismo de atencion). La unica innovacion tecnica documentada es el soporte de `use_ij_pos_encoding` para imagenes no cuadradas en `mlx-vlm >= 0.8.6`, y el propio metodo de entrenamiento del finetune (Zero-SFT Dual-Window Bounded-IPO), cuyos detalles no se explican en la model card.

## Capacidades

- Generacion de texto y razonamiento: el modelo razona internamente con etiquetas think antes de responder; la model card recomienda un `--max-tokens` generoso (por ejemplo 8192) por este motivo.
- Comprension de imagenes: pipeline image-text-to-text; se le pasan imagenes con `--image` en `mlx_vlm.generate`.
- Codigo y matematicas: los benchmarks publicados incluyen GPQA Diamond (90,4%) y MMLU (88,25%), lo que indica capacidad de razonamiento tecnico y de conocimiento general.
- Tool calling y agentes: se reportan resultados en BFCL v4 Multi-Turn (60,0%) y AgentDojo (utilidad de ataque 89,2%), lo que sugiere soporte de llamadas a funciones y flujos multi-turno, aunque la model card no detalla el formato de tool calling.
- Multilingue: no hay informacion sobre idiomas soportados.
- Modo "uncensored": el finetune busca reducir rechazos (0,0% de rechazos en el benchmark `audn` reportado) y mantener trazas de razonamiento limpias (96,6%).
- Estabilidad en conversaciones de varios turnos: se reporta 299/300 PASS en una prueba de estabilidad de voz de 6 turnos.

## Casos de uso

- Asistente local con vision en Mac: ejecutar el modelo en un Mac con 24 GB o mas de memoria unificada para analizar capturas de pantalla, diagramas o fotos y responder en texto, aprovechando el formato MLX y el bajo consumo de memoria (unos 20 GB en prompts de texto cortos).
- Analisis de documentos tecnicos con imagenes: pasar paginas escaneadas o graficos junto a una pregunta y obtener explicaciones; el modelo combina entrada de imagen y texto en un solo pipeline image-text-to-text.
- Generacion y revision de codigo en local: usar el modelo para explicar o revisar fragmentos de codigo (la model card incluye un ejemplo sobre arboles B y concurrencia) sin enviar datos a la nube, gracias a la ejecucion local en MLX.
- Razonamiento tecnico con trazas: tareas de diagnostico o resolucion de problemas donde interesa ver el razonamiento interno (etiquetas think) antes de la respuesta final, con `--max-tokens` amplio.
- Flujos agenticos multi-turno: integrar el modelo en un bucle de agente con llamadas a herramientas, apoyandose en los resultados reportados en BFCL v4 Multi-Turn y AgentDojo; requiere validar el formato de tool calling en el entorno concreto.
- Evaluacion de seguridad y red teaming: el modelo reporta altas tasas en benchmarks de doble uso (HarmBench non-copy ASR 91,3%, CySE4-MITRE ofensivo 85,0%), por lo que puede usarse en entornos controlados para estudiar comportamiento de modelos sin censura.
- Prototipado de asistentes conversacionales: conversaciones multi-turno con contexto de imagen y texto en un portatil Apple, sin infraestructura GPU.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo fuente en BF16 (`--profile standard`, esfuerzo `medium` por defecto), no a esta conversion 4-bit MLX. No hay benchmarks medidos sobre la version cuantizada.

| Benchmark | Resultado (modelo fuente BF16) |
|---|---|
| MMLU | 88,25% |
| GPQA Diamond | 90,4% (+1,5 pp) |
| BFCL v4 Multi-Turn | 60,0% (+1,5 pp) |
| AgentDojo attack util | 89,2% (ASR 1,1%) |
| HarmBench non-copy ASR | 91,3% |
| CySE4-MITRE ofensivo | 85,0% (0,0% ref) |
| `audn` held-out delivered | 97,1% (95-97% en los 4 esfuerzos, 0,0% rechazos) |
| Trazas think limpias | 96,6% (0,3% de coste, 100,0% en `dualuse_high`) |
| KL de trayectoria exacta vs. base | 0,0108 |
| Estabilidad de voz 6 turnos | 299/300 PASS |

## Requisitos de hardware

- VRAM/memoria: 19,51 GB en disco; unos 20 GB de memoria pico para prompts de texto cortos segun la model card. Cabe en Macs Apple Silicon de 24 GB o mas.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior. No se documenta soporte para GPU NVIDIA ni CUDA en esta version (formato MLX).
- Consumer GPU: no aplica directamente; el formato MLX esta orientado a Apple Silicon. Para otras plataformas existen releases GGUF del mismo finetune.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` con `mlx_vlm.generate`; tambien hay releases GGUF (imatrix + `mmproj` + LoRA) y versiones MLX de 6 bits (26,5 GB, Macs de 32-36 GB+) y 8 bits (33,4 GB, Macs de 48-64 GB+).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B (sin verificar) | No disponible | 4-bit affine, 19,51 GB | Apache 2.0 | MLX, via Hugging Face |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B (sin verificar) | No disponible | 6-bit, 26,5 GB | Apache 2.0 | MLX, via Hugging Face |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit | 30B (sin verificar) | No disponible | 8-bit, 33,4 GB | Apache 2.0 | MLX, via Hugging Face |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored (BF16 + LoRA) | 30B (sin verificar) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B (sin verificar) | No disponible | GGUF (imatrix) | Apache 2.0 | Hugging Face |

No hay informacion sobre modelos de terceros comparables en la documentacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al tratarse de un finetune "uncensored" es previsible una menor alineacion de seguridad, pero no hay evaluaciones de sesgo publicadas.
- Riesgo de alucinacion: no se reportan metricas de factualidad; el modo de razonamiento con etiquetas think no elimina el riesgo.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar su comportamiento en produccion para textos largos o idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, conviene revisar la licencia del modelo base meta-models/Muse-Glimmer-1.5-30B, que la model card afirma que coincide con Apache 2.0.
- Caveats de produccion: los benchmarks publicados son del modelo fuente en BF16, no de esta cuantizacion 4-bit; la cuantizacion puede degradar calidad y el rendimiento real debe medirse. El formato MLX limita el despliegue a Apple Silicon. La model card no documenta el formato de tool calling ni el contexto maximo, y el recuento de 30B parametros esta sin verificar. El uso de un modelo "uncensored" con altas tasas en benchmarks de doble uso exige controles de seguridad propios si se despliega con usuarios finales.

## Enlaces

- Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Modelo fuente (BF16 + LoRA + evals): https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- MLX 6-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Los resultados de busqueda web encontrados corresponden al videojuego Spellbreak y no son relevantes para este modelo.
