# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit es una conversión de 8 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, preparada por NetProjects para ejecutarse en Macs con Apple Silicon mediante mlx-lm. El modelo base es un mixture-of-experts (MoE) de 30.000 millones de parámetros totales con unos 3.000 millones activos por token, pensado para programación agéntica, uso de herramientas y razonamiento. Su ventana de contexto alcanza 1 millón de tokens.

La conversión aplica la receta propia LayerFit v3, que busca el rango de redondeo de cada grupo de pesos combinando el efecto de cada ruta de entrada sobre el texto de calibración. El resultado es una cuantización de 8 bits para expertos, atención, capas Mamba, expert shared, embeddings y capa de salida, mientras los routers y las normalizaciones permanecen en BF16.

El interés de esta ficha radica en que permite ejecutar un MoE de 30B con 1M de contexto en hardware consumer de Apple sin salir del ecosistema MLX, con pérdida de calidad medible y documentada frente al modelo original y frente a la cuantización uniforme de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba + MoE (tipo `nemotron_h`), 23 capas de expertos con 128 expertos por capa |
| Parametros totales | 30B (según model card del modelo base; no se especifica la distribución entre capas) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits (esta build); la familia incluye 6, 4, 3, 2.5, 2 y 1.75 bits más variantes TCQ |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (MLX, `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Mamba con capas de mezcla de expertos de tipo `nemotron_h`. Cuenta con 23 capas de expertos, cada una con 128 expertos, de los cuales se activan aproximadamente 3.000 millones de parámetros en total por token, sobre 30.000 millones totales. No se dispone de información detallada sobre el corpus de entrenamiento, el número de tokens procesados ni sobre procesos de ajuste tipo RLHF o DPO.

La innovación de esta ficha concreta no es el modelo, sino su cuantización. La receta LayerFit v3 evalúa el impacto de cada entrada sobre texto de calibración para elegir el rango de redondeo óptimo por grupo de pesos, expertos incluidos de forma individual. El texto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluyendo el conjunto de calibración de oMLX (Apache-2.0). Los expertos, la atención, Mamba, el experto shared, los embeddings y la capa de salida se cuantizan a 8 bits; routers y normalizaciones permanecen en BF16. El resultado se documenta en `layerfit-recipe.json`.

## Capacidades

- Generación de texto conversacional en pipeline `text-generation`.
- Razonamiento y uso de herramientas; la model card indica que los tool calls funcionan en esta build.
- Programación agéntica, motivo principal por el que NVIDIA diseñó el modelo base.
- Ventana de contexto de hasta 1M de tokens, adecuada para razonamiento de múltiples pasos y contextos muy largos.
- Soporte multilingüe implícito en el conjunto de calibración (varios idiomas), aunque no se enumeran los idiomas soportados.
- Capacidades de razonamiento declaradas en los tags (`reasoning`).
- No se reportan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Programación agéntica en local en Mac: el modelo puede ejecutar ciclos de razonamiento y uso de herramientas con contexto de hasta 1M de tokens, útil para tareas de refactorización o análisis sobre repositorios grandes sin salir del portátil.
- Asistentes de línea de comandos: dado que los tool calls funcionan en esta build, se puede integrar en clientes que enlacen herramientas mediante el formato de la API de mlx-lm.
- Análisis de documentos extensos: con 1M de tokens se pueden pasar manuales, contratos o informes completos y hacer preguntas sobre el conjunto en una sola pasada.
- Generación de código asistida: un MoE de 30B con 3B activos ofrece buena relación calidad/latencia para autocompletado y generación en entornos con poca memoria, y esta build de 8 bits mantiene una similitud del 95,1% en el siguiente token sobre documentos.
- Evaluación de cuantizaciones en investigación: los datos publicados de KL y coincidencia de token permiten comparar esquemas de cuantización no uniformes frente a cuantización uniforme en un MoE real.
- Servicios de texto sobre Apple Silicon en producción ligera: despliegue con mlx-lm en equipos de 64 GB o más, con un pico de memoria medido de 35,5 GB en las pruebas del autor.
- Razonamiento de múltiples pasos con contexto largo: aplicaciones de resolución de problemas estructurados donde el estado de la tarea y las herramientas acumulan mucho contexto.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor corresponden a calidad de cuantización del propio modelo frente a variantes de NetProjects y builds públicas de terceros. Se recogen a continuación (GSM8K sobre 50 preguntas):

| Build | Tamano | Siguiente token igual, respuestas propias | Siguiente token igual, documentos | KL respuestas propias | KL documentos | GSM8K (50) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit (esta build) | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| Plain 8-bit, mismo tamano | 33,6 GB | 97,4% | 94,3% | 0,0063 | 0,0204 | 48/50 | 35,5 GB |
| oQ8e (dsif2012) | 33,6 GB | 97,8% | 95,0% | 0,0051 | 0,0162 | — | — |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,0062 | 0,0190 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,0116 | 0,0397 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,0265 | 0,0834 | 47/50 | 17,2 GB |
| LayerFit 2.5-bit | 13,4 GB | 93,7% | 85,8% | 0,0461 | 0,1423 | 47/50 | 15,4 GB |
| LayerFit TCQ 2.5-bit | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 | 13,5 GB |

No se han publicado resultados de benchmarks estándar del modelo base (MMLU, HumanEval, GSM8K completos, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,5 GB de pico medido en las pruebas del autor con esta build; el repo ocupa 33,6 GB.
- Mac recomendado: 64 GB de memoria unificada o más para la build de 8 bits; el autor sugiere 48 GB para la de 6 bits (26,2 GB), 32 GB para la de 4 bits (18,9 GB) y 24 GB para 3 o 2,5 bits.
- No está concebida para GPUs NVIDIA ni AMD: es un formato MLX específico de Apple Silicon.
- Despliegue: mlx-lm estándar; el autor indica que la build funciona sin `--trust-remote-code`. Existen ficheros GGUF para llama.cpp en otro repositorio de NetProjects.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Esta build (LayerFit MLX 8-bit) | 30B totales, ~3B activos | 1M | MLX, Apple Silicon | OpenMDW 1.1 | KL 0,0058 / 0,0155; GSM8K 47/50 |
| Plain MLX 8-bit (mismo tamano) | 30B, ~3B activos | 1M | MLX, Apple Silicon | OpenMDW 1.1 | KL 0,0063 / 0,0204; GSM8K 48/50 |
| oQ8e de dsif2012 | 30B, ~3B activos | 1M | MLX, Apple Silicon | — | KL 0,0051 / 0,0162; sin GSM8K publicado |
| LayerFit 6-bit de NetProjects | 30B, ~3B activos | 1M | MLX, Apple Silicon | OpenMDW 1.1 | 26,2 GB; KL 0,0062 / 0,0190 |

No se dispone de comparación con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida medible: la coincidencia del siguiente token baja al 95,1% en documentos y la KL aumenta a 0,0155, por lo que tareas sensibles a errores léxicos pueden degradarse.
- La model card no enumera los idiomas soportados ni los sesgos conocidos del modelo base.
- El modelo base está orientado a programación agéntica y razonamiento; puede alucinar en tareas abiertas sin herramientas de verificación.
- La licencia OpenMDW 1.1 condiciona el uso comercial a sus términos; conviene revisar el texto completo en `https://openmdw.ai/license/1-1/` antes de producción.
- El tamaño del repo (33,6 GB) y el pico de memoria (35,5 GB) limitan su uso a Macs de 64 GB o más.
- Es una conversión comunitaria (netprojects) sin validación oficial de NVIDIA; el autor declara que los tool calls funcionan, pero no hay tests públicos adicionales.
- La build usa `mlx-lm` estándar y no requiere `--trust-remote-code`; las variantes TCQ sí lo requieren.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build GGUF: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build pública oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
