# Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw

## Resumen

hydra-1-flash-Sushi-STQ-2.0bpw es un paquete cuantizado a 2,0 bits por peso (bpw) del modelo perplexity-ai/hydra-1-flash, publicado por Xylolabs. Hydra 1 Flash es un modelo de mezcla de expertos (MoE) de 321B parámetros totales desarrollado por Perplexity a partir de GLM-5.3-Flash, con 8 de 288 expertos activos por token y post-entrenado mediante aprendizaje por refuerzo asíncrono a gran escala para investigación web con agentes. El paquete STQ (Sushi STQ) reduce los pesos a 85,22 GB e incluye el drafter MTP de la capa 45, pensado para ejecutarse con el motor sushi en Macs Apple Silicon de 128 GB.

La relevancia de esta ficha radica en que permite ejecutar localmente, en hardware Apple Silicon, un modelo MoE de 321B especializado en investigación web multiagente (búsqueda web, ejecución de código en sandbox JavaScript, coordinación entre pares mediante un tablón de mensajes). El paquete alcanza un KL medio de 0,3773 respecto al checkpoint FP8/BF16 original y una coincidencia top-1 del 79,6 %, con licencia MIT igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (GLM-5.3-Flash), con drafter MTP en capa 45 |
| Parametros totales | 321B (modelo base Hydra 1 Flash) |
| Parametros activos | 8 de 288 expertos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ 2,0 bpw (formato Sushi, para Apple Silicon); el base usa FP8-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (pack Sushi, libreria `trellis`); 85,22 GB de pesos |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de zai-org/GLM-5.3-Flash: 321B parámetros totales, 288 expertos por capa y 8 activos por token. Sobre esa base, Perplexity aplicó post-entrenamiento con RL puro: LoRA de rango 32, CISPO con centrado top-k de puntuaciones, entrenamiento de esfuerzo mixto y modelado de latencia de ruta crítica más coste de herramientas, sin supervisión en los mensajes entre agentes. El entrenamiento consumió unos 212B tokens en 12.000 sandboxes sobre 1.000 GPUs NVIDIA GB300 durante aproximadamente 5 días.

El paquete de Xylolabs es una cuantización STQ de 2,0 bpw con formato Sushi, orientada a Apple Silicon (macOS 26.2 o posterior) y al motor sushi v1.11+. Incluye el drafter MTP de la capa 45 (decodificación especulativa). Según el autor, la cuantización por debajo de 4,5 bpw está destinada a entornos con memoria limitada.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Investigación web: búsqueda ejecutada por el propio agente y ejecución de código en sandbox JavaScript.
- Orquestación multiagente: pares que comparten pesos de política, se coordinan de forma asíncrona mediante un tablón de mensajes compartido y escalan a K=4, K=8 y K=16.
- Entrada de imagen y texto (pipeline image-text-to-text) para tareas vision-language.
- Modo de código (JavaScript Code Mode) mediante el harness de Perplexity (perplexityai/hydra).
- Compatibilidad con motores de inferencia OpenAI-compatible (vLLM, SGLang) para servir los pesos FP8-GPTQ.
- Evaluaciones de dominio legal y financiero (Vals AI Legal Research Bench v2 y Finance Agent v2.1).
- Idiomas soportados no disponibles.

## Casos de uso

- Investigación web automatizada: el modelo ejecuta búsquedas y código en sandbox dentro de una sesión de agente; su entrenamiento específico en investigación web lo hace adecuado para tareas de recopilación y síntesis de información con verificación por herramientas.
- Investigación legal asistida: según Vals AI Legal Research Bench v2, es el modelo abierto número uno en el benchmark (55,77 % a 0,09 USD frente al 47,60 % a 0,23 USD del base GLM-5.3-Flash), lo que lo hace apto para pipelines de revisión documental con recuperación externa.
- Análisis financiero con agentes: en Finance Agent v2.1 obtiene 63,52 % a 0,06 USD por tarea, útil en flujos que combinan consulta de datos y razonamiento multi-paso.
- Despliegue local en Apple Silicon: el pack de 85,22 GB permite servir texto e imágenes en Macs de 128 GB con sushi (v1.11+), sin depender de infraestructura en la nube.
- Sesiones multiagente en equipo: con K=4 peers en esfuerzo alto el autor reporta una recompensa media de 80,6 % (65,5 % con K=1) y latencia modelada de 69,3 minutos, adecuado para tareas paralelizables de investigación.
- Integración en pipelines de CI/dev con agentes de código: el harness CLI (hydra chat --peers 4 --allow-shell) permite lanzar sesiones interactivas con acceso a shell para tareas de análisis de código y automatización.
- Prototipado con endpoint OpenAI-compatible: se puede servir el modelo con vLLM o SGLang y apuntar la CLI de Hydra al endpoint local.

## Benchmarks y rendimiento

Fidelidad de la cuantización frente al checkpoint FP8/BF16 del upstream (medido en H200; KL más bajo es mejor):

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.0bpw | 85,22 GB | 0,3909 | 0,5316 | 0,2094 | 0,3773 | 79,6 % |

Resultados del modelo base hydra-1-flash (no del pack cuantizado):

| Benchmark | Resultado | Notas |
|---|---|---|
| WANDR (single-agent, K=1) | +35 puntos porcentuales sobre GLM-5.3-Flash con esfuerzo equivalente | Supera a Claude Sonnet 5.5 y empata con Opus 5.5 a menor coste por tarea |
| WANDR (multi-agent, K=4, esfuerzo alto) | 80,6 % recompensa media | Frente a 65,5 % con K=1; latencia modelada de 69,3 min frente a 97 min; generaliza zero-shot a K=8 y K=16 |
| Vals AI Legal Research Bench v2 | 55,77 % a 0,09 USD | Modelo abierto número uno a 16/12/2026; el base GLM-5.3-Flash obtiene 47,60 % a 0,23 USD |
| Vals AI Finance Agent v2.1 | 63,52 % a 0,06 USD | Frente a 60,59 % a 0,07 USD del base |

Los benchmarks de WANDR y Vals AI corresponden al modelo base sin cuantizar; el pack STQ no publica resultados de tareas, solo la fidelidad KL y top-1.

## Requisitos de hardware

- VRAM/RAM estimada: 85,22 GB de pesos (pack completo de 85,24 GB). La ficha de Xylolabs indica que está pensado para Macs Apple Silicon de 128 GB de memoria unificada; no hay cifras de VRAM para GPU CUDA en la información disponible.
- GPU recomendadas: el base FP8-GPTQ se puede servir con vLLM o SGLang en GPU CUDA; el pack Sushi está específicamente orientado a Apple Silicon. La medición de fidelidad se hizo en H200. No se dan recomendaciones concretas de GPU para el pack.
- Consumidor: cabe en Apple Silicon de 128 GB; no se indica compatibilidad con GPUs de consumo NVIDIA por el tamaño (85 GB de pesos).
- Despliegue: motor sushi (v1.11+, macOS 26.2+) para el pack; motores OpenAI-compatible (vLLM, SGLang) para el base FP8-GPTQ, conectable con la CLI de Hydra.
- Latencia y throughput: no disponibles. Solo hay latencia modelada del modelo base en WANDR (69,3 min a K=4, esfuerzo alto; 97 min a K=1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| hydra-1-flash-Sushi-STQ-2.0bpw | 321B totales, 8 de 288 activos (2,0 bpw) | no disponible | KL medio 0,3773; top-1 79,6 % frente a FP8/BF16 | MIT |
| perplexity-ai/hydra-1-flash (base FP8-GPTQ) | 321B totales, 8 de 288 activos | no disponible | Referencia de fidelidad | MIT |
| zai-org/GLM-5.3-Flash | Arquitectura declarada; parámetros totales no disponibles en la información | no disponible | Superado por Hydra en WANDR (>35 pp), Legal Research (47,60 % vs 55,77 %) y Finance Agent (60,59 % vs 63,52 %) | no disponible en esta ficha |
| Claude Sonnet 5.5 / Opus 5.5 | no disponibles | no disponible | Comparados en WANDR: Hydra supera a Sonnet 5.5 y empata con Opus 5.5 a menor coste | Propietaria |
| GPT-6.2 Sol | no disponible | no disponible | Incluido en las comparativas de Vals AI como referencia | Propietaria |

## Limitaciones y advertencias

- La cuantización de 2,0 bpw conlleva degradación mensurable: KL medio de 0,3773 y coincidencia top-1 del 79,6 % respecto al checkpoint FP8/BF16; pérdida de fiabilidad en tareas sensibles.
- El propio autor advierte que los paquetes por debajo de 4,5 bpw están destinados a entornos con memoria limitada (compromiso calidad/memoria).
- Riesgo de alucinación no cuantificado en esta ficha; el modelo está entrenado para tareas con búsqueda web y ejecución de código, por lo que el rendimiento baja sin herramientas de verificación.
- Idiomas soportados no disponibles; no hay garantía de cobertura multilingüe.
- Longitud de contexto no disponible.
- Restricción de plataforma: el pack Sushi requiere Apple Silicon, macOS 26.2+ y sushi v1.11+; no sirve directamente en GPUs CUDA.
- El harness oficial (CLI de Perplexity) admite `--allow-shell`, con el riesgo de ejecución de comandos que implica; hay que aislar el entorno.
- Sesgos conocidos no documentados en la información disponible.
- Licencia MIT (permite uso comercial), igual que el modelo original; revisar NOTICE del repositorio para atribuciones y términos adicionales.
- No hay likes ni resultados de tareas publicados para esta cuantización específica; la evidencia de rendimiento proviene del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/hydra-1-flash-Sushi-STQ-2.0bpw
- Modelo base: https://huggingface.co/perplexity-ai/hydra-1-flash
- Modelo origen de la arquitectura: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor Sushi: https://github.com/beamivalice/sushi
- Harness y CLI Hydra: https://github.com/perplexityai/hydra
- Informe técnico: https://r2cdn.perplexity.ai/research/perplexity-hydra-1.pdf
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/hydra-1-flash-sushi-stq-2.0bpw/
- Repositorio Tensix BFP-GPTQ (activos y logo): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (página del repo del pack)
- Vals AI Legal Research Bench: https://www.vals.ai/benchmarks/legal_research
- Vals AI Finance Agent v2.1: https://www.vals.ai/benchmarks/fabv2-1
