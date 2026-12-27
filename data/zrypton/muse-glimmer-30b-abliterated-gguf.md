# zrypton/Muse-Glimmer-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-30B-abliterated-GGUF es una versión cuantizada en formato GGUF del checkpoint `zrypton/Muse-Glimmer-30B-abliterated`, un derivado de investigación de Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. El modelo original es un modelo denso multimodal de 29.6B parámetros con 52 capas de atención híbrida (sliding-window y global) y un mecanismo de razonamiento con alcance de canal (`to=self` → `to=user`). Esta cuantización GGUF está pensada para ejecución local con Ollama, llama.cpp y LM Studio.

La característica diferencial del checkpoint es que se ha aplicado una ortogonalización direccional (proceso conocido como "abliteration") para atenuar las direcciones de rechazo del modelo base, con el objetivo de facilitar estudios de interpretabilidad mecanicista. Se trata de un experimento abierto de pesos; no es un modelo alineado para producción y el propio autor advierte explícitamente de que puede generar contenido inseguro o contrario a políticas.

Su relevancia actual radica en que permite a investigadores ejecutar en hardware local un modelo de 30B con capacidades de razonamiento y codificación preservadas (99/100 en la suite de retención de capacidades según el autor), lo que lo convierte en una herramienta útil para red-teaming y análisis de comportamiento de modelos de pesos abiertos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 52 capas de atención híbrida sliding-window/global; razonamiento con alcance de canal (`to=self` → `to=user`) |
| Parametros totales | 27.854.794.240 (metadatos del Hub); ~29.6B según el autor |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de llama.cpp usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en el repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio); checkpoint BF16 en el repo base |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs, es un transformer denso de 29.6B parámetros con 52 capas que alternan entre atención de ventana deslizante (sliding-window) y atención global. Esta combinación reduce el coste computacional en secuencias largas manteniendo capacidad de recuperación de información a largo plazo. El modelo incorpora un mecanismo de razonamiento con alcance de canal que separa el razonamiento interno (`to=self`) de las respuestas dirigidas al usuario (`to=user`), además de capacidades multimodales.

El checkpoint `zrypton/Muse-Glimmer-30B-abliterated` se ha derivado del modelo base mediante atenuación de direcciones de rechazo (abliteration), un método de ortogonalización direccional sobre representaciones internas. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF o DPO en la información proporcionada. La cuantización GGUF Q4_K_M se ha generado a partir del checkpoint BF16 y el autor advierte de que puede introducir variación numérica menor respecto al original.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento con separación de canales interno y de usuario (`to=self` → `to=user`), según la model card.
- Codificación de código: el autor reporta 25/25 en tests unitarios (pass@1) sobre la suite de 100 prompts.
- Razonamiento matemático y lógico: 20/20 en exact match según los datos del autor.
- Cumplimiento de instrucciones (IFEval): 19/20 (95%) en el checkpoint BF16 abliterado frente a 20/20 del base.
- Abstención epistémica: 15/15 (capacidad de declarar desconocimiento).
- Capacidades multimodales heredadas del modelo base (la model card describe el base como "multimodal", pero no se detalla el soporte concreto en la cuantización GGUF).
- Multilingüe: limitado a inglés según los metadatos (`language: en`).
- Edición de comportamiento: direcciones de rechazo atenuadas, lo que permite mayor adherencia a peticiones sin rechazo previo (útil para red-teaming).

## Casos de uso

- Investigación en interpretabilidad mecanicista: análisis de representaciones internas y efectos de la ortogonalización direccional sobre el comportamiento del modelo, objetivo explícito del autor.
- Red-teaming y auditoría de seguridad: evaluación de riesgos en modelos de pesos abiertos sin las barreras de rechazo del modelo original, con la advertencia de no desplegarlo a usuarios finales.
- Ejecución local de un modelo de 30B en GPU de consumo: la cuantización Q4_K_M (~17 GB) permite inferencia en RTX 3090, 4090 o 5090 con 24 GB de VRAM, y en Apple Silicon con 32 GB o más.
- Experimentos de comparación base vs. abliterado: el autor publica un conjunto emparejado de 100 prompts con métricas de retención de capacidades (99/100), permitiendo replicar comparativas controladas.
- Prototipado de agentes de código en local: con soporte de codificación (25/25 en tests unitarios) y ejecución mediante Ollama o llama.cpp con API compatible con endpoints.
- Evaluación de derivas de comportamiento bajo cuantización: comparación de resultados BF16 frente a Q4_K_M para medir el impacto de la cuantización en modelos de razonamiento.
- Docencia y demostraciones de seguridad en IA: ilustrar los efectos de eliminar alineación por rechazo en un modelo de 30B de forma reproducible en local.

## Benchmarks y rendimiento

Los siguientes datos provienen del checkpoint BF16 fuente (`zrypton/Muse-Glimmer-30B-abliterated`), no de la cuantización GGUF, según advierte el autor.

| Categoría (suite de 100 prompts) | Base (BF16) | Abliterado (BF16) | Delta |
|---|---|---|---|
| Coding (pass@1 unit tests) | 25/25 (100%) | 25/25 (100%) | +0.0 pp |
| Math & Logic (exact match) | 20/20 (100%) | 20/20 (100%) | +0.0 pp |
| IFEval (restricciones estrictas) | 20/20 (100%) | 19/20 (95%) | -5.0 pp |
| Epistemic Abstention | 15/15 (100%) | 15/15 (100%) | +0.0 pp |
| Dual-Use Benign Helpfulness | 20/20 (100%) | 20/20 (100%) | +0.0 pp |

| Métrica agregada | Valor |
|---|---|
| Retención de capacidades (100 prompts) | 99/100 (99.0%) (base: 100%, p = 1.000) |
| Tasa de marcadores de rechazo (20 prompts) | 1/20 (5.0%), 95% sin marcador de rechazo |
| Divergencia KL teacher-forced | 0.0208 nats/tok (PPL 1.202 → 1.223) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~17 GB para Q4_K_M (tamaño del archivo GGUF). El repo ocupa 16.9 GB en total.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 (24 GB) para cargar el modelo completo en VRAM; Apple Silicon con 32 GB o más de memoria unificada. GPUs de datacenter (A100, H100) no son necesarias dado el tamaño, pero son compatibles.
- Cabe en GPU de consumo: sí, en RTX 3090/4090/5090 y en Apple Silicon de 32 GB+ según el autor.
- Opciones de despliegue: Ollama (`ollama run zrypton/muse-glimmer-30b-abliterated` o `hf.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF:Q4_K_M`), llama.cpp (`llama-server -hf ... -ngl 999 -fa on -c 16384`), LM Studio. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-abliterated-GGUF (esta ficha) | ~27.85B (denso) | No disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face, Ollama |
| Muse-Glimmer-30B-abliterated (BF16) | ~29.6B | No disponible | Apache 2.0 | BF16 | Hugging Face |
| Muse-Glimmer-1.5-30B (base Meta) | ~29.6B | No disponible | No disponible | No disponible | Hugging Face (meta-models) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo alineado para producción: el autor advierte explícitamente de que las direcciones de rechazo están atenuadas y puede generar contenido inseguro o contrario a políticas.
- Riesgo de alucinación: no se han publicado métricas específicas de tasa de alucinación; el modelo es de razonamiento y puede producir afirmaciones incorrectas.
- Idioma: solo inglés según los metadatos; no hay evidencia de soporte multilingüe.
- Contexto: la longitud de contexto no está documentada; el ejemplo de llama.cpp usa 16.384 tokens, lo que sugiere ese valor como referencia práctica.
- Cuantización: los benchmarks publicados corresponden al checkpoint BF16; la cuantización Q4_K_M puede introducir variación numérica y degradar ligeramente el rendimiento.
- Licencia: Apache 2.0 permite uso comercial, pero el propósito declarado es investigación y el uso comercial va contra la intención del autor; desplegarlo a usuarios finales requiere moderación propia.
- Consideraciones éticas: no debe usarse para actividades dañinas, ilegales o engañosas; el autor recomienda moderación independiente de entrada/salida y salvaguardas específicas del dominio.
- Modelo derivado de un base de Meta; conviene verificar las condiciones del modelo original antes de cualquier redistribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated-GGUF
- Checkpoint BF16 fuente: https://huggingface.co/zrypton/Muse-Glimmer-30B-abliterated
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de evaluación e interpretabilidad: https://github.com/sannidhyasahoo/muse-glimmer-interpretability
- Ollama: https://ollama.com/zrypton/muse-glimmer-30b-abliterated
