# oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-GGUF es un adaptador LoRA en formato GGUF (F16) publicado por oneiron-dev que actúa como drafter especulativo para el modelo base meta-models/Muse-Glimmer-1.5-30B. Implementa la técnica SoloSpec de NVIDIA, en la que el propio adaptador propone los siguientes tokens con el LoRA activado y Glimmer verifica las propuestas anteriores con el LoRA desactivado, todo en una sola pasada. El objetivo es acelerar la decodificación sin necesidad de cargar un segundo modelo drafter en la GPU.

La relevancia de esta publicación es práctica: el autor declara una mejora de 1,73x en velocidad de generación (54,422 tok/s en Glimmer solo frente a 93,911 tok/s con SoloSpec) sobre una RTX 4090, con decodificación greedy y hasta 256 tokens generados en 120 prompts emparejados. El repositorio no contiene los pesos base, sino el adaptador, los scripts de compilación, los parches para llama.cpp b13171 y un runner en Python (native_4090.py).

El modelo está orientado a desarrolladores que ya despliegan Muse-Glimmer-1.5-30B en llama.cpp y quieren reducir latencia en inferencia local. No es un modelo autónomo: requiere el GGUF INT4 Q4_K de Meta y una compilación parcheada de llama.cpp, ya que la versión estándar todavía no soporta el drafting de SoloSpec.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Muse-Glimmer-1.5-30B); técnica de decodificación especulativa SoloSpec |
| Parametros totales | No disponible (el recuento del repositorio no está verificado y no debe inferirse el tamaño de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador en F16 GGUF; el modelo base se usa en INT4 Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (LoRA F16) |

## Arquitectura y entrenamiento

El componente publicado es un adaptador LoRA de rango bajo en F16 que se aplica sobre Muse-Glimmer-1.5-30B. La innovación técnica reside en cómo se usa: con SoloSpec (de NVlabs), el LoRA permanece activo mientras el modelo genera candidatos especulativos y se desactiva para verificar los tokens propuestos en la misma pasada. De este modo se evita mantener en memoria un segundo modelo drafter independiente. La model card advierte explícitamente de que el LoRA no debe fusionarse con Glimmer ni cargarse con `--lora` estándar, porque eso aplicaría el adaptador también a los tokens verificados, produciendo salidas incorrectas y anulando el drafting.

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados ni si hubo etapas de RLHF o DPO. El autor tampoco publica la arquitectura interna del modelo base más allá de su nombre y tamaño nominal (30B). El repositorio incluye parches para llama.cpp b13171 y un runner en Python, lo que indica que la integración se hace a nivel de código de inferencia y no mediante las herramientas estándar de llama.cpp.

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Muse-Glimmer-1.5-30B.
- Aceleración de decodificación mediante drafting especulativo con un solo modelo (SoloSpec): el adaptador propone tokens y el modelo base los verifica en una pasada.
- Compatibilidad con decodificación greedy; el autor solo ha medido rendimiento en ese modo, no con sampling.
- Integración con llama.cpp mediante compilación parcheada (backend CUDA) y runner en Python.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio, modo thinking ni soporte multilingüe específico.

## Casos de uso

- Inferencia local en RTX 4090: el adaptador reduce la latencia de generación de 54,422 a 93,911 tok/s en el benchmark declarado, útil para prototipos y demos interactivas en una única GPU de consumo.
- Servidores de chat en producción con llama.cpp: permite aumentar el throughput por GPU sin añadir un segundo modelo drafter que consuma VRAM adicional.
- Generación de código asistida en local: el modelo base se evalúa en HumanEval dentro del conjunto de pruebas del autor; el drafting acelera la respuesta en flujos de autocompletado o generación de funciones.
- Tareas de matemáticas y razonamiento estructurado: el conjunto de pruebas incluye GSM8K, donde la velocidad de generación importa en cadenas de razonamiento largas (hasta 256 tokens por respuesta en las pruebas).
- Evaluación de pipelines de decodificación especulativa: el repositorio sirve como referencia reproducible (scripts, parches, SHA256SUMS) para investigadores que quieran comparar SoloSpec frente a otras técnicas.
- Despliegue en entornos con restricciones de memoria: al no requerir un drafter separado, encaja en configuraciones donde no cabe un segundo modelo en la GPU.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre IFEval, HumanEval y GSM8K con decodificación greedy emparejada, RTX 4090, CUDA y hasta 256 tokens generados por respuesta:

| Metrica | Valor |
|---|---|
| Tokens generados por segundo (One-Pass SoloSpec) | 93,911 |
| Speedup frente a AR plano | 1,7256x |
| Media de tokens emitidos por ronda (acceptance length) | 2,3573 |
| Tokens generados por segundo (Glimmer solo, referencia del autor) | 54,422 |

El autor indica además que, incluso con decodificación greedy, los tokens de SoloSpec difirieron de los de Glimmer solo en 89 de los 120 prompts (87 en el caso de DFlash-2), y que el primer token divergente fue siempre un empate cercano para Glimmer. No se aportan resultados de calidad (exactitud en IFEval, HumanEval o GSM8K), solo métricas de velocidad y aceptación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El autor no publica la memoria extra que consume el adaptador; el modelo base debe cargarse en INT4 Q4_K, cuyo tamaño exacto tampoco se detalla en la información disponible.
- GPU recomendadas: RTX 4090 (configuración de referencia y única medida por el autor, con backend CUDA). No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: el adaptador está validado en RTX 4090; no se documenta compatibilidad con GPU de gama inferior.
- Opciones de despliegue: llama.cpp b13171 parcheado con los scripts del repositorio (`BACKEND=cuda bash build_4090.sh`) y runner en Python (`native_4090.py`). No se soporta la versión estándar de llama.cpp ni se mencionan vLLM, Ollama o TGI.
- Latencia y throughput estimados: 93,911 tok/s con SoloSpec frente a 54,422 tok/s sin él, en RTX 4090, greedy, hasta 256 tokens, incluyendo prefill y primer token en las tasas agregadas.
- Alternativa para Apple silicon: el autor remite a una versión MLX independiente (Muse-Glimmer-1.5-30B-SoloSpec-MLX).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SoloSpec-GGUF | LoRA drafter SoloSpec | No disponible | No disponible | 93,911 tok/s (1,73x) | Apache 2.0 | Hugging Face (oneiron-dev) |
| Muse-Glimmer-1.5-30B (base) | Modelo generativo | 30B (nominal) | No disponible | 54,422 tok/s sin drafting | No disponible | Hugging Face (meta-models) |
| DFlash-2 (drafter de Meta) | Drafter separado | No disponible | No disponible | Mayor tasa de tokens según el autor, medida por separado | No disponible | No disponible |
| Muse-Glimmer-1.5-30B-SoloSpec-MLX | LoRA drafter SoloSpec para Apple silicon | No disponible | No disponible | No disponible | Apache 2.0 (según repositorio) | Hugging Face (oneiron-dev) |

La comparación con DFlash-2 no es directa: el autor señala que DFlash-2 alcanzó una tasa de tokens superior, pero se midió por separado y no en confrontación directa, y requiere espacio para un drafter independiente.

## Limitaciones y advertencias

- El adaptador no debe fusionarse con el modelo base ni cargarse con `--lora` estándar: ambas prácticas aplican el LoRA a los tokens verificados y producen salidas incorrectas sin drafting.
- llama.cpp estándar no soporta SoloSpec: es obligatorio compilar la versión parcheada incluida en el repositorio (base b13171).
- Las mediciones se limitaron a decodificación greedy con hasta 256 tokens; no hay datos sobre calidad de respuesta ni velocidad con sampling.
- Con decodificación greedy, SoloSpec produjo tokens distintos a los de Glimmer solo en 89 de 120 prompts. El autor advierte de que esto no demuestra que las respuestas tengan la misma calidad.
- El autor no publica el consumo de memoria adicional del adaptador.
- No hay información sobre idiomas soportados, sesgos ni tasas de alucinación del modelo base.
- La licencia Apache 2.0 cubre el adaptador; las condiciones del modelo base Muse-Glimmer-1.5-30B no aparecen en la información disponible.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- Antes de compilar, el autor recomienda comprobar si ya existe soporte nativo de SoloSpec para este modelo y migrar a él.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF INT4 Q4_K de Meta (revisión 916bf4e6737f6e99751310a7d4c569f21da516aa): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Versión MLX: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX
- SoloSpec (NVlabs): https://github.com/NVlabs/SoloSpec
- llama.cpp b13171 (revisión 88405c1afe4557e6e90e078650d94d61a3a568aa): https://github.com/ggml-org/llama.cpp/tree/88405c1afe4557e6e90e078650d94d61a3a568aa
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF/resolve/main/oneiron-release.json
