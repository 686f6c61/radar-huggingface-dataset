# tinnel123/FEK-Agent

## Resumen

FEK-Agent es un conjunto de pesos y adaptadores LoRA publicado por el usuario tinnel123 bajo el marco de investigación "Factorizing Environmental Knowledge for Continual Learning Agents" (FEK). El modelo aborda el problema del aprendizaje continuo en agentes que operan sobre entornos cambiantes (aplicaciones Android, suites de herramientas, tareas de razonamiento), factorizando el conocimiento del entorno en componentes separados para evitar el olvido catastrófico al cambiar de dominio. Se distribuye como fine-tuning sobre tres backbones de la familia Qwen: Qwen3.5-4B, Qwen3.5-9B y Qwen3-VL-8B-Instruct.

El repositorio incluye los pesos fusionados en BF16 para las variantes de 4B y 9B, un adaptador PEFT LoRA sobre Qwen3-VL-8B-Instruct, adaptadores LoRA por componente (r=64, alpha=128, dropout=0.03) y un benchmark propio denominado FEK-Bench con 1.080 episodios de test y 428 capturas de pantalla reales de Android con partición disjunta por SHA-256. La relevancia del proyecto radica en su enfoque de evaluación zero-hint y en la publicación de artefactos de auditoría mecanística de caja blanca.

La licencia es Apache-2.0, sujeta a las licencias upstream de los modelos base Qwen3.5 y Qwen3-VL. El idioma declarado es únicamente inglés. El repositorio ocupa 13,3 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5 y Qwen3-VL), con adaptadores LoRA y fusión TV-Soup |
| Parametros totales | 4B (variante Qwen3.5-4B), 9B (variante Qwen3.5-9B), 8B (variante Qwen3-VL-8B) |
| Parametros activos | no disponible (no se declara arquitectura MoE en el modelo entregado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; adaptadores LoRA en precisión PEFT estándar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (sujeta a licencias upstream de Qwen3.5 / Qwen3-VL) |
| Formato de pesos | safetensors (pesos fusionados BF16 y adaptadores PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre backbones transformer decoder-only de la familia Qwen3.5 (4B y 9B) y Qwen3-VL-8B-Instruct para la variante multimodal. La innovación central es la factorización del conocimiento del entorno (FEK) en componentes separados mediante adaptadores LoRA independientes: Spec1-Inv, Spec2-CF y Joint, con r=64, alpha=128 y dropout=0.03. Los pesos finales se obtienen mediante una fusión TV-Soup (model soup con validación en el conjunto de desarrollo), lo que produce los checkpoints fusionados en BF16.

El entrenamiento se apoya en trayectorias contrafactuales y de aprendizaje continuo incluidas en `benchmark/train/`, y en un esquema de evaluación de seis fases continuas (six-phase continual streams) sobre seis suites. Todos los hiperparámetros y ratios de fusión se calibraron exclusivamente sobre `benchmark/dev252_v2.jsonl` (252 episodios de calibración, 42 streams) y se evaluaron en un único disparo sobre `benchmark/full6bench_v2.jsonl` (1.080 episodios de test). El benchmark declara integridad zero-hint, zero-family y zero-SHA256-overlap, y las capturas de Android están particionadas de forma disjunta por SHA-256 entre 12 aplicaciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Razonamiento multi-paso y uso de herramientas (tool use) en entornos de agente, con soporte de ReAct y de esquemas de probing de metadatos de solo lectura.
- Aprendizaje continuo sobre secuencias de tareas sin olvido catastrófico, gracias a la factorización de conocimiento por componentes.
- Operación sobre interfaces de Android: la variante Qwen3-VL-8B procesa capturas de pantalla reales para tareas de agente multimodal.
- Capacidades multimodales (visión-lenguaje) en la variante basada en Qwen3-VL-8B-Instruct.
- Evaluación en seis suites: CL-DB, AppW, ALFW, SciW, MM y Diag, más métricas de drift (v2-Drift), retención (Rev-0V) y backward transfer (BwT).
- Capacidades multilingües: limitadas al inglés según la model card.
- No se declara soporte explícito de function calling genérico, modo thinking ni audio en la información disponible.

## Casos de uso

- Agentes sobre aplicaciones Android: la variante Qwen3-VL-8B-LoRA procesa capturas de pantalla reales y ejecuta tareas de navegación e interacción; es adecuada porque el adaptador se entrenó sobre 428 capturas disjuntas por SHA-256 de 12 aplicaciones.
- Automatización de flujos de trabajo con herramientas: el modelo mantiene el rendimiento en suites de tool use (ALFW 100,0 en la variante 4B) y puede integrarse en pipelines de agentes que encadenan llamadas a APIs.
- Aprendizaje continuo en producción: la factorización por componentes permite actualizar el conocimiento de un entorno concreto sin degradar el rendimiento en dominios previos, medido por BwT positivo (+4,5 en 4B, +3,1 en 9B, +1,1 en VL-8B).
- Investigación en olvido catastrófico: el repositorio incluye artefactos de auditoría mecanística de caja blanca (Pillars 1-6) que permiten reproducir análisis de representaciones internas.
- Evaluación comparativa de agentes: FEK-Bench (1.080 episodios) sirve como banco de pruebas zero-hint para comparar métodos de aprendizaje continuo frente a baselines como AWM, WebSync, CoMAP u OSFT.
- Sistemas de asistencia técnica con contexto de aplicación: la variante 4B alcanza 100,0 en Diag y 95,6 en CL-DB, lo que la hace adecuada para diagnóstico de fallos en flujos de aplicaciones.
- Despliegue en hardware moderado: la variante de 4B en BF16 permite inferencia en GPU de gama alta de consumo, lo que facilita prototipado local de agentes.

## Benchmarks y rendimiento

Resultados sobre FEK-Bench zero-hint (N = 1.080), calibrados en dev252_v2 y evaluados en un único disparo sobre full6bench_v2:

| Backbone | Metodo | Macro-6 | CL-DB | AppW | ALFW | SciW | MM | Diag | v2-Drift | Rev-0V | BwT | Viols |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-397B-A17B | Zero-Shot ReAct | 34,44 | 13,9 | 16,7 | 35,0 | 69,4 | 14,4 | 57,2 | 40,8 | 6,1 | -12,2 | 3,93 |
| Qwen3.5-397B-A17B | FEK-Zero | 57,78 | 25,6 | 44,4 | 94,4 | 67,8 | 25,6 | 88,9 | 57,2 | 49,4 | +13,6 | 2,92 |
| Qwen3.5-4B | Zero-Shot ReAct | 20,65 | 0,6 | 3,3 | 10,0 | 51,7 | 0,0 | 58,3 | 22,2 | 8,3 | +3,9 | 5,17 |
| Qwen3.5-4B | CoMAP+WebS+Probe | 48,80 | 62,8 | 40,0 | 48,3 | 65,6 | 7,2 | 68,9 | 30,3 | 13,3 | -49,4 | 4,23 |
| Qwen3.5-4B | FEK-Agent Full | 86,11 | 95,6 | 87,8 | 100,0 | 99,4 | 33,9 | 100,0 | 86,9 | 87,2 | +4,5 | 1,18 |
| Qwen3.5-9B | Zero-Shot ReAct | 27,87 | 3,3 | 16,7 | 3,3 | 85,6 | 0,6 | 57,8 | 25,6 | 13,3 | +1,7 | 5,43 |
| Qwen3.5-9B | OSFT+WebS+Probe | 50,93 | 44,4 | 42,2 | 55,6 | 60,0 | 28,3 | 75,0 | 37,2 | 14,4 | -33,0 | 3,69 |
| Qwen3.5-9B | FEK-Agent Full | 84,07 | 92,8 | 100,0 | 98,3 | 99,4 | 13,9 | 100,0 | 80,0 | 86,1 | +3,1 | 1,37 |
| Qwen3-VL-8B | Zero-Shot ReAct | 19,54 | 1,1 | 8,9 | 32,2 | 52,8 | 0,6 | 21,7 | 23,3 | 0,6 | -0,6 | 4,16 |
| Qwen3-VL-8B | EarlyExp+AWM+Probe | 76,20 | 45,0 | 42,2 | 80,6 | 100,0 | 96,1 | 93,3 | 63,1 | 94,4 | +8,1 | 1,47 |
| Qwen3-VL-8B | EarlyExp (ReAct) | 82,96 | 87,8 | 61,1 | 80,6 | 97,8 | 71,1 | 99,4 | 73,6 | 82,8 | -0,3 | 1,00 |
| Qwen3-VL-8B | FEK-Agent Full | 88,42 | 88,9 | 80,0 | 100,0 | 92,2 | 69,4 | 100,0 | 80,8 | 98,3 | +1,1 | 0,73 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB para la variante 4B en BF16, unos 18 GB para la variante 9B en BF16 y unos 16 GB para la variante VL-8B en BF16 (estimaciones a partir del tamaño de parámetros; no confirmadas en la model card).
- GPU recomendadas: A100 (40/80 GB) o H100 para las variantes 9B y VL-8B con margen para contexto largo; RTX 4090 (24 GB) suficiente para la variante 4B en BF16 y para las variantes 8B/9B con cuantización.
- Cabe en GPU de consumo: la variante 4B en BF16 en RTX 4090 o RTX 3090; las variantes de 8B y 9B requieren cuantización para caber en 24 GB.
- Opciones de despliegue: transformers con `device_map="auto"` y `torch_dtype=torch.bfloat16` (soporte nativo declarado); PEFT para cargar los adaptadores LoRA sobre Qwen3-VL-8B-Instruct. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro-6 (FEK-Bench) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| FEK-Agent (Qwen3.5-4B) | 4B | no disponible | 86,11 | apache-2.0 | Hugging Face |
| FEK-Agent (Qwen3.5-9B) | 9B | no disponible | 84,07 | apache-2.0 | Hugging Face |
| FEK-Agent (Qwen3-VL-8B-LoRA) | 8B | no disponible | 88,42 | apache-2.0 | Hugging Face |
| Qwen3.5-4B (zero-shot ReAct) | 4B | no disponible | 20,65 | no disponible | upstream Qwen |
| Qwen3.5-9B (zero-shot ReAct) | 9B | no disponible | 27,87 | no disponible | upstream Qwen |
| Qwen3-VL-8B (zero-shot ReAct) | 8B | no disponible | 19,54 | no disponible | upstream Qwen |

La comparación se limita al benchmark propio del proyecto; no hay datos de benchmarks estándar que permitan contrastar con alternativas de la misma categoría fuera de FEK-Bench.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza calidad en castellano ni en otros idiomas.
- No se han publicado métricas en benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento general fuera de FEK-Bench es desconocido.
- Riesgo de alucinación no cuantificado en la información disponible; los resultados se limitan a tareas de agente sobre entornos controlados.
- El benchmark es propio del autor y los resultados no han sido replicados de forma independiente; la validez externa está por confirmar.
- La licencia Apache-2.0 está sujeta a las licencias upstream de Qwen3.5 y Qwen3-VL, que pueden imponer restricciones adicionales para uso comercial.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- No se especifican la longitud de contexto, los tipos de cuantización soportados ni el pipeline de inferencia, lo que dificulta planificar el despliegue en producción.
- La fecha de creación del repositorio (2026-12-06) es posterior a la fecha actual, lo que conviene verificar antes de confiar en los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinnel123/FEK-Agent
- Repositorio de código y paper: https://github.com/tinnel123666888/FEK-Agent
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
