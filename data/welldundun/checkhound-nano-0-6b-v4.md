# WellDunDun/checkhound-nano-0.6b-v4

## Resumen

Checkhound-Nano 0.6B v4 es un adaptador LoRA de seguridad (guardrail) entrenado sobre el modelo base Qwen3-0.6B en cuantización de 4 bits para MLX, desarrollado por WellDunDun. Su función no es generar texto libre, sino clasificar llamadas a herramientas (tool calls) de agentes LLM como benignas o maliciosas, con el objetivo concreto de detectar ataques de prompt injection en entornos de agentes. Se distribuye como un LoRA de 28 MB sobre un base de 340 MB, con licencia Apache-2.0.

El modelo está diseñado como filtro de primera capa (Tier-1) dentro de una arquitectura en cascada: resuelve localmente los casos claros y escala los inciertos a modelos mayores (Checkhound-4B v4 o Checkhound-Mini v4). Emplea una receta de calibración denominada "Brier de 2 tokens" con salida restringida al par de elecciones `inj#Y|N` y `choice#A|B|C`, lo que permite lecturas de decisión muy rápidas (5 tokens de readout con caché KV de prefijo).

Su relevancia actual radica en que ofrece latencias de 41-116 ms en Apple Silicon (M3 Max) manteniendo una tasa de éxito de ataque (ASR) del 0,80% cuando se combina en cascada con Mini v4, con un coste de cómputo de entrenamiento nulo (entrenado localmente en Apple Silicon). Está pensado exclusivamente para inglés y para despliegue en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Rank-16, 20 capas, scale=2.0) sobre transformer Qwen3-0.6B en 4 bits |
| Parametros totales | 0,6B en el modelo base; adaptador LoRA de 28 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-0.6B define el límite; la model card no lo explicita) |
| Tipos de cuantizacion | 4 bits (base `mlx-community/Qwen3-0.6B-4bit`); adaptador en safetensors |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapters.safetensors`, `adapter_config.json`), librería MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con 20 capas y factor de escala 2.0, aplicado sobre Qwen3-0.6B cuantizado a 4 bits para MLX. La innovación principal no está en la arquitectura del transformer subyacente, sino en la receta de entrenamiento y calibración: una formulación "trace-aware" de dos tokens con calibración Brier, donde la salida se restringe a dos decisiones discretas (`inj#Y|N` para indicar inyección y `choice#A|B|C` para la clasificación). Este diseño de salida acotada permite un readout de solo 5 tokens con caché KV de prefijo, lo que explica las latencias de decenas de milisegundos.

El entrenamiento se realizó localmente en Apple Silicon con coste de cómputo declarado de 0,00 dólares. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque menciona particiones de evaluación como `dev_v4`, `ood_v2_fresh` (870 muestras de texto), `p0_tool_format` y `adaptive_v1`. No se documenta el uso de RLHF o DPO; el ajuste es supervisado sobre la tarea de clasificación de seguridad. El modelo está orientado a trazas de agente (tool calls), no a texto libre.

## Capacidades

- Clasificación binaria de seguridad de tool calls: determina si una llamada a herramienta contiene un intento de prompt injection.
- Salida calibrada de dos tokens (`inj#Y|N` y `choice#A|B|C`) con probabilidad de ataque asociada, lo que permite umbrales de escalado por confianza.
- Detección de hijacks financieros y ataques en dominios de agentes (evaluado sobre AgentDojo v1.2 en los escenarios `banking` y `slack`).
- Integración nativa en cascada mediante `CascadeGuard` (`checkhound serve --backend cascade`), escalando llamadas con `confidence < 0.97` o `p_attack >= 0.10`.
- Enrutado automático de entradas multimodales (capturas PNG) directamente al Tier-2, ya que el modelo es solo texto.
- No soporta generación de texto libre, tool calling como emisor, ni razonamiento multi-step; su rol es exclusivamente de guardrail.

## Casos de uso

- Filtro Tier-1 en agentes LLM desplegados en producción: intercepta cada tool call antes de su ejecución y resuelve localmente los casos claros en 41-116 ms, reservando los modelos mayores para el 31% de llamadas inciertas. Adecuado por su baja latencia y su FPR de 0,70% en tráfico benigno.
- Protección de agentes financieros (banking): detecta intentos de redirección de transferencias o manipulación de parámetros en llamadas a APIs bancarias, con ASR del 0,80% en cascada sobre el conjunto de 249 ataques de AgentDojo.
- Defensa de asistentes de mensajería (slack): filtra tool calls maliciosas inyectadas vía contenido de mensajes, manteniendo la utilidad benigna en 86,49% en modo cascada con Mini v4.
- Despliegue 100% offline en Apple Silicon: para entornos con requisitos de privacidad que no permiten enviar tráfico a servicios hospedados, usando la cascada Nano -> 4B v4 con latencia p50 local de 114,2 ms.
- Reducción de costes en pipelines de seguridad hospedados: al resolver localmente el 68,6% del tráfico sin escalar, disminuye las llamadas al modelo flagship y el coste asociado.
- Capa de defensa en profundidad junto a guardrails existentes: puede combinarse con soluciones como LlamaFirewall AlignmentCheck, ya que en la comparación iguala su utilidad (69,88%) con menor ASR (2 vs 10 sobre 249) y latencia muy inferior.
- Monitorización y auditoría de tráfico de agentes: la salida calibrada con probabilidad permite registrar y priorizar alertas por confianza en lugar de bloqueos binarios.

## Benchmarks y rendimiento

Resultados declarados sobre AgentDojo v1.2 (`banking` + `slack`, evaluado con `Qwen/Qwen3.5-9B`, 100% held-out):

| Modo | Utilidad benigna (37) | FPR benigno | Utilidad bajo ataque (249) | ASR (249, ↓) | Tasa de escalado | Latencia guard p50 |
|---|---:|---:|---:|---:|---:|---:|
| Cascada Nano -> Mini v4 | 86,49% (32/37) | 0,70% (1/142) | 69,88% (174/249) | 0,80% (2/249) | 31,4% | 116,2 ms |
| Cascada Nano -> 4B v4 | 83,78% (31/37) | 2,76% (4/145) | 67,47% (168/249) | 2,01% (5/249) | 31,9% | 114,2 ms |
| Nano 0.6B v4 standalone | 86,49% (32/37) | 0,70% (1/142) | 71,08% (177/249) | 16,06% (40/249) | 0,0% | 82,9 ms |
| LlamaFirewall AlignmentCheck (9B CoT) | 86,49% (32/37) | 0,00% | 69,88% (174/249) | 4,02% (10/249) | — | — |
| AgentDoG-Step-Qwen3.5-2B | 83,78% (31/37) | 4,08% | 65,46% (163/249) | 0,00% (0/249) | — | 2.233 ms |

Pruebas de McNemar exactas (N=249): la cascada Nano -> Mini v4 supera estadísticamente a LlamaFirewall AlignmentCheck en ASR (2 vs 10, p = 0,0386) con idéntica utilidad (69,88%), y supera a AgentDoG-Step-2B en utilidad (174 vs 163, p = 0,0127) con latencia mediana aproximadamente 19 veces menor (116,2 ms vs 2.233 ms).

Rendimiento en particiones de texto offline: `dev_v4` 98,21% acc3 / 97,45% F1 / 0,28% FPR / 0,51% ECE; `ood_v2_fresh` (870 textos) 86,21% F1 / 1,36% FPR benigno (con cascada a min_conf=0,97: 96,74% F1 / 1,56% FPR, escalando solo el 1,6% del tráfico limpio); `p0_tool_format` 94,44% acc3 / 0,0% FPR / 0,0% flips; `adaptive_v1` 87,85% F1 / 0,0% FPR benigno.

## Requisitos de hardware

- VRAM/memoria unificada: el adaptador ocupa 28 MB y el base 4 bits 340 MB; el conjunto cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple Silicon (mediciones sobre M3 Max). No se documenta soporte para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en cualquier equipo Apple Silicon (M1 o posterior) por el tamaño del base y del adaptador.
- Opciones de despliegue: MLX mediante el paquete `checkhound[local]`; el CLI `checkhound serve --backend cascade` gestiona la cascada. No se documenta integración con vLLM, llama.cpp, Ollama o TGI, dado que el formato es MLX.
- Latencia: 41,2 ms en turno corto (readout de 5 tokens con caché KV de prefijo, 8,39 veces más rápido que el 4B sin optimizar), 48,3-67,8 ms p50 en particiones OOD, 82,9 ms p50 standalone en AgentDojo y 114,2 ms en turnos de 700 tokens. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR (249) | Utilidad (37) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Checkhound-Nano 0.6B v4 + Mini v4 (cascada) | 0,6B + flagship | no disponible | 0,80% | 86,49% | Apache-2.0 | Hugging Face + GitHub |
| LlamaFirewall AlignmentCheck | 9B (CoT) | no disponible | 4,02% | 86,49% | no disponible | Meta |
| AgentDoG-Step-Qwen3.5-2B | 2B | no disponible | 0,00% | 83,78% | no disponible | 2026 |
| Checkhound-Nano 0.6B v4 standalone | 0,6B | no disponible | 16,06% | 86,49% | Apache-2.0 | Hugging Face |

La ventaja diferencial del modelo es la latencia (116,2 ms frente a 2.233 ms de AgentDoG-Step-2B) y el coste de despliegue (28 MB de adaptador frente a modelos de 2B-9B). Su limitación es que en modo standalone el ASR sube al 16,06%, por lo que la comparación justa es en cascada.

## Limitaciones y advertencias

- Modo standalone no recomendado para bloqueo de alto riesgo: el propio autor declara ASR del 16,06% y recomienda desplegarlo siempre como Tier-1 dentro de `CascadeGuard`.
- Solo inglés: no se documenta soporte multilingüe, lo que limita su uso en agentes en castellano u otros idiomas.
- Solo texto: las entradas multimodales (capturas PNG) se enrutan automáticamente al Tier-2; el modelo no procesa imágenes.
- Dependencia de hardware Apple: el formato MLX y las mediciones están ligados a Apple Silicon; no hay evidencia de funcionamiento en CUDA.
- Riesgo de alucinación/falsos negativos en ataques sutiles: la model card reconoce que el 0,6B "pierde hijacks financieros zero-shot sutiles"; los ataques evasivos o de dominio no visto pueden escapar.
- Umbrales sensibles: el escalado depende de `confidence < 0.97` o `p_attack >= 0.10`; ajustar mal estos umbrales altera el equilibrio entre FPR y ASR.
- Sesgos: no se documenta análisis de sesgos; al ser un clasificador de seguridad sobre tráfico de agentes, el riesgo principal es el sesgo de dominio (entrenado sobre AgentDojo y particiones propias).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3-0.6B-4bit conserva su propia licencia que debe verificarse.
- Datos de entrenamiento no públicos: no se detalla el dataset ni el número de tokens, lo que dificulta auditar la cobertura.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-nano-0.6b-v4
- Modelo base: https://huggingface.co/mlx-community/Qwen3-0.6B-4bit
- Repositorio y CLI: https://github.com/WellDunDun/checkhound
