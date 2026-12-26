# parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16

## Resumen

Qwen4-35B-A3B-3B-Reasoning-Core-BF16 es un prototipo de investigación publicado por el usuario parkingsoman (repo ParkingSoman/Cale_Experimentation) que consiste en un núcleo de razonamiento ("reasoning core") de 2,961B parámetros extraído mediante poda del modelo base Qwen/Qwen4-35B-A3B. Se distribuye en un único fichero safetensors en BF16 puro (5,65 GB), sin tabla PLE de 20,5B parámetros y sin cuantización de ningún tipo, y se archiva como material de reproducibilidad del prototipo `U17D_1_Raw32K`.

Su relevancia actual es limitada y acotada al ámbito de la investigación en poda y "stripping" de capacidades: el propio autor lo describe como un prototipo temprano de arquitectura anterior (PLE=OFF y vocabulario de núcleo reducido) que no está pensado como modelo de producción. No declara pipeline de inferencia ni datos de benchmarks estándar; las únicas métricas publicadas son internas de evaluación propia sobre fugas de trivia memorizada y pruebas Socráticas, junto con mediciones de velocidad en Apple Silicon.

El modelo deriva del Qwen4-35B-A3B de Alibaba/Qwen (35B totales con 3B activos, arquitectura MoE según el propio nombre del base), pero del modelo final solo se conserva el núcleo de 2,961B, por lo que su comportamiento no equivale al del modelo base completo. Licencia Apache 2.0, idioma declarado inglés y uso orientado a experimentación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer destilado por poda desde Qwen/Qwen4-35B-A3B (PLE=OFF, vocabulario de núcleo reducido) |
| Parametros totales | 2,961B (2.961B en BF16) |
| Parametros activos | No disponible (el modelo final es un núcleo denso podado; el base era A3B) |
| Longitud de contexto | No disponible (el prototipo se etiqueta como "Raw32K", sin confirmar el contexto operativo) |
| Tipos de cuantizacion | Solo BF16 nativo ("zero quantization"); el autor no publica versiones GGUF/INT8/INT4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un único fichero de 5,65 GB, BF16) |

## Arquitectura y entrenamiento

El modelo es un "Reasoning Core" obtenido por poda del base Qwen4-35B-A3B: se conservan 2,961B parámetros en 36 capas, en BF16 puro, sin la tabla PLE (Personalized Layer Embeddings) de 20,5B parámetros del base y sin cuantización. El autor indica explícitamente "zero SGD" (no se aplica entrenamiento por descenso de gradiente adicional tras la poda) y "zero PLE", por lo que el núcleo funciona con pesos extraídos del base y sin ajuste posterior documentado. El identificador interno del prototipo es `U17D_1_Raw32K`.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni fases de RLHF/DPO/SFT. Tampoco se describen innovaciones técnicas adicionales más allá de la propia metodología de poda y del recorte de vocabulario. El autor señala que esta arquitectura es anterior a su núcleo posterior de 5,9B en MLX y que no iguala a ese modelo en benchmarks de programación multi-turno y uso de herramientas.

## Capacidades

- Generación de texto y razonamiento básico en inglés, con foco declarado en "reasoning core" y evaluaciones tipo "Socratic".
- Capacidad de "trivia stripping": el autor reporta 0/13 fugas de trivia memorizada, con métricas internas `Irred = 0.789`, `OB = 0.927`, `EOS = 1.000`, 3/6 en pruebas Socráticas y `OOD6 PASS`.
- No soporta tool calling ni function calling de forma documentada (0/69 en la batería estricta `trace_study` de programación y lógica, según el propio autor).
- No se documentan capacidades de agentes, razonamiento multi-paso en cadena de herramientas, visión, audio ni modo "thinking" con etiquetas think.
- Soporte multilingüe: solo inglés declarado.
- Rendimiento en Apple Silicon: 26,2 tokens/s en un solo agente y 59,0 tokens/s en un enjambre de 3 agentes, con pico de RSS de 6,04 GB y métricas `det_err = 0.0`, `no_dc = 0.0`.

## Casos de uso

- Reproducción de experimentos de poda: el fichero se publica como material de reproducibilidad del método `U17D_1_Raw32K`; sirve para verificar la metodología de extracción de un núcleo de razonamiento de <3B desde un MoE de 35B en BF16 sin cuantización.
- Investigación en "trivia stripping" y privacidad de memorización: las métricas de 0/13 fugas de trivia permiten comparar técnicas para reducir la memorización de datos en los pesos antes de compartir un modelo.
- Evaluación de coherencia y degeneración de outputs: las métricas `det_err`, `no_dc` y `EOS = 1.000` sirven como test de determinismo y de estabilidad de la decodificación en entornos Apple Metal.
- Despliegue local ligero en portátiles Apple Silicon: con 5,65 GB de pesos y 6,04 GB de pico de RSS, cabe en un Mac con 8 GB o más de memoria unificada para pruebas de inferencia a 26,2 tokens/s en frío.
- Banco de pruebas de razonamiento tipo Socrático en lengua inglesa: se puede usar como base para evaluar prompts de razonamiento en inglés, aunque con expectativas limitadas (3/6 en las pruebas Socráticas del autor).
- Estudio comparativo frente al núcleo de 5,9B en MLX y al "Programmable Cartridges Pack" del mismo autor: sirve para documentar la evolución de arquitecturas y tasas de éxito (el autor contrasta el 0/69 del prototipo con el modelo posterior).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las únicas métricas son internas del autor:

| Metrica (interna) | Resultado |
|---|---|
| Velocidad Apple M5 Metal (1 agente) | 26,2 tok/s |
| Velocidad Apple M5 Metal (enjambre 3 agentes) | 59,0 tok/s |
| Pico RSS | 6,04 GB |
| Error de determinismo (`det_err`) | 0,0 |
| Degeneración (`no_dc`) | 0,0 |
| Fugas de trivia memorizada | 0/13 |
| `Irred` / `OB` / `EOS` | 0,789 / 0,927 / 1,000 |
| Pruebas Socráticas | 3/6 |
| `trace_study` estricto (codigo/logica) | 0/69 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,65 GB solo para los pesos en BF16; 6,04 GB de pico de RSS medido por el autor en Apple Silicon.
- GPU recomendadas: el autor solo documenta pruebas en Apple M5 Metal; no hay datos para NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU consumer: en Apple Silicon con memoria unificada de 8 GB o más (pico de 6,04 GB). En GPUs con 8 GB de VRAM (p. ej. RTX 3070/4060) cabría en BF16 por tamaño de pesos, pero no está verificado.
- Opciones de despliegue: descarga con `hf download` y carga en safetensors/Transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni existe versión GGUF.
- Latencia y throughput: 26,2 tok/s en frío (1 agente) y 59,0 tok/s con 3 agentes en Apple M5 Metal; sin datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3B-Reasoning-Core-BF16 | 2,961B (BF16) | No disponible | 0/69 en `trace_study`; métricas internas limitadas | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | No disponible | Apache 2.0 (según base) | Hugging Face |
| Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX | 5,9B | No disponible | Mejor que este prototipo según el autor | No disponible en la info | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-Programmable-Cartridges-MLX | No disponible | No disponible | No disponible | No disponible en la info | Hugging Face (mismo autor) |

## Limitaciones y advertencias

- Prototipo de investigación temprano (`U17D_1_Raw32K`), explícitamente no apto para producción.
- Arquitectura anterior: PLE desactivado y vocabulario de núcleo reducido, lo que degrada el rendimiento respecto al modelo base y a los núcleos posteriores del autor.
- Rendimiento 0/69 en la batería estricta `trace_study` de programación y lógica: no usar para generación de código ni tool calling.
- Solo inglés; no se documenta soporte multilingüe.
- Riesgo de alucinación no evaluado; las pruebas internas de trivia no miden alucinación general.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que impide comparar objetivamente con modelos similares.
- Longitud de contexto no especificada; el nombre sugiere 32K pero no está confirmado en la ficha.
- Licencia Apache 2.0 permite uso comercial, pero al ser un prototipo sin datos de robustez no se recomienda su uso en entornos de producción sin evaluación previa.
- Repositorio con 0 descargas y 0 likes: no hay validación de la comunidad ni issues documentados.

## Enlaces

- [Hugging Face: parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16](https://huggingface.co/parkingsoman/Qwen4-35B-A3B-3B-Reasoning-Core-BF16)
- [Repositorio GitHub: ParkingSoman/Cale_Experimentation - qwen4-3b-reasoning-core](https://github.com/ParkingSoman/Cale_Experimentation/tree/main/prototypes/qwen4-3b-reasoning-core)
- [Núcleo relacionado: Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX](https://huggingface.co/parkingsoman/Qwen4-35B-A3B-5.9B-Reasoning-Core-MLX)
- [Nucleo relacionado: Qwen4-35B-A3B-Programmable-Cartridges-MLX](https://huggingface.co/parkingsoman/Qwen4-35B-A3B-Programmable-Cartridges-MLX)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
