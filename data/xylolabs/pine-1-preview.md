# Xylolabs/Pine-1-Preview

## Resumen

Pine-1-Preview es un modelo multimodal de tipo MoE (mixture of experts) desarrollado por Xylolabs y afinado a partir de Qwen/Qwen4-35B-A3B. Con 35B de parametros totales y 3B activos (denominacion 35B-A3B), esta orientado a razonamiento, generacion de codigo y uso de herramientas (tool calling), con soporte nativo de vision y capacidades multilingues centradas en ingles y coreano.

El modelo emplea 40 capas hibridas, 256 expertos, una tabla de n-gram de 20B, un codificador de vision y MTP (multi-token prediction) nativo. Se publica bajo licencia Apache-2.0, lo que facilita su adopcion comercial, y cuenta con cuantizaciones GGUF y MLX (8-bit y 4-bit) en repositorios separados para despliegue en distintos entornos.

Su relevancia actual radica en que combina una arquitectura MoE eficiente (solo 3B parametros activos por token) con capacidades de razonamiento, codigo y vision, y ofrece un rendimiento competitivo en tareas de automatizacion y agentes frente a modelos similares de Qwen y Solar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (40 capas hibridas, 256 expertos, MTP nativo) |
| Parametros totales | 35B (56.823.261.843 parametros segun metadatos del Hub) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF; MLX 8-bit; MLX 4-bit |
| Idiomas soportados | Ingles, coreano |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 113.7 GB); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

Pine-1-Preview es un modelo MoE multimodal derivado por finetuning de Qwen/Qwen4-35B-A3B. Su arquitectura incluye 40 capas hibridas, 256 expertos, una tabla de n-gram de 20B y un codificador de vision que habilita el procesamiento de imagen y texto (pipeline image-text-to-text). Ademas, incorpora MTP (multi-token prediction) nativo, lo que puede favorecer la velocidad de decodificacion.

El modelo se ha afinado especificamente para razonamiento, programacion y uso de herramientas, con soporte de un modo de pensamiento ("thinking") configurable en niveles `low`, `high` y `off`. La model card indica parametros de muestreo recomendados: para thinking (`temp=0.6, top_p=0.95`) y para modo directo (`temp=0.7, top_p=0.80`). No se dispone de informacion publica detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento avanzado (modo thinking con niveles low y high).
- Generacion y evaluacion de codigo.
- Capacidades de vision: procesamiento de imagen y texto combinados (image-text-to-text).
- Soporte de tool calling / function calling.
- Soporte para agentes y razonamiento multi-paso.
- Multilingue: ingles y coreano.
- Modo de pensamiento configurable (thinking on/off) con parametros de muestreo especificos.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Asistentes de programacion en produccion: el modelo puede integrarse en flujos de desarrollo para generar, revisar y completar codigo, aprovechando su soporte de tool calling y su rendimiento en HumanEval+ (92.1%) y LiveCodeBench v6 (53.7%).
- Automatizacion de agentes con herramientas: su capacidad de function calling y razonamiento multi-paso lo hace adecuado para orquestar tareas encadenadas, como se refleja en los resultados de AutomationBench (26.7%).
- Atencion al cliente multilingue en ingles y coreano: permite gestionar conversaciones multi-turno con capacidad de vision si el usuario envia imagenes.
- Analisis de documentos con imagenes: al ser multimodal (image-text-to-text), puede extraer informacion de capturas, formularios o diagramas combinados con texto.
- Razonamiento matematico y cientifico: con resultados de 83.3% en AIME 2026 y 86.4% en GPQA Diamond, es util en asistencia para problemas tecnicos y academicos.
- Automatizacion de tareas sobre oficina y herramientas externas: su soporte de tool calling y su modo de pensamiento permiten planificar y ejecutar acciones sobre APIs y aplicaciones.
- Evaluacion de conocimiento en coreano: soporte nativo del idioma coreano para aplicaciones localizadas.

## Benchmarks y rendimiento

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 | 83.3% | 90.0% | 93.3% | 93.3% |
| GPQA Diamond | 86.4% | 86.9% | 80.3% | 85.1% |
| MMLU-Pro | 83.6% | 82.7% | 80.4% | 84.6% |
| SuperGPQA | 64.8% | 59.8% | 59.8% | 66.5% |
| LiveCodeBench v6 | 53.7% | 71.4% | 55.4% | 56.6% |
| HumanEval+ | 92.1% | 94.5% | 95.1% | 91.8% |
| IFEval (EN) | 90.4% | 96.3% | 86.7% | 89.6% |
| IFBench | 50.9% | 86.9% | 81.1% | 45.9% |
| CLIcK | 79.8% | 90.8% | 84.9% | 82.7% |
| KMMLU-Pro | 70.2% | 75.6% | 72.5% | 72.2% |
| KoBALT | 55.1% | 65.4% | 58.9% | 60.1% |
| AutomationBench (Zapier 60Q) | 26.7% | 13.3% | 1.7% | 46.7% |
| KoBALT-700 CJK Leak ↓ | 8.7% | 13.7% | 28.1% | 59.4% |

En la prueba de 2027 CSAT (358 preguntas de texto, sin imagenes, sobre 352.5 puntos): Solar 327.7, Qwen4 304.4, Mi:dm 303.7 y Pine-1-Preview 271.4. La model card indica correcciones posteriores en varios resultados (Revisión 2026-12-22 y 2026-12-24, incluyendo que LiveCodeBench de Preview baja de 57.7% a 53.7%).

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, el repo de pesos ocupa 113.7 GB, por lo que se requiere un entorno multi-GPU o con memoria unificada; las cuantizaciones GGUF y MLX (8-bit y 4-bit) en repositorios separados reducen el requisito de memoria, aunque no se especifican cifras exactas en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por tamano del modelo, se recomienda hardware de gama alta (varias GPU de gran memoria).
- Cabe en consumer GPU: no se especifica, y por el tamano de pesos en BF16 no cabe en una unica GPU de consumo; las versiones cuantizadas podrian ser mas viables en configuraciones de mayor memoria.
- Opciones de despliegue: vLLM 0.36.0, nightly o Transformers 5.27 (la model card indica `vllm serve Xylolabs/Pine-1-Preview --trust-remote-code --dtype bfloat16`). Tambien existen versiones GGUF y MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pine-1-Preview | 35B-A3B | no disponible | MMLU-Pro 83.6%, HumanEval+ 92.1%, AIME 2026 83.3% | Apache-2.0 | Hugging Face (Xylolabs/Pine-1-Preview) |
| Solar Mini 4.5 | 34B-A3B | no disponible | MMLU-Pro 82.7%, HumanEval+ 94.5%, AIME 2026 90.0% | no disponible | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | MMLU-Pro 80.4%, HumanEval+ 95.1%, AIME 2026 93.3% | no disponible | no disponible |
| Qwen4-35B-A3B | 35B-A3B | no disponible | MMLU-Pro 84.6%, HumanEval+ 91.8%, AIME 2026 93.3% | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas limitados a ingles y coreano; no se garantiza un buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinacion propio de los modelos de lenguaje; la model card no incluye evaluaciones especificas de fiabilidad factual.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que dificulta valorar usos con contexto extenso.
- En la comparativa, Pine-1-Preview queda por debajo de Solar Mini 4.5, Mi:dm K 3.0 Pro y Qwen4 en varios benchmarks de codigo y matematicas (LiveCodeBench v6, AIME 2026, CLIcK).
- La model card incluye correcciones de resultados en fechas recientes (2026-12-22 y 2026-12-24), lo que sugiere que las cifras pueden cambiar.
- El modelo se encuentra en fase "Preview", por lo que su comportamiento y resultados pueden no estar definitivamente consolidados.
- Requiere `trust-remote-code` y versiones especificas de vLLM o Transformers, lo que anade requisitos de compatibilidad en produccion.
- La licencia Apache-2.0 permite uso comercial, pero deben tenerse en cuenta las condiciones de la licencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview
- Version GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Version MLX 8-bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://xylolabs.com/en/
- Benchmarks detallados (BENCHMARKS.md): https://huggingface.co/Xylolabs/Pine-1-Preview/blob/main/BENCHMARKS.md
