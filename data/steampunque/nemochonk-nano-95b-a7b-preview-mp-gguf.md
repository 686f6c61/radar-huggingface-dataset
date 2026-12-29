# steampunque/NemoChonk-Nano-95B-A7B-Preview-MP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MP-GGUF es una cuantizacion GGUF de precision mixta por capas del modelo Mistral AI NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario steampunque. Se trata de un modelo de arquitectura de mezcla de expertos (MoE) con 98.492.739.727 parametros totales (aproximadamente 95B nominales) y unos 7B parametros activos, disenado con atencion hibrida full attention e innovaciones basadas en SSM, capaz de procesar imagenes y texto.

La relevancia de esta publicacion radica en el esquema de cuantizacion: en lugar de aplicar un unico nivel de cuantizacion, se asigna un perfil diferente por capa (combinando Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, F16 y F32) para maximizar el rendimiento y reducir el tamano del fichero simultaneamente. El resultado es un fichero de aproximadamente 50 GB, ligeramente inferior al cuant MXFP4 de referencia (53,4 GB), con una perplejidad de 5,0.

El autor indica que este MP GGUF se probo con una tasa de exito cercana al 100% en un conjunto curado de prompts de razonamiento usando muestreo greedy determinista. Para uso con especulacion, el autor senala que es necesario cargar el contexto con capacidad de rollback (73B h) y/o descarte que el modelo base fue entrenado con RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|---|
| Arquitectura | MoE con atencion hibrida (full attention intercalada + SSM en capas de atencion lineal) |
| Parametros totales | 98.492.739.727 (~95B nominales) |
| Parametros activos | ~7B |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona pruebas con contexto de 512k tokens) |
| Tipos de cuantizacion | Cuantizacion mixta por capa: Q3_K, Q4_K, Q5_K, Q6_K, Q8_0, F16 y F32; embeddings y output en Q6_K; expertos ffn_up_exps en Q3_K y ffn_down_exps en Q4_K; vision tower con perfil F16/Q8_0/Q6_K; MXFP4 eliminado |
| Idiomas soportados | No disponibles |
| Licencia | other (licencia del modelo base, no especificada) |
| Formato de pesos | GGUF (con fichero mmproj para proyeccion multimodal) |

## Arquitectura y entrenamiento

El modelo base NemoChonk-Nano-95B-A7B-Preview de Mistral AI es una arquitectura MoE con atencion hibrida: intercala capas de full attention con capas de atencion lineal basadas en SSM, segun describe el autor del cuant. La model card indica que el diseno es muy similar a Qwen3.6-35B-A3B y que el modelo base fue entrenado mediante RL. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni la tecnica de alineacion.

Esta publicacion concreta no entrenada el modelo: aplica una cuantizacion GGUF de precision mixta por capa con un perfil extendido denominado Q4_E_H. En este perfil, las capas 0 y 37 usan Q5_K_6666, las capas 38 y 39 se elevan a Q5_K_6668 y Q6_K_8666 respectivamente, y la mayor parte de las capas intermedias usan Q4_K con variantes 5555, 5554, 6555 y 6554, mientras que la capa 40 usa Q4_K_6554. Los embeddings y la capa de output se cuantizan en Q6_K y los tensores de expertos en Q3_K (ffn_up_exps) y Q4_K (ffn_down_exps). El vision tower dispone de un perfil MP E adicional de aproximadamente Q8_0 bpw con F16 en las capas iniciales y Q8_0/Q6_K en el resto. La model card indica que se elimina todo MXFP4 para evitar la dependencia de GPUs recientes y permitir ejecucion eficiente en un amplio rango de hardware.

## Capacidades

- Generacion de texto conversacional y de razonamiento, con modo de razonamiento del modelo base.
- Procesamiento multimodal de imagenes y texto (modelo con vision) mediante el fichero mmproj y la torre de vision.
- Codigo: la model card referencia como prompt de prueba un fichero humaneval, lo que sugiere capacidad de generacion de codigo.
- Soporte de especulacion mediante la capa MTP (nextn) embebida, con bloques draft de tamano fijo ND.
- Capacidad de contexto extenso: la model card reporta configuraciones de NKV de 512k+ tokens, aunque el autor advierte de que el ingesta de prompts largos es lenta.
- Inferencia con offload de expertos a CPU.
- Multilingue: no disponible (no se detallan idiomas soportados).

## Casos de uso

- Razonamiento con contexto largo en estaciones de trabajo potentes: el modelo soporta ventanas de 512k tokens, util en analisis de repositorios de codigo o documentos extensos, siempre que se acepte la latencia de procesamiento de prompt.
- Asistencia de codigo en local: con el perfil Q4_E_H cabe en configuraciones de un solo portatil o estacion con VRAM limitada mediante offload de expertos a CPU, y la model card lo prueba sobreHumanEval.
- Analisis multimodal de documentos e imagenes: la torre de vision cuantizada (~Q8_0 bpw) permite procesar entradas visuales junto con texto para extraccion y descripcion.
- Despliegue de bajo coste en hardware consumer: con ~7B parametros activos y offload de expertos en CPU, se obtienen tasas de generacion de ~20 tps en una RTX 4070 (12 GB) con 128 GB de RAM en un 9900K, suficiente para asistentes interactivos locales.
- Experimentacion en investigacion de cuantizacion: el perfil Q4_E_H esta documentado capa por capa, lo que permite reproducir y evaluar diferentes esquemas de cuantizacion mixta en modelos MoE.
- Generacion de texto conversacional con RP/chat: la etiqueta conversational y el soporte de instruct indica uso en conversacion, aunque la licencia y los datos no estan verificados.
- Evaluacion de especulacion decrecodificacion especulativa: la capa MTP permite experimentar con draft blocks ND, con tasas de acierto de 0,68 (ND=1), 0,51 (ND=2) y 0,52 en HumanEval (ND=2), segun la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente los siguientes datos:

| Metrica | Valor |
|---|---|
| Perplejidad Q4_E_H | 5,0 |
| Tamano Q4_E_H (con capa MTP) | ~50e9 bytes (~50 GB) |
| Tamano MXFP4 (ggml.org) | 53,4e9 bytes |
| Tasa de exito en prompts de razonamiento (greedy determinista) | ~100% (conjunto curado del autor) |
| Draft accuracy ND=1 | 0,68 |
| Draft accuracy ND=2 | 0,51 |
| Draft accuracy ND=2 (HumanEval) | 0,52 |

Rendimiento medido en un 9900K (128 GB RAM) + RTX 4070 (12 GB), con offload de expertos en CPU:

| Configuracion | Prompt | Gen tps | PP tps |
|---|---|---|---|
| 4070 + 9900K (expertos en CPU) | goldcoin | 20 | 67 |
| 4070 + 9900K (ND=1) | goldcoin | 20 | - |
| 4070 + 9900K (ND=2) | goldcoin | 18 | - |
| 4070 + 9900K (ND=2) | humaneval | 18 | - |

No hay datos de comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada: el fichero Q4_E_H ocupa ~50 GB, de modo que una carga completa en GPU requiere al menos 50-55 GB de VRAM (mas contexto), no disponible en GPUs consumer.
- Tamano en disco: el repositorio ocupa 55,5 GB en total (incluye cuant del modelo y mmproj de vision).
- GPU recomendadas: para carga completa, GPU de 80 GB (A100/H100) o configuraciones multi-GPU; el vision tower anade algunos GB adicionales.
- Cabe en GPU consumer: parcialmente, mediante offload de expertos a CPU. El autor reporta 20 tps con una RTX 4070 de 12 GB mas 128 GB de RAM de sistema; se requiere RAM proporcional al tamano de los expertos descargados.
- Opciones de despliegue: llama.cpp / GGUF (formato nativo), Ollama, LM Studio y otros motores GGUF; el cuant lleva los tags endpoints_compatible y region US.
- Latencia y throughput: 20 tps de generacion y 67 tps de procesamiento de prompt en la configuracion citada; el autor advierte de que ingerir un fichero de codigo de 200k tokens lleva mucho tiempo ("un tiempo considerable") y que la especulacion MTP no aporta beneficio con offload en CPU (debe desactivarse).
- Requisito adicional: para decodificacion especulativa, el contexto debe cargarse con capacidad de rollback, lo que incrementa los requisitos de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-MP-GGUF (este) | 98,5B / ~7B | No disponible (pruebas con 512k) | other | GGUF en HF (0 descargas) | PPL 5,0 en Q4_E_H; ~100% exito en conjunto curado del autor |
| NemoChonk-Nano-95B-A7B-Preview (base) | 98,5B / ~7B | No disponible | No disponible | HF (mistralai) | No disponible |
| Cuant MXFP4 de ggml.org | 98,5B / ~7B | No disponible | No disponible | GGUF | Tamano 53,4e9, PPL no reportada |
| Qwen3.6-35B-A3B (citado por el autor como diseno analogo) | ~35B / ~3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa de rendimiento mas alla de los datos reportados por el autor.

## Limitaciones y advertencias

- Licencia "other": no procede de una licencia abierta estandar; las restricciones de uso comercial dependen del modelo base de Mistral AI y no se detallan en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; la model card no reporta evaluaciones de factibilidad ni seguridad.
- La model card del cuant no incluye datos de idiomas ni evaluaciones multilingues.
- El autor afirma que la cuantizacion se probo "en un conjunto curado de prompts" y "un conjunto muy reducido de prompts" para la torre de vision; no sustituye a una evaluacion exhaustiva.
- La model card advierte de que la ingesta de prompts de ~200k tokens es muy lenta; el contexto configurado no equivale a contexto usable en latencia practica.
- Con offload en CPU, la decodificacion especulativa MTP no aporta rendimiento y consume VRAM adicional; debe desactivarse.
- Con GPU de gran VRAM y especulacion activa, el autor recomienda ND=1 porque la tasa de acierto cae rapidamente con ND mayor.
- El propio nombre del modelo base contiene "Preview", lo que sugiere que el modelo base no es una version final.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta.
- No se documenta soporte de tool calling / function calling ni de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/steampunque/NemoChonk-Nano-95B-A7B-Preview-MP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Prompt de prueba goldcoin: https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de prueba humaneval: https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
