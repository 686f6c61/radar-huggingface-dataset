# Xylolabs/Kolibri-1.1-MLX-8bit

## Resumen
Kolibri-1.1-MLX-8bit es una conversion a formato MLX con cuantizacion de 8 bits del modelo Aleph-Alpha/Kolibri-1.1, realizada por Xylolabs. Se distribuye como checkpoint cuantizado listo para ejecutarse en Apple Silicon mediante la libreria mlx-lm, con pesos en safetensors y licencia Apache 2.0.

El modelo base es un modelo de mezcla de expertos (MoE) orientado a generacion de texto y conversacion, con soporte declarado de aleman e ingles. El objetivo de esta publicacion es facilitar el despliegue local en equipos con memoria unificada de Apple sin renunciar apenas a la fidelidad numerica respecto al original en BF16: la cuantizacion de 8 bits mantiene un acuerdo top-1 del 92,94 % en WikiText-2 frente a los pesos originales.

Su relevancia practica reside en que permite servir un modelo de gran tamano MoE en un Mac Studio de 96 GB o mas con una ventana declarada de 256K, a cambio de un fichero de 79,85 GB. No es un modelo nuevo desde cero, sino una variante de cuantizacion: conviene evaluarla por la calidad de la conversion y por la compatibilidad de despliegue, no como una arquitectura distinta.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun etiquetas del autor; estructura interna no disponible |
| Parametros totales | No disponible (el recuento de parametros de la ficha no esta verificado; no se infiere tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | 256K (segun la tabla de encaje en memoria de la model card) |
| Tipos de cuantizacion | 8 bits (este repositorio); el autor publica tambien una variante de 4 bits |
| Idiomas soportados | Aleman (de) e ingles (en) |
| Licencia | Apache 2.0, con los terminos de la model card del modelo original |
| Formato de pesos | MLX, safetensors |
| Tamano del repositorio | 79,9 GB |
| Libreria de ejecucion | mlx-lm (probado con la version 0.32.2) |
| Modelo base | Aleph-Alpha/Kolibri-1.1 (relacion: cuantizado) |

## Arquitectura y entrenamiento
El modelo base, Aleph-Alpha/Kolibri-1.1, es una arquitectura de mezcla de expertos segun la etiqueta `moe` de la ficha. La informacion disponible no detalla el numero de capas, la dimension oculta, el numero de expertos ni el regimen de enrutamiento; tampoco hay datos publicados aqui sobre tokens de entrenamiento, composicion del corpus ni uso de RLHF, DPO u otras tecnicas de alineamiento. La model card de esta variante no documenta entrenamiento adicional: Xylolabs solo describe una conversion a MLX y una cuantizacion de los pesos.

La innovacion tecnica documentada es la cuantizacion en 8 bits con evaluacion de fidelidad frente al original en BF16. La model card reporta divergencias KL y acuerdos top-1 sobre cuatro conjuntos de evaluacion, lo que permite decidir entre la variante de 8 bits (79,85 GB) y la de 4 bits (43,61 GB). No se menciona decodificacion especulativa, atencion lineal ni hibridaciones SSM.

## Capacidades
- Generacion de texto y conversacion multi-turno, con el preentrenamiento y ajuste del modelo base.
- Razonamiento a traves de contexto largo: la model card declara soporte de hasta 256K tokens de contexto en los equipos listados.
- Capacidad bilingue aleman-ingles, con evaluacion especifica en aleman (metrica "German KL" en la tabla de fidelidad).
- Ejecucion local en Apple Silicon mediante mlx-lm, con utilidades de generacion (`mlx_lm.generate`) e interfaz interactiva (`mlx_lm.chat`).
- Soporte de pesos cuantizados en 8 bits con degradacion medida frente a BF16.
- Capacidades de agentes y tool calling: no documentadas en la informacion disponible.
- Capacidades de vision o audio: no documentadas.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso
- Despliegue local en Mac Studio con memoria unificada: la variante de 8 bits ocupa 79,9 GB y la propia model card la asigna a equipos de 96 GB o mas (M5 Ultra) y de 128 a 512 GB (M5 Max y M5 Ultra), manteniendo 256K de contexto. Es el escenario principal y mas realista de esta publicacion.
- Asistente conversacional bilingue aleman-ingles: el modelo declara ambos idiomas y se evalua explicitamente en aleman, por lo que encaja en herramientas internas de equipos germanoparlantes donde no se quiera enviar datos a la nube.
- Procesamiento de documentos largos: con una ventana declarada de 256K tokens, permite resumir, clasificar o extraer informacion de contratos, informes tecnicos o expedientes extensos en una sola pasada de inferencia.
- Generacion y revision de codigo en local: util como asistente de programacion sin conexion en entornos con requisitos de confidencialidad, siempre que el contexto de trabajo quepa en memoria.
- Prototipado de aplicaciones de investigacion sobre modelos MoE: el par 4 bits / 8 bits del mismo checkpoint base permite estudiar el impacto de la precision en los resultados sin variar el modelo de partida.
- Generacion de contenido tecnico en aleman, como documentacion, articulos o explicaciones tecnicas; la propia model card propone como ejemplo explicar el funcionamiento de una bomba de calor en aleman.
- Experimentos de evaluacion de cuantizacion: la tabla de KL y top-1 publicada sirve como referencia para quienes necesiten calibrar el tradeoff memoria/calidad en otros modelos MoE.

## Benchmarks y rendimiento
La model card publica metricas de fidelidad frente a los pesos originales en BF16 (divergencia KL, menor es mejor; acuerdo top-1, mayor es mejor):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | German KL | German top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 79,85 GB | 0,037269 | 92,94 % | 0,030178 | 94,04 % | 0,034909 | 92,49 % | 0,024459 | 93,47 % |
| Xylolabs MLX 4-bit | 43,61 GB | 0,049350 | 91,225 % | 0,041060 | 92,373 % | 0,047258 | 90,353 % | 0,036535 | 91,765 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden fidelidad respecto al modelo original, no calidad absoluta de tareas.

## Requisitos de hardware
- VRAM/memoria para inferencia: la variante de 8 bits pesa 79,85 GB, por lo que necesita al menos 96 GB de memoria unificada en Apple Silicon segun la tabla del autor; la de 4 bits ocupa 43,61 GB y encaja en 64 GB.
- Hardware validado en la model card: Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (96, 256 y 512 GB) con la variante de 8 bits; Mac Studio M5 Max (64 GB) con la variante de 4 bits.
- GPU NVIDIA o AMD: no hay soporte documentado de MLX en esas plataformas; la comprobacion actual de la inferencia mas directa es usar el modelo base en BF16 con otro runtime, no esta variante concreta.
- Opciones de despliegue: exclusivamente mlx-lm sobre MLX (version 0.32.2 recomendada), con los comandos `mlx_lm.generate` y `mlx_lm.chat` y `--trust-remote-code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Aviso: el despliegue requiere confiar en codigo remoto (`--trust-remote-code`), lo que implica revisar el codigo del repositorio antes de usarlo en produccion.

## Comparativa con modelos similares
| Aspecto | Xylolabs Kolibri-1.1 MLX 8-bit | Xylolabs Kolibri-1.1 MLX 4-bit | Aleph-Alpha/Kolibri-1.1 (BF16) |
|---|---|---|---|
| Tamano de pesos | 79,85 GB | 43,61 GB | No disponible en esta informacion |
| Precision | 8 bits | 4 bits | BF16 |
| Arquitectura | MoE | MoE | MoE |
| Contexto | 256K (segun model card) | 256K (segun model card) | No disponible |
| Idiomas | de, en | de, en | No disponible |
| Fidelidad WikiText-2 (KL / top-1) | 0,037269 / 92,94 % | 0,049350 / 91,225 % | Referencia |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (segun la model card citada) |
| Runtime | mlx-lm (Apple Silicon) | mlx-lm (Apple Silicon) | Depende del runtime; no disponible |
| Descargas publicadas | 685 | No disponible | No disponible |

No hay en la informacion disponible otros modelos comparables de terceros de la misma categoria.

## Limitaciones y advertencias
- Solo funcionamiento verificado en Apple Silicon con MLX; no es un formato portable a GPU NVIDIA, AMD ni CPU sin conversion adicional.
- No existe soporte documentado de tool calling, agentes, vision ni modo de razonamiento extendido; conviene no asumirlo en produccion.
- Cobertura linguistica limitada a aleman e ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion inherente a los modelos de lenguaje: no hay datos publicados de alineamiento, RLHF o mitigaciones, por lo que debe validarse antes de uso en dominios sensibles.
- La evaluacion publicada mide unicamente fidelidad frente al modelo original, no calidad absoluta en tareas; un alto acuerdo top-1 no garantiza respuestas correctas.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache 2.0 con los terminos de la model card del modelo original: hay que leer ambos textos, y el archivo NOTICE del repositorio, antes de un uso comercial.
- El comando recomendado usa `--trust-remote-code`; ejecutar codigo arbitrario del repositorio es un riesgo de seguridad en entornos compartidos.
- El recuento de parametros de la ficha no esta verificado y no se debe usar para estimar VRAM; guiarse por el tamano real del repositorio.
- El requisito de memoria (96 GB o mas para la variante de 8 bits) descarta su uso en portatiles y GPUs de consumo habituales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Modelo base original: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/kolibri-1.1-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks completa: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit/blob/main/LICENSE
