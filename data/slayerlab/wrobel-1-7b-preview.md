# SlayerLab/Wrobel-1.7B-Preview

## Resumen

Wróbel-1.7B-Preview es un modelo de lenguaje base bilingüe (polaco/inglés) desarrollado por SlayerLab, derivado de LiquidAI/LFM3-1.7B-Base mediante entrenamiento continuado (CPT) de parámetros completos sobre 1.000 millones de tokens. El modelo resuelve el problema de adaptar un modelo base predominantemente anglosajón a un idioma de recursos medios como el polaco, manteniendo al mismo tiempo el rendimiento en inglés mediante una estrategia de replay 50/50.

Con 1.728.801.536 parámetros (1,73B) y una arquitectura híbrida Liquid Foundation Model (LFM3) de 24 capas —combinando 13 convoluciones cortas con compuerta, 5 capas de atención de ventana deslizante y 6 de atención global—, el modelo emplea un vocabulario de 128.000 tokens y un esquema de cooldown WSD (Warmup-Stable-Decay) con coseno lento de 2e-5 a 1e-6. Es relevante ahora porque demuestra que un CPT bien diseñado con cooldown WSD mejora simultáneamente el idioma objetivo (MultiBLiMP-PL +5,26 pp) y retiene o mejora el inglés en 8 de 11 benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 híbrida: 24 capas (13 convoluciones cortas con compuerta, 5 atención de ventana deslizante, 6 atención global) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base y aplica un CPT de parámetros completos sobre 1.000 millones de tokens con una proporción 50% polaco / 50% inglés de replay. La mezcla de datos polacos se compone de polish-dynaword (49%) y technika-i-nauka (1%); la parte inglesa incluye fineweb-edu (30%), dolmino STEM/Math/Code (15%) y english-technical-1b (5%). El entrenamiento se ejecutó en 1× NVIDIA H200 SXM con FP32 master + BF16 + FA3, alcanzando 43,5k–44,7k tok/s con micro=8 y 262.144 tokens por paso.

La innovación técnica destacable es el cooldown WSD con coseno lento (2e-5 → 1e-6) entre los 754,2M y los 1.000M de tokens: el checkpoint final mejora 9 de 11 benchmarks respecto al checkpoint plateau, incluyendo MultiBLiMP-PL (+0,83 pp), ARC-Challenge (+0,68 pp) y MedMCQA (+1,13 pp). El vocabulario de 128.000 tokens del tokenizador LFM3 se mantiene sin cambios.

## Capacidades

- Generación de texto en polaco e inglés como modelo base (no ajustado con instrucciones).
- Adaptación mejorada al polaco: MultiBLiMP-PL sube de 89,15% a 94,41% (+5,26 pp) sin saturarse a lo largo de 1.000M de tokens.
- Retención de inglés: 8 de 11 benchmarks CodeSOTA mejoran sobre el base (ARC-Challenge +1,11 pp, Social IQa +1,28 pp, BLiMP +1,21 pp, PIQA +0,76 pp, ARC-Easy +0,72 pp, MedMCQA +0,12 pp, WikiText-2 -0,015).
- Razonamiento de sentido común y comprensión lectora evaluados en Social IQa, PIQA, ARC-Easy y ARC-Challenge.
- Conocimiento STEM y médico evaluado en MedMCQA.
- Capacidad multilingüe limitada al par polaco/inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Fine-tuning posterior en polaco: el modelo sirve como punto de partida para SFT o DPO en tareas polacas (atención al cliente, resumen, clasificación), con la ventaja de un MultiBLiMP-PL de 94,41% que reduce el coste de adaptación lingüística.
- Generación de texto bilingüe en producción: al ser un modelo base, se integraría en pipelines de continuación de texto o en un sistema con prompts estructurados para tareas de redacción técnica en polaco e inglés.
- Procesamiento de documentación técnica polaca: la mezcla de datos incluye technika-i-nauka, lo que favorece la generación de texto técnico y científico en polaco.
- Investigación en entrenamiento continuado: el modelo y sus scripts (Fabryka-AI/fabryka-experiments) sirven como referencia reproducible de CPT bilingüe con cooldown WSD sobre arquitecturas LFM3.
- Evaluación lingüística comparativa: útil como baseline para medir degradación de inglés al adaptar a idiomas de recursos medios, gracias a su suite CodeSOTA documentada.
- Despliegue en entornos con recursos limitados: con 1,73B parámetros y pesos safetensors de ~3,5 GB en el repo, es viable en GPU de consumo para inferencia en lote o prototipado.
- Educación y asistencia en inglés: los benchmarks de comprensión (ARC, PIQA, Social IQa) respaldan su uso en tareas de respuesta a preguntas y razonamiento básico.

## Benchmarks y rendimiento

Resultados CodeSOTA en FP32 según la model card:

| Benchmark | Base (Step 0) | 754.2M Plateau | 1.00B WSD (Default) | Delta vs Base |
|---|---|---|---|---|
| MultiBLiMP-PL | 89,15% | 93,58% | 94,41% | +5,26 pp |
| Social IQa | 42,73% | 43,71% | 44,01% | +1,28 pp |
| BLiMP (EN) | 79,30% | 80,39% | 80,51% | +1,21 pp |
| ARC-Challenge | no disponible en el extracto | no disponible | no disponible | +1,11 pp |
| PIQA | no disponible en el extracto | no disponible | no disponible | +0,76 pp |
| ARC-Easy | no disponible en el extracto | no disponible | no disponible | +0,72 pp |
| MedMCQA | no disponible en el extracto | no disponible | no disponible | +0,12 pp |
| WikiText-2 | no disponible en el extracto | no disponible | no disponible | -0,015 |

Nota: la model card proporcionada está truncada; las filas marcadas como "no disponible en el extracto" figuran con delta pero sin valores absolutos en la información disponible. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 1,73B en BF16 requiere del orden de 3,5 GB de pesos, aunque este dato no está confirmado en la documentación.
- GPU de entrenamiento documentada: 1× NVIDIA H200 SXM (FP32 master + BF16 + FA3), 43,5k–44,7k tok/s con micro=8 y 262.144 tokens por paso.
- GPU recomendadas para inferencia: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: transformers con custom_code (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput de inferencia: no disponibles; solo se reporta throughput de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento relevante |
|---|---|---|---|---|---|
| Wróbel-1.7B-Preview | 1,73B | no disponible | pl, en | LFM Open License v1.0 | MultiBLiMP-PL 94,41%; BLiMP EN 80,51% |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | en (principalmente) | LFM Open License v1.0 | MultiBLiMP-PL 89,15%; BLiMP EN 79,30% |
| Alternativas de ~1,7B bilingües PL/EN | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base muestra la ganancia del CPT: +5,26 pp en MultiBLiMP-PL y +1,21 pp en BLiMP inglés, sin coste apreciable en WikiText-2 (-0,015). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint base preview, no ajustado con instrucciones: no se debe esperar comportamiento conversacional fiable sin SFT/RLHF posterior.
- Sesgos conocidos: no documentados en la información disponible; el entrenamiento con fineweb-edu y polish-dynaword puede heredar sesgos de esos corpus.
- Riesgo de alucinación: inherente a un modelo base de 1,73B; no se reportan evaluaciones de factualidad.
- Cobertura lingüística restringida a polaco e inglés; el rendimiento en otros idiomas no está evaluado.
- Longitud de contexto no documentada en la información disponible, lo que limita planificar casos de uso con ventanas largas.
- Restricciones de licencia: LFM Open License v1.0 (license: other); es necesario revisar los términos del fichero LICENSE antes de uso comercial.
- El modelo requiere custom_code en transformers, lo que puede complicar el despliegue en entornos con librerías restringidas.
- Estado preview: sin garantías de estabilidad ni de soporte a largo plazo.
- Los benchmarks publicados están en FP32; el rendimiento en cuantizaciones no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Scripts de entrenamiento: https://github.com/Fabryka-AI/fabryka-experiments/tree/main/projects/lfm3/lfm3-1.7b-cpt-pl-en/scripts
- Licencia: https://huggingface.co/SlayerLab/Wrobel-1.7B-Preview/blob/main/LICENSE
