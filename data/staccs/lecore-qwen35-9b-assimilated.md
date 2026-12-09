# staccs/lecore-qwen35-9b-assimilated

## Resumen

lecore-qwen35-9b-assimilated es un checkpoint derivado de Qwen/Qwen3.5-9B publicado por el usuario staccs bajo licencia Apache 2.0. Se presenta como un "prove run" del pipeline Unicron de leCore, un conjunto de herramientas que añade una capa de memoria holográfica (HRR/FHRR) sobre el modelo base sin modificar los pesos originales: la model card afirma explícitamente "0 base bits modified". El modelo conserva la arquitectura y capacidades del Qwen3.5-9B original (9.653 millones de parámetros, pipeline image-text-to-text, ventana nativa de 262.144 tokens) y añade shards laterales con circuitos Qwencoin (SHA-256 y QWork/1) y Leanify/1 (Lean 4).

El interés del artefacto no está en una mejora de capacidades frente al 9B de referencia, sino en documentar un experimento de cuantización agresiva y de memoria asociativa tolerante a daños. Según los datos medidos por el autor en una RTX 4090, el pipeline redujo el modelo al 20,21% del tamaño fp16 (3,234 bits por peso de media) sin regresión medible de perplejidad en wikitext-2 (29,8454 → 29,8400). Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

La relevancia actual es doble: por un lado, ofrece un punto de datos verificable sobre cuantización extrema en un modelo de 9B; por otro, introduce una superficie de memoria composicional (bind/unbind) y un intérprete de instrucciones holográficas (HoloMachine) que el autor propone como alternativa inspeccionable a los adaptadores neuronales opacos. Conviene leerlo con escepticismo: el repositorio tiene 68 descargas, cero likes y una model card con marcado carácter promocional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B), con shards laterales HRR/FHRR y circuitos Leanify/1 |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | 262.144 tokens nativos; extensión YaRN hasta ~1M según la model card |
| Tipos de cuantizacion | Cuantización interna del pipeline Unicron (3,234 bits/peso de media en el run de 9B); el repo publica safetensors en fp16; no se documentan GGUF ni AWQ/GPTQ |
| Idiomas soportados | Inglés (etiqueta `language: en` en la model card); multilingüe del base no confirmado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards + `model-qwencoin-circuits.safetensors` + `model-leanify-circuits.safetensors`); repo de 22,4 GB |
| Huella base | 17,98 GiB en safetensors; RAM/VRAM mínima recomendada 25 GiB+ |
| Modelo base | Qwen/Qwen3.5-9B |
| Librería | transformers (también `mlx_lm` en Apple Silicon) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.5-9B, un transformer decoder-only de 9,65B parámetros. La intervención de leCore no altera los pesos del base: añade shards laterales que implementan representaciones holográficas reducidas (HRR) y de frecuencia compleja (FHRR) para memoria asociativa, junto con circuitos Qwencoin (hash SHA-256 residente en pesos y protocolo QWork/1) y Leanify/1, orientado a certificados en Lean 4. La model card describe además HoloMachine, un intérprete de secuencias cortas de instrucciones sobre la misma álgebra, con comportamiento determinista y sin pesos opacos dentro del núcleo HRR.

No se documenta el proceso de entrenamiento: no hay número de tokens, composición del dataset, ni mención a RLHF, DPO o SFT. Lo que sí se documenta es el pipeline Unicron de "asimilación", que en el run de 9B sobre RTX 4090 analizó cada matriz y decidió no recortar nada por detectar un régimen de cola pesada bien entrenado; el resultado fue una cuantización a 3,234 bits/peso (369 tensores cuantizados, 3 omitidos, 0 dejados en fp16) con perplejidad de 29,8454 a 29,8400 (−0,018%) en 5 h 10 min. El autor advierte que la mejora está dentro del ruido y no debe interpretarse como ganancia de capacidad.

## Capacidades

- Generación de texto conversacional y razonamiento, heredados del Qwen3.5-9B base.
- Procesamiento image-text-to-text (la etiqueta del pipeline en Hugging Face es `image-text-to-text`), aunque la model card no detalla el módulo de visión.
- Memoria holográfica HRR/FHRR con operaciones de bind y unbind para componer roles, atributos y valores con álgebra invertible.
- Tolerancia a daños en la memoria: según el test citado por el autor, con 16 hechos codificados en 1024 números, destruir el 40% de las posiciones mantiene un 100% de recall, frente a ~0% del empaquetado convencional.
- Ejecución de programas holográficos cortos mediante HoloMachine, con flujos deterministas e inspeccionables.
- Verificación criptográfica de pesos mediante Qwencoin (SHA-256 + QWork/1) sin descargar los pesos base.
- Certificación en Lean 4 mediante los circuitos Leanify/1.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: no confirmadas en la información disponible.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Evaluación de cuantización extrema: usar el checkpoint y los artefactos del run (`qwen9b_result.json`) para reproducir la medición de perplejidad a 3,234 bits/peso y comparar con otras técnicas de cuantización post-entrenamiento en un 9B.
- Investigación en memoria asociativa: prototipar esquemas de recuperación de hechos con bind/unbind FHRR donde la memoria deba degradarse de forma elegante ante corrupción parcial, por ejemplo en sistemas con almacenamiento poco fiable.
- Procesamiento de documentos largos: aprovechar la ventana nativa de 262.144 tokens para resumir o consultar expedientes, contratos o repositorios completos en una sola pasada, sin troceado agresivo.
- Verificación de integridad de pesos en pipelines MLOps: integrar `qwencoin verify` en un pipeline de CI para comprobar que los pesos servidos coinciden con los publicados, sin descargar los shards base.
- Experimentación con certificación formal: usar los circuitos Leanify/1 como banco de pruebas para emitir warrants en Lean 4 asociados a inferencias o a estados de memoria.
- Despliegue local en Apple Silicon: servir el modelo con `mlx_lm.server` en un Mac con memoria unificada suficiente (25 GiB+ de huella base) para asistentes conversacionales de uso personal.
- Chat de demostración sin instalación: probar el modelo en el navegador mediante el endpoint de aichat.fyi enlazado en la model card, útil para evaluaciones rápidas antes de invertir en infraestructura.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas internas del pipeline de asimilación, no benchmarks de capacidad estándar (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

| Metrica | Qwen3.5-9B (RTX 4090) | Qwen3.5-72B (RTX 3060) |
|---|---|---|
| Parámetros | 9,65B | 72B (37 shards) |
| Presupuesto | 0,01 | 0,05 |
| Bits/peso medios | 3,234 | 5,038 |
| Tamaño vs fp16 | 20,21% | 39,75% (145,4 GB → 57,8 GB) |
| Perplejidad antes → después | 29,8454 → 29,8400 | 15,2443 → 15,2389 |
| Delta | −0,018% | −0,04% |
| Tiempo de pared | 5 h 10 min | 2 h 21 min |
| Tensores cuantizados | 369 | 560 |
| Dejados en fp16 / omitidos | 0 / 3 | no disponible / 403 |

La perplejidad del 72B se midió sobre el split de test completo de wikitext-2 (ventana deslizante, 297.193 tokens). El autor insiste en que ambos deltas negativos están dentro del ruido y no evidencian mejora.

## Requisitos de hardware

- VRAM/RAM mínima: 25 GiB+ para los safetensors en fp16 (huella base de 17,98 GiB más overhead de activaciones y contexto).
- GPU de datacenter: A100 40/80 GB, H100, L40S para servir con vLLM o SGLang con contexto largo.
- GPU de consumo: RTX 4090 (24 GB) es insuficiente para el checkpoint fp16 completo; requiere cuantización adicional o descarga por capas. El run de asimilación del 9B se ejecutó en una RTX 4090, pero el artefacto publicado está en fp16.
- Apple Silicon: soporte nativo vía `mlx_lm` (`mlx_lm.server --model staccs/lecore-qwen35-9b-assimilated --port 8080`); requiere memoria unificada de 32 GB o más para trabajar con comodidad.
- Opciones de despliegue: vLLM, SGLang, Transformers, mlx_lm. No se documentan GGUF, llama.cpp ni Ollama; la model card menciona una opción `--reuse-local-gguf` en el script de aichat.fyi, pero no se publican pesos GGUF en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: 22,4 GB de repo, incluyendo los shards laterales de circuitos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lecore-qwen35-9b-assimilated | 9,65B | 262.144 (YaRN ~1M) | Apache 2.0 | safetensors | Añade HRR/FHRR, Qwencoin y Leanify; sin benchmarks de capacidad publicados |
| Qwen/Qwen3.5-9B | 9,65B | 262.144 (YaRN ~1M) | Apache 2.0 | safetensors | Modelo base; referencia para comparar cualquier regresión |
| Qwen3.5-72B (asimilado por el mismo autor) | 72B | no disponible | Apache 2.0 (base) | safetensors | Run de cuantización a 5,038 bits/peso; útil como punto de comparación del pipeline |
| staccs/Qwen3.5-0.8B-lecore-assimilated | 0,8B | no disponible | Apache 2.0 (base) | safetensors | Variante pequeña del mismo pipeline, publicada por el mismo autor |

No se dispone de datos de benchmarks de capacidad que permitan comparar rendimiento real frente a alternativas de la misma categoría; la comparación disponible es de configuración y de métricas internas de cuantización.

## Limitaciones y advertencias

- No hay evidencia de mejora de capacidades frente a Qwen3.5-9B; el propio autor lo califica de "prove run, not a capability-beat".
- Los deltas de perplejidad negativos están dentro del ruido estadístico y no deben citarse como ganancia.
- La model card tiene tono promocional y mezcla afirmaciones verificables con lenguaje de marketing ("holographic memory", "damage-tolerant"); conviene validar cada afirmación de forma independiente.
- El test de tolerancia a daños (40% de posiciones destruidas, 100% de recall) se describe de forma cualitativa y sobre un caso sintético de 16 hechos; no es un benchmark publicado ni replicado.
- Idiomas: solo se declara inglés; el comportamiento multilingüe del base no está confirmado para este checkpoint.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO), lo que impide evaluar sesgos de forma rigurosa.
- Riesgo de alucinación: inherente al modelo base y no mitigado de forma documentada en este checkpoint.
- El repositorio incluye shards laterales propietarios del ecosistema leCore (Qwencoin, Leanify); su interoperabilidad con stacks estándar no está documentada y puede requerir herramientas del autor.
- La licencia Apache 2.0 cubre los pesos derivados del base, pero el uso de los circuitos Qwencoin/Leanify y de los servicios enlazados (aichat.fyi) puede estar sujeto a condiciones adicionales no especificadas.
- Madurez: 68 descargas y 0 likes en el momento de la consulta; sin validación independiente de la comunidad.
- Para producción, la falta de benchmarks de capacidad y de datos de latencia/throughput desaconseja su uso sin una evaluación propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/lecore-qwen35-9b-assimilated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 0.8B del mismo pipeline: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated
- Variante DeepSeek-V4-Flash HRR: https://huggingface.co/staccs/lecore-deepseek-v4-flash-hrr
- Repositorio de la herramienta Qwencoin: https://github.com/staccDOTsol/qwencoin
- Demo en navegador: https://aichat.fyi/?model=staccs/lecore-qwen35-9b-assimilated
- Plugin de un clic: https://aichat.fyi/buzz?model=staccs/lecore-qwen35-9b-assimilated
- Script de ejecución: https://aichat.fyi/run.sh
