# scikit-plots/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF (BF16) del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo de lenguaje de 4.116.202.816 parametros desarrollado por NVIDIA Labs dentro de la familia Nemotron. Esta publicada por el usuario scikit-plots y esta pensada para su uso con llama.cpp. Su rasgo diferencial es la arquitectura: un modelo hibrido de "gated delta product" (GDP) y atencion, con un bloque recurrente compartido que puede aplicarse un numero variable de veces (de 1 a 4 bucles) en inferencia, lo que permite escalar el computo por token sin anadir parametros.

El modelo resuelve el problema de obtener razonamiento de calidad en un presupuesto de memoria pequeno: con 4B de parametros y hasta 256K tokens de contexto, compite con modelos de mayor tamano en tareas de razonamiento, agentes y codigo, ajustando el numero de bucles segun la carga. Es relevante ahora porque combina tres ideas poco habituales en modelos abiertos de este tamano: computo elastico en inferencia, decodificacion especulativa propia (el mismo checkpoint redacta con un bucle y verifica con mas) y cache KV de un solo bucle mediante "last-loop KV caching". Se publica bajo licencia OpenMDW-1.1, que permite uso comercial y no comercial, y esta disponible tambien en BF16 y NVFP4 ademas de GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de gated delta product (GDP) y atencion, con bloque recurrente compartido (looped) |
| Parametros totales | 4.116.202.816 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | BF16 (GGUF publicado); el modelo base esta tambien en NVFP4 y BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (permite uso comercial y no comercial) |
| Formato de pesos | GGUF (para llama.cpp); safetensors en la version BF16 del modelo base |

## Arquitectura y entrenamiento

Dory2.0-4B es un modelo de lenguaje looped: la arquitectura se compone de un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces (con k entre 1 y 4, elegido por peticion) y un bloque de salida de 14 capas, seguido de la cabeza de lenguaje. Cada bucle recibe de nuevo la salida del bloque de entrada h^in y una condicion de bucle c_i que codifica su posicion y el presupuesto de bucles. Sobre esa estructura se combina una capa de gated delta product (GDP) con atencion, lo que da el caracter hibrido del modelo. El entrenamiento emplea "Elastic Latent Recurrence", que entrena al modelo para funcionar con distintos numeros de bucles sin reentrenar.

Los datos provienen de los conjuntos de NVIDIA: nvidia/nemotron-pre-training-datasets para el preentrenamiento y nvidia/nemotron-post-training-v3 para el postentrenamiento. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; las fechas de corte del preentrenamiento y postentrenamiento aparecen como TODO en la model card, por lo que no estan disponibles. Las innovaciones destacadas en la documentacion son el computo elastico por peticion (1 a 4 bucles), el cacheo KV solo en el ultimo bucle (con lo que la memoria de atencion equivale a la de un unico bucle independientemente del numero de bucles), la decodificacion especulativa propia sin modelo borrador y el ahorro de tokens generados al resolver tareas con mas computo por token en lugar de salidas mas largas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y de competicion: la model card reporta resultados en AIME25, AIME26 e IMO-AnswerBench.
- Razonamiento agentico y uso de herramientas en escenarios tipo tau^3-Banking y GDPval.
- Resolucion de tareas de ingenieria de software (SWE-bench Verified) y lectura de contexto largo (AA-LCR).
- Ajuste del presupuesto de computo por peticion mediante el numero de bucles (1 a 4), sin cambiar de checkpoint.
- Decodificacion especulativa autocontenida: un bucle redacta y varios verifican.
- Pensamiento en espacio latente: el computo adicional se invierte en razonamiento interno, no en alargar la salida.
- Razonamiento con ventanas de hasta 256K tokens y memoria KV reducida por el esquema de last-loop caching.
- Soporte de llama.cpp y de endpoints compatibles (endpoints_compatible en los metadatos del Hub).
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion educativa: usar K=4 bucles para problemas de competicion (AIME25 pasa de 74.8 a 94.6 segun la model card) y K=1 para consultas sencillas, con un unico modelo desplegado.
- Asistentes de programacion para tareas de SWE-bench: con K=4 el modelo alcanza 65.5 en SWE-bench Verified, lo que permite resolver incidencias de repositorio dentro de un presupuesto de 4B de parametros.
- Agentes bancarios y flujos transaccionales (tau^3-Banking): la documentacion lo situa como mejor modelo de la comparativa en esa prueba con cuatro bucles.
- Procesado de documentos largos en ingles: con 256K de contexto puede resumir o responder sobre contratos, informes o repositorios completos, con memoria KV controlada gracias al cacheo solo del ultimo bucle.
- Despliegue en servidor economico con llama.cpp: el GGUF BF16 de 8.2 GB cabe en una GPU consumer de gama alta y permite atender peticiones a distinta profundidad segun la carga (K=1 en picos, K=4 en tareas criticas).
- Generacion acelerada con decodificacion especulativa propia: el mismo checkpoint borrador/verificador reduce la latencia sin cargar un segundo modelo.
- Evaluacion de coste por tarea resuelta: la model card indica que a dos bucles se reduce el coste por tarea resuelta en la mayoria de benchmarks frente a un bucle, util para dimensionar infraestructura.

## Benchmarks y rendimiento

Datos publicados en la model card (puntuacion segun bucles K de 1 a 4, frente a modelos comparables):

| Benchmark | Dory2.0 K=1 | Dory2.0 K=2 | Dory2.0 K=3 | Dory2.0 K=4 |
|---|---|---|---|---|
| AIME25 | 74.8 | no disponible | no disponible | 94.6 |
| SWE-bench Verified | 47.1 | no disponible | no disponible | 65.5 |

La model card tambien afirma que con cuatro bucles Dory2.0-4B obtiene la mejor puntuacion de la comparativa en tau^3-Banking, AIME25, AIME26, IMO-AnswerBench y AA-LCR frente a Qwen3.5 4B, Qwen3.5 9B, Gemma4 12B, Gemma4 26B-A4B y Qwen3.6 35B-A3B, y muestra una tabla de benchmarks en imagen cuyo contenido completo, salvo AIME25 y SWE-bench Verified, no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el GGUF BF16 ocupa 8.2 GB de repositorio, por lo que la inferencia en BF16 necesita aproximadamente 9-10 GB de VRAM contando cache KV y overhead; con cuantizaciones de menor precision del mismo modelo (no listadas en esta publicacion) el requisito bajaria a la horquilla de 3-5 GB.
- GPU: cabe en consumer de gama alta como RTX 4090 o RTX 3090 en BF16; para servidor encajan A100, H100 o L40S. El modelo base tambien se publica en NVFP4, optimizado para GPUs NVIDIA con soporte FP4.
- El esquema de last-loop KV caching mantiene la memoria de atencion al nivel de un bucle, por lo que K=4 no multiplica el coste de cache KV.
- Opciones de despliegue: llama.cpp (formato nativo de esta publicacion), backends compatibles con GGUF y endpoints compatibles con la API de Hugging Face; no se documentan en esta ficha integraciones especificas con vLLM, TGI u Ollama, por lo que no estan disponibles como dato verificado.
- Latencia y throughput: no se proporcionan cifras de tokens por segundo en la informacion disponible; la model card si afirma reduccion de tokens generados al aumentar K y decodificacion especulativa propia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| Dory2.0-4B (K=4) | 4B | 256K | OpenMDW-1.1 | AIME25 94.6; SWE-bench 65.5 |
| Qwen3.5 4B | no disponible en la informacion | no disponible | no disponible | comparado en la tabla de la model card |
| Qwen3.5 9B | no disponible en la informacion | no disponible | no disponible | comparado en la tabla de la model card |
| Gemma4 12B | no disponible en la informacion | no disponible | no disponible | comparado en la tabla de la model card |
| Gemma4 26B-A4B | no disponible en la informacion | no disponible | no disponible | comparado en la tabla de la model card |
| Qwen3.6 35B-A3B | no disponible en la informacion | no disponible | no disponible | comparado en la tabla de la model card |

Los modelos comparables se citan tal como aparecen en la model card; no se dispone de sus parametros, contexto ni licencia en la informacion proporcionada, y la comparativa numerica completa esta en una imagen que no se ha podido extraer.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; cabe esperar sesgos propios de los datos de entrenamiento en ingles y de los datasets de NVIDIA.
- Riesgo de alucinacion: no se cuantifica; el modelo es conversacional y de razonamiento, con el riesgo habitual en tareas abiertas.
- Idioma: solo ingles. El rendimiento en castellano no esta documentado y no puede asumirse.
- La licencia OpenMDW-1.1 no es una licencia de codigo abierto tipo Apache o MIT; conviene revisar el texto completo en openmdw.ai antes de integrarla en producto.
- Las fechas de corte de los datos de preentrenamiento y postentrenamiento figuran como TODO en la model card, por lo que no se puede evaluar su actualidad.
- El numero de bucles elegido por peticion puede cambiar el resultado entre ejecuciones: la reproducibilidad depende de fijar K de forma determinista.
- La model card no detalla el dataset de postentrenamiento ni si hubo RLHF o DPO.
- La cuantizacion GGUF publicada es BF16 (8.2 GB); no se ofrecen variantes Q4 o Q8 en esta publicacion.
- Los benchmarks estan mayoritariamente en una imagen de la model card; solo AIME25 y SWE-bench Verified estan verificados como cifras numericas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/scikit-plots/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe tecnico: https://arxiv.org/abs/2612.47240
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Dataset de postentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-post-training-v3
- Dataset de preentrenamiento: https://huggingface.co/datasets/nvidia/nemotron-pre-training-datasets
