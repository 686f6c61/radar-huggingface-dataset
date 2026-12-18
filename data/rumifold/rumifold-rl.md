# RumiFold/rumifold-rl

## Resumen

RumiFold-RL es un modelo de investigación publicado por RumiFold que actúa como "writer" (escritor) sobre un modelo congelado de plegamiento de proteínas. Concretamente, es un adaptador LoRA de rango 128 entrenado sobre Qwen/Qwen3-8B que, junto con un lector indexado por residuo, transforma el plegamiento congelado de RumiFold en un programa Python corto y ejecutable que devuelve la traza C-alpha de la proteína. El repositorio incluye dos variantes de pesos entrenables: `g3b-c2f/writer.pt` (coarse-to-fine) y `v12/writer.pt` (writer de motivos/ángulos con feedback de ejecución).

El modelo resuelve un problema muy específico de la biología computacional: convertir la salida de un predictor de estructura proteica en código ejecutable verificable, lo que permite inspeccionar, depurar y ejecutar la predicción en lugar de tratarla como una caja negra. Es relevante ahora porque demuestra un enfoque de reinforcement learning aplicado a un LLM generalista (Qwen3-8B) para una tarea científica concreta, con métricas de TM-score publicadas en FoldBench.

El repositorio ocupa 3,1 GB y contiene únicamente los pesos entrenables (unos 388M de parámetros: el LoRA sobre Qwen3-8B más el lector indexado por residuo). Requiere ejecutarse sobre la carpeta congelada `rumifold-95k` de `RumiFold/RumiFold_Models` y necesita características ESM-C 6B como entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de rango 128 sobre Qwen/Qwen3-8B (transformer decoder-only) más lector indexado por residuo |
| Parametros totales | Aproximadamente 388M parámetros entrenables (LoRA + lector); el backbone Qwen3-8B está congelado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch pickle (`torch.load(..., weights_only=False)`) con claves `reader`, `state_source`, `adapt_mode` y `state_dict` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B como backbone congelado y añade un adaptador LoRA de rango 128, junto con un módulo lector indexado por residuo. El pipeline completo toma características de ESM-C 6B como entrada y las combina con el plegamiento congelado de `rumifold-95k` para generar un programa Python ejecutable que produce la traza C-alpha. La variante `g3b-c2f` emplea una estrategia coarse-to-fine, mientras que `v12` incorpora un esquema de motivos y ángulos con feedback de ejecución.

El entrenamiento se enmarca en un pipeline de reinforcement learning (según los tags y el campo `pipeline: reinforcement-learning` del repositorio), orientado a que el writer genere código cuya ejecución reproduzca correctamente la estructura objetivo. No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO más allá de la etiqueta de reinforcement learning.

## Capacidades

- Generación de código Python ejecutable a partir de un plegamiento proteico congelado.
- Producción de la traza C-alpha de una proteína como salida del programa generado.
- Integración con características ESM-C 6B y con el modelo congelado `rumifold-95k`.
- Dos variantes de writer: coarse-to-fine (`g3b-c2f`) y motivos/ángulos con feedback de ejecución (`v12`).
- Aprendizaje por refuerzo aplicado a la generación de código científico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Predicción de estructura proteica verificable: el writer genera un programa Python que, al ejecutarse, produce la traza C-alpha; esto permite auditar y reproducir la predicción en lugar de aceptar una salida opaca.
- Investigación en plegamiento de proteínas: usar la variante `g3b-c2f` (TM 0,795 en monómeros de FoldBench con L < 625) como baseline reproducible en experimentos de estructura de monómeros.
- Generación de código científico asistida: el modelo demuestra cómo un LLM generalista adaptado con LoRA y RL puede emitir código ejecutable para una tarea de dominio concreto (biología estructural).
- Depuración de pipelines de estructura: la variante `v12` con feedback de ejecución permite iterar sobre programas que fallen o produzcan trazas incorrectas.
- Benchmarking de writers sobre FoldBench: los scripts del repositorio de GitHub permiten evaluar TM-score de monómeros sobre 322-334 objetivos.
- Educación y prototipado en bioinformática: ilustra el acoplamiento entre modelos de lenguaje, características ESM-C y predictores de plegamiento congelados.
- Integración en flujos de validación estructural: el programa generado puede ejecutarse en CI para comprobar que la traza C-alpha cumple restricciones geométricas antes de pasar a etapas posteriores.

## Benchmarks y rendimiento

| Writer | FoldBench monómero TM | Conjunto evaluado |
|---|---|---|
| `g3b-c2f/writer.pt` (coarse-to-fine) | 0,795 | L < 625, 324 objetivos |
| `g3b-c2f/writer.pt` (coarse-to-fine) | 0,792 | Todos, 334 objetivos |
| `v12/writer.pt` (motivos/ángulos con feedback) | 0,496 | L ≤ 600, 322 objetivos |

No se han publicado en la información disponible resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) ni comparativas con otros writers.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 3,1 GB y contiene unos 388M de parámetros entrenables, pero requiere además cargar Qwen3-8B congelado, `rumifold-95k` y características ESM-C 6B, lo que eleva sustancialmente el consumo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; el repositorio usa PyTorch (`torch.load`) y un script `scripts/predict.py` del repositorio de GitHub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RumiFold-RL (`g3b-c2f`) | ~388M entrenables sobre Qwen3-8B congelado | No disponible | TM 0,795 (L < 625, 324 objetivos) | Apache 2.0 | Hugging Face |
| RumiFold-RL (`v12`) | ~388M entrenables sobre Qwen3-8B congelado | No disponible | TM 0,496 (L ≤ 600, 322 objetivos) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| RumiFold_Models (`rumifold-95k`) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de información suficiente para comparar con otros writers de estructura proteica o con predictores de plegamiento alternativos.

## Limitaciones y advertencias

- El modelo no funciona de forma autónoma: depende del plegamiento congelado `rumifold-95k` y de características ESM-C 6B como entrada.
- Los checkpoints son pickles de PyTorch cargados con `weights_only=False`, lo que implica riesgos de seguridad al cargar pesos de origen no verificado.
- El rendimiento de la variante `v12` (TM 0,496) es notablemente inferior al de `g3b-c2f` (TM 0,795) en los conjuntos evaluados.
- No se han publicado detalles sobre sesgos, idiomas soportados, contexto máximo ni riesgos de alucinación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El uso comercial está permitido por la licencia Apache 2.0, pero debe verificarse la licencia de los componentes dependientes (`rumifold-95k`, ESM-C 6B).
- La fecha de creación del repositorio (2026-12-08) debe tratarse con cautela; no se dispone de información adicional sobre su estado de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/RumiFold/rumifold-rl
- Repositorio de código, uso y benchmarks: https://github.com/kevinlu4588/rumifold-rl
- Modelo base de plegamiento: https://huggingface.co/RumiFold/RumiFold_Models
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3-8B
