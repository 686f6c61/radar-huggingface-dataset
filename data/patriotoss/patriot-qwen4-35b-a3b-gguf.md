# PatriotOSS/Patriot-Qwen4-35B-A3B-GGUF

## Resumen

Patriot-Qwen4-35B-A3B-GGUF es una cuantización GGUF del modelo Qwen4-35B-A3B de Qwen, preparada por PatriotOSS para su ejecución en GPUs de consumo con solo 6-8 GB de VRAM. El modelo base combina una arquitectura híbrida MoE (Mixture of Experts) con una tabla de n-gramas por capa denominada Engram, sumando 56.376.690.560 elementos de parámetros totales, de los cuales 35B corresponden al MoE (con 3B activos por token) y 20.5B a la tabla Engram.

La propuesta de PatriotOSS es reducir la huella de memoria del camino denso residente en GPU en 275,32 MiB respecto a la cuantización IQ3_XXS de ISTA-DASLab, manteniendo los 120 tensores de expertos enrutados 100% bit-exactos. El objetivo es liberar espacio para la caché de expertos en VRAM de llama.cpp y evitar el spill de VRAM en Windows WDDM, permitiendo contextos de 64K-128K sin desbordamiento.

Es relevante porque demuestra que un modelo de 35B MoE con capacidades de visión, código y agentes puede ejecutarse en tarjetas como la RTX 4060 de 8 GB mediante cuantización agresiva del camino denso y decodificación especulativa DFlash2, con velocidades declaradas de hasta 58,2 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE + Engram (30 capas Gated DeltaNet + 10 capas de atención completa dispersa, 256 expertos con 8 activos) |
| Parametros totales | 56.376.690.560 (35B MoE + 20.5B tabla Engram) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 64K-128K (según la model card) |
| Tipos de cuantizacion | IQ3_XXS (expertos enrutados), Q6_K (expertos compartidos y hyper-connections), Q8_0 (proyecciones densas y routers), IQ4_NL (tabla Engram), BF16 (proyector de visión), Q4_K/Q6_K (draft DFlash2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split en 2 archivos para pesos principales + mmproj + draft) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina 40 capas: 30 capas de Gated DeltaNet (atención lineal) y 10 capas de atención completa dispersa. El bloque MoE cuenta con 256 expertos por capa, de los cuales 8 se activan por token, más expertos compartidos. Adicionalmente incorpora una tabla de n-gramas por capa (Engram) de 20.5B elementos que actúa como memoria de lookup, almacenada en RAM del sistema (10,73 GiB) sin coste de VRAM.

La cuantización de PatriotOSS parte de la versión GSQ-RCO IQ3_XXS de ISTA-DASLab, manteniendo los 120 tensores de expertos enrutados bit-exactos y comprimiendo únicamente el camino denso residente en GPU: los expertos compartidos y hyper-connections pasan de Q8_0 a Q6_K (280 tensores), las proyecciones 2D en GPU pasan de BF16 a Q8_0 (74 tensores) y los routers MoE pasan de F32 a Q8_0 (40 tensores). Se incluye un modelo draft DFlash2 opcional para decodificación especulativa con verificación sin pérdida por parte del modelo objetivo. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni proceso de alineación (RLHF/DPO) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional (pipeline image-text-to-text).
- Generación de código, con etiquetas específicas de "coding" en el repositorio.
- Capacidades de visión mediante el proyector multimodal `qwen3vl_merger` en BF16 (puede ejecutarse en CPU con `--no-mmproj-offload`).
- Soporte para flujos agénticos y multi-paso (etiqueta "agentic").
- Decodificación especulativa opcional con DFlash2 para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente de código local en GPU de 6-8 GB: el modelo puede generar código en un equipo con RTX 4060 8 GB manteniendo contextos de 64K-128K, gracias a que la tabla Engram reside en RAM y los expertos enrutados se cachean dinámicamente en VRAM.
- Atención al cliente automatizada multi-turno: la ventana de contexto de 64K-128K permite gestionar conversaciones largas con historial extenso sin truncar, y el modo conversacional del pipeline image-text-to-text facilita integrar capturas o documentos como entrada.
- Análisis de documentos con imágenes: el proyector de visión BF16 permite procesar capturas de pantalla, diagramas o documentos escaneados junto con texto, ejecutándose en CPU si no hay VRAM disponible.
- Agentes autónomos de desarrollo: las etiquetas "agentic" y "coding" indican soporte para tareas de múltiples pasos, adecuado para pipelines que requieran planificación y ejecución de acciones sobre repositorios.
- Despliegue en estaciones de trabajo con RAM abundante y GPU modesta: con 32 GB de RAM del sistema y una GPU de 6-8 GB, el modelo completo (27,9 GB en repo) puede servirse localmente sin depender de la nube.
- Prototipado rápido con llama.cpp: al ser GGUF compatible con llama.cpp b13468 sin modificaciones, se puede integrar en flujos existentes de inferencia local con `--moe-cache-mib` para ajustar la caché de expertos.
- Evaluación de cuantizaciones para investigación: el repositorio incluye `manifest.json` con hashes de corpus, métricas KLD/PPL y resultados de la suite de fiabilidad, útil para reproducir experimentos de cuantización.

## Benchmarks y rendimiento

Datos declarados en la model card (verificados según el autor en RTX 4060 8 GB, Intel Core i5-13400F, 32 GB DDR4-3200, Windows 11, driver 621.40, llama.cpp b13468 sin modificar):

| Metrica | Valor |
|---|---|
| Decodificación de código con DFlash2 | hasta 58,2 tok/s |
| Decodificación standalone | 49,8 tok/s |
| Prefill | 924-962 tok/s |
| Suite de fiabilidad b13468 | 15/18 PASS |
| Huella GPU del modelo | 1.550,08 MiB |
| Draft DFlash2 en GPU | 224,45 MiB (pesos) |
| Ahorro de VRAM vs upstream | -275,32 MiB (camino denso) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,55 GB para el camino denso del modelo principal más unos 224 MB del draft DFlash2 si se usa decodificación especulativa; la caché de expertos MoE se gestiona con `--moe-cache-mib` y consume VRAM adicional según configuración.
- GPU recomendadas: RTX 4060 8 GB (verificada por el autor); el repositorio está etiquetado para 6-8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 6-8 GB como la RTX 4060; también en GPUs superiores (A100, H100, RTX 4090) con mayor margen para caché de expertos.
- RAM del sistema: 32 GB recomendados (24 GB mínimo con mmap NVMe rápido), ya que la tabla Engram (10,73 GiB) y los tensores de expertos enrutados (11,28 GiB) se mapean en RAM.
- Opciones de despliegue: llama.cpp (versión ≥ b13468 sin modificar), con soporte de `--moe-cache-mib` y `--no-mmproj-offload`; compatible con el ecosistema GGUF (Ollama, entre otros, aunque no se mencionan explícitamente en la información).
- Latencia y throughput: 49,8 tok/s standalone y hasta 58,2 tok/s con DFlash2 en RTX 4060 8 GB; prefill de 924-962 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Patriot-Qwen4-35B-A3B-GGUF | 56,4B totales (35B MoE + 20,5B Engram), 3B activos | 64K-128K | 49,8-58,2 tok/s en RTX 4060 8 GB | Apache-2.0 | Hugging Face (PatriotOSS) |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 56,4B totales (mismo base) | no disponible | no disponible | Apache-2.0 (según repo) | Hugging Face (ISTA-DASLab) |
| Qwen/Qwen4-35B-A3B | 56,4B totales, 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face (Qwen) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks de modelos alternativos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere 32 GB de RAM del sistema recomendados (24 GB mínimo) por la tabla Engram y los expertos enrutados en RAM; equipos con menos memoria pueden sufrir degradación severa.
- El rendimiento declarado está verificado en un entorno concreto (RTX 4060 8 GB, Windows 11, driver 621.40, llama.cpp b13468); otros entornos pueden variar.
- La cuantización IQ3_XXS de los expertos enrutados introduce pérdida de precisión respecto al modelo original en BF16; no se han publicado métricas KLD/PPL completas en la información disponible.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgo.
- Idiomas soportados no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar la atribución de Qwen, ISTA-DASLab, Unsloth AI y RadixArk según el archivo NOTICE.
- El modelo draft DFlash2 es opcional; sin él, el rendimiento baja a 49,8 tok/s.
- La suite de fiabilidad reporta 15/18 PASS, lo que indica 3 fallos en las pruebas del autor; no se detallan cuáles.

## Enlaces

- Hugging Face: https://huggingface.co/PatriotOSS/Patriot-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización upstream ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- llama.cpp b13468: https://github.com/ggml-org/llama.cpp/releases/tag/b13468
- Papers referenciados (arXiv): arxiv:2604.18556, arxiv:2605.00649
