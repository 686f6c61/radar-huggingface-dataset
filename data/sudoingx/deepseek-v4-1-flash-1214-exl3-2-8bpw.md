# sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw es una cuantizacion EXL3 de 2,80 bits por peso (bpw) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario sudoingx. El checkpoint esta disenado para servirse con tensor parallel 2 sobre dos NVIDIA DGX Spark (GB10) mediante vLLM upstream parcheado y el plugin `vllm_exl3_moe`, con un contexto maximo por peticion de 262.144 tokens. El objetivo es ejecutar un modelo de razonamiento y codigo de gran tamano en hardware de escritorio con memoria unificada, manteniendo una fidelidad cercana al modelo nativo.

La cuantizacion emplea tensores trellis EXL3 con anchos de 2, 3, 4 o 5 bits por peso elegidos por experto segun estadisticas y sensibilidad medidas sobre el modelo 1214. El resultado ocupa 2,80 bpw en memoria y 3,10 bpw por token decodificado. Segun la model card, el pack iguala al nativo en codigo, seguimiento de instrucciones e imagenes medicas (p de McNemar emparejada entre 0,45 y 1,0 en cada puntuacion) y queda segundo de los tres packs de 1214 medidos por KLD.

Es relevante ahora porque demuestra que un modelo MoE de gran escala puede servirse en dos GB10 con alrededor de 6-7 GiB de memoria disponible tras la carga, a velocidades de decodificacion de 100,5 tok/s en codigo y 142,9 tok/s en salida estructurada, lo que abre la puerta a inferencia local de modelos de frontera en entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con drafter DSpark y tablas Engram (familia `deepseek_v41`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (15.360 expertos enrutados en el backbone) |
| Longitud de contexto | 262.144 tokens por peticion (1M no soportado en este build) |
| Tipos de cuantizacion | EXL3 trellis, 2/3/4/5 bits por peso; 2,80 bpw en memoria, 3,10 bpw por token decodificado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts de la familia DeepSeek V4.1. En esta cuantizacion, los 15.360 expertos enrutados del backbone se almacenan como tensores trellis EXL3 con anchos de 2, 3, 4 o 5 bits por peso, asignados por experto a partir de estadisticas y sensibilidad medidas sobre el checkpoint 1214. La distribucion resultante es K2 con 5.703 expertos, K3 con 7.068, K4 con 2.547 y K5 con 42; 693 de los 15.360 expertos tienen un ancho distinto al del build 1017. Las lineales densas de las 40 capas tambien son EXL3: `wq_a`, `wo_a`, `wo_b` y el experto compartido a K5, `wq_b` a K4, y la LM head a K5.

El drafter DSpark se cuantiza de forma independiente: sus lineales densas a EXL3 K5 (con `main_proj` y `attn.wo_a` en FP8), sus expertos enrutados a K3 y su propia copia K4 de la LM head. El archivo `dspark_conf_feat_head.npz` contiene el modelo de profundidad de borrador por ronda ajustado a la aceptacion de este pack (un registro de ronda sobre 30 prompts de panel en cada uno de los 8 dominios), que el lanzador lee desde la carpeta del modelo. Las tablas Engram son las oficiales y se leen de disco en el momento de la consulta; el resto de componentes (normas de atencion, compresores, routers, embeddings y la torre de vision) provienen del checkpoint original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable de este pack es la asignacion heterogenea de bits por experto y el ajuste del modelo de profundidad del drafter a la aceptacion real del pack cuantizado, lo que permite decodificacion especulativa adaptada.

## Capacidades

- Generacion de texto y razonamiento en dominios generales, con buen rendimiento medido en matematicas y conocimiento.
- Generacion de codigo: HumanEval+ base 97,0 / plus 91,5 y MBPP+ base 92,1 / plus 77,0, practicamente identicos al modelo nativo.
- Seguimiento de instrucciones: IFEval con 87,6 en prompt strict y 91,6 en instruction strict.
- Vision: soporte de imagenes, con evaluacion en VQA-RAD (64,5%) y SLAKE English (66,3%), y needles 3/3 con vision activada hasta 256K tokens.
- Contexto largo: 262.144 tokens por peticion, con needles 3/3 a 8K, 32K, 128K y 256K (255.709 tokens de prompt) con vision activada.
- Decodificacion especulativa mediante el drafter DSpark, con modelo de profundidad por ronda ajustado a este pack.
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de codigo en local para desarrolladores: el modelo mantiene HumanEval+ en 97,0 base y 91,5 plus, y decodifica codigo a 100,5 tok/s en dos DGX Spark, por lo que puede integrarse en un IDE o CLI de programacion con latencia interactiva.
- Generacion de salida estructurada (JSON, esquemas) en pipelines de datos: alcanza 142,9 tok/s en decodificacion estructurada, el modo mas rapido medido, adecuado para extraccion y transformacion de datos en lote.
- Analisis de imagenes medicas asistido: con VQA-RAD en 64,5% y SLAKE English en 66,3%, puede usarse como apoyo en revision de radiografias y preguntas clinicas, siempre con supervision humana.
- Procesamiento de documentos largos con vision: soporta prompts de hasta 256K tokens con imagenes activadas y needles 3/3, util para analisis de informes, historiales o contratos extensos.
- Servicio de chat multi-turno con contexto largo: 262.144 tokens por peticion permiten mantener conversaciones extensas o cargar bases de conocimiento en el prompt sin recuperacion externa.
- Evaluacion y comparacion de cuantizaciones: el pack incluye paneles de KLD y top-1 agreement frente al nativo, lo que lo convierte en referencia para medir el impacto de EXL3 en modelos MoE de gran escala.
- Despliegue en hardware de escritorio con memoria unificada: tras la carga quedan 6-7 GiB de MemAvailable por nodo en modo texto y 5-6 GiB con vision, lo que permite ejecutar el modelo junto a otras cargas en dos GB10.

## Benchmarks y rendimiento

Resultados medidos en dos DGX Spark frente al modelo nativo 1214:

| Metrica | Este build | Nativo 1214 |
|---|---|---|
| KLD vs nativo, panel propio (media, nats) | 0,0158 (0,0259) | referencia |
| Top-1 agreement, panel propio | 96,25% | referencia |
| KLD vs nativo, panel nativo-1214 | 0,0168 (0,0323) | referencia |
| Top-1 agreement, panel nativo-1214 | 96,46% | referencia |
| KLD en panel IFEval-reply | 0,0726 | referencia |
| Perplejidad, panel propio / nativo-1214 | 1,6974 / 1,5317 | 1,6891 / 1,5188 |
| HumanEval+ (164), base / plus | 97,0 / 91,5 | 97,6 / 92,1 |
| MBPP+ (378), base / plus | 92,1 / 77,0 | 92,1 / 77,5 |
| IFEval (541), prompt strict / instruction strict | 87,6 / 91,6 | 87,3 / 91,4 |
| VQA-RAD (451) / SLAKE English (1.061) | 64,5% / 66,3% | 64,5% / 66,1% |
| Decode, set b, code / prose / structured (DSpark on) | 100,5 / 54,3 / 142,9 tok/s | no disponible |
| Prefill a 2K / 8K / 32K | 1.771 / 1.878 / 1.865 tok/s | no disponible |

Comparativa de packs de cuantizacion 1214 sobre los mismos paneles:

| Pack | Panel propio KLD / top-1 | Panel nativo-1214 KLD / top-1 | IFEval-reply KLD |
|---|---|---|---|
| Este build (2,80 bpw) | 0,0158 / 96,25% | 0,0168 / 96,46% | 0,0726 |
| Avifenesh 2.8 bpw | 0,0146 / 96,43% | 0,0158 / 96,61% | 0,0711 |
| Mia-AiLab v3 2.9 bpw | 0,0216 / 95,52% | 0,0225 / 95,83% | 0,0829 |

El pack de Avifenesh es el mas cercano al nativo en los tres paneles (KLD 7,7% menor en el panel propio, 5,7% en el nativo-1214 y 2,1% en IFEval-reply). Este build es mas cercano en matematicas en ambos paneles (0,0123 frente a 0,0139 en el propio) y en conocimiento en el panel nativo-1214. Frente a Mia-AiLab, este build es un 26,8%, 25,3% y 12,3% mas cercano al nativo en los tres paneles respectivamente.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 203,9 GB; las dos shards oficiales de Engram (203 GB) se descargan aparte desde el repo de DeepSeek. Tras la carga quedan 6/7 GiB de MemAvailable (texto) y 5/6-7 GiB (con vision) en los dos nodos; tras un prompt de 256K con vision, 4.310/5.618 MiB.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) en tensor parallel 2, configuracion validada por el autor. Otras GPU no han sido probadas.
- Cabe en consumer GPU: si, en dos GB10 con memoria unificada; no se documenta soporte en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: vLLM main `6e517b15` con los parches 0001-0039 del repositorio `sudoingX/dgx-spark-deepseek-v41` v2.1 y el plugin `vllm_exl3_moe` (imagen `dsv41-serve:v6`, construida por `install.sh`). vLLM stock no reconoce el metodo de cuantizacion `deepseek_v41_exl3`. Otros motores no han sido probados.
- Latencia y throughput: decodificacion de 100,5 tok/s en codigo, 54,3 en prosa y 142,9 en salida estructurada con DSpark activado y ambas GPU a 2.000 MHz; prefill de 1.771, 1.878 y 1.865 tok/s a 2K, 8K y 32K. Entre 8K y 256K de profundidad con vision, la decodificacion se mantiene en 71,6-77,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (EXL3 2,80 bpw) | no disponible (15.360 expertos) | 262.144 | KLD 0,0158; HumanEval+ 97,0/91,5; IFEval 87,6/91,6 | MIT | Hugging Face |
| Avifenesh 2.8 bpw | no disponible | no disponible | KLD 0,0146 (mejor de los tres); HumanEval+ no disponible | no disponible | Hugging Face |
| Mia-AiLab v3 2.9 bpw | no disponible | 1M segun la card del autor | KLD 0,0216; prefill 25-39% mas rapido | no disponible | Hugging Face |
| Nativo DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | referencia | MIT segun este repo | Hugging Face |

## Limitaciones y advertencias

- El contexto maximo por peticion es 262.144 tokens; el soporte de 1M tokens de otros packs no esta disponible en este build.
- Requiere vLLM parcheado con los parches 0001-0039 y el plugin `vllm_exl3_moe`; vLLM stock falla al no reconocer el metodo de cuantizacion. Otros motores no han sido probados.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera de los dominios evaluados.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo es de tipo instructivo general y debe tratarse con las precauciones habituales en produccion.
- La licencia MIT del repo de cuantizacion no necesariamente cubre el modelo base; conviene verificar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.
- El repo no incluye las dos shards oficiales de Engram (203 GB); es necesario descargarlas desde el repositorio de DeepSeek para el despliegue.
- La cuantizacion introduce una degradacion medible frente al nativo: KLD de 0,0158-0,0168 y perplejidad de 1,6974 frente a 1,6891 en el panel propio.
- En IFEval-reply el KLD asciende a 0,0726, notablemente superior al de los otros paneles, lo que sugiere mayor desviacion en respuestas de tipo instructivo.
- El rendimiento en prosa (54,3 tok/s) es aproximadamente la mitad que en codigo y salida estructurada; cargas orientadas a texto libre pueden ser mas lentas.
- El pack de Avifenesh 2.8 bpw es mas fiel al nativo en los tres paneles medidos, por lo que este build no es la opcion de mayor fidelidad de la familia.

## Enlaces

- Hugging Face: https://huggingface.co/sudoingx/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de despliegue: https://github.com/sudoingX/dgx-spark-deepseek-v41
- Pack Avifenesh 2.8 bpw: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Pack Mia-AiLab v3 2.9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
