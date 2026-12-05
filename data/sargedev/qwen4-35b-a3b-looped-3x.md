# SargeDev/Qwen4-35B-A3B-Looped-3X

## Resumen

Qwen4-35B-A3B-Looped-3X es una variante experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario SargeDev. Se trata de un modelo MoE (mixture of experts) de aproximadamente 56.800 millones de parametros totales y 3.000 millones activos por token, sobre el que se ha aplicado una modificacion arquitectonica de "looping": las capas centrales 20 a 29 se ejecutan tres veces por token en lugar de una, lo que eleva el computo efectivo de 40 evaluaciones de capa (modelo base) a 60 (variante 3X).

El modelo resuelve un problema de investigacion: explorar si la recurrencia de capas (reutilizar bloques del transformer varias veces) mejora la capacidad de razonamiento sin aumentar el numero de parametros. Para ello se entrena un adaptador de recurrencia (compuerta de entrada al workspace y mezcladores entre pasadas) mediante destilacion KL sobre el modelo 2X previo, y los deltas resultantes se fusionan en los pesos FP8 del modelo base.

Es relevante ahora porque demuestra una via poco explorada para escalar capacidad computacional en inferencia sin reentrenar desde cero, y porque su despliegue requiere un plugin especifico de vLLM (`looped_qwen4_moe`), lo que lo convierte en un caso practico de arquitecturas no estandar en produccion. Su naturaleza experimental y el escaso soporte de herramientas lo sitúan en el terreno de la investigacion mas que del uso comercial directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de capas (looping T=3 sobre capas 20-29) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | ~3 mil millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (segun `--max-model-len` del ejemplo de despliegue) |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards) + `looped_adapter.pt` (sidecar de recurrencia) |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B, un transformer con mezcla de expertos. La modificacion consiste en ejecutar las capas 20 a 29 tres veces por token (T=3), con una compuerta de entrada al workspace y mezcladores entre pasadas por capa que controlan como fluye la informacion entre repeticiones. Esto da 60 evaluaciones efectivas de capa frente a las 40 del modelo base y las 50 de la variante 2X. El adaptador de recurrencia se distribuye por separado como `looped_adapter.pt` y se carga mediante el plugin `vllm_looped_qwen4_moe`.

El entrenamiento del adaptador se realizo por destilacion KL (etapa 1, lr 1e-5) durante 1200 pasos sobre el corpus `SargeDev/jev-distill-corpus-v3` combinado con FineWeb-Edu. El adaptador 3X se inicializo en caliente desde el adaptador 2X ya entrenado (reutilizando el slot de la pasada 0) y los slots de las pasadas 1 y 2 se inicializaron desde cero. Los deltas resultantes se fusionaron en los pesos FP8 del modelo base; el autor verifica la fusion mediante aritmetica de fold muestreada, con un error maximo de ~5e-4 en bf16 y pesos no objetivo (capa 0) identicos bit a bit al base 2X. La innovacion principal es la reutilizacion de pesos entrenados entre pasadas: la pasada 2 reutiliza los pesos de la pasada 1, lo que el propio autor senala como la parte experimental.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen4-35B-A3B, con el computo adicional de las pasadas extra sobre las capas centrales.
- Codigo y matematicas: presumiblemente equivalente al modelo base, aunque no se han publicado evaluaciones especificas para esta variante.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible; depende de las capacidades del modelo base Qwen4.
- Razonamiento multi-paso y agentes: la recurrencia de capas esta disenada para favorecer el razonamiento iterativo, pero no hay datos publicados que lo cuantifiquen.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa: compatible con el drafter DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`), aunque el autor advierte que la aceptacion en T=3 puede ser inferior a los 3,45 tokens por paso del 2X.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre recurrencia de capas: el modelo sirve como banco de pruebas para medir si la reutilizacion de capas mejora el razonamiento frente al modelo base y al 2X, con una diferencia controlada de computo (60 frente a 40 evaluaciones de capa).
- Despliegue de referencia con vLLM: valido para equipos que quieran evaluar el plugin `looped_qwen4_moe` y la integracion de adaptadores de recurrencia en pipelines de inferencia existentes.
- Generacion de texto de contexto largo: con ventana de 262.144 tokens, adecuado para resumir o analizar documentos extensos, siempre que se valide la calidad frente al base.
- Experimentos de destilacion y fusion de adaptadores: el repositorio documenta el proceso de fold aritmetico, util como caso de estudio para tecnicas de merge de LoRAs.
- Benchmarking de decodificacion especulativa: permite comparar la tasa de aceptacion del drafter DFlash2 en regimenes T=2 y T=3.
- Prototipado de asistentes conversacionales de codigo: el tamano activo de 3B y la cuantizacion FP8 facilitan iteraciones rapidas en entornos con GPU de gama alta, aunque la calidad debe validarse contra el base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 suman aproximadamente 61,1 GB en el repositorio; con overhead de KV cache para contexto largo (262.144 tokens) se recomienda al menos 80 GB de VRAM.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para contexto completo; multiples GPUs para ventanas maximas.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8 sin cuantizacion adicional ni offloading; no se dispone de versiones GGUF publicadas.
- Opciones de despliegue: vLLM con el plugin `looped_qwen4_moe` y las variables `VLLM_LOOPED_NUM_PASSES=3`, `VLLM_LOOPED_CKPT` y `VLLM_LOOPED_CD_OMEGA=0.0`; requiere el parche de taps de DFlash2 de tonyd2wild montado en el contenedor. No se debe usar el metodo `"mtp"` estandar de vLLM.
- Latencia y throughput: no disponibles; el autor advierte que la aceptacion especulativa en T=3 puede ser inferior a los 3,45 tokens por paso del 2X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recurrencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Looped-3X | ~56,8B totales, ~3B activos | 262.144 | T=3 (capas 20-29) | Apache-2.0 | Hugging Face, requiere plugin vLLM |
| Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | No | Apache-2.0 | Hugging Face, soporte estandar |
| Qwen4-35B-A3B-Looped-2X | ~56,8B totales, ~3B activos | no disponible | T=2 | Apache-2.0 | Hugging Face, plugin vLLM |

## Limitaciones y advertencias

- Modelo experimental: la pasada 2 reutiliza los pesos entrenados de la pasada 1, lo que el autor califica como la parte experimental; se recomienda revisar generaciones largas en busca de repeticiones.
- Aceptacion especulativa degradada: el drafter DFlash2 se destilo contra los taps del modelo base y del 2X, por lo que su tasa de aceptacion en T=3 puede ser inferior a 3,45 tokens por paso.
- Dependencia de herramientas no estandar: requiere el plugin `looped_qwen4_moe`, el adaptador `looped_adapter.pt` y un parche de vLLM para DFlash2; no funciona con el metodo MTP estandar.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una variante destilada, la fidelidad respecto al base no esta cuantificada.
- Idiomas y sesgos: no hay informacion publicada sobre cobertura linguistica ni evaluaciones de sesgo.
- Licencia: Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero la ausencia de benchmarks y el caracter experimental desaconsejan su uso en produccion sin validacion previa.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador 3X: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Modelo 2X: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-2X
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Metodo de looping de referencia: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Corpus de destilacion: https://huggingface.co/SargeDev/jev-distill-corpus-v3
