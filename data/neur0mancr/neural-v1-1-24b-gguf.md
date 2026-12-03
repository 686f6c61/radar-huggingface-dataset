# NeuR0mancR/Neural-v1.1-24B-GGUF

## Resumen

Neural v1.1 24B es un modelo de lenguaje conversacional orientado a roleplay y escritura creativa, desarrollado por el usuario NeuR0mancR. Esta ficha cubre concretamente la publicacion de sus pesos cuantizados en formato GGUF, que reproduce el modelo base NeuR0mancR/Neural-v1.1-24B (23.572.403.200 parametros) en seis niveles de cuantizacion con metrica de divergencia KLD frente a los pesos bf16. El modelo se distribuye bajo licencia Apache 2.0 y declara soporte de ingles y frances.

La publicacion es relevante porque incluye un trabajo de cuantizacion poco habitual: las variantes IQ3_XS a Q5_K_M se generan con una importance matrix (imatrix) y, en el caso de IQ3_XS, se mantienen los tensores de atencion y de salida en Q6_K para reducir la perdida de calidad. El autor documenta KLD, coincidencia de token superior y perplejidad relativa para cada fichero, lo que permite elegir el nivel de compresion con datos objetivos en lugar de estimaciones.

La model card no detalla arquitectura interna, composicion del dataset ni proceso de alineamiento; solo etiqueta el modelo como mistral y remite a la pagina del modelo base para esa informacion. Los enlaces a la model card original, samplers recomendados y aviso de contenido no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como mistral) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso configura 32.768 tokens en llama.cpp) |
| Tipos de cuantizacion | IQ3_XS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo base (tipo de transformer, numero de capas, dimensiones de atencion, uso de GQA u otras variantes). La etiqueta mistral sugiere una familia de transformer decoder-only, pero no se confirma en la documentacion. Tampoco se especifican el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada se situa en la capa de cuantizacion. Las variantes IQ3_XS, IQ4_XS, Q4_K_M y Q5_K_M se generan con una importance matrix incluida en el repositorio para permitir recalibrados; Q6_K y Q8_0 son cuantizaciones estaticas. En IQ3_XS se mantienen todos los tensores de atencion y el tensor de salida en Q6_K, lo que reduce el KLD de 0,151 a 0,114 respecto a un IQ3_XS plano con la misma imatrix, a cambio de 1,7 GB adicionales (11 GB frente a 9,3 GB). Las metricas se midieron contra el GGUF bf16 sobre wikitext-2, con 50 fragmentos de 512 tokens no usados en la calibracion. El GGUF incorpora la plantilla de chat original, incluidos los tokens de tool calling reparados, y requiere `--jinja` en llama.cpp.

## Capacidades

- Generacion de texto conversacional orientada a roleplay y escritura creativa, segun la clasificacion del autor.
- Soporte de tool calling mediante plantilla de chat con tokens de llamada a herramientas reparados; el autor indica usar `--jinja` en llama.cpp para activarla.
- Conversaciones multi-turno con contexto configurable hasta 32.768 tokens en el ejemplo de despliegue.
- Capacidades multilingues limitadas a ingles y frances.
- No se documentan capacidades de vision, audio, razonamiento explicito con etiquetas think ni modo de agente multi-paso.
- No se documentan resultados de codigo ni matematicas.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta etiquetado especificamente para roleplay y creative, y el ejemplo del autor recomienda `--temp 1 --min-p 0.02`, parametros habituales en generacion creativa de alta diversidad.
- Escritura creativa asistida en ingles y frances: la ventana de 32.768 tokens permite mantener tramas y fichas de personaje extensas dentro de una misma sesion.
- Despliegue local en estaciones de trabajo: la variante Q4_K_M (14 GB) o IQ4_XS (12 GB) cabe en GPU de consumo con 16 GB de VRAM, lo que permite ejecutar el modelo sin infraestructura en la nube.
- Prototipado de asistentes conversacionales bilingues (en/fr): la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin obligaciones de atribucion adicionales.
- Integracion de tool calling en flujos ligeros: la plantilla de chat incluye los tokens de llamada a herramientas, lo que permite conectar el modelo a funciones externas mediante llama.cpp y servidores compatibles con endpoints.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye imatrix y metricas KLD por fichero, util para comparar el impacto de cada nivel de compresion en wikitext-2 antes de elegir un despliegue.
- Fine-tuning o experimentacion sobre pesos comprimidos: la imatrix publicada permite generar cuantizaciones adicionales con la misma calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente al bf16:

| Fichero | Tamano | KLD medio | Mismo token superior | PPL / bf16 |
|---|---:|---:|---:|---:|
| IQ3_XS (atencion y salida en Q6_K) | 11 GB | 0,114 | 87,0 % | 1,124 |
| IQ4_XS | 12 GB | 0,027 | 93,5 % | 1,030 |
| Q4_K_M | 14 GB | 0,022 | 94,2 % | 1,027 |
| Q5_K_M | 16 GB | 0,0071 | 96,6 % | 1,004 |
| Q6_K | 19 GB | 0,0031 | 97,6 % | 1,003 |
| Q8_0 | 24 GB | 0,0007 | 98,9 % | 1,000 |

## Requisitos de hardware

- VRAM estimada segun fichero: 11 GB (IQ3_XS), 12 GB (IQ4_XS), 14 GB (Q4_K_M), 16 GB (Q5_K_M), 19 GB (Q6_K) y 24 GB (Q8_0), sin contar el espacio de cache KV para el contexto.
- Con contexto de 32.768 tokens la cache KV anade memoria adicional no cuantificada en la informacion disponible; conviene reservar margen sobre el tamano del fichero.
- GPU de consumo: IQ3_XS e IQ4_XS caben en tarjetas de 12-16 GB (por ejemplo RTX 3060 de 12 GB, RTX 4070 Ti Super de 16 GB); Q4_K_M y Q5_K_M requieren 16 GB o mas; Q6_K y Q8_0 quedan fuera de la mayoria de GPU de consumo y encajan en RTX 4090 (24 GB) o A100/H100.
- Despliegue: llama.cpp mediante `llama-server` con `--jinja`; el repositorio esta etiquetado como compatible con endpoints, lo que permite servirlo con backends que consuman GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus competidores en la informacion proporcionada, por lo que la comparativa se limita a parametros y licencia.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Neural v1.1 24B (esta ficha) | 23,57 B | no disponible | Apache 2.0 | GGUF y safetensors (base) |
| Mistral Small 24B | 24 B (aproximado, no confirmado) | no disponible | no disponible | no disponible |
| Gemma 2 27B | 27 B (aproximado, no confirmado) | no disponible | no disponible | no disponible |

Los datos de las filas alternativas no estan confirmados en la informacion proporcionada y deben verificarse en sus fichas oficiales antes de usarse en una decision tecnica.

## Limitaciones y advertencias

- La model card remite a un aviso de contenido en la pagina del modelo base que no esta disponible en la informacion proporcionada; al estar orientado a roleplay, conviene revisar ese aviso antes de un despliegue publico.
- Solo se declaran ingles y frances; el rendimiento en castellano no esta verificado y no deberia asumirse.
- No hay datos publicados de benchmarks de tareas, por lo que no se puede estimar su calidad frente a alternativas del mismo tamano.
- No se documenta el proceso de alineamiento ni los filtros de seguridad aplicados al modelo base; el riesgo de alucinacion y de contenido inapropiado no esta cuantificado.
- Las cuantizaciones de 3 y 4 bits pierden fidelidad medible (KLD 0,114 y 0,027 respectivamente); para produccion con requisitos de calidad alta se recomienda Q5_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero no cubre posibles restricciones heredadas del dataset de entrenamiento del modelo base, que no se documentan.
- El repositorio ocupa 99 GB y contiene todas las variantes; la descarga selectiva de un solo fichero es necesaria para un uso practico.
- El tool calling depende de que el backend respete la plantilla de chat con `--jinja`; sin esa opcion los tokens de llamada a herramientas pueden no interpretarse correctamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B-GGUF
- Modelo base: https://huggingface.co/NeuR0mancR/Neural-v1.1-24B
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.
