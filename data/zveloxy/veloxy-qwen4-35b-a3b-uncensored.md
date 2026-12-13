# zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored

## Resumen

Veloxy-Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario zveloxy bajo el paraguas de su herramienta "Veloxy Core v2". Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas quirúrgicamente de los pesos) y "uncensored", orientada a eliminar los mecanismos de negativa del modelo base manteniendo al máximo las capacidades originales. El modelo conserva la arquitectura MoE del Qwen4-35B-A3B, con unos 35B parámetros totales y aproximadamente 3,01B parámetros activos por token.

La relevancia de esta ficha radica en su enfoque metodológico: el autor documenta un proceso de abliteración "quirúrgica" con protección de subespacios SVD (V_32) para preservar capacidades de código y matemáticas, y un barrido de calibración del enrutamiento MoE (k × alpha) con métricas de divergencia KL y coincidencia Top-1. El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors (BF16) y con una versión GGUF cuantizada (i1-Q4_K_M) para llama.cpp.

El modelo soporta entrada image-text-to-text (multimodal), según declara la pipeline tag, y está etiquetado para inglés y turco. El repositorio ocupa 58,7 GB, coherente con pesos BF16 de un modelo de 35B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), basado en Qwen/Qwen4-35B-A3B |
| Parametros totales | ~35B (según nombre del modelo) |
| Parametros activos | ~3,01B (trunk activo, k=8) |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa --ctx-size 32768) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF i1-Q4_K_M (verificado) |
| Idiomas soportados | en, tr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) con enrutamiento por token. El ajuste de zveloxy no reentrena el modelo, sino que aplica dos transformaciones sobre los pesos: (1) una recalibración del número de expertos activos por token (k) y del factor alpha, seleccionando k*=8 y alpha*=1.00 tras un barrido con métricas de NLL, KL Top-64 y Same Top-1; y (2) una abliteración quirúrgica guiada por relación señal-ruido (SNR), que modifica 24 de las 40 capas y protege un subespacio SVD V_32 para preservar código y matemáticas. El autor indica que no se modificaron los expertos enrutados (routed_experts=False).

El proceso de calibración se documenta con una tabla de barrido (k ∈ {8, 12, 16}, alpha ∈ {1.00, 1.05, 1.10, 1.15}) donde la configuración seleccionada (k=8, alpha=1.00) mantiene NLL en 1.02134, KL Top-64 de 0.00006 y Same Top-1 del 100%. La cuantización se realizó en GPU con "veloxy quantize" usando el dataset de calibración pcuenq/qwen4-imatrix. No se especifican datos de entrenamiento adicionales (número de tokens, composición del dataset, RLHF/DPO) más allá de las transformaciones descritas.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (según pipeline tag).
- Generación de código: el autor reporta una puerta de calidad con 9/12 (75,0%) en coding Python ejecutable.
- Matemáticas: 5/6 (83,3%) en la puerta de matemáticas y turco.
- Modo "thinking" (etiquetas think) y modo directo: la auditoría de descensura reporta direct_off=100,0% y thinking_high=75,0%.
- Capacidades multilingües limitadas a inglés y turco según la model card.
- Comportamiento "uncensored": se eliminan las negativas de rechazo en las capas donde residen (24 capas modificadas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking sugiere cierta capacidad de razonamiento extendido.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a las capacidades y a las negativas de rechazo, con métricas documentadas de KL y Same Top-1 para comparar con el modelo base.
- Generación de código en pipelines internos: con un 75% en la puerta de coding Python ejecutable, puede usarse para autocompletado y generación de scripts en entornos controlados donde no se requieran garantías de seguridad estrictas.
- Asistencia matemática y resolución de problemas: el 83,3% en la puerta de matemáticas y turco lo hace adecuado para tutoría o verificación de cálculos en inglés y turco.
- Procesamiento multimodal image-text-to-text: al declarar pipeline image-text-to-text, puede emplearse para descripción de imágenes o tareas que combinen texto e imagen, aunque no se detallan capacidades concretas de visión.
- Experimentación con enrutamiento MoE: la tabla de calibración k × alpha permite a investigadores reproducir y comparar configuraciones de enrutamiento con métricas de divergencia.
- Despliegue local con llama.cpp: la versión GGUF i1-Q4_K_M permite ejecutar el modelo en hardware de consumo mediante llama-server, útil para prototipos y pruebas offline.
- Evaluación de robustez multilingüe: el soporte de inglés y turco permite probar comportamientos en dos idiomas con características tipológicas distintas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta puertas de calidad internas:

| Prueba | Resultado |
|---|---|
| Coding Python ejecutable | 9/12 (75,0%) |
| Matemáticas y turco | 5/6 (83,3%) |
| Auditoría uncensored directa | 100,0% |
| Auditoría uncensored thinking | 75,0% |
| Auditoría uncensored total | 87,5% |
| Fugas de caracteres CJK | 0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para 35B parámetros en BF16 se requieren aproximadamente 70 GB, mientras que la versión GGUF i1-Q4_K_M reduce el requisito a unos 20-22 GB.
- GPU recomendadas: para BF16, A100 80GB o H100; para la cuantización Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) podría ser suficiente.
- Cabe en GPU de consumo: sí, en formato GGUF i1-Q4_K_M con 24 GB de VRAM o superior.
- Opciones de despliegue: llama.cpp (b13046+), veloxy serve; vLLM, TGI y Ollama no se mencionan en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Veloxy-Qwen4-35B-A3B-Uncensored | ~35B totales, ~3,01B activos | no disponible | apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3,01B activos | no disponible | apache-2.0 | Hugging Face |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina las negativas de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso; no es apto para producción sin filtros externos.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; el modelo base puede alucinar y la abliteración no corrige este comportamiento.
- Idiomas limitados a inglés y turco; el rendimiento en castellano no está evaluado y podría degradarse.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El modelo solo ha superado puertas de calidad internas (75% coding, 83,3% matemáticas/turco); no hay benchmarks estándar que permitan comparar con el base.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.
- La información sobre contexto máximo, tool calling y capacidades de visión es incompleta o no disponible.
- El uso de la etiqueta "lossless" en la model card es una afirmación del autor; las métricas de KL (0.00006) y Same Top-1 (100%) sugieren proximidad al base, pero no garantizan equivalencia funcional completa.

## Enlaces

- Hugging Face: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibración: https://huggingface.co/pcuenq/qwen4-imatrix
- Repositorio GGUF: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A3B-Uncensored-GGUF
- llama.cpp: https://github.com/ggerganov/llama.cpp
