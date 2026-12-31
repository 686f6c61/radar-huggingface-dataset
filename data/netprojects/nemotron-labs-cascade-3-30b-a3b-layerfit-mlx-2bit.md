# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, publicada por netprojects (NetProjects) para ejecutarse en Macs con Apple Silicon mediante la libreria mlx-lm. El modelo base es un mixture-of-experts de 30.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, disenado por NVIDIA para coding agentico, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La innovacion de esta publicacion es el metodo de cuantizacion LayerFit v3, una receta propia de NetProjects que busca el rango de redondeo optimo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de calibracion. En Cascade 3, cada una de las 23 capas de expertos contiene 128 expertos, de modo que cada experto se redondea sobre el texto que realmente se enruta hacia el. El resultado es un artefacto de 11,5 GB (frente a los 13,5 GB de memoria pico que necesita) que cabe en Macs de 18 GB de memoria unificada y conserva el soporte de tool calling en la version estandar de mlx-lm.

Es relevante porque permite ejecutar localmente, sin GPU dedicada, un MoE de 30B orientado a agentes y razonamiento con 1M de contexto, a un coste de almacenamiento inferior a 12 GB, con una degradacion medible y documentada frente al modelo original: KL de 0,090 sobre respuestas propias y 0,221 sobre documentos, frente a 0,236 y 0,409 del redondeo uniforme a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (nemotron_h: capas de atencion, Mamba y expertos; 23 capas de expertos con 128 expertos por capa) |
| Parametros totales | 30.000 millones (aprox., segun el nombre del modelo; recuento no verificado) |
| Parametros activos | ~3.000 millones por token (segun model card) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 2 bits en expertos; 8 bits en atencion, Mamba, expertos compartidos, embeddings y capa de salida; routers y normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (en la metadata: license other con license_name openmdw-1.1) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

Datos adicionales: tamano del repositorio 11,6 GB (descarga indicada de 11,5 GB), 620 descargas y 2 likes en el momento de la consulta; creado el 19 de diciembre de 2026 y actualizado el 30 de diciembre de 2026; pipeline text-generation, requiere `custom_code`.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h de NVIDIA, una combinacion de atencion, capas Mamba y capas de mezcla de expertos (mixture-of-experts). De las capas del modelo, 23 son capas de expertos, con 128 expertos cada una y un regimen de activacion dispersa que moviliza aproximadamente 3.000 millones de parametros por token sobre un total de 30.000 millones. La ventana de contexto alcanza 1.000.000 de tokens. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion.

La capa anadida por netprojects es LayerFit v3, una receta de cuantizacion post-entrenamiento que, en lugar de redondear cada grupo de pesos de forma independiente, busca el rango de redondeo de cada grupo segun la importancia de sus entradas evaluada sobre texto de muestra (respuestas propias del modelo, texto general, codigo y varios idiomas, incluido el conjunto de calibracion oMLX con licencia Apache-2.0). Como cada capa de expertos tiene 128 expertos, cada experto se calibra sobre el texto que efectivamente se le enruta y se elige el redondeo mas cercano al original en un conjunto de retencion. Segun la model card, a igual tamano esto reduce la divergencia KL de 0,236 a 0,090 en respuestas propias y de 0,409 a 0,221 en documentos frente al redondeo individual de cada peso. La receta completa esta en `layerfit-recipe.json` del repositorio.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento de multiples pasos y modo de razonamiento declarado en las etiquetas del modelo.
- Coding agentico y uso de herramientas: la model card indica explicitamente que el soporte de tool calling funciona en esta compilacion de 2 bits con mlx-lm estandar.
- Mezcla de expertos dispersa: solo ~3B de parametros activos por token, lo que reduce el coste computacional por paso.
- Contexto de hasta 1 millon de tokens.
- Capacidades multilingues: no disponibles como lista explicita; la calibracion incluye "varios idiomas".
- Ejecucion local en Apple Silicon mediante MLX, sin GPU dedicada.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo cubre coding agentico y soporta tool calling, por lo que puede invocarse desde mlx-lm en un flujo de edicion de archivos, ejecucion de comandos y pruebas sobre repositorios locales sin enviar codigo a la nube.
- Agentes autonomos de multiples pasos: con ~3B de parametros activos y 1M de tokens de contexto, es adecuado para bucles de planificacion y llamadas a herramientas donde el historial de conversacion y los resultados intermedios crecen mucho.
- Analisis de documentos extensos en equipos de 18 GB de RAM: el contexto de 1M tokens permite cargar libros tecnicos, expedientes o bases de codigo completas; conviene asumir la degradacion documentada (81,9% de coincidencia de siguiente token en documentos frente a 91,2% en respuestas propias).
- Prototipado e investigacion en cuantizacion: el repositorio expone `layerfit-recipe.json` y una tabla comparativa frente a redondeo uniforme y compilaciones publicas de terceros (oQ8e, oQ6e, oQ4e, oQ3.5e), lo que lo convierte en material de referencia para evaluar recetas de cuantizacion sobre MoE dispersos.
- Clasificacion y resumen de texto en local con bajo requisito de memoria: para tareas de baja sensibilidad a errores de precision, permite usar un MoE de 30B en Macs de 18 GB donde no cabria un 8-bit.
- Razonamiento con matematicas supervisado: la model card reporta 47/50 en GSM8K (50 preguntas) para esta compilacion, igual que las variantes 8, 6, 3 y 2,5 bits, lo que la hace viable para problemas escolares de aritmetica en local.

## Benchmarks y rendimiento

Resultados de la compilacion LayerFit 2-bit frente al redondeo uniforme de igual tamano y a variantes vecinas (datos de la model card; la columna de GSM8K corresponde a 50 preguntas):

| Compilacion | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 45/50 | 17,2 GB |
| LayerFit 2,5-bit | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 46/50 | 15,4 GB |
| LayerFit TCQ 2,5-bit | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 | 13,5 GB |
| **LayerFit 2-bit (esta compilacion)** | **11,5 GB** | **91,2%** | **81,9%** | **0,090** | **0,221** | **46/50** | **13,5 GB** |
| Redondeo uniforme 2-bit | 11,5 GB | 85,7% | 74,8% | 0,230 | (truncado en la fuente) | (no indicado) | (no indicado) |

En el mismo repositorio se comparan tambien compilaciones publicas de terceros: oQ8e (33,6 GB, 97,8% / 95,0%, KL 0,0051 / 0,0162), oQ6e (26,2 GB, 97,8% / 94,8%, KL 0,006 / 0,019), oQ4e (18,9 GB, 96,7% / 92,1%, KL 0,012 / 0,040) y oQ3.5e (15,2 GB, 94,7% / 88,7%, KL 0,032 / 0,084). No hay resultados publicados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria unificada estimada: 11,5 GB de descarga y 13,5 GB de pico medido en las pruebas; el autor recomienda esta compilacion para Macs de 18 GB de memoria unificada.
- GPU soportadas: Apple Silicon con MLX (Macs con memoria unificada de 18 GB o mas). No esta pensada para GPU NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; el equivalente en Apple Silicon son MacBooks y Mac mini/Studio de 18 GB o mas. En Macs de 16 GB el autor ofrece la variante LayerFit TCQ 1.75-bit (9,1 GB), que requiere `--trust-remote-code`.
- Opciones de despliegue: mlx-lm en su version estandar (`pip install mlx-lm`) para este artefacto; las variantes TCQ requieren `--trust-remote-code` por `custom_code`. Existe una version para llama.cpp en formato GGUF publicada por el mismo autor (Nemotron-Labs-Cascade-3-30B-A3B-GGUF), no verificada como compatible con esta cuantizacion LayerFit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit (esta compilacion) | 30B / ~3B | 1M | MLX 2-bit (mix 8-bit y BF16) | openmdw-1.1 | Hugging Face, 11,5 GB |
| Nemotron-Labs-Cascade-3-30B-A3B (NVIDIA, base) | 30B / ~3B | 1M | safetensors original | openmdw-1.1 | Hugging Face (nvidia) |
| Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit (misma receta) | 30B / ~3B | 1M | MLX 4-bit | openmdw-1.1 | Hugging Face, 18,9 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e (masaomi346) | 30B / ~3B | 1M | MLX mixto | openmdw-1.1 | Hugging Face, 15,2 GB |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (llama.cpp) | 30B / ~3B | 1M | GGUF | openmdw-1.1 | Hugging Face |

La comparativa se limita a derivados del mismo modelo base, porque no se ha proporcionado informacion sobre modelos de otros proveedores con la misma arquitectura hibrida Mamba+MoE y 1M de contexto. Frente a ellos, esta compilacion ocupa el minimo de almacenamiento (11,5 GB) al precio de la mayor divergencia KL entre las variantes LayerFit (0,090 / 0,221), mientras que las variantes 2,5-bit y superiores mantienen KL por debajo de 0,05 / 0,15.

## Limitaciones y advertencias

- Degradacion por cuantizacion: a 2 bits la coincidencia de siguiente token baja al 91,2% en respuestas propias y al 81,9% en documentos; es la variante LayerFit con mayor KL (0,090 / 0,221) y no debe usarse en tareas que exijan fidelidad alta al modelo original.
- Riesgo de alucinacion incrementado: el aumento de KL y la perdida de coincidencia en documentos son indicios de deriva mayor con entradas largas o de dominio especializado; conviene validar salidas en produccion.
- Idiomas soportados no disponibles: la model card solo indica que la calibracion incluye varios idiomas, sin lista oficial, por lo que no hay garantia de calidad multilingue.
- Contesto de 1M de tokens: el limite es del modelo base; en 18 GB de memoria unificada la ventana efectiva queda limitada por la cache KV, no por la arquitectura. El autor sugiere la variante 2.5-bit (13,4 GB, 15,4 GB de pico) para "mas sitio para contexto".
- Licencia openmdw-1.1: es una licencia propia ("other" en metadata) con condiciones que deben revisarse antes de uso comercial; no es Apache-2.0 ni MIT. El termino LayerFit es marca registrada de NetProjects.
- Requiere `custom_code`: la carga implica ejecutar codigo del repositorio; las variantes TCQ exigen ademas `--trust-remote-code`.
- Parametros no verificados: el recuento de parametros del hub no esta verificado y no debe inferirse VRAM a partir de el.
- Alcance de plataforma: MLX solo funciona en Apple Silicon; en otras plataformas hay que recurrir a la version GGUF o a otras cuantizaciones del modelo base.
- Sesgos: no hay informacion sobre sesgos en la documentacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Variante 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Variante 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Variante 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Variante 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Variante 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Variante TCQ 2,5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Variante TCQ 1,75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Catalogo del autor: https://huggingface.co/netprojects
- Compilaciones de terceros citadas: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e, https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e, https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e, https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
