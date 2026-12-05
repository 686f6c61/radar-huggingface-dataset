# SargeDev/arete-dflash2-incoai

## Resumen

Arete-Dflash2 es un modelo borrador (draft model) de 1.924.404.480 parámetros diseñado para decodificación especulativa con el método DFlash2. Lo desarrolla SargeDev como un ajuste fino del borrador incoai/Qwen3.8-27B-DFlash2, que a su vez deriva del DFlash2 original de Z-Lab. Su función no es generar respuestas de forma autónoma, sino proponer bloques de tokens que un modelo verificador de mayor tamaño (27B) valida en una sola pasada de forward, aceptando un prefijo. El resultado es una aceleración sin pérdida: la salida es idéntica a la del modelo objetivo sin borrador.

El modelo se distribuye en formato de exportación z-lab (`DFlash2DraftModel` más `dflash_config`) y es compatible de forma directa con la configuración `--speculative-config` de vLLM. Está entrenado específicamente para los modelos objetivo Arete-27B, Arete-27B-Uncensored, Qwen3.8-27B y Qwen3.8-27B-Uncensored. El repositorio ocupa 3,8 GB y los pesos están en safetensors.

Su relevancia práctica está en el coste de inferencia: al aumentar la longitud media de aceptación (accept length) se reduce el número de pasos de decodificación del modelo grande. En la matriz publicada alcanza 3,80 tokens aceptados por bloque con Qwen3.8-27B (40,0 % de tasa de borrador) y hasta 4,71 en ventanas estructuradas de contenido técnico de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 draft model (modelo borrador para decodificación especulativa, export z-lab `DFlash2DraftModel`) |
| Parametros totales | 1.924.404.480 (1,92B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (probado en serving con objetivo de 262k tokens de contexto) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor reporta uso en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (borrador base); el objetivo Arete-27B es cc-by-nc-4.0 |
| Formato de pesos | safetensors (export z-lab con `dflash_config`) |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de decodificación especulativa, no de un modelo generativo generalista. El borrador propone bloques de 7 tokens que el verificador puntúa en un único forward pass y acepta como prefijo; el proceso es sin pérdida, de modo que la salida final coincide con la del objetivo sin borrador (verificado 5/5 en prompts con decodificación greedy). La arquitectura interna concreta del borrador no se detalla en la información disponible más allá de su encuadre como DFlash2 y su integración en vLLM 0.28.

El ajuste fino se realizó durante 7 épocas sobre 6.903 filas generadas on-policy a partir de Arete-27B-Uncensored, con las filas de bucle puestas en cuarentena. Para el entrenamiento se extrajeron hidden states de las capas 6, 20, 34, 48, 62 y 64 del modelo objetivo (tensor BF16 con forma `[seq, 6, 5120]`). El corpus de linaje es `SargeDev/jev-distill-corpus-v3` y el entrenador utilizado fue vllm-project/speculators 0.9.0a0 con el tipo de speculator dflash2. El entrenamiento se ejecutó en un clúster de 2x GB10 con vLLM 0.28.

## Capacidades

- Decodificación especulativa sin pérdida: propone tokens para un verificador de 27B y mantiene la salida idéntica a la del objetivo.
- Compatibilidad directa con vLLM mediante `--speculative-config` con método `dflash` y `num_speculative_tokens: 7`.
- Soporte para cuatro objetivos: Arete-27B, Arete-27B-Uncensored, Qwen3.8-27B y Qwen3.8-27B-Uncensored.
- Mayor tasa de aceptación en contenido técnico estructurado que en prosa libre.
- No es un modelo de chat, razonamiento, código o visión por sí mismo: no genera respuestas finales ni soporta tool calling de forma nativa.
- No se documentan capacidades multilingües propias del borrador.

## Casos de uso

- Aceleración de serving de Qwen3.8-27B: desplegar el objetivo con `--speculative-config` apuntando a este borrador para reducir pasos de decodificación con una tasa de borrador del 40,0 % y accept length de 3,80.
- Serving de Arete-27B-Uncensored en bf16 con TP2 y contexto de 262k: el autor reporta accept length de 2,6 a 3,9 en ventanas generales, adecuado para cargas de trabajo de contexto largo.
- Cargas de pentesting y seguridad ofensiva: en ventanas estructuradas de contenido técnico se alcanza accept length de 4,71 y 53,0 % de tasa de borrador, por lo que el borrador rinde mejor cuanto más se parece el prompt a su estilo de entrenamiento.
- Reducción de coste en inferencia batch de modelos de 27B: al aceptar varios tokens por paso se disminuye el número de forwards del verificador, lo que rebaja el coste por token generado en despliegues de alta concurrencia.
- Evaluación de pipelines de decodificación especulativa: sirve como referencia reproducible para medir accept length y tasas de borrador con vLLM 0.28 sobre hardware GB10.
- Investigación sobre destilación de hidden states: los datasets de trainset y hidden states publicados permiten reproducir el ajuste fino y estudiar cómo la distribución de entrenamiento afecta a la tasa de aceptación.
- Integración en despliegues existentes de Arete-27B: al ser drop-in, se puede añadir a un serving ya montado sin cambiar el modelo objetivo ni el contrato de salida.

## Benchmarks y rendimiento

Matriz de benchmarks publicada por el autor (vLLM 0.28, GB10, serving de un único objetivo, bloques de 7 tokens, greedy):

| Objetivo | Accept length | Tasa de borrador |
|---|---|---|
| Arete-27B-Uncensored | 3,00 | 28,6 % |
| Arete-27B (censored) | 2,97 | 28,2 % |
| Qwen3.8-27B | 3,80 | 40,0 % |

Pruebas en vivo con Arete-27B-Uncensored bf16 TP2 y contexto de 262k sobre carga de pentesting:

| Tipo de ventana | Accept length | Tasa de borrador |
|---|---|---|
| Ventanas estructuradas | hasta 4,71 | 53,0 % |
| Ventanas generales | 2,6 a 3,9 | 23 % a 41 % |

La pérdida de fidelidad (losslessness) con decodificación greedy se verificó en 5 de 5 prompts idénticos a la salida del objetivo sin borrador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, algo esperable al no ser un modelo generativo autónomo.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 3,8 GB en bf16 para los 1,92B parámetros; el repositorio completo ocupa 3,8 GB.
- El borrador se suma a la VRAM del modelo objetivo de 27B, que domina los requisitos de memoria del despliegue.
- GPU recomendadas: GB10 (hardware usado por el autor en clúster de 2x GB10); el objetivo de 27B en bf16 con TP2 requiere agregar memoria de las dos GPU.
- GPU de consumo: el borrador por sí solo cabe en cualquier GPU consumer con más de 4 GB libres, pero el objetivo de 27B en bf16 no cabe en una sola GPU de consumo.
- Opciones de despliegue: vLLM 0.28 con `--speculative-config` y método `dflash`. No se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; el beneficio se expresa como accept length y tasa de borrador.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SargeDev/arete-dflash2-incoai | 1,92B | Borrador DFlash2 para objetivos de 27B | no disponible | Apache-2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | 1,92B | Borrador DFlash2 base del ajuste | no disponible | no disponible | Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2 | 1,92B | Borrador DFlash2 original | no disponible | no disponible | Hugging Face |

La comparativa se limita a la línea de procedencia del propio borrador, ya que no se dispone de datos de otros borradores alternativos en la información proporcionada. El diferenciador de este ajuste es su entrenamiento específico sobre datos de Arete-27B-Uncensored, que eleva la tasa de aceptación en ese objetivo frente a la variante base.

## Limitaciones y advertencias

- No es un modelo autónomo: no responde prompts ni genera contenido final; requiere siempre un verificador compatible.
- La tasa de aceptación depende del estilo del prompt: el propio autor indica que el rendimiento baja en prosa libre frente a contenido técnico estructurado.
- El ajuste está orientado a objetivos concretos (Arete-27B y Qwen3.8-27B y sus variantes); el comportamiento con otros verificadores no está documentado.
- El objetivo Arete-27B es cc-by-nc-4.0, lo que restringe el uso comercial del sistema completo aunque el borrador sea Apache-2.0.
- La variante Arete-27B-Uncensored carece de filtros de seguridad, con los riesgos asociados en producción.
- No se documentan sesgos, idiomas soportados ni evaluación de alucinación del sistema completo; al ser sin pérdida, hereda las limitaciones del objetivo.
- El soporte está verificado en vLLM 0.28; otras versiones o backends no están validados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SargeDev/arete-dflash2-incoai
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Borrador original de Z-Lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Objetivo no censurado: https://huggingface.co/SargeDev/Arete-27B-Uncensored-V2
- Objetivo original: https://huggingface.co/NousResearch/Arete-27B
- Objetivo Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/arete-dflash2-trainset
- Hidden states del profesor: https://huggingface.co/datasets/SargeDev/arete-dflash2-hidden-states
- Entrenador speculators: https://github.com/vllm-project/speculators
