# Xylolabs/flint-v1.1-MLX-4bit

## Resumen

Flint v1.1 MLX 4-bit es la conversión cuantizada a 4 bits del modelo Flint v1.1 de Recursive, un transformer decoder-only de arquitectura mixture-of-experts (MoE) con 39,8 mil millones de parámetros totales y aproximadamente 2,5 mil millones activos por token. El paquete ha sido preparado por Xylolabs para ejecutarse con MLX y `mlx-lm` en Apple Silicon, con pesos de 4 bits y precisión de 6 bits en las 167 proyecciones más sensibles a la cuantización. El repositorio ocupa 24,94 GB.

El modelo está orientado a agentes de programación: investigar bases de código, corregir errores, implementar funcionalidades y escribir tests, con soporte de razonamiento y uso de herramientas en múltiples turnos. Su configuración documentada alcanza los 262.144 tokens de contexto, con una ventana deslizante de 513 tokens en 35 de las 49 capas y atención completa en las 14 restantes.

La relevancia del paquete reside en que permite ejecutar un MoE de 39,8B en hardware de Apple Silicon con una pérdida de fidelidad medida frente al BF16 original (KL media de 0,812588 en WikiText-2 y 74,33 % de acuerdo top-1), lo que facilita el desarrollo local de agentes de código sin depender de GPUs NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts (49 capas: 2 densas y 47 MoE) |
| Parametros totales | 39,8B |
| Parametros activos | Aproximadamente 2,5B por token (unos 2,2B sin cabeza de salida) |
| Longitud de contexto | 262.144 tokens documentados (prompt y salida generada) |
| Tipos de cuantizacion | 4 bits con 6 bits en las 167 proyecciones más sensibles; variante MLX 8-bit disponible por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

Flint v1.1 emplea un transformer decoder-only MoE de 49 capas: 2 densas seguidas de 47 capas MoE. Cada capa MoE contiene 256 expertos enrutados, con 6 seleccionados por token, más un experto compartido siempre activo. La atención combina 35 capas de ventana deslizante de 513 tokens (token actual más 512 precedentes) con 14 capas de atención completa; las capas de ventana usan RoPE como codificación posicional, mientras que las de atención completa no aplican codificación posicional. Hay 32 cabezas de query y 4 de key/value, con dimensión de cabeza 128, normalización QK RMSNorm por cabeza y *attention sinks* aprendidas por cabeza. El vocabulario tiene 150.144 tokens y el corte de conocimiento declarado es junio de 2026.

El repositorio de esta ficha no contiene el BF16 original, sino la conversión realizada por Xylolabs con MLX y `mlx-lm`, aplicando cuantización de 4 bits con 6 bits en las 167 proyecciones más sensibles. La model card del modelo base no detalla el volumen de tokens de entrenamiento ni el uso de RLHF o DPO. Sí se documenta que el entrenamiento prioriza la generalización entre harness de agentes de código: sobre seis harness distintos (200 tareas de programación cada uno, un solo intento) mantiene tasas de resolución del 91,0 % al 93,5 % y reduce los errores de llamadas a herramientas no ejecutables a ≤0,4 %. La cuantización NVFP4 simulada en BF16 reduce la tasa de resolución 1,2 puntos (92,0 % a 90,8 %), frente a 3,4 puntos en la versión anterior Flint.

## Capacidades

- Generación de texto y razonamiento en tareas de programación y conversación.
- Uso de herramientas y function calling multi-turno, con errores de llamada no ejecutables ≤0,4 % entre harness de agentes.
- Ejecución de agentes de código: exploración de repositorios, corrección de errores, implementación de funcionalidades y generación de tests.
- Generalización entre harness (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex, entre otros).
- Capacidades lingüísticas multilingües: no disponible (idiomas no declarados).
- Entrada y salida solo de texto; no se documenta visión ni audio.
- Modo de razonamiento separado (etiquetas think) según la model card del modelo base.

## Casos de uso

- Agente de corrección de errores en repositorios propios: el modelo explora el código, localiza el fallo y propone un parche; su ventana de 262.144 tokens permite cargar árboles de proyecto completos y varios ficheros de contexto.
- Integración en pipelines de CI/CD para triage de fallos: con uso de herramientas y 2,5B parámetros activos por token, es viable lanzar llamadas repetidas con latencia moderada en Apple Silicon.
- Asistente de desarrollo integrado en `mlx-lm.chat`: permite conversaciones multi-turno locales con el chat template incluido en el repositorio base, sin salida a servicios externos.
- Generación de tests unitarios a partir de código existente: el modelo está entrenado para escribir tests y mantener el uso de herramientas consistente entre harness, lo que reduce intervención manual.
- Automatización de tareas de búsqueda y consulta en documentación de proyecto (WideSearch): obtiene 66,6 % de Item F1 según la model card del base, útil para agentes que consultan referencias técnicas.
- Evaluación de robustez bajo cuantización: útil como referencia para investigadores que comparan la degradación de un MoE de 39,8B al pasar de BF16 a 4 bits (KL media 0,812588 en WikiText-2, acuerdo top-1 del 74,33 %).
- Prototipado de agentes con seguimiento de instrucciones: dado su 96,2 % en IFEval, sirve para validar prompts de sistema y llamadas a herramientas antes de desplegar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Nota: la model card del modelo base incluye cifras de evaluación de Flint 1.1 en BF16 (Terminal-Bench 2.1 64,5 %, SWE-bench Pro v2 91,5 %, SWE-bench Verified 76,6 %, MCP-Atlas filtrado 66,8 %, WideSearch 66,6 %, IFEval 96,2 %), pero se refieren al modelo base sin cuantizar y no a este paquete MLX 4-bit. La única métrica de fidelidad específica de esta conversión es la tabla de la model card del cuantizado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mix | 24,94 GB | 0,812588 | 74,33 % | 0,611345 | 80,43 % | 0,765404 | 75,95 % |
| Xylolabs MLX 8-bit | 42,30 GB | 0,290489 | 87,07 % | 0,214646 | 89,98 % | 0,276756 | 87,82 % |

Medidas frente a Flint v1.1 BF16 en MLX con `mlx-lm` en el commit `2d4df8d9`, bloques de 512 tokens de WikiText-2, chat y texto reservado.

## Requisitos de hardware

- El repositorio del cuantizado ocupa 24,94 GB, por lo que se requiere memoria unificada de al menos 32 GB en Apple Silicon para cargarlo con margen de caché KV.
- La ventana de 262.144 tokens implica un coste de caché KV considerable; con contextos largos harán falta configuraciones de 64 GB o superiores (Mac Studio, MacBook Pro con memoria ampliada).
- Hardware objetivo: Apple Silicon con MLX 0.32.5 y `mlx-lm` posterior al tag v0.32.2 (probado con el commit `2d4df8d9`). No se documentan GPUs NVIDIA para este paquete; el modelo base ofrece un kit de servicio SGLang y variantes cuantizadas para NVIDIA.
- No se documentan tasas de latencia ni throughput medidas para esta conversión.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan llama.cpp, Ollama, vLLM ni TGI para este repositorio.
- La versión MLX 8-bit del mismo modelo ocupa 42,30 GB y sirve como alternativa de mayor fidelidad si la memoria lo permite.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint v1.1 MLX 4-bit (este) | 39,8B totales, ~2,5B activos | 262.144 | KL media WikiText-2 0,812588; top-1 74,33 % frente a BF16 | Apache 2.0 | Hugging Face, librería `mlx` |
| Flint v1.1 MLX 8-bit | 39,8B totales, ~2,5B activos | 262.144 | KL media WikiText-2 0,290489; top-1 87,07 % | Apache 2.0 | Hugging Face, librería `mlx` |
| Flint v1.1 BF16 (`RecursiveSI/flint-v1.1`) | 39,8B totales, ~2,5B activos | 262.144 | Referencia; SWE-bench Verified 76,6 %, IFEval 96,2 % | Apache 2.0 (según repositorio base) | Hugging Face, checkpoint BF16 y kit SGLang |

No se dispone de datos de otros modelos comparables dentro de la información consultada.

## Limitaciones y advertencias

- La cuantización a 4 bits degrada la fidelidad: con KL media de 0,812588 en WikiText-2 y 74,33 % de acuerdo top-1 frente al BF16, es esperable un aumento de errores en tareas que dependan de matices finos, como formato estricto o código de baja frecuencia.
- No se declaran los idiomas soportados; conviene validar el comportamiento en castellano antes de usarlo en producción en ese idioma.
- No hay información sobre sesgos ni sobre el dataset de entrenamiento del modelo base en la documentación aportada.
- Al ser un modelo generativo de lenguaje, mantiene riesgo de alucinación; en agentes de código, las llamadas a herramientas deben validarse y ejecutarse en un entorno aislado.
- El soporte de MLX exige una versión de `mlx-lm` posterior al tag v0.32.2 (commit de referencia `2d4df8d9`) y MLX 0.32.5; el modelo no cargará en versiones anteriores.
- El límite de 513 tokens en 35 de las 49 capas de atención implica que, más allá de esa ventana, la modelización de dependencias locales depende de las 14 capas de atención completa; el rendimiento en contextos muy largos debe medirse empíricamente.
- La licencia Apache 2.0 permite uso comercial, pero es recomendable revisar `LICENSE` y `NOTICE` del repositorio para las condiciones de la conversión.
- Los resultados publicados del modelo base corresponden a BF16 y a harness concretos (Terminus 2, mini-swe-agent) con temperatura 1.0, top-p 0,95 y top-k 20; no deben extrapolarse sin más a esta versión cuantizada.

## Enlaces

- Hugging Face (este cuantizado): https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Cuantizado 8-bit: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentación de Recursive: https://docs.recursive.com/getting-started
- MLX: https://github.com/ml-explore/mlx
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Repositorio de utilidades de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks del repositorio: `BENCHMARKS.md` (relativa a la raíz del repo en Hugging Face)
- Organización Xylolabs en Hugging Face: https://huggingface.co/Xylolabs
