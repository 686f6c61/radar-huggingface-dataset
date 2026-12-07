# tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp

## Resumen

Qwen4-35B-A3B-oQ3.5h-hc8-mtp es una cuantizacion de 3,5 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tc3oliver y orientada especificamente al runtime oMLX sobre Apple Silicon. El objetivo es claro: hacer que un modelo MoE de aproximadamente 28.500 millones de parametros reales (nominalmente 35B con 3B activos) pueda ejecutarse en un Mac de 32 GB de memoria unificada, algo imposible con los pesos en BF16. Para lograrlo combina rotacion de Hadamard, una tabla de embeddings n-gram con offload a SSD y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

La relevancia practica esta en el equilibrio entre fidelidad y huella de memoria. Frente a la variante oQ4e, este checkpoint ocupa 19,0 GB en memoria con el offload activo (3,4 GB menos) a cambio de una deriva mayor respecto a BF16 (KL medio 0,063 frente a 0,031) y una decodificacion entre un 1 % y un 5 % mas lenta. Aun asi, conserva capacidades de vision, tool calling y decodificacion MTP, y mantiene puntuaciones de tarea cercanas a la cuantizacion de 4 bits.

Se distribuye bajo licencia Apache 2.0, en formato safetensors para la libreria MLX, con un repositorio de 31,8 GB. Es, por tanto, una pieza de infraestructura para despliegue local en Mac mas que un modelo de proposito general nuevo: hereda las capacidades del Qwen4 base y las empaqueta para hardware de consumo de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con vision y cabeza MTP; pesos cuantizados con rotacion de Hadamard |
| Parametros totales | 28.484.631.187 (segun safetensors); nominalmente 35B con 3B activos |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (se probaron prompts de hasta 33.460 tokens) |
| Tipos de cuantizacion | 3,5 bits (oQ3.5h-hc8); variantes disponibles en la familia: oQ3.5e, oQ3.5h, oQ3.5e-hc8, oQ4e y oQ4h-hc8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de tipo disperso: unos 28.500 millones de parametros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por paso frente a un denso de tamano equivalente. Incorpora ademas capacidades multimodales (pipeline image-text-to-text) y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa integrada.

Esta version no reentrena el modelo: aplica una cuantizacion de 3,5 bits sobre los pesos originales. La innovacion tecnica esta en el proceso de cuantizacion. Se parte de una matriz de importancia (imatrix) y se generan cuatro brazos (oQ3.5e, oQ3.5h, oQ3.5e-hc8 y oQ3.5h-hc8) evaluados sobre las mismas 32.704 posiciones de KL contra BF16 bajo una regla de decision fijada antes de medir. El brazo elegido, oQ3.5h-hc8, incorpora rotacion de Hadamard y obtuvo el KL medio mas bajo (0,0630) y la mayor concordancia top-1 (0,827), superando al brazo portable oQ3.5e-hc8 en todas las categorias de texto y al menos un 10 % en el agregado. Adicionalmente, el runtime oMLX implementa un offload de la tabla de embeddings n-gram a SSD, que reduce los pesos residentes en memoria de 31,8 GB a 19,0 GB.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (thinking) activado por defecto, desactivable mediante `enable_thinking: false` en la plantilla de chat.
- Generacion de codigo: HumanEval+ de 0,890 en la evaluacion del autor.
- Razonamiento matematico: GSM8K de 0,980.
- Tool calling / function calling: puntuacion de 0,920 en el conjunto de prueba del autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text); 45 de 60 aciertos en un test de vision sintetico.
- Decodificacion especulativa mediante cabeza MTP, con aceleracion de 1,08x a 1,23x frente a MTP desactivado.
- Soporte de prompts largos: se probaron entradas de hasta 33.460 tokens con decodificacion estable.
- API compatible con OpenAI a traves del servidor oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: con HumanEval+ de 0,890 y soporte de tool calling, puede integrarse en un flujo de edicion de codigo asistida sin enviar datos a la nube, aprovechando el contexto largo para incluir varios ficheros en el prompt.
- Automatizacion de agentes con llamadas a herramientas: la puntuacion de 0,920 en tool calling y la API compatible con OpenAI permiten conectarlo a frameworks de agentes existentes sin adaptadores adicionales.
- Procesamiento de documentos extensos: con prompts de 33.000 tokens decodificando a 93-98 tok/s, es viable resumir o extraer informacion de informes y contratos largos en una sola pasada.
- Analisis de imagenes con texto asociado: el pipeline image-text-to-text permite describir capturas, extraer datos de formularios escaneados o responder preguntas sobre diagramas tecnicos.
- Resolucion de problemas matematicos paso a paso: GSM8K de 0,980 lo hace adecuado para tutoria automatizada o verificacion de calculos en pipelines de datos.
- Desarrollo y pruebas sin conexion: al ejecutarse integramente en un Mac de 32 GB, sirve para prototipar aplicaciones de IA en entornos con requisitos de privacidad o sin acceso a red.
- Servicio local multiusuario ligero: el servidor oMLX expone un endpoint compatible con OpenAI, util para equipos pequenos que quieran un LLM interno en hardware Apple.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (subconjuntos muestreados, no ejecuciones de leaderboard; intervalos de confianza al 95 %):

| Metrica | oQ3.5h-hc8-mtp (este) | oQ4e-mtp | BF16 |
|---|---|---|---|
| KL medio vs BF16 | 0,06303 | 0,03075 | referencia |
| KL p99 vs BF16 | 0,7798 | 0,3693 | referencia |
| Concordancia top-1 con BF16 | 0,8268 | 0,8785 | referencia |
| Perplejidad | 6,964 | 6,945 | 6,923 |
| GSM8K | 0,980 [0,950; 0,992] n=200 | 0,970 [0,936; 0,986] n=200 | no ejecutado |
| HumanEval+ | 0,890 [0,833; 0,929] n=164 | 0,921 [0,869; 0,953] n=164 | no ejecutado |
| Tool calling | 0,920 [0,874; 0,950] n=200 | 0,955 [0,917; 0,976] n=200 | no ejecutado |

Comparativa interna de los cuatro brazos oQ3.5 sobre 32.704 posiciones de KL:

| Brazo | KL medio | Concordancia top-1 |
|---|---|---|
| oQ3.5e | 0,0764 | 0,797 |
| oQ3.5h | 0,0660 | 0,819 |
| oQ3.5e-hc8 | 0,0730 | 0,804 |
| oQ3.5h-hc8 (este) | 0,0630 | 0,827 |

Rendimiento medido en Apple M4 Max de 64 GB, una peticion a la vez, 128 tokens de salida:

| Offload | Tokens de prompt | Primer token (s) | Decodificacion (tok/s) |
|---|---|---|---|
| Desactivado | 1.133 | 0,72 | 109,1 |
| Desactivado | 8.475 | 4,98 | 102,1 |
| Desactivado | 33.460 | 20,00 | 98,3 |
| Activado | 1.133 | 0,72 | 104,9 |
| Activado | 8.475 | 5,00 | 97,2 |
| Activado | 33.460 | 20,01 | 93,6 |

Memoria pico del proceso: 29,9 GB con offload desactivado y 20,5 GB con offload activado.

## Requisitos de hardware

- VRAM/memoria unificada: 19,0 GB de pesos en memoria con `qwen4_ple_ssd_offload` activo; 31,8 GB con la tabla n-gram residente. La memoria de contexto se suma aparte.
- Hardware objetivo: Apple Silicon; el autor lo valida en un M4 Max de 64 GB y lo disena para caber en un Mac de 32 GB. La variante oQ4h-hc8 no carga bajo el limite de 32 GB.
- GPU consumer: si, en Macs de 32 GB o mas con Apple Silicon. No esta pensado para GPUs NVIDIA ni CUDA.
- Opciones de despliegue: exclusivamente oMLX (probado en los commits 46a31ded y 020e17c5), con servidor compatible con OpenAI en el puerto 8000. Requiere `trust_remote_code: true` porque el tokenizador y la plantilla de chat son ficheros Python del modelo base.
- Latencia y throughput: primer token de 0,72 s con prompts de 1.133 tokens y de 20 s con 33.460 tokens; decodificacion de 93,6 a 109,1 tok/s segun offload y longitud de prompt. Con MTP activado se obtiene entre 1,08x y 1,23x de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Memoria en carga | KL medio vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp | 28,5B (3B activos) | 3,5 bits | 19,0 GB con offload | 0,0630 | Apache 2.0 | Hugging Face, MLX/oMLX |
| tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp | 28,5B (3B activos) | 4 bits | No disponible | No disponible (el mas bajo de los tres segun el autor) | Apache 2.0 | Hugging Face, MLX/oMLX |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 28,5B (3B activos) | 4 bits | 22,4 GB con offload | 0,03075 | Apache 2.0 | Hugging Face, MLX |

La eleccion entre estas variantes depende del hardware: 32 GB exige este checkpoint; 64 GB con prioridad de fidelidad recomienda oQ4h-hc8; 64 GB con prioridad de velocidad recomienda oQ4e-mtp.

## Limitaciones y advertencias

- Deriva de cuantizacion superior a la de 4 bits: KL medio de 0,063 frente a 0,031 de oQ4e, con mayor impacto en wikitext y prosa y menor en codigo y JSON de tool calls.
- Perdida de rendimiento en tareas de codigo: HumanEval+ de 0,890 frente a 0,921 de oQ4e, aunque los intervalos se solapan.
- Dependencia estricta del runtime oMLX y de Apple Silicon; no es utilizable en vLLM, llama.cpp, TGI ni GPUs NVIDIA.
- Requiere `trust_remote_code: true`, lo que implica ejecutar codigo Python del repositorio (tokenizador y plantilla de chat): conviene auditar esos ficheros antes de desplegar.
- El modo thinking esta activado por defecto; todas las metricas del autor se obtuvieron con thinking desactivado, por lo que el rendimiento en produccion con thinking puede diferir.
- El offload a SSD reduce la memoria pero cuesta entre un 4 % y un 5 % de velocidad de decodificacion, y anade dependencia de la latencia del disco.
- El autor indica que solo 5 de 6 ejecuciones de 32K completaron bajo un limite de 21 GB, lo que sugiere riesgo de fallo en el limite de memoria en Macs de 32 GB.
- Sesgos conocidos y tasas de alucinacion: no disponibles en la informacion proporcionada; al heredarse del modelo base, aplican los del Qwen4 original.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingue especifica.
- Benchmarks con subconjuntos pequenos (n entre 164 y 200) y ejecutados por el autor de la cuantizacion, no verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ3.5h-hc8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ4h-hc8: https://huggingface.co/tc3oliver/Qwen4-35B-A3B-oQ4h-hc8-mtp
- Variante oQ4e-mtp de mlx-community: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Runtime oMLX: https://github.com/jundot/omlx
