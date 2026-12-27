# Xylolabs/granite-3.0-8b-base-MLX-8bit

## Resumen

`Xylolabs/granite-3.0-8b-base-MLX-8bit` es una cuantizacion en 8 bits, en formato MLX, del modelo base `ibm-granite/granite-3.0-8b-base` de IBM. La publica Xylolabs, un tercero que distribuye una coleccion de pesos cuantizados para Apple Silicon, y esta pensada para ejecutarse con `ml-explore/mlx-lm` en equipos con chips de Apple (M1 en adelante), aprovechando la memoria unificada y el backend Metal de MLX.

El modelo original es un transformer denso de aproximadamente 8.000 millones de parametros, orientado a generacion de texto en formato base (sin ajuste de instrucciones). La cuantizacion usa aritmetica de 8 bits con cuantizacion afin de grupo (`g=64`, con normas, escalas y sesgos en BF16), lo que reduce el repositorio a 8,68 GB frente al peso en BF16. Segun la propia model card, la degradacion respecto a la referencia BF16 es minima: divergencia KL media de 0,000809 en WikiText-2 y una tasa de coincidencia top-1 del 98,28 %.

Es relevante ahora porque permite correr un modelo de 8B de calidad en portatiles Apple sin conexion ni GPU dedicada, con una ventana de contexto de hasta 32K tokens cuando la memoria unificada alcanza los 24 GB o mas. Viene acompanada de una variante de 4 bits (OBS) y de utilidades de terceros para distribuir y lanzar los pesos localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base `ibm-granite/granite-3.0-8b-base`) |
| Parametros totales | Aproximadamente 8.000 millones (el recuento de parametros de la ficha no esta verificado; el repositorio pesa 8,7 GB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K tokens segun la model card (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8 bits; cuantizacion afin de grupo g=64 con normas, escalas y sesgos en BF16; existe variante oficial de 4 bits en OBS |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (`library_name: mlx`), consumible por `mlx-lm` |
| Modelo base | `ibm-granite/granite-3.0-8b-base` (revision `4fad7f8a`) |
| Biblioteca | `mlx`, `mlx-lm` |
| Tarea | `text-generation` |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base de IBM: un transformer denso de aproximadamente 8.000 millones de parametros, disenado para generacion de texto autoregresivo. Sobre el entrenamiento del modelo base, la informacion disponible en esta ficha no incluye datos (numero de tokens, composicion del dataset ni uso de RLHF o DPO).

La innovacion tecnica de esta publicacion concreta es la cuantizacion. Xylolabs aplica cuantizacion afin de 8 bits en grupos de 64 elementos y mantiene las normas, escalas y sesgos en BF16 para preservar precision. Los datos reportados en la model card muestran la fidelidad de la cuantizacion:

| Metric | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (afin 8 bits, g=64) | 0,000809 | 98,28 % | 0,000948 | 98,11 % |
| Xylolabs MLX 4-bit (OBS) | 0,024944 | 92,05 % | 0,020731 | 91,77 % |

Ambas cifras se miden contra la referencia BF16 del modelo base y confirman que la version de 8 bits conserva practicamente la distribucion original (KL por debajo de 0,001), mientras que la de 4 bits reduce tamano a cambio de una perdida de fidelidad estadisticamente medible.

## Capacidades

- Generacion de texto autoregresiva mediante prompt directo (modelo base, no ajustado a instrucciones).
- Continuacion de documentos y completado de contexto.
- Razonamiento y matematicas en funcion del uso de prompts de pocos ejemplos, sin entrenamiento especifico de razonamiento verificado.
- Generacion de codigo como modelo base, util como punto de partida para ajuste fino.
- Capacidad multilingue: no disponible en la ficha.
- Tool calling / function calling: no documentado en esta publicacion (el base model no incluye un formato de chat instruccional).
- Soporte de agentes: no documentado.
- Capacidades de vision ni audio: no soportadas.
- Ejecucion local en Apple Silicon con memoria unificada via MLX.

## Casos de uso

- Prototipado local en macOS: ejecutar `mlx_lm.generate --model Xylolabs/granite-3.0-8b-base-MLX-8bit --prompt "Hello"` para tener un modelo de 8B en un MacBook Air con 16 GB sin depender de la nube ni de la tarjeta grafica.
- Continuacion de texto y auto-completado de documentos: usar el modelo base para completar borradores largos, aprovechando la ventana de hasta 32K tokens en equipos con 24 GB o mas.
- Base para ajuste fino (LoRA/QLoRA): partir de una cuantizacion fiel al BF16 (KL 0,000809) para adaptar el modelo a dominios concretos sin repetir el entrenamiento a gran escala.
- Generacion de codigo en prototipos desconectados: integrar MLX en herramientas locales para autocompletar fragmentos o explicar codigo sin enviar datos a servicios externos.
- Experimentacion academica y reproducibilidad: comparar el comportamiento del modelo a 8 bits frente a BF16 con las metricas de KL y top-1 publicadas, sin infraestructura GPU.
- Agentes de investigacion sobre documentos privados: aunque no hay formato de chat, con prompts de few-shot se puede usar el modelo como generador de borradores o resumenes sobre corpus largos procesados localmente.
- Distribucion de inferencia en perfil de bajo consumo: usar la variante de 4 bits (5,99 GB) como alternativa cuando la memoria unificada es limitada, aceptando la perdida de fidelidad publicada (92,05 % top-1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las metricas de fidelidad de cuantizacion frente a BF16:

| Metrica | 8-bit | 4-bit (OBS) | Referencia |
|---|---:|---:|---|
| KL WikiText-2 | 0,000809 | 0,024944 | 0 (BF16) |
| Top-1 WikiText-2 | 98,28 % | 92,05 % | 100 % |
| KL held-out | 0,000948 | 0,020731 | 0 (BF16) |
| Top-1 held-out | 98,11 % | 91,77 % | 100 % |
| Tamano del repositorio | 8,68 GB | 5,99 GB | no disponible |

No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 8,68 GB; en Apple Silicon se recomienda al menos 16 GB de memoria unificada en total para el modelo mas el k-v cache.
- Compatibilidad segun model card:
  - MacBook Air / Mac mini con 16 GB: cabe el 8-bit con contexto de hasta 8K.
  - MacBook Pro / Mac mini con 24 GB o mas: contexto de hasta 32K.
  - Mac Studio (128 GB) y Mac Studio Ultra (256 GB): 32K de contexto.
- GPU compatibles: el formato MLX esta disenado para Apple Silicon (M1 y posteriores). No es compatible con CUDA ni con GPUs NVIDIA de forma nativa; no hay datos para A100, H100 o RTX 4090 en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con soporte de la libreria `mlx`. No hay datos de vLLM, llama.cpp, Ollama o TGI para este formato en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Tamano | Fidelidad de cuantizacion |
|---|---|---|---|---:|---:|---|
| `Xylolabs/granite-3.0-8b-base-MLX-8bit` | ~8B | hasta 32K (8K en 16 GB) | Apache-2.0 | MLX/safetensors | 8,68 GB | KL WikiText-2 0,000809 |
| `Xylolabs/granite-3.0-8b-base-MLX-4bit` | ~8B | no disponible | Apache-2.0 | MLX/safetensors | 5,99 GB | KL WikiText-2 0,024944 |
| `ibm-granite/granite-3.0-8b-base` (BF16) | ~8B | no disponible en esta ficha | Apache-2.0 | safetensors | no disponible | referencia BF16 |

Comparativas con modelos de otros fabricantes o formatos (por ejemplo cuantizaciones GGUF del mismo base) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, sin ajuste instruccional: no sigue instrucciones de forma fiable sin tecnicas de few-shot, y no tiene formato de chat ni etiquetas `think` documentadas.
- Idiomas soportados no documentados en esta ficha; no se puede garantizar el comportamiento multilingue del modelo original.
- La cuantizacion introduce una degradacion medible aunque pequena en 8 bits (KL 0,000809) y notablemente mayor en 4 bits (KL 0,024944, top-1 ~92 %); si la precision es critica, validar contra la referencia BF16.
- La model card no detalla sesgos del modelo base ni riesgos de alucinacion; al ser un modelo base, la generacion no esta afinada para seguridad ni filtrado de contenido.
- El formato MLX limita el despliegue a Apple Silicon; en servidores Linux con NVIDIA no es directamente utilizable.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la cuantizacion (Xylolabs) es un tercero: conviene revisar el repositorio original y las condiciones del modelo base.
- La model card advierte de que el recuento de parametros de la ficha no esta verificado; no inferir el tamano por ese campo.
- No se puede asumir la fidelidad del modelo a un contexto de 32K en equipos de 16 GB de memoria unificada: la propia tabla de hardware lo restringe a 8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/granite-3.0-8b-base-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-mlx-8bit/
- Biblioteca mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks de la publicacion: `./BENCHMARKS.md` (en el repositorio del modelo)
