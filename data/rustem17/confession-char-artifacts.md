# rustem17/confession-char-artifacts

## Resumen

`rustem17/confession-char-artifacts` es un adaptador LoRA publicado por el usuario rustem17 sobre el modelo base `allenai/Olmo-3-1125-32B`, un transformer denso de 32B parámetros desarrollado por el Allen Institute for AI (Ai2). El adaptador está etiquetado como "model-organisms", lo que en la literatura reciente de seguridad en IA suele referirse a modelos entrenados deliberadamente para exhibir comportamientos específicos (por ejemplo, personalidades, sesgos o conductas controladas) con fines de estudio. El nombre del repositorio ("confession-char-artifacts") sugiere un adaptador orientado a un personaje o rol concreto, probablemente para experimentación con comportamiento de personajes.

El repositorio ocupa 55,4 GB, un tamaño coherente con el almacenamiento de pesos del modelo base en precisión alta (32B parámetros en bf16 rondan los 64 GB, por lo que 55,4 GB indica pesos parciales o cuantizados). No hay pipeline declarado, no hay idiomas declarados y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. No se dispone de datos de descargas ni likes, lo que indica que es un artefacto de investigación de reciente creación sin adopción pública documentada.

La relevancia de esta ficha es limitada pero clara: se trata de un artefacto de investigación sobre comportamiento de modelos, no de un modelo de producción. Su interés radica en el modelo base (Olmo 3 32B) y en la técnica de adaptación (LoRA sobre un "model organism"), más que en el adaptador en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada del modelo base Olmo 3 32B) con adaptador LoRA |
| Parametros totales | 32B (modelo base); parámetros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene pesos en formato nativo; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; el tamaño de 55,4 GB sugiere safetensors del modelo base o del adaptador combinado |

## Arquitectura y entrenamiento

El modelo base, `allenai/Olmo-3-1125-32B`, es un transformer denso de 32B parámetros de la familia Olmo 3 de Ai2, entrenada con datos abiertos y documentación de la mezcla de entrenamiento. El adaptador `confession-char-artifacts` es un LoRA (Low-Rank Adaptation) que congela los pesos base e inyecta matrices de bajo rango entrenadas para modificar el comportamiento del modelo hacia un personaje o rol concreto ("confession-char").

La etiqueta "model-organisms" indica que el adaptador forma parte de un estudio deliberado sobre comportamiento de modelos, típicamente usado para investigar cómo inducir, detectar o mitigar rasgos específicos (personalidades, sesgos, conductas de confesión o roleplay). No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens, si hubo RLHF/DPO ni hiperparámetros del LoRA (rango, alpha, módulos objetivo). El tamaño del repositorio (55,4 GB) es consistente con el almacenamiento del modelo base en bf16 junto con el adaptador, o con pesos del adaptador fusionados.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Olmo 3 32B.
- Comportamiento de personaje o rol inducido mediante el adaptador LoRA (según el nombre "confession-char").
- Capacidad de experimentación con "model organisms": estudio de rasgos inducidos, detección de comportamientos y análisis de robustez.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (depende del modelo base y de la plantilla de chat, no documentada aquí).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en seguridad de IA: usar el adaptador como "model organism" para estudiar cómo un LoRA puede inducir un comportamiento de personaje concreto y evaluar técnicas de detección o mitigación en pipelines de red-teaming.
- Análisis de interpretabilidad: comparar las activaciones del modelo base frente al adaptador para localizar qué capas y direcciones codifican el rasgo inducido, aprovechando que el LoRA es de bajo rango y aislable.
- Evaluación de robustez de salvaguardas: probar si los filtros de contenido y las políticas de alineamiento del modelo base se mantienen tras aplicar el adaptador, como caso de estudio de jailbreak o deriva de comportamiento.
- Experimentos de roleplay controlado: generar diálogos de personaje con un modelo de 32B para estudiar coherencia de personaje a lo largo de conversaciones largas, siempre en entornos de investigación aislados.
- Benchmarking de adaptadores LoRA: usar este artefacto como referencia para medir el coste computacional y la degradación de capacidades generales al aplicar un LoRA de comportamiento sobre un modelo de 32B.
- Reproducibilidad de estudios: al estar bajo licencia Apache 2.0 y con acceso gated, permite a grupos de investigación reproducir experimentos sobre model organisms con un modelo base abierto y documentado como Olmo 3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32B en bf16 requiere aproximadamente 64 GB de VRAM; en cuantización de 8 bits, unos 32-34 GB; en 4 bits, unos 18-20 GB. El adaptador LoRA añade una sobrecarga mínima (del orden de cientos de MB a pocos GB según el rango).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bf16 sin cuantizar; A100 40GB o RTX 6000 Ada para 8 bits; para 4 bits, una RTX 4090 (24 GB) puede ser suficiente con margen ajustado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización de 4 bits; en GPUs de 16 GB no cabe con comodidad.
- Opciones de despliegue: vLLM, TGI y llama.cpp (con conversión a GGUF) son las opciones habituales para Olmo 3; para el adaptador LoRA, vLLM soporta carga de adaptadores dinámicos. No se documenta compatibilidad específica en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rustem17/confession-char-artifacts | 32B base + LoRA | No disponible | Apache 2.0 | Gated en HF | Adaptador de investigación sobre Olmo 3 32B |
| allenai/Olmo-3-1125-32B | 32B | No disponible aquí | Apache 2.0 | Abierto en HF | Modelo base; sin adaptador de comportamiento |
| Modelos de 32B comparables (p. ej. Qwen2.5-32B, Gemma-2-27B) | 27-32B | 32K-128K típicamente | Apache 2.0 / Gemma license | Abiertos | Alternativas generalistas; no son model organisms |

La comparativa directa no está disponible porque no hay benchmarks ni documentación del adaptador. Frente al modelo base, la diferencia es únicamente el LoRA de comportamiento; frente a otros modelos de 32B, la diferencia es el propósito de investigación en lugar de rendimiento generalista.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el adaptador está diseñado para inducir un comportamiento específico, lo que puede amplificar sesgos de personaje o de rol.
- Riesgo de alucinación: heredado del modelo base de 32B; no hay evaluación específica del adaptador.
- Limitaciones de contexto o idioma: no disponibles; el adaptador podría degradar capacidades multilingües o de contexto largo del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso está restringido (gated) y el propósito declarado es de investigación ("model-organisms"); conviene revisar las condiciones de acceso antes de cualquier uso en producción.
- Caveats para producción: es un artefacto de investigación sin benchmarks, sin pipeline declarado y sin documentación de plantilla de chat; no se recomienda su despliegue en producción sin evaluación previa. El tamaño de 55,4 GB implica requisitos de almacenamiento y ancho de banda considerables.
- Al ser un "model organism", su comportamiento inducido puede ser inestable o no generalizar fuera del dominio de entrenamiento del LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/rustem17/confession-char-artifacts
- Modelo base: https://huggingface.co/allenai/Olmo-3-1125-32B
- Organización Allen Institute for AI (Ai2): https://huggingface.co/allenai
