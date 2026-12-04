# shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter

## Resumen

Inkling-2-Mini-LookAtMyQuant-drafter es un drafter especulativo cuantizado a 4 bits, destilado a partir del cabezal de predicción multi-token (MTP) del modelo base thinkingmachines/Inkling-2-Mini. Lo publica el desarrollador independiente shinmegamiboson dentro del ecosistema LookAtMyQuant, un runtime de inferencia para Apple Silicon (MLX) y NVIDIA CUDA. Su función no es generar texto por sí mismo, sino acelerar la decodificación especulativa del modelo objetivo: propone tokens candidatos que el modelo grande verifica en bloque, de modo que se aceptan varios tokens por paso de verificación y se reduce el coste por token generado.

El artefacto pesa 179,0 MB, un 3,55 veces menos que el fichero BF16 mtp.safetensors de 635,8 MB incluido en el modelo base. Incorpora una lista corta empírica de 32.768 tokens (shortlist) embebida directamente en los pesos, que restringe el espacio de candidatos del drafter y eleva la tasa de aceptación. Según la model card, frente al drafter stock cuantizado a 4 bits mejora la aceptación offline en bloques de 8 tokens un 22,9 % en el build de 12,8 GB y un 20,0 % en el de 5,4 GB, y en decodificación real sobre Apple M5 Max sube el throughput un 5,7 % y un 6,2 % respectivamente, con salidas greedy idénticas.

Es relevante ahora porque la decodificación especulativa se ha consolidado como la vía práctica para aumentar el throughput de modelos grandes sin reentrenar el modelo principal, y este drafter demuestra que una destilación con cuantización consciente de 4 bits y una shortlist empírica pueden lograrse en 11,5 minutos sobre una H100. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DSpark) derivado del cabezal MTP del modelo base; transformer con cuantización de 4 bits |
| Parametros totales | no disponible (pesos de 179,0 MB en 4 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | 4 bits con group_size = 64 (único formato publicado) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mtp_4bit.safetensors) más shortlist_freq_32k.npy; compatible con runtimes MLX y CUDA |
| Tamano del repositorio | 0,7 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini (relación: quantized) |
| Shortlist embebida | 32.768 tokens (int32[32768]), 197 tokens especiales, ASCII y de sintaxis fijados |
| Descargas | 2.332 |

## Arquitectura y entrenamiento

El drafter sigue el esquema DSpark de decodificación especulativa: un cabezal ligero que predice varios tokens futuros (multi-token prediction, MTP) y que el modelo objetivo valida en bloque. Se destila a partir del cabezal MTP BF16 del modelo base Inkling-2-Mini mediante destilación con cuantización consciente (QAT) a 4 bits con group_size = 64. La innovación central es la shortlist empírica de 32.768 tokens: en lugar de un conjunto de candidatos genérico basado en buckets, se construye una lista de frecuencias a partir de rollouts on-policy, con 197 tokens especiales, ASCII y de sintaxis anclados, lo que reduce la tasa de fallo de la shortlist un 61,4 % en el build de 12,8 GB, un 76,3 % en el de 5,4 GB y un 53,0 % en texto crudo. La lista se incrusta en el propio fichero safetensors y también se distribuye como shortlist_freq_32k.npy.

Los datos de entrenamiento combinan rollouts on-policy de los dos objetivos empaquetados (55 % del build de 12,8 GB y 45 % del de 5,4 GB), repartidos a partes iguales entre prompts de chat/thinking y continuaciones de texto crudo, sin solapamiento con los conjuntos de evaluación. El entrenamiento consistió en 1.200 pasos con muestreo programado (0,22), pérdida combinada KL más entropía cruzada (0,86 / 0,14), regularización KL anclada al drafter stock (0,45), media móvil exponencial (0,996) y promediado de pesos posterior (alpha = 0,80). Todo el proceso se completó en 11,5 minutos sobre una NVIDIA H100: 7 minutos de recolección paralela de rollouts y 2,6 minutos de entrenamiento.

## Capacidades

- Decodificación especulativa: propone tokens candidatos que el modelo objetivo Inkling-2-Mini verifica en bloques de 8 tokens o en árboles de 16 nodos.
- Aceleración de inferencia: aumenta las tokens por verificación de 3,05 a 3,75 en el build de 12,8 GB y de 3,57 a 4,29 en el de 5,4 GB (bloques de 8 tokens).
- Predicción multi-token (MTP): genera varias posiciones futuras por paso, base del esquema especulativo.
- Shortlist restringida: limita los candidatos a 32.768 tokens de alta frecuencia, con anclaje de tokens especiales, ASCII y de sintaxis.
- Compatibilidad multiplataforma: runtimes MLX para Apple Silicon y CUDA para NVIDIA (builds de 3,9, 4,7, 5,4 y 8,9 GB en CUDA).
- Codec opcional latin: para inglés, código, matemáticas y JSON, con un 3-4 % adicional de velocidad y 48-79 MB menos de memoria.
- Idiomas: únicamente inglés.
- No soporta tool calling, agentes ni visión por sí mismo; esas capacidades dependen del modelo base.

## Casos de uso

- Servicio de generación de texto en Apple Silicon: desplegado con lamq serve junto al build de 5,4 GB, acelera la respuesta en un 6,2 % en M5 Max (106,8 a 113,4 tokens por segundo) manteniendo salidas idénticas, lo que reduce la latencia percibida en APIs locales.
- Asistentes de chat con razonamiento largo: el drafter mantiene la aceptación en prompts de chat/thinking, por lo que es adecuado para conversaciones multi-turno donde el modelo base emplea muchos tokens de pensamiento (hasta 960 configurados en los ejemplos).
- Generación de código en producción: en el dominio de Python y PostgreSQL de la evaluación a 7 dominios, el drafter gana en los 7 dominios, lo que lo hace útil para autocompletado y generación de código en editores o pipelines de CI/CD.
- Edición agéntica de ficheros: uno de los dominios evaluados es la edición de ficheros por agentes; el drafter acelera estas tareas sin alterar la salida greedy, lo que encaja en flujos de agentes que encadenan muchas llamadas cortas.
- Salida JSON estricta: el dominio de JSON estricto forma parte de la evaluación y el codec latin está optimizado para JSON, por lo que sirve para extracción estructurada y APIs que exigen formato rígido.
- Despliegue en GPU de consumo: los builds CUDA de 3,9 y 4,7 GB permiten ejecutar el sistema completo en GPUs NVIDIA de gama media con el drafter como acelerador.
- Investigación en decodificación especulativa: el repositorio incluye la shortlist y los scripts de evaluación, útil para reproducir experimentos de aceptación y comparar estrategias de shortlist.

## Benchmarks y rendimiento

Throughput en vivo, 7 dominios emparejados y contrabalanceados, Apple M5 Max:

| Build objetivo | Serial, tok/s | Drafter stock 4 bits, tok/s | mtp_4bit actualizado, tok/s | Mejora sobre stock |
|---|---:|---:|---:|---:|
| 12,8 GB | 63,8 | 88,7 | 93,8 | +5,7 % |
| 5,4 GB | 77,9 | 106,8 | 113,4 | +6,2 % |

Aceptación offline con pesos de 4 bits (group_size = 64):

| Conjunto de evaluación | Stock (shortlist por buckets), tokens/check | Actualizado (shortlist empírica 32K), tokens/check | Cobertura de shortlist | Mejora |
|---|---:|---:|---:|---:|
| 12,8 GB, dev 5 dominios, bloque de 8 | 3,05 | 3,75 | 98,09 % a 99,26 % | +22,9 % |
| 12,8 GB, dev 5 dominios, árbol de 16 nodos | 3,36 | 3,96 | 98,09 % a 99,26 % | +17,6 % |
| 5,4 GB, chat y texto crudo, bloque de 8 | 3,57 | 4,29 | 98,33 % a 99,61 % | +20,0 % |
| 5,4 GB, chat y texto crudo, árbol de 16 nodos | 3,84 | 4,43 | 98,33 % a 99,61 % | +15,3 % |
| Texto crudo (guarda anti-olvido), bloque de 8 | 2,52 | 2,63 | 97,31 % a 98,74 % | +4,3 % |

Otros datos: en verificación fija de bloques de 8 tokens sin salto adaptativo sobre 12,8 GB (4 dominios), el drafter actualizado sube el throughput un 12,9 % sobre el stock (70,7 a 79,8 tok/s). Con --codec latin, un 3,3 % adicional en 12,8 GB (116,9 a 120,7 tok/s, 79 MB menos) y un 4,3 % en 5,4 GB (102,4 a 106,8 tok/s, 48 MB menos), con 7/7 salidas idénticas. No hay resultados de MMLU, HumanEval ni GSM8K, ya que el drafter no se evalúa como modelo generativo autónomo.

## Requisitos de hardware

- VRAM adicional para el drafter: 179,0 MB en 4 bits, sobre los 3,9, 4,7, 5,4, 8,9 o 12,8 GB del build objetivo.
- Apple Silicon: runtimes MLX; la model card reporta mediciones en Apple M5 Max.
- NVIDIA CUDA: soportado en los builds de 3,9, 4,7, 5,4 y 8,9 GB; entrenamiento validado en H100.
- GPU de consumo: los builds de 3,9 y 4,7 GB más el drafter caben en GPUs NVIDIA de gama media; no se especifican modelos concretos.
- Despliegue: runtime LookAtMyQuant (lamq generate y lamq serve con --ui), instalable vía pip desde el repositorio de GitHub; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 93,8 tok/s en 12,8 GB y 113,4 tok/s en 5,4 GB sobre M5 Max; con codec latin hasta 120,7 tok/s.
- Latencia: no disponible de forma absoluta; solo se publican mejoras relativas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LookAtMyQuant-drafter | Drafter especulativo 4 bits | no disponible (179 MB) | no disponible | Apache 2.0 | Hugging Face, MLX y CUDA |
| mtp.safetensors BF16 de Inkling-2-Mini | Drafter MTP original | no disponible (635,8 MB) | no disponible | la del modelo base | Incluido en thinkingmachines/Inkling-2-Mini |
| Drafter stock 4 bits de LookAtMyQuant | Drafter especulativo 4 bits con shortlist por buckets | no disponible | no disponible | Apache 2.0 | Runtimes LookAtMyQuant |

Frente al drafter BF16 original, este artefacto es 3,55 veces más pequeño y añade la shortlist empírica. Frente al drafter stock de 4 bits, mejora la aceptación entre un 15,3 % y un 22,9 % según el conjunto y el modo de verificación, y el throughput entre un 5,7 % y un 6,2 % en decodificación real. No se dispone de comparaciones con drafters especulativos de otros ecosistemas (EAGLE, Medusa u otros) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente el idioma en; no hay soporte multilingüe verificado.
- No es un modelo generativo autónomo: requiere el modelo base Inkling-2-Mini y un build LookAtMyQuant compatible; no funciona de forma aislada.
- Dependencia del runtime: está atado al ecosistema LookAtMyQuant (MLX y CUDA); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Sesgos: no se documentan sesgos específicos del drafter; hereda los del modelo base, no evaluados en esta ficha.
- Alucinación: al ser un drafter verificado por el modelo objetivo, no introduce texto no verificado en modo greedy, pero en muestreo la distribución final depende del modelo base.
- Cobertura de la shortlist: aunque alcanza el 99,26 % en el mejor caso, sigue habiendo un 0,74-2,69 % de tokens fuera de la lista, lo que limita la aceptación en dominios alejados del entrenamiento.
- Evaluación limitada: las métricas provienen de 7 dominios y de hardware Apple M5 Max; el rendimiento en otras GPUs o cargas puede diferir.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de desplegar en producción.
- Fecha de creación (2026-11-21) y autor independiente: no hay revisión por pares ni publicación académica asociada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-drafter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build de 12,8 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-12.8GB
- Build de 5,4 GB: https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB
- Repositorio del runtime: https://github.com/ShinMegamiBoson/lookatmyquant
- Sitio del runtime: https://lookatmyquant.com/
