# Xylolabs/ERNIE-5.5-Flash-Preview-GGUF

## Resumen

ERNIE-5.5-Flash-Preview-GGUF es la version cuantizada en formato GGUF del modelo baidu/ERNIE-5.5-Flash-Preview, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de generacion de texto de arquitectura MoE (mixture of experts) con 279.591.615.959 parametros totales segun los metadatos del Hub, orientado a generacion de texto y conversacion en ingles y chino.

La relevancia de esta publicacion radica en que permite ejecutar en local un modelo de casi 280.000 millones de parametros mediante cuantizacion agresiva: los ficheros van desde 72,97 GB (IQ1_M) hasta 138,51 GB (Q3_K_M), lo que hace viable su despliegue en estaciones de trabajo con varias GPU. Incluye una matriz de importancia (imatrix de 1,10 GB) para mejorar la fidelidad de las cuantizaciones de baja precision.

La model card advierte de que estos GGUF se han generado sin la cabecera de borrador DSpark y que requieren una version de llama.cpp compilada desde el pull request #31925 (commit 7d9d5c35), por lo que no funcionan con builds estandar de llama.cpp ni, presumiblemente, con herramientas que no incorporen ese PR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 279.591.615.959 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de arranque usa -c 32768) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M (con imatrix) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 5 partes por cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es baidu/ERNIE-5.5-Flash-Preview, y la informacion disponible lo etiqueta como MoE con 279.591.615.959 parametros totales. No se proporcionan datos sobre el numero de expertos, los parametros activos por token, la longitud de contexto nativa ni la composicion del dataset de entrenamiento. Tampoco hay informacion sobre si se aplico RLHF, DPO u otras tecnicas de ajuste.

Lo unico destacable a nivel tecnico es que la cuantizacion GGUF se ha realizado con una matriz de importancia (ERNIE-5.5-Flash-Preview.imatrix, 1,10 GB), lo que permite cuantizaciones de 1 a 3 bits con perdida de fidelidad medida y reportada. La conversion omite la cabecera de borrador DSpark presente en el modelo original, lo que sugiere que el modelo base incorpora un mecanismo de decodificacion especulativa que aqui no esta disponible.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo: el modelo base es de proposito general, aunque no se documentan capacidades especificas en la informacion disponible.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible) y llama-server.
- Uso con plantilla de chat Jinja (chat_template.jinja incluida en el repositorio y activada con --jinja).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo de casi 280.000 millones de parametros en un servidor con varias GPU: los cuantizados IQ2_XXS (82,84 GB) o Q3_K_M (138,51 GB) permiten servir el modelo sin depender de API externa, con control total sobre los datos.
- Asistente conversacional interno en entornos con requisitos de privacidad: despliegue con llama-server, plantilla Jinja y contexto configurado a 32.768 tokens como en el ejemplo de la model card.
- Servicio bilingue ingles-chino en atencion al cliente o soporte tecnico: el modelo cubre los dos idiomas declarados y puede emplearse en conversaciones de multiples turnos, aunque la ventana de contexto nativa no esta documentada.
- Evaluacion de calidad frente a cuantizaciones rivales: el repositorio publica metricas KL y top-1 agreement frente a los pesos originales, util para decidir que cuantizacion usar en funcion de la memoria disponible.
- Investigacion sobre cuantizacion extrema en modelos MoE: el rango de IQ1_M a Q3_K_M con imatrix permite estudiar la degradacion de calidad a 1-3 bits en modelos de gran escala.
- Integracion en pipelines de generacion de texto masiva en local: el modelo puede arrancarse como servidor compatible con la API de OpenAI mediante llama-server, lo que facilita conectar clientes existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica metricas de fidelidad de la cuantizacion frente a los pesos originales:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q3_K_M | 138,51 GB | 0,159302 | 88,93% | 0,034455 | 93,82% | 0,064832 | 91,10% |
| IQ3_XXS | 127,23 GB | 0,225180 | 86,94% | 0,050677 | 92,61% | 0,101372 | 87,88% |
| Q2_K | 108,21 GB | 0,451899 | 80,26% | 0,099800 | 88,94% | 0,197415 | 83,57% |
| IQ2_XXS | 82,84 GB | 0,781156 | 72,97% | 0,251677 | 84,04% | 0,370447 | 78,00% |
| IQ1_M | 72,97 GB | 1,119074 | 66,62% | 0,404082 | 79,51% | 0,622966 | 70,45% |

## Requisitos de hardware

- VRAM estimada: al menos 73 GB con IQ1_M, 83 GB con IQ2_XXS, 108 GB con Q2_K, 127 GB con IQ3_XXS y 139 GB con Q3_K_M, mas el overhead de contexto KV cache.
- GPU recomendadas: configuraciones multi-GPU con 2 a 4 GPU de 40-80 GB (A100, H100, H200) para cuantizaciones bajas y medias; IQ1_M o IQ2_XXS caben en dos A100/H100 de 80 GB.
- En GPU consumer: no cabe en una unica RTX 4090 (24 GB). Requiere repartir el modelo entre varias GPU de 24 GB (por ejemplo, 4-6 unidades) o combinar GPU y RAM/offload de CPU, con penalizacion severa de rendimiento.
- Opciones de despliegue: llama.cpp desde el PR #31925 (commit 7d9d5c35), compilado con soporte CUDA; llama-server acepta --jinja, --chat-template-file y -ngl 99. No se confirma soporte en vLLM, Ollama o TGI para esta variante.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizaciones disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ERNIE-5.5-Flash-Preview-GGUF | 279,59 B | no disponible | IQ1_M, IQ2_XXS, Q2_K, IQ3_XXS, Q3_K_M | Apache 2.0 | Hugging Face, llama.cpp (PR #31925) |
| baidu/ERNIE-5.5-Flash-Preview | no disponible | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| Alternativas MoE de ~280 B | no disponible en la busqueda | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de alternativas comparables, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo cubre ingles y chino; no se declara soporte de espanol.
- La cuantizacion IQ1_M reduce el acuerdo top-1 a 66,62% en WikiText-2 y 79,51% en chat respecto al modelo original; para calidad alta se recomienda Q3_K_M o IQ3_XXS.
- No se incluye la cabecera de borrador DSpark del modelo base, por lo que se pierde cualquier aceleracion por decodificacion especulativa asociada.
- Requiere llama.cpp compilado desde el PR #31925 (commit 7d9d5c35); las builds estandar no cargaran el modelo.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; no hay evaluacion publicada de este aspecto en la ficha.
- Los pesos se distribuyen en 5 partes por cuantizacion; el repo completo ocupa 525,6 GB.
- Licencia Apache 2.0 heredada de la publicacion de Baidu, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base.
- No hay informacion sobre parametros activos, longitud de contexto nativa ni requisitos de tool calling, lo que complica su integracion en pipelines de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ernie-5.5-flash-preview-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request requerido: https://github.com/ggml-org/llama.cpp/pull/31925
- Documento de benchmarks del repositorio: https://huggingface.co/Xylolabs/ERNIE-5.5-Flash-Preview-GGUF/blob/main/BENCHMARKS.md
