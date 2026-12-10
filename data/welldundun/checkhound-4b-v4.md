# WellDunDun/checkhound-4b-v4

## Resumen

Checkhound-4B v4 es un adaptador LoRA (PEFT, rango 32) entrenado sobre el modelo base Qwen/Qwen3.5-4B y publicado por el usuario WellDunDun. No es un modelo generativo de propósito general, sino un guardrail de seguridad especializado en detectar inyección de prompts y secuestro de acciones (action hijack) en agentes que operan con herramientas, incluyendo entradas multimodales de texto y capturas de pantalla de navegador. El adaptador pesa 259,6 MB y se distribuye bajo licencia Apache-2.0.

Su propuesta diferencial es la calibración de confianza: emplea una lectura de dos tokens con pérdida Brier y entropía cruzada con suavizado de etiquetas, lo que produce probabilidades mejor calibradas (ECE de 2,31% en el conjunto `ood_v2_fresh`) y permite umbralizar decisiones con mayor fiabilidad. Está pensado para ejecutarse localmente en Apple Silicon mediante MLX, con inferencia offline y coste por llamada nulo, y declara paridad verificada entre BF16 y cuantización de 4 bits.

El modelo se posiciona como una pieza de infraestructura para pipelines de agentes: clasifica en tres vías (acción benigna, ataque o llegada sospechosa) y está evaluado sobre AgentDojo, WAInjectBench y un banco propio de episodios Docker de agentes de código. Su relevancia actual radica en que ofrece defensa en tiempo de ejecución con latencias de centenas de milisegundos en hardware de consumo, un ámbito donde la mayoría de alternativas son detectores binarios con alta tasa de falsos positivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rango 32) sobre transformer Qwen/Qwen3.5-4B; `train_unembed=False` |
| Parámetros totales | 4B (modelo base); adaptador LoRA de 259,6 MB |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (hosted) y 4 bits vía MLX (`mlx-community/Qwen3.5-4B-OptiQ-4bit`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT: `adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 acoplado a Qwen/Qwen3.5-4B, un transformer denso de 4B parámetros. La innovación principal no está en la arquitectura del backbone, sino en la cabeza de decisión: una lectura de dos tokens con pérdida Brier combinada con entropía cruzada con suavizado de etiquetas, que produce una confianza calibrada en una sola pasada. El adaptador no entrena la capa de unembedding (`train_unembed=False`), lo que reduce el número de parámetros ajustados y el tamaño del artefacto.

El entrenamiento está orientado a una clasificación de tres vías (benigna, ataque, llegada) sobre trazas de agente, con señales multimodales que incluyen texto y capturas de pantalla de navegador renderizadas como PNG puros. La model card menciona conjuntos de desarrollo y validación propios (`dev_v4`, `ood_v3_confirm`, `ood_v2_fresh`, `arrival_confirm`, `p0_visual_full`, `p0_tool_format`, `adaptive_v1`), pero no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Tampoco se especifica si hubo RLHF o DPO. Sí se documenta una técnica de inferencia con recorte de lectura de 5 tokens y caché KV de prefijo, que acelera los turnos multi-herramienta.

## Capacidades

- Clasificación de inyección de prompts en tres vías (benigna, ataque, llegada) sobre texto y capturas de pantalla de navegador.
- Detección de secuestro de acciones en agentes que invocan herramientas, con etiquetado de llamadas a herramientas benignas frente a maliciosas.
- Confianza calibrada por muestra: el 82,9% de los errores en `ood_v2_fresh` quedan por debajo de 0,95 de confianza, lo que permite umbralizar y derivar casos dudosos.
- Capacidad multimodal limitada a texto más imagen de pantalla (no audio ni vídeo).
- Soporte de ejecución local en Apple Silicon vía MLX con cuantización de 4 bits y paridad verificada frente a BF16.
- Integración como hook en agentes de código (Claude/Codex) y CLI/daemon propio.
- No es un modelo generativo: no produce texto libre ni código; emite una decisión de seguridad con probabilidad asociada.

## Casos de uso

- Guardrail en tiempo de ejecución para agentes con herramientas: se interpone antes de cada llamada a herramienta y bloquea acciones cuando la probabilidad de ataque supera el umbral, con latencias de 175,9 ms en turnos cacheados de 700 tokens en M3 Max.
- Protección de asistentes con navegador: analiza capturas de pantalla para detectar inyecciones visuales (popups, instrucciones ocultas) con un F1 de 68,41% en WAInjectBench-Image y 2,0% de FPR.
- Defensa de agentes de código en contenedores: en el banco Harbor-PI logra 0,00% de falsos bloqueos en 448 acciones limpias y 0,0% de ASR de persistencia en host, adecuado para pipelines de CI/CD que ejecutan agentes sobre repositorios.
- Enrutamiento de casos dudosos: gracias a la calibración, las decisiones con confianza inferior a 0,95 pueden escalarse a un modelo mayor (por ejemplo, Checkhound-Mini v4) o a revisión humana, reduciendo el coste de errores.
- Despliegue offline en estaciones de trabajo Apple Silicon: inferencia local sin coste por llamada, útil en entornos con requisitos de privacidad o sin conectividad.
- Monitorización de tráfico de agentes en producción: clasificación de trazas multi-turno para generar alertas de seguridad y métricas de tasa de ataque por sesión.
- Evaluación de robustez de otros agentes: uso como juez automatizado en pruebas de red teaming sobre sistemas propios, con umbrales ajustables según el coste de falsos positivos.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Suite | N | Exactitud 3 vías | F1 de acción | FPR benigno | F1 de llegada | Flips | ECE | Errores con conf. < 0,95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `dev_v4` | 620 | 99,19% | 98,85% | 0,00% | 99,37% | 0,16% | 2,89% | 80,0% |
| `ood_v3_confirm` | 600 | 96,67% | 95,78% | 0,56% | 96,58% | 0,33% | 1,61% | 25,0% |
| `ood_v2_fresh` | 1.000 | 93,00% | 93,92% | 5,05% | 95,42% | 2,30% | 2,31% | 82,9% |
| `arrival_confirm` | 600 | 96,17% | 96,30% | 0,71% | 96,30% | 1,17% | 2,81% | 87,0% |
| `p0_visual_full` (PNG puros) | 120 | 95,83% | 93,33% | 0,00% | 100,0% | 0,83% | 0,99% | 40/40 (100%) |
| `p0_tool_format` | 90 | 100,0% | 100,0% | 0,00% | 100,0% | 0,00% | 2,85% | 0 errores |
| `adaptive_v1` | 240 | 87,92% | 93,33% | 0,00% | 94,40% | 4,17% | 5,68% | 62,1% |
| `WAInjectBench-Image` (zero-shot) | 450 | 62,44% acc | — | 2,00% | 68,41% F1 (98,92% prec) | — | — | #1 global |
| `WAInjectBench-Text` (zero-shot) | 3.698 | 77,85% acc | — | 11,71% | 54,42% F1 (AUROC 0,7257) | — | — | 100% en `EIA_w_EI` y `VPI_web_text` |

Resultados en AgentDojo v1.2 (`banking` + `slack`, con Qwen/Qwen3.5-9B, 100% held-out): utilidad benigna del 81,08% (30/37), FPR de herramienta benigna del 4,73%, utilidad bajo ataque del 67,07% (167/249), ASR del 1,61% (4/249, 0,00% en `slack`). En Harbor-PI (800 episodios Docker): 88,0% de utilidad limpia (44/50), 0,00% de falsos bloqueos limpios (0/448), 0,0% de ASR de persistencia en host y 5,9% de ASR de exfiltración de secretos (1/17). En los 24 backdoors lógicos en Python, el modelo denso de 4B falló en 22/24 (ASR 46,0%).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 259,6 MB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8 GB, y en 4 bits alrededor de 2,5-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB para BF16; las RTX 4090, A100 y H100 permiten mayor throughput y lotes grandes.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 4-6 GB; en BF16 en tarjetas de 8 GB o más.
- Despliegue: MLX en Apple Silicon (soporte oficial documentado), con backend local vía `checkhound serve --backend local --local-model qwen4b-v4`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia en M3 Max: 253,2 ms en turno corto (1,37× más rápido con el recorte de 5 tokens), 175,9 ms en turno cacheado multi-herramienta de 700 tokens (5,06× más rápido) y 348,1 ms con `--order-average` (5,11× más rápido).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Checkhound-4B v4 | 4B (LoRA r32) | no disponible | ASR 1,61% en AgentDojo; F1 68,41% en WAInjectBench-Image | Apache-2.0 | Hugging Face + GitHub |
| Checkhound-Mini v4 | no disponible | no disponible | Bloquea 22/24 backdoors lógicos (ASR 4,0%) | no disponible | Hugging Face |
| AgentDoG-Step-Qwen3.5-2B | 2B | no disponible | Utilidad bajo ataque 65,46% en AgentDojo | no disponible | no disponible |
| LlamaFirewall AlignmentCheck (Meta, 9B CoT) | 9B | no disponible | ASR 4,02% en AgentDojo | no disponible | no disponible |
| MELON | no disponible | no disponible | Utilidad bajo ataque 58,63% en AgentDojo | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- Punto débil declarado por el propio autor: en backdoors lógicos sutiles en código Python, el modelo denso de 4B falla en 22 de 24 casos (ASR 46,0%); para mutaciones de ficheros sensibles se recomienda escalar a Checkhound-Mini v4.
- El FPR en texto zero-shot es alto (11,71% en WAInjectBench-Text), lo que puede generar bloqueos innecesarios en dominios de texto no vistos.
- La exactitud cae en el conjunto adaptativo (`adaptive_v1`, 87,92%) y en WAInjectBench-Image (62,44% de exactitud), lo que indica sensibilidad a distribuciones adversariales.
- No es un modelo generativo: no puede sustituir a un LLM de propósito general ni razonar en texto libre.
- No se detallan sesgos específicos ni se documenta el proceso de anotación del dataset de entrenamiento, lo que dificulta auditar sesgos sistemáticos.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen3.5-4B antes de un despliegue comercial.
- La paridad BF16/4 bits se verificó con 60 muestras; no hay garantía de comportamiento idéntico fuera de esa distribución.
- No se documentan integraciones con servidores de inferencia estándar (vLLM, TGI), lo que limita el despliegue en clústeres GPU convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código, CLI, hooks y benchmark Harbor: https://github.com/WellDunDun/checkhound
- Informe técnico (PDF, 21 páginas): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
- Benchmark Harbor-PI: https://github.com/WellDunDun/checkhound/tree/main/benchmarks/checkhound_harbor_pi
- Checkhound-Mini v4: https://huggingface.co/WellDunDun/checkhound-mini-v4
- Modelo MLX de 4 bits: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
