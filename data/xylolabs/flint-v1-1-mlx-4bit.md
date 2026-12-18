# Xylolabs/flint-v1.1-MLX-4bit

## Resumen

Flint v1.1 MLX 4-bit es una conversión cuantizada del modelo Flint 1.1 de Recursive, un transformer decoder-only de tipo mixture-of-experts (MoE) orientado a agentes de programación. El original cuenta con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, y esta versión ha sido convertida a MLX por Xylolabs para su ejecución en Apple Silicon mediante `mlx-lm`, con pesos en 4 bits y 6 bits en las 167 proyecciones más sensibles a la cuantización.

El modelo está diseñado para investigar bases de código, corregir errores, implementar funcionalidades y escribir tests, con soporte de razonamiento, uso de herramientas multi-turno y una ventana de contexto documentada de 262.144 tokens. Su relevancia radica en que ofrece capacidades de agente de código de nivel frontera en un formato ejecutable localmente en hardware Apple, manteniendo una degradación de precisión controlada frente al checkpoint BF16.

La ficha se centra en la variante MLX 4-bit, aunque incluye las especificaciones del modelo base Flint 1.1 cuando resultan relevantes para evaluar el rendimiento y los requisitos de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only mixture-of-experts (MoE) |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones (2,5B) por token, incluyendo la cabeza de salida; cuerpo activo ~2,2B |
| Longitud de contexto | 262.144 tokens (configuración documentada, incluye prompt y salida generada) |
| Tipos de cuantizacion | 4-bit mixto (4 bits general, 6 bits en 167 proyecciones sensibles); existe variante MLX 8-bit separada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx-lm` |
| Capas | 49: 2 densas seguidas de 47 capas MoE |
| Atención | 35 capas de ventana deslizante (513 tokens) y 14 capas de atención completa |
| Cabezas de atención | 32 query heads y 4 key/value heads; dimensión de cabeza 128 |
| Expertos por capa MoE | 256 expertos enrutados, 6 seleccionados por token, más un experto compartido siempre activo |
| Vocabulario | 150.144 tokens |
| Entrada / salida | Texto / texto |
| Fecha de corte de conocimiento | Junio de 2026 |
| Tamaño del repo | 25,0 GB |

## Arquitectura y entrenamiento

Flint 1.1 emplea una arquitectura Transformer decoder-only con mezcla de expertos: 49 capas en total, de las cuales las dos primeras son densas y las 47 restantes son capas MoE. Cada capa MoE dispone de 256 expertos enrutados, de los que se seleccionan 6 por token, además de un experto compartido siempre activo. La atención combina 35 capas de ventana deslizante de 513 tokens (el token actual más los 512 anteriores) con 14 capas de atención completa; las capas de ventana usan RoPE y las de atención completa no aplican codificación posicional. Incorpora normalización QK por cabeza (RMSNorm) y attention sinks aprendidos por cabeza.

El modelo está entrenado específicamente para agentes de programación, con soporte de razonamiento y uso de herramientas multi-turno. La model card menciona mejoras en generalización entre harnesses de agente y una mayor robustez a la cuantización: según los datos del autor, la cuantización NVFP4 simulada en BF16 reduce la tasa de resolución en 1,2 puntos (de 92,0% a 90,8%) frente a 3,4 puntos en la versión anterior Flint. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La variante MLX 4-bit de Xylolabs aplica una cuantización mixta: 4 bits en la mayoría de pesos y 6 bits en las 167 proyecciones más sensibles, lo que según sus mediciones de divergencia KL y acuerdo top-1 frente al BF16 mantiene una fidelidad razonable (KL media de 0,81 en WikiText-2 y acuerdo top-1 del 74,33%).

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Programación y agente de código: investigación de bases de código, corrección de errores, implementación de funcionalidades y escritura de tests.
- Uso de herramientas (tool calling / function calling) multi-turno, con baja tasa de errores de llamada a herramienta según el autor (≤0,4% en seis harnesses de agente).
- Soporte de agentes y razonamiento multi-paso con contexto largo de hasta 262.144 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento (reasoning) integrado en el entrenamiento del modelo base.
- Entrada y salida exclusivamente de texto; no se mencionan capacidades de visión ni audio.

## Casos de uso

- Agente de programación autónomo en local: el modelo puede explorar un repositorio, localizar la causa de un fallo, aplicar un parche y ejecutar tests dentro de un bucle de herramientas, aprovechando su entrenamiento específico para harnesses de agente y su ventana de 262.144 tokens para mantener el contexto del proyecto.
- Asistente de corrección de errores en producción: integrado en un pipeline de CI/CD mediante tool calling, el modelo puede recibir el fallo de un test, inspeccionar los archivos implicados y proponer una corrección verificable, con una tasa de errores de llamada a herramienta reportada inferior al 0,4%.
- Generación de tests unitarios: dado un módulo y su documentación, el modelo puede generar casos de prueba y ejecutarlos mediante herramientas, lo que resulta adecuado por su entrenamiento en tareas de escritura de tests dentro de harnesses de código.
- Refactorización asistida de bases de código grandes: la combinación de ventana de contexto de 262.144 tokens y capas de atención completa permite razonar sobre archivos extensos y dependencias cruzadas sin trocear en exceso el contexto.
- Automatización de tareas de búsqueda y recuperación en repositorios: el modelo obtiene 66,6% en WideSearch (Item F1), por lo que puede emplearse en flujos de búsqueda de información técnica dentro de documentación y código.
- Evaluación y prototipado en Apple Silicon: al estar convertido a MLX 4-bit, permite probar un agente de código de 39,8B parámetros en un Mac con memoria unificada, sin depender de GPUs NVIDIA, para experimentación y desarrollo local.
- Atención al cliente técnica con acceso a herramientas: el modelo puede gestionar conversaciones multi-turno con contexto largo y llamar a APIs internas para consultar estado de tickets o documentación, aunque su especialización principal es el código.

## Benchmarks y rendimiento

Resultados publicados por el autor para Flint 1.1 (modelo base, no específicos de la variante MLX 4-bit). Configuración de evaluación: temperatura 1,0, top-p 0,95, top-k 20.

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado) | 66,8% |
| WideSearch | 66,6% |
| IFEval | 96,2% |

Métricas de cuantización de la variante MLX 4-bit frente al BF16 de Flint v1.1 (chunks de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33% | 0,611345 | 80,43% | 0,765404 | 75,95% |
| Xylolabs MLX 8-bit | 42,30 GB | 0,290489 | 87,07% | 0,214646 | 89,98% | 0,276756 | 87,82% |

Robustez de cuantización reportada por el autor: la cuantización NVFP4 simulada en BF16 reduce la tasa de resolución media en seis harnesses de agente de 92,0% a 90,8% (1,2 puntos), frente a una caída de 3,4 puntos en Flint.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el repo ocupa 25,0 GB, por lo que se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead del runtime.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (Mac con 32 GB o más; idealmente 48–64 GB para contexto largo).
- GPU recomendadas para el modelo base BF16: una B300 o H200 por réplica según la model card original, con el kit SGLang incluido.
- Cabe en GPU de consumo: no para el modelo completo; la variante MLX 4-bit está pensada para Apple Silicon, no para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (requiere versión main posterior al tag v0.32.2, commit `2d4df8d9`, y MLX 0.32.5) para la variante MLX; SGLang para el checkpoint BF16 en NVIDIA.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Flint v1.1 MLX 4-bit (Xylolabs) | 39,8B totales / ~2,5B activos | 262.144 tokens | Apache 2.0 | Hugging Face, MLX | Cuantización 4-bit mixta para Apple Silicon |
| Flint v1.1 (RecursiveSI, BF16) | 39,8B totales / ~2,5B activos | 262.144 tokens | Apache 2.0 | Hugging Face, SGLang | Checkpoint de referencia, requiere B300/H200 |
| Flint v1.1 MLX 8-bit (Xylolabs) | 39,8B totales / ~2,5B activos | 262.144 tokens | Apache 2.0 | Hugging Face, MLX | Mayor fidelidad (KL 0,29 vs 0,81), 42,30 GB |

No se dispone en la información proporcionada de comparativas con modelos de otros desarrolladores de la misma categoría (agentes de código MoE de ~40B).

## Limitaciones y advertencias

- La cuantización 4-bit introduce una degradación medible: el acuerdo top-1 con el BF16 baja al 74,33% en WikiText-2 y al 75,95% en texto reservado, frente al 87% de la variante 8-bit. Para tareas sensibles a la precisión podría ser preferible la versión 8-bit.
- El modelo está especializado en código y agentes; su rendimiento en tareas generales de conversación o dominios no técnicos no está documentado.
- Idiomas soportados no disponibles: no se puede garantizar un buen rendimiento en castellano u otros idiomas distintos del inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código puede generar APIs o dependencias inexistentes, por lo que conviene validar con ejecución real de tests.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y el archivo NOTICE con el registro de conversión y cuantización.
- Requiere versiones específicas de `mlx-lm` (main posterior a v0.32.2) y MLX 0.32.5; el soporte de Flint no está en versiones estables anteriores.
- El código de modelado de Transformers no está incluido en el repositorio del modelo base; el despliegue en NVIDIA depende del kit SGLang.
- Los benchmarks publicados corresponden al modelo base BF16, no a esta variante cuantizada; el rendimiento real en MLX 4-bit puede ser inferior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Organización RecursiveSI: https://huggingface.co/RecursiveSI
- Motor local Recursive: https://github.com/recursive-oss/rec
- Documentación Recursive: https://docs.recursive.com/getting-started
- MLX: https://github.com/ml-explore/mlx
- Repositorio de conversión Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
