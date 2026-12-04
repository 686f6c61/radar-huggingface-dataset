# Xylolabs/flint-v1.1-MLX-8bit

## Resumen

Flint v1.1 MLX 8-bit es la conversión cuantizada a 8 bits del checkpoint BF16 RecursiveSI/flint-v1.1, publicada por Xylolabs para su uso con la librería MLX de Apple en el runtime mlx-lm. El modelo original lo desarrolla Recursive y es un transformer decoder-only de tipo mezcla de expertos (MoE) orientado específicamente a agentes de código: investigar repositorios, corregir errores, implementar funcionalidades y escribir tests. Cuenta con 39.800 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que permite un coste de inferencia mucho menor que el de un modelo denso del mismo tamaño.

La relevancia de esta ficha concreta reside en que empaqueta el modelo para hardware Apple Silicon con pesos de 8 bits (42,3 GB), manteniendo una divergencia KL media de 0,29 frente al BF16 en WikiText-2 y un 87,07 % de acuerdo top-1, además de un 89,98 % de acuerdo top-1 en datos de chat. El modelo base documenta una ventana de contexto de 262.144 tokens, aunque la model card del quantizado limita el contexto práctico a 124K en configuraciones de 64 GB de memoria unificada y permite los 256K completos a partir de 96 GB.

Se trata de un lanzamiento muy reciente (3 de diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha, por lo que debe evaluarse con cautela en producción. La licencia Apache 2.0 facilita su uso comercial, y el modelo base incluye un kit de servicio SGLang para NVIDIA, mientras que esta variante cubre el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 39.785.285.888 (39,8B) |
| Parametros activos | Aproximadamente 2,5B por token, incluida la cabeza de salida |
| Longitud de contexto | 262.144 tokens documentados en el modelo base; 124K en 64 GB de memoria unificada y 256K desde 96 GB segun la model card del quantizado |
| Tipos de cuantizacion | 8 bits (esta variante MLX); el modelo base menciona NVFP4 de 4 bits y existe una variante MLX 4-bit mix de 24,94 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only MoE con 49 capas: 2 capas densas seguidas de 47 capas MoE. Cada capa MoE dispone de 256 expertos enrutados, de los que se seleccionan 6 por token, más un experto compartido siempre activo. La atención combina 35 capas de ventana deslizante (513 tokens: el token actual y los 512 precedentes) con 14 capas de atención completa; las primeras usan RoPE y las segundas no aplican codificación posicional. Emplea 32 cabezas de consulta y 4 de clave/valor con dimensión de cabeza 128, normalización QK RMSNorm por cabeza y attention sinks aprendidos por cabeza.

No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del modelo base sí documenta una innovación relevante: la robustez frente a cuantización, con una caída de solo 1,2 puntos en la tasa de resolución al pasar a NVFP4 de 4 bits (92,0 % a 90,8 %), frente a los 3,4 puntos que perdía la versión anterior Flint. Esta variante MLX 8-bit conserva además los pesos en safetensors y requiere mlx-lm posterior a la etiqueta v0.32.2 (commit 2d4df8d9) con MLX 0.32.5.

## Capacidades

- Generación de texto y razonamiento, con soporte explícito de modo de razonamiento en el modelo base.
- Programación y agentes de código: investigación de repositorios, corrección de errores, implementación de funcionalidades y escritura de tests.
- Uso de herramientas multi-turno (tool calling / function calling), con errores de llamada no ejecutable inferiores al 0,4 % en seis arneses de agente distintos.
- Generalización entre arneses: Pi, Mini-SWE-Agent (incluidos argumentos renombrados), Claude Code, Cline y Codex.
- Razonamiento multi-paso y ejecución de tareas largas de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión ni audio según la información disponible; el modelo base solo declara entrada y salida de texto.

## Casos de uso

- Reparación automática de errores en repositorios: el modelo puede recibir un informe de fallo y el árbol del proyecto, localizar la causa e implementar un parche, aprovechando sus 256K tokens de contexto para mantener varios ficheros relevantes en memoria.
- Implementación de funcionalidades guiadas por especificación: dado un issue o una descripción, el modelo planifica los cambios, edita los ficheros y verifica el resultado dentro de un arnés de agente como Mini-SWE-Agent.
- Generación y mantenimiento de tests: escribe pruebas unitarias y de integración sobre código existente, una tarea para la que el modelo base reporta 91,5 % en SWE-bench Pro v2.
- Integración en pipelines de CI/CD: con tool calling fiable y una tasa de errores de llamada inferior al 0,4 %, puede conectarse a herramientas de compilación, linters y ejecutores de tests para automatizar revisiones.
- Asistente de terminal y operaciones: el 64,5 % en Terminal-Bench 2.1 indica que puede resolver tareas de línea de comandos de varios pasos, útil para scripts de aprovisionamiento o diagnóstico.
- Búsqueda y síntesis sobre documentación técnica: el 66,6 % en WideSearch sugiere uso en tareas de recuperación amplia, como localizar APIs o dependencias en bases de código grandes.
- Despliegue local en estaciones de trabajo Apple: al ejecutarse con mlx-lm en Mac Studio con memoria unificada de 48 a 512 GB, permite un agente de código privado sin enviar el código a servicios externos.

## Benchmarks y rendimiento

Resultados del modelo base Flint 1.1 (temperatura 1.0, top-p 0.95, top-k 20; pass@1 medio sobre 5 intentos salvo donde se indica):

| Benchmark | Resultado | Notas |
|---|---:|---|
| Terminal-Bench 2.1 | 64,5 % | Terminus 2; las soluciones por recuperación web cuentan como fallo |
| SWE-bench Pro v2 | 91,5 % | mini-swe-agent |
| SWE-bench Verified | 76,6 % | mini-swe-agent |
| MCP-Atlas (filtrado) | 66,8 % | pass@0.75 sobre 407/500 tareas sin tareas rotas |
| WideSearch | 66,6 % | Item F1 |
| IFEval | 96,2 % | pass@1 medio |
| Tasa de resolución en 6 arneses | 91,0 %–93,5 % | 200 tareas por arnés, un intento |
| Errores de tool-call | ≤0,4 % | seis arneses de código |

Fidelidad de la cuantización MLX 8-bit frente al BF16 (mlx-lm 2d4df8d9, fragmentos de 512 tokens):

| Cuantización | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 42,30 GB | 0,290489 | 87,07 % | 0,214646 | 89,98 % | 0,276756 | 87,82 % |
| MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33 % | 0,611345 | 80,43 % | 0,765404 | 75,95 % |

## Requisitos de hardware

- VRAM o memoria unificada: 42,3 GB para los pesos de 8 bits; la model card indica 48 GB como mínimo práctico y recomienda 64 GB o más para contexto amplio.
- Contexto según memoria: 124K tokens con 64 GB en Mac Studio M5 Max de 40 núcleos GPU; 256K con 96 GB (M5 Ultra), 128 GB (M5 Max), 256 GB (M5 Ultra) y 512 GB (M5 Ultra de 80 núcleos GPU).
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac Studio M5 Max y M5 Ultra). Para NVIDIA, el modelo base ofrece un kit de servicio SGLang y variantes cuantizadas separadas, no incluidas en este repositorio.
- Cabe en GPU de consumo: no en el sentido habitual; requiere al menos 48 GB de memoria, por lo que no entra en tarjetas de 24 GB. La variante MLX 4-bit mix de 24,94 GB es la opción para equipos de 32 GB.
- Opciones de despliegue: mlx-lm (comandos `mlx_lm.generate` y `mlx_lm.chat`) con MLX 0.32.5 y el commit 2d4df8d9 de mlx-lm; para NVIDIA, SGLang según el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Flint v1.1 MLX 8-bit (esta ficha) | 39,8B | ~2,5B | 262.144 (124K–256K segun memoria) | Apache 2.0 | MLX en Hugging Face |
| Flint v1.1 BF16 (base) | 39,8B | ~2,5B | 262.144 | Apache 2.0 | Hugging Face, kit SGLang |
| Flint v1.1 MLX 4-bit mix | 39,8B | ~2,5B | 256K en 48 GB | Apache 2.0 | MLX en Hugging Face |
| Flint (version anterior) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparación de rendimiento entre Flint 1.1 y Flint solo está documentada en la robustez a cuantización: 92,0 % frente a 81,6 % de tasa de resolución media en BF16, y 90,8 % frente a 78,2 % en 4 bits. No se dispone de datos de benchmarks de modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en código y agentes; su comportamiento en dominios generales, creativos o conversacionales no está documentado.
- Idiomas soportados no declarados: no hay garantía de calidad fuera del inglés y no se especifica cobertura multilingüe.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en la generación de APIs, dependencias o rutas de fichero inexistentes; conviene validar con ejecución real y tests.
- El contexto práctico depende de la memoria: con 64 GB se limita a 124K tokens, la mitad de los 262.144 documentados.
- Requiere versiones concretas de software (MLX 0.32.5 y mlx-lm en el commit 2d4df8d9); otras versiones pueden no cargar el modelo correctamente.
- Repositorio con cero descargas y cero likes en el momento de la ficha: sin validación comunitaria ni informes independientes de calidad.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisar el fichero NOTICE, que registra la conversión y cuantización realizadas por Xylolabs.
- La ficha no reporta latencia ni throughput, por lo que el dimensionamiento de producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organización Recursive en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentación de Recursive: https://docs.recursive.com/getting-started
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
