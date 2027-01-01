# zeekay/zen4

## Resumen
Zen 4 (80B-A3B) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) disperso de cuarta generación, desarrollado por Hanzo AI, Inc. y la Zoo Labs Foundation, con Zach Kelling (zeekay) como CTO fundador. Esta ficha corresponde a la edición de investigación personal `zeekay/zen4`, un fork de investigación derivado del modelo canónico `zenlm/zen4` y empaquetado específicamente para Apple Silicon mediante MLX en cuantización de 4 bits. El modelo resuelve el problema de servir un modelo de gran capacidad (80.000 millones de parámetros totales) con un coste computacional reducido por token, gracias a que solo activa 3.000 millones de parámetros en cada paso.

La relevancia de esta versión radica en su formato de despliegue: el repositorio ocupa 45,23 GB repartidos en 9 shards `.safetensors`, con cuantización afín de 4 bits (`group_size=64`) y 8 bits en determinados módulos, lo que permite ejecutar un modelo de 80B en hardware Apple Silicon con memoria unificada. El modelo soporta una ventana de contexto de hasta 262.144 tokens y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 4 Hybrid Sparse MoE Transformer |
| Parametros totales | 80B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | Hasta 262.144 tokens |
| Tipos de cuantizacion | MLX afín 4-bit por defecto (`group_size=64`), 8-bit en módulos seleccionados |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, 45,23 GB), librería MLX |

## Arquitectura y entrenamiento
Zen 4 emplea una arquitectura híbrida de tipo Sparse MoE Transformer con 48 capas y un tamaño oculto de 2.048. El diseño MoE disperso activa 3B de los 80B parámetros totales por token, lo que reduce de forma drástica el coste de inferencia frente a un modelo denso equivalente. La model card describe la arquitectura como "Hybrid Sparse MoE Transformer" y la etiqueta como `hybrid-moe`, si bien no detalla qué componentes híbridos concretos (atención lineal, SSM u otros) se combinan con las capas de atención estándar.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se documentan innovaciones de decodificación especulativa o mecanismos de atención lineal más allá de la etiqueta de arquitectura híbrida. El modelo base es `zenlm/zen4`, y esta variante es un fine-tune empaquetado para MLX.

## Capacidades
- Generación de texto conversacional en inglés y chino, con soporte multilingüe adicional según las etiquetas del repositorio.
- Razonamiento y generación de código: el pipeline declarado es `text-generation` y el modelo está orientado a conversación.
- Ventana de contexto de hasta 262.144 tokens, adecuada para tareas de contexto largo.
- Capacidad MoE con 3B parámetros activos, que reduce el coste por token en inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponibles en la información proporcionada.

## Casos de uso
- Análisis de documentos extensos: con 262.144 tokens de contexto, el modelo puede procesar contratos, informes o bases de código completas en una sola ventana, sin necesidad de trocear el contenido.
- Asistentes conversacionales en inglés y chino: el soporte nativo de ambos idiomas lo hace adecuado para atención al cliente bilingüe o herramientas internas de equipos distribuidos.
- Investigación en Apple Silicon: la versión MLX 4-bit permite experimentar con un modelo de 80B en equipos Mac con memoria unificada, algo inviable con formatos sin cuantizar.
- Prototipado de aplicaciones MoE: al activar solo 3B parámetros por token, el modelo es útil para estudiar el comportamiento de routing MoE en entornos de investigación.
- Generación de resúmenes y extracción de información sobre corpus largos, aprovechando la ventana de contexto extendida.
- Evaluación comparativa de cuantización: el formato mixto 4-bit/8-bit permite medir el impacto de la cuantización en calidad frente al modelo base `zenlm/zen4`.
- Despliegue local con `mlx-lm` o `hanzo-engine`, como backend de generación de texto en entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio ocupa 45,23 GB en cuantización MLX 4-bit (con 8-bit en módulos seleccionados), por lo que se requiere al menos esa cantidad de memoria unificada en Apple Silicon para cargar los pesos.
- GPU recomendadas: no disponible en la información proporcionada; el formato MLX está orientado a Apple Silicon (chips de la serie M).
- Cabe en GPU de consumo: el formato MLX no está pensado para GPU NVIDIA/AMD convencionales; en Apple Silicon, requiere un equipo con memoria unificada suficiente (45 GB o más) para cargar los pesos completos.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `hanzo-engine` (`hanzo-engine serve --model zeekay/zen4`) y descarga verificada con `hf download` y `SHA256SUMS`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparación se limita a los datos estructurales del propio modelo:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| zeekay/zen4 (esta ficha) | 80B | 3B | 262.144 tokens | Apache 2.0 | MLX safetensors 4-bit |
| zenlm/zen4 (modelo base) | 80B | 3B | 262.144 tokens | Apache 2.0 | no disponible en la información |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; no hay datos sobre alineación (RLHF/DPO) en la información disponible.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Idiomas: el soporte declarado se centra en inglés y chino; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del modelo base para las atribuciones de terceros.
- Esta es una edición de investigación personal (fork de `zenlm/zen4`), con 0 descargas y 0 likes en el momento de la consulta; no debe tratarse como la versión canónica del modelo.
- El formato MLX limita el despliegue a entornos Apple Silicon; para GPU NVIDIA o despliegues en servidor será necesario recurrir al modelo base en otro formato.
- La model card no detalla los componentes híbridos de la arquitectura ni los datos de entrenamiento, lo que dificulta evaluar su comportamiento en producción.

## Enlaces
- Hugging Face: https://huggingface.co/zeekay/zen4
- Modelo base: https://huggingface.co/zenlm/zen4
- Licencia: https://huggingface.co/zenlm/zen4/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen4/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
- Blog de Zach Kelling: https://blog.zeekay.io
- Web de Zach Kelling: https://zeekay.io
