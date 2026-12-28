# Xylolabs/flint-v1.1-MLX-4bit

## Resumen

Flint v1.1 MLX 4-bit es una cuantizacion en formato MLX del modelo Flint 1.1 de Recursive, un transformer decoder-only con arquitectura de mezcla de expertos (MoE) orientado a agentes de programacion. El modelo original cuenta con 39,8 mil millones de parametros totales y aproximadamente 2,5 mil millones activos por token, con una ventana de contexto documentada de 262.144 tokens. Xylolabs publica esta variante cuantizada para su uso con la libreria `mlx-lm` en Apple Silicon, aplicando pesos de 6 bits en las 167 proyecciones mas sensibles y de 4 bits en el resto de capas cuantizadas.

La relevancia de esta publicacion reside en que permite ejecutar en hardware Apple un modelo de casi 40B con calidad cercana al checkpoint BF16 original: segun los datos del autor, la variante 4-bit mixta ocupa 24,94 GB y mantiene un 74,33% de acuerdo top-1 frente al BF16 en WikiText-2, con divergencia KL media de 0,812588. El modelo esta disenado para investigar bases de codigo, corregir errores, implementar funcionalidades y escribir pruebas, con soporte de razonamiento y uso de herramientas multi-turno. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) |
| Parametros totales | 39,8B (modelo base); la variante MLX 4-bit pesa 24,94 GB en disco |
| Parametros activos | Aproximadamente 2,5B por token, incluida la cabeza de salida (cuerpo activo ~2,2B) |
| Longitud de contexto | 262.144 tokens (configuracion documentada, incluye prompt y salida generada) |
| Tipos de cuantizacion | 4-bit mixto: 6 bits en las 167 proyecciones mas sensibles, 4 bits en el resto de capas cuantizadas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`) |

Otras especificaciones del modelo base: 49 capas (2 densas seguidas de 47 capas MoE), 35 capas de atencion con ventana deslizante de 513 tokens y 14 capas de atencion completa, 32 cabezas de consulta y 4 de clave/valor con dimension de cabeza 128, 256 expertos enrutados por capa MoE con 6 seleccionados por token mas un experto compartido siempre activo, vocabulario de 150.144 tokens y corte de conocimiento declarado en junio de 2026.

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only con mezcla de expertos. De sus 49 capas, las dos primeras son densas y las 47 restantes son MoE con 256 expertos enrutados, de los que se seleccionan 6 por token, ademas de un experto compartido siempre activo. La atencion combina 35 capas con ventana deslizante de 513 tokens (el token actual y 512 anteriores) y 14 capas de atencion completa. El modelo usa normalizacion QK RMSNorm por cabeza y sumideros de atencion aprendidos por cabeza; la codificacion posicional RoPE se aplica solo en las capas de ventana deslizante, mientras que las capas de atencion completa carecen de codificacion posicional.

Respecto al entrenamiento, la informacion disponible no detalla el numero de tokens ni la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Si se documenta que Flint 1.1 es una actualizacion del modelo Flint orientada a agentes de programacion, con mejoras en generalizacion entre harnesses de uso de herramientas y una reduccion notable de errores de llamadas a herramientas. La cuantizacion MLX 4-bit de Xylolabs aplica 6 bits a las 167 proyecciones mas sensibles, lo que segun el autor preserva la precision conversacional y textual mejor que una cuantizacion uniforme de 4 bits.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento segun la model card del modelo base.
- Programacion y tareas de agentes de codigo: investigacion de bases de codigo, correccion de errores, implementacion de funcionalidades y escritura de pruebas.
- Uso de herramientas multi-turno (tool calling) con baja tasa de errores de llamada a herramienta en multiples harnesses de agentes (Pi, Mini-SWE-Agent, Claude Code, Cline y Codex, entre otros).
- Razonamiento de multiples pasos apto para flujos agente-herramienta.
- Contexto largo de hasta 262.144 tokens.
- Entrada y salida exclusivamente de texto.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card).

## Casos de uso

- Resolucion automatica de incidencias en repositorios: integrado en un pipeline tipo SWE-bench con un agente que lee el repositorio, reproduce el fallo y propone un parche, el modelo alcanza un 76,6% en SWE-bench Verified y un 91,5% en SWE-bench Pro v2.
- Automatizacion de tareas de terminal y operaciones: con un agente como Terminus 2, el modelo logra un 64,5% en Terminal-Bench 2.1, lo que lo hace adecuado para tareas acotadas de administracion y lineas de comandos guiadas por pruebas.
- Asistente de programacion dentro de editores y harnesses: su generalizacion entre harnesses (91,0%-93,5% de tasa de exito con menos del 0,4% de errores de llamada a herramienta) permite integrarlo en flujos como Claude Code o Cline sin reentrenamiento por harness.
- Generacion de pruebas unitarias y de integracion: el modelo esta especificamente entrenado para escribir tests sobre bases de codigo existentes, lo que encaja en pipelines de CI/CD que exigen cobertura adicional antes de aceptar cambios.
- Busqueda amplia con sintesis de resultados: con un 66,6% en WideSearch (Item F1), puede emplearse en agentes de investigacion que consultan multiples fuentes y redactan una respuesta con citas.
- Extraccion de datos estructurados desde interfaces MCP: con un 66,8% en MCP-Atlas (subconjunto filtrado), sirve para flujos que consumen herramientas mediante el protocolo MCP y necesitan convertir respuestas heterogeneas en JSON valido.
- Ejecucion local en equipos Apple Silicon: al ser una variante MLX de ~25 GB, permite usar el modelo en estaciones de trabajo Mac sin GPU NVIDIA, por ejemplo para desarrollo asistido con datos sensibles que no deben salir de la maquina.
- Seguimiento de instrucciones en asistentes conversacionales: su 96,2% en IFEval lo hace adecuado para aplicaciones donde la adherencia estricta a formatos de salida es critica.

## Benchmarks y rendimiento

El modelo base (Flint 1.1) reporta los siguientes resultados con temperatura 1,0, top-p 0,95 y top-k 20; salvo donde se indica, la metrica es pass@1 medio sobre 5 intentos:

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 (Terminus 2, sin exito por recuperacion web) | 64,5% |
| SWE-bench Pro v2 (mini-swe-agent) | 91,5% |
| SWE-bench Verified (mini-swe-agent) | 76,6% |
| MCP-Atlas (subconjunto filtrado 407/500, pass@0,75) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |
| Harnesses de agentes de codigo (6 harnesses, 200 tareas cada uno) | 91,0%-93,5% de exito, <=0,4% errores de llamada a herramienta |
| Robustez NVFP4 simulada en BF16 (6 harnesses) | 90,8% frente a 92,0% en BF16 (caida de 1,2 puntos) |

Para la variante MLX 4-bit de Xylolabs, la fidelidad frente al BF16 del modelo base se mide con divergencia KL media y acuerdo top-1 en fragmentos de 512 tokens de WikiText-2, chat y texto reservado:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Texto reservado KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit mixto | 24,94 GB | 0,812588 | 74,33% | 0,611345 | 80,43% | 0,765404 | 75,95% |
| MLX 8-bit | 42,30 GB | 0,290489 | 87,07% | 0,214646 | 89,98% | 0,276756 | 87,82% |

Nota importante: estas cifras miden la fidelidad de la cuantizacion respecto al BF16, no el rendimiento absoluto en tareas. El autor no publica resultados tarea por tarea de la variante MLX 4-bit.

## Requisitos de hardware

- VRAM/unificada estimada en inferencia: el repositorio ocupa 25,0 GB y el archivo cuantizado 24,94 GB, por lo que se recomienda memoria unificada de al menos 32 GB en Apple Silicon para cargar pesos y cache KV con margen.
- GPU recomendadas: la variante esta pensada para Apple Silicon mediante `mlx-lm`; para el modelo base se mencionan variantes separadas para NVIDIA (kit de servicio SGLang) y Apple Silicon.
- Compatibilidad con GPU de consumo: viable en Mac con memoria unificada igual o superior a 32 GB; no utilizable con `mlx-lm` sobre GPU NVIDIA o AMD.
- Despliegue: `mlx-lm` (requiere la rama main posterior a la etiqueta v0.32.2; el autor usa el commit 2d4df8d9 y MLX 0.32.5) para generacion y chat; el modelo base dispone de kit SGLang.
- Latencia y throughput: no disponibles (no se proporcionan datos numericos).
- Requisito de software concreto: `mlx==0.32.5` y `mlx-lm` desde ese commit; versiones anteriores no incluyen soporte para Flint.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Licencia/comentario |
|---|---|---|---|---|
| Flint v1.1 MLX 4-bit (Xylolabs) | 39,8B / ~2,5B | 262.144 tokens | Apache 2.0 | Variante MLX 4-bit de 24,94 GB; requiere `mlx-lm` reciente |
| Flint v1.1 MLX 8-bit (Xylolabs) | 39,8B / ~2,5B | 262.144 tokens | Apache 2.0 | 42,30 GB; mayor fidelidad (87,07% top-1 en WikiText-2) |
| RecursiveSI/flint-v1.1 (BF16) | 39,8B / ~2,5B | 262.144 tokens | Apache 2.0 | Checkpoint original sin cuantizar, con kit SGLang para NVIDIA |
| Flint v1.0 | No disponible en la informacion | No disponible | No disponible | Version previa: 81,6% de resolucion media en los 6 harnesses frente a 92,0% de Flint 1.1 |

No se dispone en la informacion proporcionada de modelos comparables de otros desarrolladores con datos verificables.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a modelos de lenguaje; no se publican tasas de alucinacion especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no declarados; la evaluacion se enfoca en tareas de codigo en ingles (IFEVAL, SWE-bench), por lo que el comportamiento en castellano no esta verificado.
- Perdida de calidad por cuantizacion: el acuerdo top-1 frente al BF16 es del 74,33% en WikiText-2, lo que implica que una fraccion significativa de tokens difiere del modelo original, con posible impacto en tareas donde el formato exacto es critico (JSON, codigo, numeros).
- Requiere una version de `mlx-lm` posterior a la etiqueta v0.32.2 (commit 2d4df8d9) y MLX 0.32.5; no funciona con instalaciones estandar de `mlx-lm` estables mas antiguas.
- Licencia Apache 2.0: permite uso comercial y modificaciones con las obligaciones de la licencia (incluir aviso de copyright, licencia y NOTICE del proyecto).
- La etiqueta "Alcance del recuento de parametros sin verificar" indica que el numero de parametros no ha sido validado por la plataforma; los datos de tamano proceden de la model card.
- El contexto declarado de 262.144 tokens corresponde al modelo base; no se documenta si la cuantizacion MLX 4-bit preserva ese rendimiento hasta el limite de contexto.
- Recomendacion del autor de verificar la fidelidad en tareas tarea-a-tarea antes de mover la variante 4-bit a produccion en flujos criticos de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-v1.1-MLX-4bit
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/flint-v1.1-MLX-8bit
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/flint-v1.1-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Organizacion Recursive en Hugging Face: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Repositorio de Xylolabs (utilidades de cuantizacion): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la variante (archivo en la model card): BENCHMARKS.md
