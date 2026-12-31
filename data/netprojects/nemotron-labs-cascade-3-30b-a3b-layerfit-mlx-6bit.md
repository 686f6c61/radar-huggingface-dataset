# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit

## Resumen
Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, orientada a su ejecución en Macs con Apple Silicon. El modelo original es un transformer de mezcla de expertos (MoE) de 30.000 millones de parámetros con unos 3.000 millones activos por token, diseñado por NVIDIA para programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millón de tokens.

La versión publicada por NetProjects aplica una receta propia denominada LayerFit v3, que ajusta el rango de redondeo de cada grupo de pesos según la importancia de las entradas sobre texto de calibración. El resultado ocupa 26,2 GB en disco y mantiene una fidelidad superior al redondeo uniforme del mismo tamaño (KL 0,006 frente a 0,009 en las respuestas propias del modelo).

Es relevante porque permite ejecutar un MoE de 30B en equipos Apple Silicon de 48 GB o más mediante la librería estándar mlx-lm, conservando el soporte de tool calling y sin requerir código remoto (`custom_code` solo afecta a la definición de arquitectura `nemotron_h`). Se posiciona como la opción intermedia de la familia de builds cuantizados de 8, 6, 4, 3, 2,5, 2 y 1,75 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con capas Mamba y atención (`nemotron_h`), 23 capas de expertos con 128 expertos cada una |
| Parámetros totales | 30B (30.000 millones) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens (límite del modelo original) |
| Tipos de cuantización | MLX 6-bit LayerFit v3: expertos en 6-bit; atención, Mamba, capas de expertos compartidos, embeddings y capa de salida en 8-bit; routers y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (`license: other`, licencia enlazada en el README original) |
| Formato de pesos | safetensors en formato MLX (repo de 26,3 GB; descarga indicada de 26,2 GB) |

## Arquitectura y entrenamiento
El modelo base es un MoE híbrido con 30.000 millones de parámetros totales y ~3.000 millones activos por token, con 23 capas de expertos que contienen 128 expertos cada una, combinando atención con capas Mamba y expertos compartidos. La definición de la arquitectura requiere `custom_code` (`nemotron_h`). No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, ni sobre si hubo ajuste con RLHF, DPO u otras etapas de alineamiento posteriores.

La cuantización aplica LayerFit v3, una receta de NetProjects que busca el rango de redondeo óptimo de cada grupo de pesos evaluando la importancia de las entradas sobre texto de muestra. En las capas de expertos, cada uno de los 128 expertos se redondea con el texto que realmente se enruta hacia él, seleccionando el redondeo más cercano al original en texto reservado. El conjunto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluido el conjunto de calibración de oMLX (Apache-2.0). Comparado con redondear cada peso de forma independiente al mismo tamaño, reduce la divergencia KL de 0,009 a 0,006 en las respuestas propias y de 0,025 a 0,019 en documentos. El detalle de la receta está en `layerfit-recipe.json`.

## Capacidades
- Generación de texto conversacional y de razonamiento en modo chat.
- Programación y uso de herramientas (tool calling / function calling), verificado por el autor del build ("tool calls work").
- Tareas agenticas y razonamiento de varios pasos, caso de uso principal declarado por NVIDIA.
- Contexto de hasta 1M tokens para conversaciones o documentos extensos.
- Multilingüismo: la calibración incluye varios idiomas, pero la lista de idiomas soportados no está disponible.
- Capacidades especiales adicionales (modo de pensamiento, visión, audio): no disponibles en la información proporcionada.

## Casos de uso
- Asistente de programación en local en Mac: como soporta tool calling y ventana de 1M tokens, puede interactuar con el sistema de archivos o terminales mediante agentes (mlx-lm, LM Studio, etc.) sin enviar el código a la nube.
- Atención al cliente o chat de documentación técnica: el contexto de 1M tokens permite cargar manuales completos o historiales largos de conversación multi-turno en un Mac de 48 GB.
- Revisiones de código sobre repositorios completos: la combinación de tool calling y contexto largo permite pasar múltiples archivos y pedir análisis cruzados con llamadas a herramientas.
- Agente de automatización de tareas administrativas: creando flujos que consulten APIs mediante function calling (calendarios, tickets, bases de datos internas).
- Análisis de documentos extensos (contratos, informes, expedientes): con la ventana de 1M tokens puede resumir, buscar y extraer información de documentos que exceden la capacidad de modelos de contexto corto.
- Prototipado offline para entornos con restricciones de privacidad: el modelo se ejecuta íntegramente en el Mac sin conexión, apto para investigación y datos sensibles.
- Generación de código y pruebas unitarias en pipelines de desarrollo: integrable vía mlx-lm o como servidor local compatible con OpenAI para automatizar generación de código y herramientas de CI.

## Benchmarks y rendimiento
La información disponible incluye métricas de calidad de la cuantización del autor, no benchmarks completos del modelo original (MMLU, HumanEval, etc.). Se presentan las del build de 6 bits y sus comparativas del mismo tamaño:

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8 % | 95,1 % | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit (este build) | 26,2 GB | 97,8 % | 94,5 % | 0,006 | 0,019 | 47/50 | 28,2 GB |
| Plain 6-bit, mismo tamaño | 26,2 GB | 97,0 % | 93,7 % | 0,009 | 0,025 | 48/50 | 28,2 GB |
| oQ6e (dsif2012) | 26,2 GB | 97,8 % | 94,8 % | 0,006 | 0,019 | no disponible | no disponible |
| LayerFit 4-bit | 18,9 GB | 96,7 % | 92,2 % | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2 % | 88,9 % | 0,026 | 0,083 | 47/50 | 17,2 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K completo del modelo base) en la información disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: la descarga ocupa 26,2 GB y la memoria pico medida en las pruebas del autor es de 28,2 GB, lo que deja margen para contexto y overhead en equipos de 48 GB.
- Equipos recomendados: Mac con Apple Silicon y 48 GB de memoria unificada (M2/M3/M4 Pro o Max); con 64 GB o más el autor recomienda el build de 8 bits (33,6 GB).
- ¿Cabe en GPU de consumo no Apple? Este build es MLX/Apple Silicon; para CUDA existe la versión GGUF de NetProjects y el modelo original de NVIDIA, cuyos requisitos no están detallados en la información disponible.
- Opciones de despliegue: mlx-lm (release estándar, sin `--trust-remote-code` salvo la arquitectura `custom_code`), LM Studio o cualquier front que use MLX; para llama.cpp, los GGUF de NetProjects.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Calidad (KL documentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este build (LayerFit 6-bit MLX) | 30B | ~3B | 1M tokens | 0,019 | OpenMDW-1.1 | Mac / mlx-lm |
| Plain 6-bit MLX | 30B | ~3B | 1M tokens | 0,025 | (derivado del base) | Mac / mlx-lm |
| oQ6e (dsif2012) | 30B | ~3B | 1M tokens | 0,019 | (derivado del base) | Mac / mlx-lm |
| LayerFit 8-bit MLX | 30B | ~3B | 1M tokens | 0,0155 | OpenMDW-1.1 | Mac / mlx-lm (64 GB+) |
| NVIDIA Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B | ~3B | 1M tokens | referencia | OpenMDW-1.1 | Hugging Face nvidia |

Además, el propio autor publica variantes GGUF para llama.cpp del mismo modelo base para entornos fuera de Apple Silicon.

## Limitaciones y advertencias
- Al ser un modelo cuantizado a 6 bits, existe pérdida de fidelidad medible (KL 0,006 en respuestas propias y 0,019 en documentos); la fidelidad baja más en cuantizaciones inferiores (4-bit o menos).
- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base no detalla su composición de datos ni sesgos conocidos en esta ficha.
- Riesgo de alucinación estándar en modelos de texto, agravado por la cuantización; conviene validar salidas de código y razonamiento crítico.
- Idiomas soportados: no disponibles; el conjunto de calibración menciona varios idiomas, pero no hay lista oficial.
- Licencia: OpenMDW-1.1; hay que revisar sus términos (https://openmdw.ai/license/1-1/) antes de uso comercial, y también la licencia del modelo base NVIDIA (etiquetada `license: other`).
- El build usa `custom_code` por la arquitectura `nemotron_h`: si se carga con herramientas que exigen `--trust-remote-code`, hay que aceptar su ejecución; las builds TCQ requieren explícitamente esta bandera.
- Requiere hardware Apple Silicon y memoria unificada suficiente; en 48 GB el margen para contexto largo con 1M tokens es limitado.
- En las pruebas del autor, GSM8K con 50 preguntas obtuvo 47/50 frente a 48/50 de las versiones plain; diferencias menores de 1 pregunta no son concluyentes.

## Enlaces
- Hugging Face (este build): https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Build 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build TCQ 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build TCQ 1.75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibración oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Builds alternativos públicos: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e, https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e, https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e, https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
