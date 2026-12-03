# TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-3.42bpw-hb4

## Resumen

Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-3.42bpw-hb4 es una cuantización en formato ExLlamaV3 (EXL3) de un modelo derivado de la familia Qwen3, publicada por el colectivo TeamUNLa (Comunidad de Sistemas de la Universidad Nacional de Lanús). El modelo base, obra de DavidAU, es un fine-tune denso de 27B parámetros construido mediante una receta de ajuste multietapa (Cold Fusion, GAIN Training) sobre un Qwen3 de la serie 3.8, con etiquetado "Heretic" y "Uncensored" que indica la eliminación deliberada de mecanismos de rechazo y alineamiento restrictivo.

Esta variante concreta no aporta pesos nuevos: aplica una asignación no uniforme de bits por tensor (3,42 bpw efectivos, esquema hb4-mb4) para reducir el peso en disco a 13,4 GB y permitir la inferencia completa en VRAM en GPUs de consumo a partir de 16 GB. Es relevante para desarrolladores que quieran ejecutar localmente un modelo de 27B con buen equilibrio entre calidad de razonamiento/código y huella de memoria, sin depender de APIs en la nube.

La arquitectura subyacente combina capas de atención completa con capas de atención lineal (atención híbrida), e incluye módulos MTP (multi-token prediction) según la receta de cuantización. La ficha se centra en la variante EXL3, ya que el modelo base completo no está incluido en los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención completa + atención lineal), con módulos MTP; familia Qwen3 |
| Parámetros totales | 7.206.999.424 (según safetensors del repo); el autor declara 27B en el modelo base denso |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3 a 3,42 bpw efectivos (esquema hb4-mb4, asignación no uniforme por tensor: 5 / 4 / 3,5 / 2,5 bpw) |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3); el repo declara también safetensors y transformers |
| Tamaño de descarga | 13,4 GB (repo: 14,4 GB) |
| VRAM mínima recomendada | 16 GB (requiere carga íntegra en VRAM) |
| Memoria total recomendada | 32 GB (VRAM + cachés de contexto en RAM) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parámetros de la familia Qwen3, con una arquitectura híbrida que alterna capas de atención completa (`self_attn`) y capas de atención lineal (`linear_attn`), e incorpora módulos de predicción multi-token (MTP). La receta de cuantización confirma esta estructura al asignar bits de forma diferenciada: 5 bpw a todas las capas de atención completa y a las proyecciones `in_proj_z` de atención lineal, 4 bpw a la cabeza de salida (`lm_head`), a las capas 0–2 y 61–63 completas y a los módulos MTP, y bits menores (3,5 y 2,5 bpw) a las proyecciones MLP de las capas intermedias.

El entrenamiento del modelo base, según los tags del autor, se realizó mediante ajuste fino multietapa con las técnicas denominadas Cold Fusion y GAIN Training, partiendo de un Qwen3 de la serie 3.8 y pasando por la serie 3.6. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La etiqueta "Heretic" indica un proceso de desalineamiento deliberado orientado a eliminar rechazos, y "Uncensored" confirma la ausencia de filtros de contenido. La cuantización EXL3 fue realizada por TeamUNLa con ExLlamaV3, sin reentrenamiento: solo compresión de pesos con preservación selectiva de las capas críticas para razonamiento y código.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y español.
- Razonamiento y resolución de problemas de varios pasos (la receta prioriza capas de atención para preservar esta capacidad).
- Generación de código, con énfasis explícito en mantener calidad de programación tras la cuantización.
- Respuestas sin rechazo ni filtros de contenido (comportamiento "uncensored").
- Soporte de etiquetas think para modos de razonamiento extendido, según la nomenclatura de la familia Qwen3 (no confirmado explícitamente en la model card de esta variante).
- Compatibilidad con endpoints de API estilo OpenAI mediante TabbyAPI.
- Procesamiento de imagen y texto declarado en los tags (`image-text-to-text`), aunque no se detalla en la model card.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente de código local en IDE: el modelo puede levantarse como servidor compatible con la API de OpenAI mediante TabbyAPI y usarse como agente en VS Code u otros editores, con la ventaja de que los datos no salen de la máquina y la latencia es baja al residir íntegramente en VRAM.
- Generación y revisión de código en pipelines de desarrollo: con 27B parámetros y capas de atención preservadas a 5 bpw, es adecuado para autocompletado, refactorización y explicación de fragmentos en entornos con GPU de 16 GB o más.
- Procesamiento de documentación técnica multilingüe: al soportar inglés y español, puede resumir, traducir y extraer información de manuales y especificaciones en ambos idiomas.
- Atención al cliente y chat conversacional: su naturaleza conversacional y su ventana de contexto (no especificada) permiten gestionar diálogos multi-turno; la ausencia de filtros lo hace apto para dominios donde los rechazos son contraproducentes, como seguridad ofensiva o investigación de contenidos sensibles.
- Investigación sobre alineamiento y seguridad: al ser un modelo "Heretic" y "Uncensored", sirve como objeto de estudio para comparar comportamientos con modelos alineados y analizar sesgos y riesgos.
- Prototipado rápido en estaciones de trabajo con una sola GPU: el tamaño de 13,4 GB permite iterar sobre prompts y fine-tunes ligeros sin infraestructura de servidor.
- Inferencia en entornos con requisitos de privacidad: al ejecutarse localmente y con licencia Apache 2.0, puede desplegarse en instalaciones aisladas sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 16 GB; el modelo debe cargarse íntegramente en VRAM (no hay offloading parcial documentado para EXL3 en esta variante).
- Memoria total recomendada: 32 GB, sumando VRAM y cachés de contexto en RAM.
- GPUs compatibles (CUDA): cualquier GeForce GTX 10 o superior con VRAM suficiente; para 16 GB, una RTX 4060 Ti de 16 GB, RTX 4080, RTX 4090, RTX 5070 Ti o similares.
- GPUs compatibles (ROCm): serie RX 7000 o superior; RX 6800 y superiores de la serie 6000 deberían funcionar, aunque no fueron probados.
- GPUs Intel: no soportadas.
- Despliegue: TabbyAPI como servidor compatible con la API de OpenAI; ExLlamaV3 como motor de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Parámetros de muestreo recomendados: temperature 0,6, top_p 0,95, top_k 20, min_p 0,0, presence_penalty 0,0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (TeamUNLa, EXL3) | 27B (denso) | No disponible | EXL3 3,42 bpw | Apache 2.0 | Hugging Face, 126 descargas |
| Modelo base DavidAU (sin cuantizar) | 27B (denso) | No disponible | Safetensors | Apache 2.0 | Hugging Face |
| Qwen3 original de la familia | No disponible | No disponible | Múltiples | Apache 2.0 (según familia) | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada. La comparación se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- El modelo está explícitamente desalineado ("Heretic", "Uncensored"): no aplica filtros de contenido y puede generar respuestas dañinas, ilegales o inseguras. No es apto para aplicaciones de cara al público sin una capa de moderación externa.
- Riesgo elevado de alucinación, agravado por la cuantización agresiva a 2,5 bpw en las proyecciones MLP de compuerta y ascendentes de las capas 3–60, que puede degradar la coherencia en tareas complejas.
- La cuantización a 3,42 bpw efectivos introduce pérdida de calidad respecto al modelo base completo; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- Idiomas limitados a inglés y español; el rendimiento en otros idiomas no está garantizado.
- La longitud de contexto no está documentada, lo que impide planificar despliegues con ventanas largas.
- Requiere carga íntegra en VRAM: no hay soporte documentado de offloading parcial, lo que limita su uso en GPUs con menos de 16 GB.
- Solo soportado en CUDA y ROCm; las GPUs Intel quedan excluidas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre la legalidad del contenido generado en jurisdicciones concretas.
- El número de parámetros declarado en safetensors (7.206.999.424) no coincide con los 27B anunciados en la model card; esta discrepancia no está explicada y conviene verificarla antes de desplegar.

## Enlaces

- Repositorio Hugging Face de esta variante: https://huggingface.co/TeamUNLa/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU-exl3-3.42bpw-hb4
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Índice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3 (motor de cuantización e inferencia): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible con OpenAI): https://github.com/theroyallab/tabbyAPI
