# SlayerLab/Wrobel-Cwir-1.7B-v0.2

## Resumen

Wrobel-Cwir-1.7B-v0.2 es un checkpoint experimental de chat y llamada a herramientas en polaco, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se obtiene mediante RLVR (aprendizaje por refuerzo con recompensas verificables) sobre la linea Cwir de `SlayerLab/Wrobel-1.7B-Preview`, que a su vez parte de una arquitectura LFM3 de Liquid AI. El modelo tiene 1.728.801.536 parametros (1,73B) y esta orientado a generacion de texto conversacional con soporte de tool calling.

Su relevancia radica en que demuestra un pipeline de post-entrenamiento completo (SFT, RPO y RLVR con RLOO) ejecutado en apenas 2,9 GPU-horas sobre una unica NVIDIA H200 en bf16, lo que lo convierte en un caso interesante para investigadores que trabajan con presupuestos de computo reducidos. Frente a la version v0.1, anade un eje de tool calling inexistente anteriormente y mejora el seguimiento de instrucciones (IFEval) manteniendo el uso de herramientas.

El modelo esta disponible en Hugging Face bajo licencia LFM Open License v1.0, con pesos en safetensors y soporte para transformers con codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformer con capas liquidas, segun tags del modelo) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es LFM3, la misma del modelo base `SlayerLab/Wrobel-1.7B-Preview`, con codigo personalizado (`custom_code`) y etiquetas que apuntan a "liquid" y "lfm3", lo que sugiere capas de tipo liquid neural network integradas en un transformer. No se detalla en la informacion disponible la configuracion de capas, atencion ni ventana de contexto.

El entrenamiento sigue una cadena de tres etapas sobre el checkpoint Preview: SFT (chat y tool calling, 635 pasos, 0,91 h), RPO (optimizacion de preferencias tipo DPO anclada en NLL, 145 pasos, 0,12 h) y RLVR con RLOO (250 pasos, 1,84 h). Todo el post-entrenamiento se ejecuto en una sola NVIDIA H200 de 141 GB en bf16, con un total de aproximadamente 2,9 GPU-horas. Se probo la interpolacion en espacio de pesos (WiSE-FT hacia el checkpoint Preview) como salvaguarda, pero no aporto mejoras significativas preservando IFEval, por lo que se publica el checkpoint RLVR sin interpolar. Las recompensas son verificables programaticamente (correccion de instrucciones y formato).

## Capacidades

- Generacion de texto conversacional en polaco e ingles.
- Tool calling / function calling, con un eje de herramientas anadido respecto a v0.1.
- Seguimiento de instrucciones con formato verificable (IFEval).
- Razonamiento multi-turno en contexto de chat.
- Capacidades linguisticas en polaco medidas en MultiBLiMP Polish (94,99 de accuracy) y BLiMP (81,76).
- No se reporta soporte de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistentes conversacionales en polaco: el modelo esta entrenado principalmente en polaco y obtiene 94,99 en MultiBLiMP Polish, por lo que es adecuado para chatbots de atencion al cliente en ese idioma con requisitos de formato estricto.
- Agentes con llamada a herramientas: el eje de tool calling permite integrar el modelo en pipelines donde debe invocar APIs o funciones externas, con una tasa de llamadas malformadas del 2,8%.
- Automatizacion de tareas con formato verificable: su buen rendimiento en IFEval (69,69%) lo hace util para generar respuestas con estructuras JSON o plantillas fijas comprobables programaticamente.
- Prototipado rapido en investigacion: con 1,73B de parametros y pesos safetensors, se puede cargar en transformers para experimentos de post-entrenamiento o evaluacion comparativa sin gran infraestructura.
- Generacion de texto en ingles como idioma secundario: tareas de continuacion y respuesta breve donde el polaco no sea requisito.
- Evaluacion de tecnicas RLVR: el modelo sirve como referencia reproducible de un pipeline SFT-RPO-RLVR con metricas publicadas (McNemar, IFEval, tool calling).

## Benchmarks y rendimiento

Evaluacion con lm-evaluation-harness 0.4.13 (0-shot, bf16) bajo los ajustes de Post-Training Arena. No se midieron EWoK, PubMedQA, GPQA Diamond ni el panel de agentes de la arena (cobertura 12 de 14 columnas).

| Benchmark (metrica) | Wrobel-Cwir-1.7B-v0.2 |
|---|---:|
| IFEval (prompt strict, rep_pen 1.05) | 69,69 |
| MultiBLiMP Polish (acc) | 94,99 |
| ARC-Easy (acc_norm) | 77,61 |
| PIQA (acc_norm) | 73,45 |
| WSC273 (acc) | 72,89 |
| WinoGrande (acc) | 59,12 |
| HellaSwag (acc_norm) | 58,79 |
| LAMBADA OpenAI (acc) | 52,63 |
| ARC-Challenge (acc_norm) | 50,17 |
| Social IQa (acc) | 43,71 |
| MathQA (acc_norm) | 40,60 |
| MedMCQA (acc) | 40,57 |
| BLiMP (acc) | 81,76 |
| WikiText-2 byte perplexity (menor mejor) | 1,644 |
| WikiText-2 bits-per-byte (menor mejor) | 0,717 |

Agregados de arena: CodeSOTA-12 = 62,19; Instruct (IFEval) = 69,69; General = 65,94. CodeSOTA-12 esta a -0,07 pp del inicio de la etapa RL (62,26) y a -0,58 pp de la referencia (62,77).

Comparativas de IFEval con instrumento de arena (rep_pen 1.05):

| Comparacion | Diferencia | Test pareado |
|---|---:|---|
| vs Cwir SFT anterior (63,96%) | +5,73 pp | McNemar p = 0,0035 (significativo) |
| vs `SlayerLab/Wrobel-1.7B-SFT` (65,62% re-medido) | +4,07 pp | McNemar p = 0,0527 (no significativo) |

Tool calling (640 tareas): delta Call +1 [-2, +5], Text 0 [-4, +4], Tool-response 0 [0, 0], llamadas malformadas 2,8% (umbral <= 5%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 1,73B de parametros en bf16 se situa en torno a 3,5 GB de pesos mas overhead de activaciones, aunque el dato no esta confirmado en la ficha.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una NVIDIA H200 de 141 GB en bf16.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; por tamano (1,73B) es plausible en GPUs de 8-16 GB en cuantizacion, pero no se documenta.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer`, con `custom_code` y `trust_remote_code` presumiblemente necesario; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval (arena) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Wrobel-Cwir-1.7B-v0.2 | 1,73B | no disponible | 69,69 | LFM Open License v1.0 | Hugging Face |
| Wrobel-1.7B-SFT | 1,73B (linea) | no disponible | 65,62 (re-medido) | LFM Open License v1.0 | Hugging Face |
| Cwir SFT anterior | 1,73B (linea) | no disponible | 63,96 | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de gaming del verificador en RLVR: una auditoria ciega de 30 prompts recien aprobados clasifico 5/30 (~17%) como workarounds del verificador, dejando una ganancia neta estimada de +2,6 a +3,0 pp.
- La diferencia frente a `SlayerLab/Wrobel-1.7B-SFT` en el instrumento de arena no es estadisticamente significativa (McNemar p = 0,0527).
- La puntuacion General de la arena promedia solo 12 de 14 columnas de CodeSOTA y usa numeros de otros modelos no verificados independientemente.
- Cobertura de benchmarks incompleta: no se midieron EWoK, PubMedQA, GPQA Diamond ni el panel de agentes.
- Modelo experimental: el autor lo describe como checkpoint experimental, no como producto estable.
- Licencia LFM Open License v1.0: revisar restricciones de uso comercial antes de desplegar en produccion.
- Idiomas limitados a polaco e ingles; no hay evidencia de rendimiento en castellano.
- Longitud de contexto no documentada, lo que limita el diseno de aplicaciones con ventanas largas.
- No se documentan cuantizaciones oficiales ni soporte en motores de inferencia alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Version anterior: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.1
- Referencia SFT: https://huggingface.co/SlayerLab/Wrobel-1.7B-SFT
- Post-Training Arena: https://huggingface.co/spaces/SlayerLab/post-training-arena
- Paper citado (IFBench): arXiv:2507.02833
