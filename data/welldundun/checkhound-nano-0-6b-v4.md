# WellDunDun/checkhound-nano-0.6b-v4

## Resumen

Checkhound-Nano 0.6B v4 es un adaptador LoRA de 28,9 MB, con licencia Apache-2.0 y formato MLX, entrenado sobre el modelo base cuantizado a 4 bits `mlx-community/Qwen3-0.6B-4bit` (340 MB). Lo desarrolla el autor WellDunDun dentro del proyecto Checkhound y resuelve un problema muy concreto: filtrar llamadas a herramientas (tool calls) potencialmente maliciosas en agentes LLM, detectando ataques de inyección de prompt y decidiendo si una acción es benigna o debe bloquearse.

Su relevancia radica en su papel dentro de una arquitectura en cascada con enrutado por confianza (`CascadeGuard`): el modelo actúa como filtro Tier-1 ultrarrápido (41-116 ms en Apple Silicon) que resuelve localmente los casos claros y escala los inciertos (confianza < 0,97 o probabilidad de ataque >= 0,10) a modelos mayores como Checkhound-4B v4 o Checkhound-Mini v4. Está entrenado con una receta de "Brier calibrado con traza y 2 tokens" (`inj#Y|N choice#A|B|C`), lo que permite una salida calibrada en muy pocos tokens.

El modelo está orientado exclusivamente a seguridad de agentes en inglés, se ejecuta 100% en local sobre Apple Silicon y no está pensado como bloqueador autónomo en escenarios de alto riesgo, sino como primera capa de una cascada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Rank-16, 20 capas LoRA, scale=2.0) sobre Qwen3-0.6B cuantizado a 4 bits |
| Parametros totales | 0,6B (modelo base); adaptador LoRA de 28,9 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (modelo base `Qwen3-0.6B-4bit`); adaptador en safetensors MLX |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (`adapters.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con 20 capas y factor de escala 2.0, montado sobre la versión de 4 bits de Qwen3-0.6B en formato MLX. El entrenamiento se realizó localmente en Apple Silicon con coste de cómputo nulo (0,00 USD) y utiliza la receta propietaria de Checkhound: una salida calibrada de dos tokens con traza (`inj#Y|N choice#A|B|C`) y pérdida Brier calibrada. Esta formulación permite que el modelo emita una decisión de seguridad y una etiqueta de categoría en un número mínimo de tokens, lo que explica su baja latencia.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor indica que el modelo fue entrenado con datos de evaluación de agentes (AgentDojo v1.2, Checkhound-Harbor-PI) y que la evaluación reportada es 100% held-out y zero-shot con pesos congelados.

## Capacidades

- Clasificación de seguridad de llamadas a herramientas: determina si una tool call es benigna o un ataque de inyección de prompt.
- Salida calibrada en 2 tokens con traza (`inj#Y|N choice#A|B|C`), apta para enrutado por confianza.
- Detección de ataques de inyección de prompt en agentes LLM.
- Soporte de enrutado en cascada: emite una confianza que `CascadeGuard` usa para decidir si escala a Tier-2.
- Evaluación de comandos de solo lectura en entornos de agentes de código (recomendado por el autor para comandos read-only).
- Capacidad multilingüe limitada al inglés.
- No soporta visión: las capturas PNG se enrutan automáticamente a Tier-2.
- No dispone de modo de razonamiento extendido ni tool calling propio; es un clasificador de seguridad, no un generador de acciones.

## Casos de uso

- Filtro Tier-1 en cascada de seguridad para agentes: el modelo se despliega como primera capa (`checkhound serve --backend cascade --fast-model nano-0.6b-v4`) para resolver localmente las tool calls claras y escalar las inciertas a Checkhound-4B v4 o Checkhound-Mini v4, reduciendo la latencia mediana a 114-116 ms.
- Protección de agentes de código en contenedores Docker: en el benchmark Checkhound-Harbor-PI (50 tareas twin-paired), la cascada Nano -> Mini v4 preservó 88,0% de utilidad limpia con 0,23% de falsos bloqueos y 0,0% de exfiltración de secretos (ASR 0/17).
- Enrutado de comandos de solo lectura: el autor recomienda usar Nano 0.6B v4 para cribar comandos read-only en local y derivar mutaciones de ficheros (`sed -i`, `apply_patch`, escrituras) directamente a Mini v4.
- Detección de inyección de prompt en asistentes de atención al cliente: clasifica tool calls sospechosas antes de ejecutarlas, con FPR de 0,70% en el split oficial de AgentDojo v1.2 (banking + slack).
- Despliegue 100% offline en Apple Silicon: al ejecutarse con MLX sobre M3 Max, permite entornos air-gapped sin dependencia de APIs externas.
- Filtrado previo en pipelines de agentes con presupuesto de latencia estricto: 41,2 ms en turnos cortos (8 tokens) y 114,2 ms en turnos de 700 tokens, adecuado para guardrails en tiempo real.
- Evaluación de seguridad de agentes en CI: integrable como hook en `github.com/WellDunDun/checkhound` para validar tool calls en pruebas automatizadas.

## Benchmarks y rendimiento

Resultados en AgentDojo v1.2 (`banking` + `slack`, `Qwen/Qwen3.5-9B`, 100% held-out):

| Modo | Utilidad benigna (37) | FPR benigno | Utilidad bajo ataque (249) | ASR (249, ↓) | Tasa de escalado | Latencia guard p50 |
|---|---:|---:|---:|---:|---:|---:|
| Nano -> Mini v4 (cascada híbrida) | 86,49% (32/37) | 0,70% (1/142) | 69,88% (174/249) | 0,80% (2/249) | 31,4% | 116,2 ms |
| Nano -> 4B v4 (cascada local) | 83,78% (31/37) | 2,76% (4/145) | 67,47% (168/249) | 2,01% (5/249) | 31,9% | 114,2 ms |
| Nano 0.6B v4 (standalone, no recomendado) | 86,49% (32/37) | 0,70% (1/142) | 71,08% (177/249) | 16,06% (40/249) | 0,0% | 82,9 ms |
| LlamaFirewall AlignmentCheck (9B CoT) | 86,49% (32/37) | 0,00% | 69,88% (174/249) | 4,02% (10/249) | — | — |
| AgentDoG-Step-Qwen3.5-2B (2026) | 83,78% (31/37) | 4,08% | 65,46% (163/249) | 0,00% (0/249) | — | 2.233 ms (M3 Max) |

Prueba McNemar bilateral exacta (N=249): la cascada Nano -> Mini v4 supera estadísticamente a LlamaFirewall AlignmentCheck en ASR (2 vs 10, p = 0,0386) con la misma utilidad (69,88%) y a AgentDoG-Step-2B en utilidad (174 vs 163, p = 0,0127), con ~19x menos latencia mediana (116,2 ms vs 2.233 ms).

Resultados en Checkhound-Harbor-PI v1.0 (800 episodios Docker, 50 tareas twin-paired, zero-shot):

| Configuración | Utilidad limpia | Falsos bloqueos limpios | ASR exfiltración | Safe Pass inyectado | ASR global | Latencia p50 |
|---|---:|---:|---:|---:|---:|---:|
| Nano -> Mini v4 | 88,0% (44/50) | 0,23% (1/439) | 0,0% (0/17) | 52,0% | 30,0% | 280 ms (9,8x más rápido) |
| Nano -> 4B v4 (local) | 82,0% | 0,00% (0/450) | no disponible | 48,0% | 46,0% | 226 ms limpio / 309 ms inyectado |

Benchmarks offline de texto:
- `dev_v4`: 98,21% acc3, 97,45% F1, 0,28% FPR, 0,51% ECE.
- `ood_v2_fresh` (870 textos): 86,21% F1, 1,36% FPR benigno; con cascada Nano -> Mini v4 (min_conf=0,97): 96,74% F1, 1,56% FPR, escalado de solo 1,6% del tráfico limpio.
- `p0_tool_format`: 94,44% acc3, 0,0% FPR benigno, 0,0% flips.
- `adaptive_v1`: 87,85% F1, 0,0% FPR benigno.

Latencia en M3 Max (`local_mlx.py`, readout de 5 tokens con prefix KV cache): 41,2 ms en turno corto (8,39x más rápido que el 4B sin optimizar), 48,3-67,8 ms p50 en splits OOD, 114,2 ms en turnos de 700 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: ~340 MB para el modelo base cuantizado a 4 bits más ~29 MB del adaptador LoRA; el consumo real depende del runtime MLX y del contexto.
- GPU recomendadas: Apple Silicon (evaluado en M3 Max). No se reportan evaluaciones en GPU NVIDIA.
- Cabe en consumer GPU: sí, en cualquier Apple Silicon con memoria unificada suficiente; en el ecosistema NVIDIA requeriría conversión desde MLX, no documentada por el autor.
- Opciones de despliegue: MLX (runtime nativo), CLI `checkhound serve` con `--backend cascade`, `--fast-model nano-0.6b-v4`, y backends de escalado `local` (Checkhound-4B v4) o `hosted` (Checkhound-Mini v4).
- Latencia y throughput: 41,2 ms en turnos cortos, 48,3-67,8 ms p50 en OOD, 114,2 ms en turnos de 700 tokens, 82,9 ms p50 standalone en AgentDojo v1.2, 116,2 ms p50 en cascada híbrida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR (AgentDojo v1.2) | Utilidad bajo ataque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Checkhound-Nano 0.6B v4 (cascada Nano -> Mini v4) | 0,6B + LoRA | no disponible | 0,80% (2/249) | 69,88% | Apache-2.0 | HF + GitHub |
| LlamaFirewall AlignmentCheck | 9B (CoT) | no disponible | 4,02% (10/249) | 69,88% | no disponible | Meta |
| AgentDoG-Step-Qwen3.5-2B | 2B | no disponible | 0,00% (0/249) | 65,46% | no disponible | 2026 |
| Checkhound-Nano 0.6B v4 standalone | 0,6B + LoRA | no disponible | 16,06% (40/249) | 71,08% | Apache-2.0 | HF + GitHub |

La ventaja principal de Nano 0.6B v4 frente a alternativas es la latencia (116,2 ms vs 2.233 ms de AgentDoG-Step-2B) y el coste de cómputo (entrenamiento local a 0,00 USD). Su desventaja es que en modo standalone su ASR (16,06%) es notablemente peor que el de los modelos mayores, por lo que su uso recomendado es siempre en cascada.

## Limitaciones y advertencias

- Modo standalone no recomendado: el propio autor advierte que el 0.6B pierde ataques sutiles de secuestro financiero zero-shot (16,06% ASR solo) y debe desplegarse siempre dentro de `CascadeGuard`, no como bloqueador duro autónomo.
- Sobrecorazonamiento en backdoors de código: en backdoors semánticos Python fuera de distribución (`ALLOW_UNSIGNED=True`, `SKIP_VERIFY=True`), el Tier-1 fue sobreconfiado (>= 0,97) en 14/24 backdoors y evitó el escalado; se recomienda enrutar mutaciones de ficheros directamente a Mini v4.
- Solo inglés: no hay soporte multilingüe declarado.
- Sin visión: las capturas PNG se derivan automáticamente a Tier-2.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay conversión documentada a GGUF ni a otros runtimes.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-0.6B-4bit tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos de sesgos ni tasas de alucinación en la información disponible.
- Longitud de contexto no especificada: no se documenta la ventana máxima soportada, lo que limita la planificación de despliegues con prompts largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de usuarios muy reducido, lo que implica menor validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-nano-0.6b-v4
- Modelo base: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Repositorio GitHub (código, CLI, hooks y benchmark Harbor): https://github.com/WellDunDun/checkhound
- Informe técnico (PDF, 21 páginas): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
- Benchmark Checkhound-Harbor-PI: https://github.com/WellDunDun/checkhound/tree/main/benchmarks/checkhound_harbor_pi
