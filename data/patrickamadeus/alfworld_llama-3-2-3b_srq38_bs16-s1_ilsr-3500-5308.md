# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El nombre del checkpoint indica que forma parte de un experimento de entrenamiento sobre ALFWorld (entorno de tareas de agente en texto, tipo TextWorld) con un esquema de aprendizaje por refuerzo o auto-supervisión denominado ILSR, dentro de un repositorio de investigación llamado `imagined-experience`. No es un modelo de propósito general nuevo, sino un artefacto intermedio de un pipeline de investigación.

El checkpoint corresponde al paso 3.500 de un total de 5.308 pasos de entrenamiento, con tamaño de batch 16 y semilla 1 (según la nomenclatura `bs16-s1`). El autor indica explícitamente que solo se publican los pesos, no el estado del optimizador, y que la carpeta `resume/` contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git. Esto lo convierte en un artefacto reproducible para investigación, no en un modelo listo para producción.

La relevancia es limitada fuera del contexto del experimento: tiene 0 descargas y 0 likes, y no se ha publicado ninguna evaluación de rendimiento. Hereda la arquitectura y capacidades base de Llama 3.2 3B Instruct, pero su comportamiento específico tras el ajuste fino en tareas de agente no está documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (se hereda la del modelo base, 128k tokens según Meta, no confirmado en la ficha del autor) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3.500 de 5.308 |
| Tamaño del repo | 7,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con aproximadamente 3.600 millones de parámetros. No se introduce ninguna modificación arquitectónica conocida en la información disponible; el ajuste es puramente de pesos.

El entrenamiento se realizó sobre el entorno ALFWorld, un benchmark de tareas de agente en el que un modelo debe completar objetivos mediante comandos de texto en un mundo simulado. El nombre del checkpoint (`SRq38`, `arm SRreal`, `branch repro/srreal`) sugiere una variante de un método denominado ILSR (probablemente "Imagined Learning with Self-Reflection" o similar) dentro del repositorio `github.com/patrickamadeus/imagined-experience`. El autor no documenta el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Se desconoce si el ajuste incluyó datos de instrucciones generales o exclusivamente trayectorias de ALFWorld.

## Capacidades

- Generación de texto y razonamiento general: heredadas del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales: el ajuste está orientado a ALFWorld, por lo que se espera cierta especialización en seguir instrucciones de entorno y emitir comandos válidos.
- Soporte de tool calling / function calling: no documentado para este checkpoint; el modelo base lo soporta parcialmente, pero el ajuste puede haber alterado este comportamiento.
- Razonamiento multi-paso: potencialmente mejorado por el entrenamiento en ALFWorld, aunque no hay evaluación publicada.
- Capacidades multilingües: no documentadas; se heredan las del modelo base (principalmente inglés, con soporte limitado de otros idiomas).
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Investigación en agentes textuales: el checkpoint sirve como punto de partida o comparación en experimentos de aprendizaje por refuerzo o auto-supervisión sobre ALFWorld, gracias a que el autor publica la configuración y los hashes del dataset.
- Reproducción de experimentos: al incluir la carpeta `resume/` con la configuración exacta y el commit de git, permite reproducir el entrenamiento hasta el paso 3.500 y continuar hasta el 5.308.
- Evaluación de métodos de ajuste fino: útil para comparar la variante ILSR con otras estrategias de entrenamiento en tareas de agente, midiendo tasas de éxito en ALFWorld.
- Generación de trayectorias sintéticas: el modelo puede emplearse para producir secuencias de acciones en entornos simulados, que luego se filtren y reutilicen en pipelines de datos.
- Estudio de degradación de capacidades generales: permite analizar cómo un ajuste fino intensivo en una tarea estrecha afecta a las habilidades generales del modelo base (olvido catastrófico).
- Prototipado de asistentes de tareas domésticas simuladas: en un entorno de laboratorio, se puede usar para generar comandos de manipulación de objetos en TextWorld, aunque no para producción real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización 4-bit (si se genera con herramientas externas): alrededor de 2-3 GB, aunque no se proporcionan archivos GGUF en el repo.
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4 para fp16; A100 o H100 para entrenamiento o evaluación a gran escala.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, siempre que se utilice fp16 o cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión previa a GGUF), Ollama (previa conversión), Transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Ajuste fino en ALFWorld, paso 3.500/5.308 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa generalista con mejor soporte multilingüe |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa generalista con licencia permisiva |

La comparación directa con alternativas generalistas no es del todo justa: este checkpoint está especializado en una tarea concreta y no se ha evaluado en benchmarks estándar. Para uso general, el modelo base o las alternativas de la tabla son opciones más seguras.

## Limitaciones y advertencias

- No hay evaluación publicada: se desconoce su rendimiento real en ALFWorld y en tareas generales.
- Riesgo de olvido catastrófico: el ajuste fino intensivo en una tarea estrecha puede degradar las capacidades generales del modelo base.
- Sesgos: hereda los sesgos de Llama 3.2 3B Instruct, no mitigados específicamente en este ajuste.
- Alucinación: probable en tareas fuera de ALFWorld, ya que el modelo no ha sido alineado para uso general tras el ajuste.
- Idiomas: no documentados; se espera un rendimiento principalmente en inglés.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; no es una licencia open source pura.
- Checkpoint intermedio: al ser el paso 3.500 de 5.308, no representa el modelo final del experimento.
- Reproducibilidad: depende de la carpeta `resume/` y del repositorio de GitHub, que pueden no estar disponibles a largo plazo.
- Uso en producción: no recomendado sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.3500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ALFWorld (benchmark): no se proporciona enlace en la información disponible.
