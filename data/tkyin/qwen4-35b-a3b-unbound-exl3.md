# tkyin/Qwen4-35B-A3B-Unbound-exl3

## Resumen

Qwen4-35B-A3B-Unbound-exl3 es una cuantizacion EXL3 del modelo Qwen4-35B-A3B-Unbound, un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts desarrollado originalmente por Alibaba Cloud (Qwen) y adaptado por nokeep.ai para eliminar las capas de seguridad. Esta version concreta la publica tkyin, que aplica la receta de cuantizacion de turboderp para ExLlamaV3 sobre los pesos BF16 del modelo Unbound v1.2.

El modelo resuelve el problema de desplegar un MoE de 35.000 millones de parametros totales con solo 3.000 millones activos en hardware de consumo, comprimiendo los pesos a 6,08 bits por peso (47 GB) sin reentrenamiento ni fusion de pesos. La relevancia actual radica en que combina una ventana de contexto amplia, capacidades de vision, modo de razonamiento y una licencia Apache-2.0 permisiva, todo ello en un formato optimizado para inferencia local con ExLlamaV3.

La cuantizacion mantiene la arquitectura original intacta (transformer MoE con torre de vision y cabeza de borrador MTP) y se calibra con trazas autogeneradas por el propio modelo Unbound, lo que preserva mejor su distribucion de salida que una calibracion generica. El resultado es una perplexity de 7,5454 en Wikitext-2, ligeramente mejor que la del cuantizado intermedio de 6,00 bpw usado para generar la traza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con torre de vision y cabeza MTP |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,08 bpw (H6, NG8); prevista una de 5,13 bpw |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | EXL3 (requiere ExLlamaV3 v1.7.1 o superior) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un denso del mismo tamano. Incorpora una torre de vision que lo habilita para tareas image-text-to-text, una cabeza de borrador MTP (multi-token prediction) almacenada en los shards del modelo y una tabla de embeddings de n-gramas (NG8) ligada al tokenizador. La variante Unbound de nokeep.ai parte de Qwen4-35B-A3B y elimina la capa de seguridad sin anadir ninguna capa de moderacion posterior.

Esta cuantizacion concreta no implica entrenamiento adicional: es una conversion EXL3 de los pesos BF16 del tag v1.2, sin fusion ni abliteration. La receta replica la de turboderp con calibracion autogenerada: primero se produce un cuantizado intermedio de 6,00 bpw calibrado sobre el corpus incluido en ExLlamaV3 (250 x 2048 tokens); con el se ejecuta `sc_trace.py` en modo thinking con `reasoning_effort: high`, generando 591 conversaciones (346.859 tokens de prompt y 1.571.589 de respuesta) empaquetadas en 384 filas de 4096 tokens (1.142.304 tokens); finalmente se cuantiza a 6,08 bpw con `-b 6 -hq 2 -hb 6 -mb 6 -vb 6 -eb 6`, elevando selectivamente capas MoE. Los 30.981 tensores cuantizados coinciden bit a bit con el cuantizado de turboderp, incluidos los 778 tensores MTP y los 164 de vision.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activable y control de esfuerzo de razonamiento (`reasoning_effort: high`).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision cuantizada a 6 bits.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades heredadas del Qwen4 base.
- Soporte multilingue en ingles, chino y otras lenguas.
- Decodificacion especulativa mediante la cabeza MTP incluida en los shards, que acelera la generacion.
- Comportamiento sin restricciones de seguridad: sigue instrucciones daninas que el Qwen4 original rechaza.
- Compatibilidad con presets de SillyTavern incluidos en el repositorio.

## Casos de uso

- Inferencia local en estaciones de trabajo con dos GPU: el cuantizado de 47 GB cabe en dos tarjetas de 24 GB y permite ejecutar un MoE de 35B con solo 3B activos, con latencia baja gracias a la decodificacion especulativa MTP.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o formularios combinados con texto en una misma conversacion multi-turno.
- Generacion de codigo en pipelines internos: el modelo puede integrarse en herramientas de desarrollo para autocompletar, revisar o explicar codigo, siempre con una capa de moderacion propia por delante.
- Investigacion sobre alineacion y seguridad: al carecer de capa de seguridad, sirve para estudiar comportamientos no filtrados y comparar respuestas frente a la version stock de Qwen4.
- Roleplay y escritura creativa sin filtros: los presets de SillyTavern incluidos y el modo thinking permiten conversaciones largas y coherentes.
- Procesamiento por lotes de texto multilingue: el soporte de ingles y chino lo hace util para clasificacion, resumen o traduccion en entornos controlados.
- Despliegue aislado en laboratorio: al requerir ExLlamaV3 v1.7.1 o superior, encaja en entornos donde se controla estrictamente la version del runtime y el acceso a los usuarios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplexity Wikitext-2, 6,00 bpw intermedio (corpus) | 7,5651 |
| Perplexity Wikitext-2, 6,08 bpw / H6, NG8 | 7,5454 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar para esta cuantizacion; la model card remite a la del modelo original para consultarlos.

## Requisitos de hardware

- VRAM estimada: 47 GB para el cuantizado de 6,08 bpw, mas overhead de contexto y cache KV.
- GPU recomendadas: dos GPU de 24 GB (por ejemplo, 2x RTX 4090 o 2x A10) o una unica GPU de 48 GB o mas (A6000, L40S, A100 80 GB).
- No cabe en una sola GPU de consumo de 24 GB; requiere al menos dos o una tarjeta profesional de 48 GB.
- Opciones de despliegue: exclusivamente ExLlamaV3 v1.7.1 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato EXL3.
- La model card confirma que el cuantizado carga en ExLlamaV3 repartido en dos GPU y completa un turno de chat en modo thinking con respuesta correcta y token de parada normal.
- Latencia y throughput: no disponibles de forma numerica; la cabeza MTP y los 3B parametros activos reducen el coste por token frente a un denso equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-exl3 (este) | 35B totales / 3B activos | no disponible | EXL3 6,08 bpw | Apache-2.0 | Sin capa de seguridad, multimodal |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Version stock con filtros de seguridad |
| turboderp/Qwen4-35B-A3B-exl3 | 35B totales / 3B activos | no disponible | EXL3 5,13 y 6,08 bpw | Apache-2.0 | Cuantizacion de la version stock, calibrada con trazas de Qwen4 |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Base de este cuantizado, sin capa de seguridad |

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo sigue instrucciones daninas que el Qwen4 stock rechaza; no debe exponerse directamente a usuarios finales sin moderacion propia.
- Riesgo elevado de alucinacion, comun en modelos de este tamano y agravado por la falta de filtros.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de seguridad de nokeep traslada al desplegador la responsabilidad legal y etica del contenido generado.
- Compatibilidad limitada a ExLlamaV3 v1.7.1 o superior; no funciona en otros runtimes, lo que restringe las opciones de despliegue.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla en la model card del modelo base antes de disenar flujos de contexto largo.
- La cuantizacion a 6,08 bpw puede degradar ligeramente tareas sensibles a precision, aunque la perplexity medida es practicamente identica a la del intermedio de 6,00 bpw.
- El cuantizado de 5,13 bpw esta anunciado pero aun no publicado; solo existe la rama de 6,08 bpw.
- Idiomas no verificados de forma independiente; el soporte declarado se limita a ingles, chino y multilingue sin garantias por lengua.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tkyin/Qwen4-35B-A3B-Unbound-exl3
- Rama del cuantizado 6,08 bpw: https://huggingface.co/tkyin/Qwen4-35B-A3B-Unbound-exl3/tree/6.08bpw_h6_ng8
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de cuantizacion de turboderp: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Sitio de nokeep: https://nokeep.ai
