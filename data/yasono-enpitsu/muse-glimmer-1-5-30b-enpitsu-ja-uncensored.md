# yasono-enpitsu/Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored es una coleccion de cuantizaciones GGUF y un paquete Basalt del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, distribuida por el usuario yasono-enpitsu. El modelo base pertenece a la familia Muse-Glimmer 1.5, con aproximadamente 27.854 millones de parametros en los metadatos del Hub, y la distribucion anade ajuste y destilacion posteriores a la cuantizacion orientados a conservar calidad en tamanos pequenos, con especial enfasis en japones.

La relevancia practica de esta ficha esta en la disponibilidad de nueve variantes GGUF (desde IQ2_M de 10,30 GB hasta BF16 de 55,73 GB), dos borradores DFlash2 para decodificacion especulativa en llama.cpp, un proyector multimodal mmproj en BF16 y un paquete Basalt para GPU RTX 50 con NVFP4. El modelo procesa texto e imagen (pipeline image-text-to-text), soporta japones e ingles y se publica bajo licencia Apache-2.0, aunque con etiquetas de contenido no censurado y no apto para todos los publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (estimacion para IQ2_M) y 32.768 tokens (estimacion para IQ3_M); maximo oficial no disponible |
| Tipos de cuantizacion | IQ2_M, IQ3_M, Q4_K_M, Quality-IQ4_XS, NVFP4, Q5_K_M, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), empaquetado Basalt (v0.10.0) con NVFP4; mmproj BF16; borradores DFlash2 GGUF |

## Arquitectura y entrenamiento

Los metadatos describen el modelo como un sistema multimodal de entrada imagen-texto y salida texto, con nombres y empaquetados especificos (Muse-Glimmer, Muse-Glimmer 1.5, Basalt, DFlash2). No se dispone en la informacion proporcionada del detalle de la arquitectura interna (atencion, capas, dimensiones, atencion visual) ni del numero de tokens de entrenamiento del modelo base.

Si se documenta el proceso de ajuste de esta distribucion: cuantizacion con calibracion propia, mezcla de precisiones y destilacion posterior a la cuantizacion hacia la version BF16 de Muse-Glimmer-1.5-30B-Unbound. El autor evaluo cuatro ambitos (japones, ingles, codigo y conversacion) con igual peso mediante un conjunto propio de 150 tareas puntuadas por IA. Para la decodificacion especulativa se entrenaro borradores DFlash2 japoneses a partir de un asistente oficial de Meta adaptado con datos centrados en japones, y se genero una variante compacta de 1,37 GB (30,1% menor que la estandar de 1,96 GB) partiendo del mismo checkpoint.

## Capacidades

- Generacion de texto conversacional multilingue en japones e ingles.
- Procesamiento de imagenes en entradas de tipo imagen-texto mediante el archivo mmproj en BF16 (3,85 GB).
- Generacion de codigo y razonamiento, con mejoras de velocidad reportadas de aproximadamente 2,2x al usar el borrador DFlash2 en tareas de razonamiento y codigo.
- Escritura creativa, aunque el autor la califica como el area mas debil y con menor ganancia por especulacion (1,13x).
- Escenarios de uso de herramientas simulados en japones: 45 de 48 escenarios exitosos con DFlash2 compacto sobre RTX 5090.
- Decodificacion especulativa opcional en llama.cpp mediante DFlash2 (estandar y compacto), con aceleracion de 2,67x en escenarios de herramientas y 0,99x en conversacion.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y uso como modelo conversacional.
- Modo sin censura declarado por el autor; el detalle de mecanismos de control de contenido no esta disponible.

## Casos de uso

- Atencion al cliente y soporte en japones: respuesta conversacional multilingue con ventana practica de 16.384 a 32.768 tokens segun cuantizacion, adecuada para historiales de conversacion largos.
- Analisis de imagenes en flujos documentales: el pipeline image-text-to-text junto con mmproj permite describir o resumir capturas, diagramas o documentos escaneados con salida en texto.
- Generacion de codigo asistida en entornos locales: el modelo produce codigo en un espacio de 27.854 millones de parametros, y la aceleracion de aproximadamente 2,2x con DFlash2 reduce la latencia en tareas de razonamiento y codigo.
- Agentes con llamada a herramientas en japones: el rendimiento medido en 48 escenarios simulados (45/48 exitosos) con DFlash2 compacto sobre RTX 5090 lo hace util para prototipos de automatizacion de herramientas.
- Despliegue en equipos de 12 GB: la variante IQ2_M (10,30 GB) permite ejecucion en GPU de gama consumidora con contexto reducido de 16.384 tokens, aunque el rendimiento en tarjetas de 12, 16 y 24 GB no se ha verificado fisicamente.
- Despliegue en servidores RTX 50: el paquete Basalt (19,31 GB, NVFP4) integra modelo, borrador japones y procesamiento de imagen en un solo archivo, con 198,6 tok/s medidos en RTX 5090 con Basalt v0.10.0.
- Generacion de ficcion corta y escritura creativa en japones: uso posible, aunque el autor senala menor rendimiento en relatos cortos y menor ganancia por decodificacion especulativa.

## Benchmarks y rendimiento

El autor publica una evaluacion propia de 150 tareas puntuadas por IA, mayoritariamente en japones, sin resultados de benchmarks publicos como MMLU, HumanEval o GSM8K.

| Variante | Tareas superadas | Errores graves | Notas |
|---|---:|---:|---|
| Quality-IQ4_XS | 107/150 | 6 | Mejor resultado entre las cinco variantes comparadas |
| IQ2_M | 89/113 (sin relatos cortos) | no disponible | Comparable a Q4/Q5 en el subconjunto evaluado |
| IQ3_M | 89/113 (sin relatos cortos) | no disponible | Comparable a Q4/Q5 en el subconjunto evaluado |
| Q4 y Q5 (tres variantes) | 85 a 90/113 (sin relatos cortos) | no disponible | Rango publicado por el autor |

Rendimiento de decodificacion especulativa (RTX 5090, IQ3_M + DFlash2 compacto, Windows 11):

| Tarea | Aceleracion frente a solo modelo | Notas |
|---|---:|---|
| Escenarios de herramientas simulados (48) | 2,67x | 45/48 exitosos |
| Razonamiento y codigo | aproximadamente 2,2x | no disponible detalle por tarea |
| Escritura creativa | 1,13x | no disponible detalle |
| Conversacion | 0,99x | practicamente sin cambio |
| Paquete Basalt | 198,6 tok/s | Basalt v0.10.0, RTX 5090 |
| DFlash2 compacto | Ahorro de 758 MiB de VRAM | Misma velocidad que la version estandar |

Nota: las medidas se limitaron a Windows 11 con RTX 5090 (32 GB); las tarjetas de 12, 16 y 24 GB no se probaron directamente.

## Requisitos de hardware

- VRAM estimada por variante, segun incremento medido en RTX 5090 con contexto inicial: IQ2_M aproximadamente 9,68 GiB con 16.384 tokens; IQ3_M aproximadamente 13,09 GiB con 32.768 tokens.
- Tarjetas objetivo indicadas por el autor: 12 GB para IQ2_M; 16 GB para IQ3_M; 24 GB para Quality-IQ4_XS; 32 GB para Q5_K_M o Basalt.
- GPU recomendadas por el propio autor: RTX 5090 (32 GB) para todas las medidas; series RTX 50 para NVFP4 y Basalt. No se publican medidas en A100, H100 ni RTX 4090.
- Comparacion en GPU consumidora: IQ2_M cabe teoricamente en tarjetas de 12 GB; IQ3_M en 16 GB. No obstante, el autor indica que las tarjetas de 12, 16 y 24 GB no fueron verificadas directamente.
- Opciones de despliegue: llama.cpp (etiqueta de libreria gguf), con soporte de archivos mmproj para imagen y DFlash2 para decodificacion especulativa; Basalt v0.10.0 para GPU RTX 50. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 198,6 tok/s en RTX 5090 con el paquete Basalt; 2,67x de aceleracion en escenarios de herramientas con IQ3_M y DFlash2 compacto.
- Repeticion completa del repositorio: 85,7 GB; las variantes individuales van de 10,30 GB (IQ2_M) a 55,73 GB (BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored (esta ficha) | 27,85B | 16.384-32.768 practica; maximo no disponible | GGUF, Basalt, NVFP4 | Apache-2.0 | Ajuste y destilacion tras cuantizacion; borradores DFlash2; multimodal |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | no disponible (modelo base) | no disponible | no disponible | no disponible | Modelo base declarado en los metadatos |
| Otros modelos de la serie Enpitsu-JA de yasono-enpitsu | no disponible | no disponible | GGUF | no disponible | Mencionados como serie del mismo autor |
| Alternativas de aproximadamente 30B en GGUF de terceros | no disponible | no disponible | GGUF | no disponible | No se aportan modelos concretos en la informacion recibida |

La comparacion con modelos de la misma categoria (LLM multimodales de aproximadamente 30B) no puede completarse con los datos disponibles; unicamente se identifica con claridad el modelo base.

## Limitaciones y advertencias

- Modelo etiquetado como no censurado y no apto para todos los publicos: puede generar contenido sensible o inapropiado, por lo que requiere filtros externos en entornos expuestos al usuario final.
- Riesgo de alucinacion no cuantificado; no hay datos de evaluacion factual ni benchmarks externos.
- Soporte linguistico limitado a japones e ingles; el rendimiento en otros idiomas no esta documentado.
- Las estimaciones de VRAM y las aceleraciones se midieron unicamente en Windows 11 con RTX 5090; no hay verificacion en GPU de 12, 16 o 24 GB, ni en entornos Linux.
- Los borradores DFlash2 no pueden ejecutarse solos y solo aportan mejora en llama.cpp; en conversacion su ganancia es nula (0,99x).
- La evaluacion de calidad procede de un conjunto propio de 150 tareas puntuadas por IA, no de benchmarks estandarizados y auditados; los resultados son dificiles de comparar con terceros.
- Los relatos cortos son el ambito mas flojo segun el autor, con menor tasa de exito y menor ganancia por especulacion.
- Los tamanos de archivo se expresan en GB decimales (10^9 bytes) y no equivalen a requisitos de VRAM.
- La licencia Apache-2.0 cubre los pesos declarados, pero el autor del modelo base no documenta en esta ficha las condiciones adicionales de uso derivadas del contenido no censurado.
- El repositorio ocupa 85,7 GB; descargarlo completo exige almacenamiento considerable y las variantes BF16 (55,73 GB) y Q8_0 (29,61 GB) son poco practicas en equipos de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/yasono-enpitsu/Muse-Glimmer-1.5-30B-Enpitsu-JA-Uncensored
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Serie Enpitsu-JA del autor: https://huggingface.co/yasono-enpitsu
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
