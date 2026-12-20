# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit

## Resumen

Nemotron Labs Cascade 3 30B A3B (LayerFit MLX 6-bit) es una cuantización comunitaria, realizada por netprojects, del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` de NVIDIA, adaptada para ejecutarse en Apple Silicon mediante MLX. El modelo original es un mixture-of-experts (MoE) de 30B parámetros totales con unos 3B parámetros activos por token, orientado a programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1M tokens.

La aportación de esta build es la receta LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos usando la importancia de las entradas sobre texto de calibración, y que en las capas de expertos (128 expertos en cada una de las 23 capas de expertos) redondea cada experto con el texto que realmente se enruta hacia él. El resultado es un modelo de 26,2 GB que, según el autor, reduce la divergencia KL frente a los pesos BF16 originales respecto a un redondeo uniforme del mismo tamaño (KL 0,006 frente a 0,009 en respuestas propias del modelo).

Es relevante porque permite ejecutar un MoE de 30B con contexto muy largo en un Mac de 48 GB o más usando únicamente `mlx-lm`, sin necesidad de GPU NVIDIA, manteniendo soporte de tool calling, modo de razonamiento y una API compatible con OpenAI a través de `mlx_lm.server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H híbrida: mezcla de capas de atención, capas Mamba y capas de expertos (MoE), con expertos compartidos |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | Aproximadamente 3B (A3B en el nombre del modelo base) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 6-bit (expertos), 8-bit (atención, Mamba, expertos compartidos, embeddings y capa de salida), BF16 (routers y normas); la familia LayerFit incluye builds de 2, 2.5, 3, 4 y 6 bits |
| Idiomas soportados | No disponible (el texto de calibración incluye varios idiomas, pero no se declara la lista de idiomas soportados) |
| Licencia | OpenMDW License Agreement, versión 1.1 (`openmdw-1.1`) |
| Formato de pesos | MLX / safetensors; requiere `custom_code` y la librería `mlx-lm` |

Datos adicionales de la build: tamaño del repositorio 26,2 GB; memoria pico medida en pruebas 28,2 GB; modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (revisión `69f8b672`); receta de cuantización en `layerfit-recipe.json`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron H, una arquitectura híbrida que combina capas de atención con capas Mamba (state space models) y capas de mezcla de expertos. En concreto, Cascade 3 tiene 23 capas de expertos con 128 expertos por capa, además de expertos compartidos. El modelo está diseñado para cargas de trabajo agénticas: programación, uso de herramientas y razonamiento multi-paso, con soporte de contexto de hasta 1M tokens.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta build concreta es LayerFit v3, una receta de cuantización que busca, para cada grupo de pesos, el rango de redondeo que minimiza la divergencia respecto a los pesos originales evaluando la importancia de las entradas sobre texto de muestra. En las capas MoE, cada experto se calibra con el texto que realmente se enruta hacia él y se conserva el redondeo más cercano al original sobre texto reservado. El texto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluido el conjunto de calibración de oMLX (Apache-2.0).

## Capacidades

- Generación de texto conversacional con plantilla de chat.
- Razonamiento con modo de pensamiento activado por defecto: la respuesta comienza con razonamiento que termina en la etiqueta `end of thinking`; se puede desactivar con `enable_thinking=False`.
- Programación y generación de código, orientado a programación agéntica.
- Uso de herramientas y function calling; `mlx_lm.server` expone una API compatible con OpenAI con soporte de tool calls.
- Razonamiento multi-paso y flujos agénticos.
- Contexto largo de hasta 1M tokens.
- Capacidades multilingües: no se detalla la lista de idiomas soportados, aunque el texto de calibración incluye varios idiomas.
- No se mencionan capacidades de visión ni de audio.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede generar y revisar código con tool calling mediante `mlx_lm.server`, integrándose en editores o pipelines locales sin depender de servicios en la nube, gracias a sus 3B parámetros activos que reducen el coste de inferencia.
- Agentes autónomos con contexto largo: con hasta 1M tokens de contexto, es adecuado para tareas que requieren mantener en memoria repositorios completos, documentación técnica extensa o historiales largos de conversación con múltiples llamadas a herramientas.
- Atención al cliente automatizada: conversaciones multi-turno con contexto extenso y modo de razonamiento para resolver consultas complejas, desplegado en local en un Mac de 48 GB o más.
- Automatización de tareas de desarrollo en local: generación de tests, refactorizaciones y explicación de código dentro de flujos de trabajo personales o de equipos pequeños que priorizan privacidad y no quieren enviar código a terceros.
- Análisis de documentación técnica: la build está evaluada específicamente sobre documentos técnicos (KL 0,019), por lo que es apta para resumir, responder preguntas y extraer información de manuales y especificaciones largas.
- Prototipado de aplicaciones con API compatible con OpenAI: `mlx_lm.server` permite sustituir llamadas a una API remota por un servidor local durante el desarrollo, manteniendo el formato de mensajes y tool calls.
- Investigación y evaluación de cuantizaciones: la receta LayerFit y las métricas publicadas (KL, coincidencia del siguiente token, GSM8K) sirven como referencia para estudiar el impacto de la cuantización en modelos MoE híbridos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 originales de NVIDIA ejecutados en MLX, medidas en un MacBook Pro M5 Max (128 GB) sobre texto no usado para construir las builds:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 6-bit (esta build) | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| 6-bit plano, mismo tamano | 26,2 GB | 97,0% | 93,7% | 0,009 | 0,025 | 48/50 | 28,2 GB |
| oQ6e (dsif2012) | 26,2 GB | 97,8% | 94,8% | 0,006 | 0,019 | no disponible | no disponible |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| 4-bit plano | 18,9 GB | 95,6% | 90,8% | 0,020 | 0,054 | 48/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| 3-bit plano | 15,2 GB | 92,7% | 85,5% | 0,060 | 0,130 | 45/50 | 17,2 GB |
| LayerFit 2-bit | 11,5 GB | 91,2% | 81,9% | 0,090 | 0,221 | 47/50 | 13,5 GB |
| 2-bit plano | 11,5 GB | 85,7% | 74,8% | 0,236 | 0,409 | 39/50 | 13,5 GB |

No se han publicado en la información disponible resultados de benchmarks estándar del modelo base (MMLU, HumanEval, etc.) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26,2 GB de pesos; memoria pico medida de 28,2 GB en las pruebas del autor.
- Mac recomendado para esta build: 48 GB de memoria unificada o más (según la tabla del autor).
- Alternativas de la misma familia para equipos con menos memoria: LayerFit 4-bit (18,9 GB, 32 GB de RAM), 3-bit (15,2 GB, 24 GB), 2.5-bit (13,4 GB, 24 GB con más margen para contexto) y 2-bit (11,5 GB, 18 GB).
- GPU: no aplica a esta build; está pensada para Apple Silicon mediante MLX. No hay datos de requisitos en GPU NVIDIA para esta cuantización concreta.
- Opciones de despliegue: `mlx-lm` (chat interactivo, generación en Python y `mlx_lm.server` con API compatible con OpenAI). El autor enlaza además archivos GGUF para llama.cpp en un repositorio aparte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (LayerFit MLX 6-bit) | 30B totales, ~3B activos | Hasta 1M tokens | 6-bit MLX, 26,2 GB | OpenMDW 1.1 | Hugging Face (netprojects) |
| LayerFit MLX 4-bit | 30B totales, ~3B activos | Hasta 1M tokens | 4-bit MLX, 18,9 GB | OpenMDW 1.1 | Hugging Face (netprojects) |
| oQ6e (dsif2012) | 30B totales, ~3B activos | Hasta 1M tokens | 6-bit, 26,2 GB | no disponible | Hugging Face (dsif2012) |
| GGUF para llama.cpp (netprojects) | 30B totales, ~3B activos | Hasta 1M tokens | GGUF | OpenMDW 1.1 | Hugging Face (netprojects) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria (netprojects), no una release oficial de NVIDIA; la fidelidad respecto al modelo original depende de la receta LayerFit y de los datos de calibración.
- La cuantización introduce degradación medible: incluso en 6-bit, la coincidencia del siguiente token es del 97,8% en respuestas propias y del 94,5% en documentos, con divergencia KL no nula.
- El modelo base tiene un tamaño de contexto declarado de hasta 1M tokens, pero el uso real de contextos muy largos está limitado por la memoria disponible en el equipo; en Macs de 48 GB el margen tras cargar los 26,2 GB de pesos es reducido.
- El modo de pensamiento está activado por defecto y genera razonamiento antes de la respuesta, lo que aumenta la latencia y el consumo de tokens si no se desactiva con `enable_thinking=False`.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no se declara una lista oficial; el texto de calibración incluye varios idiomas, pero no hay evaluación multilingüe publicada.
- Licencia OpenMDW 1.1: es necesario revisar `LICENSE` y `NOTICE` del repositorio para confirmar las condiciones de uso comercial y redistribución antes de llevarlo a producción.
- Esta build está orientada exclusivamente a Apple Silicon con MLX; no es directamente utilizable en GPUs NVIDIA sin recurrir a los GGUF u otras cuantizaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
