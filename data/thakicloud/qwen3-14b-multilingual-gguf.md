# ThakiCloud/Qwen3-14B-Multilingual-GGUF

## Resumen

ThakiCloud/Qwen3-14B-Multilingual-GGUF es un paquete de cuantizacion en formato GGUF generado por ThakiCloud a partir de Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`). El repositorio contiene un unico archivo de pesos de 3,00 bits por peso (BPW) y 5,54 GB, pensado para ejecucion local con llama.cpp y despliegues compatibles con endpoints. El objetivo no es definir un metodo de cuantizacion nuevo, sino entregar un archivo equilibrado en tamano y calidad para uso multilingue en ingles, coreano, japones y chino.

La propuesta resulta relevante porque el autor publica un proceso de evaluacion reproducible con intervalos de confianza bootstrap del 90%, matrices de importancia (imatrix) calculadas sobre texto multilingue y comparaciones contra cuantizaciones publicas de otros autores. El archivo reporta 84,7% de acierto medio, 93,3% en GSM8K y una tasa de bucle del 0,9%, frente a 85,9% y 94,7% del modelo en BF16, lo que supone una perdida de 1,2 y 1,4 puntos porcentuales respectivamente a cambio de una reduccion del 81,3% en el peso.

El modelo base tiene 14.768.307.200 parametros, licencia Apache 2.0 y se distribuye como un unico GGUF de 5.538.102.208 bytes. No hay informacion publicada sobre ventana de contexto, datos de entrenamiento del modelo base ni benchmarks estandar fuera de los incluidos en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-14B; cuantizacion GGUF para llama.cpp, con asignacion automatica orientada a tamano `--target-scoring measured` e imatrix multilingue) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a 3,00 BPW (un unico archivo `Qwen3-14B-Multilingual-3.00bpw.gguf`; en evaluacion se comparo con IQ2_M, IQ3_XXS, Q2_K, Q2_K_L, IQ2_S, IQ2_XS y BF16) |
| Idiomas soportados | en, ko, ja, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5.538.102.208 bytes; 5,6 GB de repositorio) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base Qwen3-14B; solo se indica que los pesos provienen de la revision `40c069824f4251a91eefaf281ebe4c544efd3e18` y que se han cuantizado como GGUF para llama.cpp. La cuantizacion usa la asignacion automatica existente de llama.cpp con el modo `--target-scoring measured`, que busca un tamano objetivo y reparte bits por capa segun su importancia medida; a ello se suma una importance matrix generada sobre texto de calibracion multilingue (ingles, coreano, japones y chino).

No hay informacion sobre el numero de tokens, la composicion del dataset ni si el modelo base recibio RLHF, DPO u otro tipo de ajuste por preferencias. Tampoco se documenta la elevacion del contexto ni tecnicas de decodificacion especulativa o atencion lineal. Lo unico verificable es que las mediciones presentadas se hicieron en modo no-thinking y que la divergencia KL se calcula como media de ingles, codigo y matematicas, coreano, japones y chino (16 x 512 tokens por cada bloque).

## Capacidades

- Generacion de texto en conversacion (el tag `conversational` aparece en los metadatos), en ingles, coreano, japones y chino.
- Razonamiento aritmetico evaluado con GSM8K: 93,3% en este archivo, frente a 94,7% en BF16, medido en modo no-thinking.
- Resolucion de preguntas de opcion multiple: 84,7% de acierto medio, frente a 85,9% en BF16.
- Respuestas largas en coreano con baja tasa de repeticion: repeticion en coreano del 100,0% segun la metrica "Korean resp." (respuestas que pasan la prueba de no repetir) y tasa de bucle del 0,9%.
- Compatibilidad con el ecosistema llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidad de tool calling, function calling, agentes o modo thinking: no disponible en la informacion publicada para esta cuantizacion (el autor senala que la evaluacion se realizo en modo no-thinking).

## Casos de uso

- Atencion al cliente en coreano: el archivo reduce la tasa de bucle al 0,9% frente al 5,7% de su propia linea base uniforme, algo critico en respuestas repetitivas de cara al usuario. Se puede servir con llama.cpp o un servidor compatible de endpoints en una unica GPU de 24 GB.
- Motor de preguntas y respuestas en japones y chino en entornos sin acceso a la nube: al reduccion del 81,3% respecto a BF16 permite ejecutar un modelo de 14B en hardware de consumo con una perdida de 1,2 puntos porcentuales en opcion multiple.
- Procesamiento de problemas de matematica de primaria/secundaria: 93,3% en GSM8K, frente a 94,7% del BF16, con un error de 0,8 puntos frente a IQ3_XXS de unsloth que ocupa 6,01 GB, por lo que este archivo ahorra un 7,9% de disco sin perder precision estadisticamente significativa.
- Despliegue multilingue en una sola maquina: con 32 requests simultaneas de 4.096 tokens el servidor de evaluacion ocupo 26.652 MiB de VRAM, lo que encaja en una GPU de 32 GB (por ejemplo A6000 o L40S) para cuadruple idioma.
- Prototipos de asistentes en ingles y coreano sobre Apple Silicon o GPUs de 16-24 GB: un GGUF de 5,54 GB permite cuantizaciones mixtas con pesos en RAM y offload parcial.
- Evaluacion reproducible de cuantizaciones: el repositorio incluye las recetas y comparativas, por lo que se puede validar el archivo contra IQ2_M (5,43 GB) o IQ3_XXS (6,01 GB) de unsloth con la misma semilla y ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible diferentes de las mediciones propias del autor sobre los GGUF comparados. Las siguientes cifras proceden de la model card y corresponden a evaluacion en modo no-thinking con el mismo codigo y version de llama.cpp:

| Metrica | 3.00bpw (este) | BF16 | UD-IQ2_M (unsloth) | UD-IQ3_XXS (unsloth) | Base uniforme (no publica) |
|---|---:|---:|---:|---:|---:|
| Opcion multiple (H mean) | 84,7% | 85,9% | 82,8% | 84,6% | 81,9% |
| Generacion media | 84,7% | 85,7% | 81,9% | 84,4% | 82,2% |
| GSM8K | 93,3% | 94,7% | 92,4% | 93,5% | 91,1% |
| Repeticion en coreano | 100,0% | 100,0% | 100,0% | 100,0% | 99,8% |
| Bucle | 0,9% | 0,3% | 2,3% | 1,6% | 5,7% |
| Divergencia KL | 0,1285 | 0,0000 | 0,1965 | 0,1185 | no disponible |
| Tamano en bytes | 5.538.102.208 | 29.543.385.520 | 5.425.956.224 | 6.013.732.224 | 4.853.378.976 |
| Prompt t/s (pp512) | 6.578 | 24.324 | 6.487 | 6.519 | 7.013 |
| Generacion t/s (tg128) | 159,4 | 133,3 | 154,4 | 155,7 | 241,7 |
| VRAM server con 32x4096 (MiB) | 26.652 | 48.114 | 26.190 | 26.750 | 25.714 |

Diferencias frente a otros archivos, con intervalos bootstrap del 90%: opcion multiple +2,7 pp [+1,4; +4,1] frente a la linea base uniforme; +1,8 pp [+0,9; +2,8] frente a UD-IQ2_M; +0,1 pp [-0,7; +0,8] frente a UD-IQ3_XXS; -1,2 pp [-2,1; -0,4] frente a BF16. En GSM8K: +2,2 pp [+1,0; +3,4] frente a la uniforme, +0,8 pp [-0,3; +2,0] frente a UD-IQ2_M, -0,2 pp [-1,2; +0,8] frente a UD-IQ3_XXS y -1,4 pp [-2,4; -0,5] frente a BF16. En repeticion en coreano, -4,9 pp [-6,6; -3,1] frente a la linea base uniforme (menor es mejor).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 5,54 GB; con 32 slots de 4.096 tokens el servidor de evaluacion registro un pico de 26.652 MiB sobre su linea base, por lo que en produccion conviene presupuestar 26-27 GB de VRAM con cuantizaciones multiples si se sirven contextos largos por lotes.
- GPU recomendadas: tarjetas de 24-32 GB para concursos moderados (RTX 3090, RTX 4090 o L40S/A6000); para servidores muy cargados, A100 o H100, aunque la ficha no incluye mediciones concretas con esas tarjetas.
- Cabe en GPU de consumo: si, en RTX 4090/3090 de 24 GB con contextos reducidos y baja concurrencia; con contextos largos y slots multiples sera necesaria una capacidad de 32 GB. Los datos presentados sobre tarjetas Apple no estan disponibles.
- Opciones de despliegue: llama.cpp (requiere build 13660 o superior segun las notas, ya que archivos con un formato distinto no se pudieron cargar); el tag `endpoints_compatible` indica compatibilidad con servicios de endpoints espejo de llama.cpp; vLLM, TGI u Ollama no se han probado en la informacion publicada.
- Latencia y throughput: 6.578 tokens/s de prompt en pp512 y 159,4 tokens/s de generacion en tg128, frente a 24.324 y 133,3 del BF16 con la misma GPU. En comparacion, unsloth UD-IQ2_M rinde 6.487/154,4 y UD-IQ3_XXS 6.519/155,7. El probador con 32x4.096 ocupa 26,6 GB de VRAM.

## Comparativa con modelos similares

Todos los modelos comparados son cuantizaciones GGUF de Qwen/Qwen3-14B con 14.768.307.200 parametros y licencia Apache 2.0; lo que cambia es el reparto de bits y el tamano.

| Alternativa | Tamano | Divergencia KL | Opcion multiple | GSM8K | Bucle | Licencia |
|---|---:|---:|---:|---:|---:|---|
| ThakiCloud 3.00bpw (este) | 5,54 GB | 0,1285 | 84,7% | 93,3% | 0,9% | Apache 2.0 |
| unsloth Qwen3-14B-UD-IQ2_M | 5,43 GB | 0,1965 | 82,8% | 92,4% | 2,3% | Apache 2.0 |
| unsloth Qwen3-14B-UD-IQ3_XXS | 6,01 GB | 0,1185 | 84,6% | 93,5% | 1,6% | Apache 2.0 |
| bartowski IQ3_XXS | no disponible en bytes, indice 1,073 | 0,1265 | no medido | no medido | no medido | Apache 2.0 |
| mradermacher i1-IQ3_XXS | no disponible en bytes, indice 1,073 | 0,1285 | no medido | no medido | no medido | Apache 2.0 |
| Qwen/Qwen3-14B BF16 | 29,54 GB | 0 | 85,9% | 94,7% | 0,3% | Apache 2.0 |

Frente autorizaciones publicas de 0,90-1,10x este tamano, el archivo de ThakiCloud queda en una zona intermedia: iguala la divergencia KL de mradermacher i1-IQ3_XXS con 7,3% menos de bytes, y queda ligeramente por debajo de unsloth UD-IQ3_XXS (0,1185) aunque es 7,9% mas pequeno que este y obtiene 0,1 pp mas en opcion multiple. El repositorio excluye geoffmunn/Qwen3-14B-f16 con Q2_K_HIFI por incompatibilidad con llama.cpp b13660, lo que impide compararlas.

## Limitaciones y advertencias

- La evaluacion se hizo en modo no-thinking y con vocabulario de 16 archivos publicos; los resultados pueden no trasladarse a agentes con llamada a herramientas o a razonamiento extenso.
- La ventana de contexto no se documenta en el repositorio; a pesar de que el servidor se midio con 4.096 tokens por slot, no se puede confirmar el limite nativo.
- Sesgos del modelo base Qwen3-14B no heredados: al ser una cuantizacion, arrastra los sesgos y las alucinaciones del modelo original y anade errores de cuantizacion, con una perdida de 1,2 pp en opcion multiple y 1,4 pp en GSM8K respecto a BF16.
- La divergencia KL de 0,1285 y las tasas de bucle del 0,9% muestran que no es una copia exacta: en generaciones largas es esperable deriva sobre todo en matematicas compuestas y codigo.
- Si se requiere la maxima fidelidad numerica en produccion, conviene usar IQ3_XXS (6,01 GB) o BF16 (29,54 GB), aunque este ultimo exige 48 GB de VRAM en el servidor de evaluacion.
- Restricciones de licencia: Apache 2.0 en el archivo GGUF y en el modelo base, por lo que no hay restricciones de uso comercial, pero conviene revisar el aviso legal del modelo base y los terminos de Qwen.
- El archivo no se puede cargar en versiones de llama.cpp anteriores a los cambios que soportan este formato de KV/opcodes; el autor reporta problemas con Q2_K_HIFI de otros autores en b13660.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantizacion reciente sin validacion externa amplia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3-14B-Multilingual-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Revision base: `40c069824f4251a91eefaf281ebe4c544efd3e18`
- Comparativa externa: https://huggingface.co/unsloth/Qwen3-14B-GGUF
- Cuantizaciones relacionadas mencionadas: https://huggingface.co/bartowski/Qwen_Qwen3-14B-GGUF, https://huggingface.co/mradermacher/Qwen3-14B-i1-GGUF, https://huggingface.co/Mungert/Qwen3-14B-GGUF
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
