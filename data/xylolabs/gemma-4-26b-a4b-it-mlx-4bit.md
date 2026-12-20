# Xylolabs/gemma-4-26B-A4B-it-MLX-4bit

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-MLX-4bit` es una cuantizacion en 4 bits del modelo `google/gemma-4-26B-A4B-it` de Google, convertida al formato MLX para su ejecucion en Apple silicon mediante la libreria `mlx-lm`. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, segun la nomenclatura A4B del identificador, orientado a tareas de conversacion multimodal (pipeline `image-text-to-text`).

El repositorio publica unicamente los pesos de texto en MLX (la model card indica explicitamente "Text-only MLX weights"), por lo que, pese a la etiqueta `image-text-to-text` heredada del modelo base, las capacidades de vision no estan disponibles en esta conversion. El tamano del repositorio es de 14,5 GB, lo que permite ejecutar el modelo en equipos Apple con memoria unificada de 128 GB o superior segun la tabla de hardware del autor.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de bajo coste de memoria para inferencia local en Mac, con metricas de degradacion publicadas (KL de 0,0768 y top-1 del 90,14 % frente a la referencia BF16 en GGUF de llama.cpp) y una licencia Apache 2.0 que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura A4B del modelo base |
| Parametros totales | 26B (segun identificador del modelo base) |
| Parametros activos | 4B (segun identificador A4B del modelo base) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`), tamano 14,47 GB |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` emplea una arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden al modelo base de Google y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de este repositorio es el proceso de cuantizacion a 4 bits en formato MLX. El autor indica que los pesos fueron convertidos y cuantizados por Xylolabs, con una recuantizacion el 2026-12-02 que redujo la divergencia KL de 0,1531 a 0,0768 frente a la referencia BF16 en GGUF de llama.cpp sobre texto con plantilla de chat. La variante 8-bit del mismo autor alcanza KL de 0,005099 y top-1 del 97,603 %, lo que sirve de referencia para medir la perdida de calidad de la version 4-bit.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno, con soporte de plantilla de chat.
- Razonamiento y respuesta a preguntas generales (heredado del modelo instruct `-it`).
- Capacidades de vision: la etiqueta `image-text-to-text` proviene del modelo base, pero la model card declara explicitamente que esta conversion contiene "Text-only MLX weights", por lo que no se garantiza soporte de imagen en esta version.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta poblado).
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el modelo cabe en equipos Apple silicon de 128 GB o mas con un archivo de 14,5 GB y contexto de 32K, lo que permite ejecutar un MoE de 26B sin GPU dedicada mediante `mlx-lm`.
- Asistentes conversacionales de escritorio: la plantilla de chat y el pipeline conversacional permiten integrar el modelo en aplicaciones de chat local en macOS con latencia aceptable gracias a los 4B de parametros activos por token.
- Procesamiento de documentos largos en local: la ventana de 32K tokens permite resumir o analizar contratos, informes o articulos sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de pipelines de IA generativa: al ser una cuantizacion 4-bit con licencia Apache 2.0, es util para validar prompts, plantillas y flujos antes de migrar a una version 8-bit o al modelo base en BF16.
- Generacion de codigo y asistencia tecnica en local: el modelo base instruct es capaz de tareas de codigo y matematicas; la version 4-bit mantiene un 90,14 % de acuerdo top-1 con la referencia BF16, suficiente para asistencia de desarrollo no critica.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y top-1 frente a BF16, lo que lo convierte en un banco de pruebas para medir el impacto de la cuantizacion 4-bit en tareas reales.
- Despliegue en entornos de investigacion sin acceso a GPU: `mlx-lm` funciona sobre CPU y GPU integrada de Apple silicon, lo que facilita experimentos academicos en portatiles y estaciones Mac.

## Benchmarks y rendimiento

| Metrica | Xylolabs MLX 4-bit | Xylolabs MLX 8-bit | Referencia |
|---|---:|---:|---|
| Tamano | 14,47 GB | 26,81 GB | BF16 GGUF (llama.cpp) |
| Divergencia KL | 0,076783 | 0,005099 | 0 (referencia) |
| Top-1 agreement | 90,14 % | 97,603 % | 100 % (referencia) |

Las metricas se midieron sobre texto con plantilla de chat frente a la salida BF16 en GGUF de llama.cpp. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,5 GB de pesos en 4-bit; con contexto de 32K y overhead de `mlx-lm`, se recomienda al menos 32 GB de memoria unificada, aunque la tabla del autor solo lista configuraciones de 128 GB, 256 GB y 512 GB.
- GPU recomendadas: Apple silicon con memoria unificada de 128 GB o superior segun la tabla del autor (series M2 Ultra, M3 Ultra, M4 Max y superiores).
- Cabe en consumer GPU: no esta disenado para GPU NVIDIA o AMD; el formato MLX es especifico de Apple silicon. En Mac consumer de 32-64 GB podria caber tecnicamente, pero el autor no lo certifica.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 o superior), con el comando `mlx_lm.generate --model Xylolabs/gemma-4-26B-A4B-it-MLX-4bit --prompt "..."`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-MLX-4bit | 26B totales / 4B activos | 32K | MLX 4-bit (14,5 GB) | Apache 2.0 | Solo texto; KL 0,0768; top-1 90,14 % |
| Xylolabs/gemma-4-26B-A4B-it-MLX-8bit | 26B totales / 4B activos | 32K | MLX 8-bit (26,8 GB) | Apache 2.0 | Solo texto; KL 0,0051; top-1 97,60 % |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo base oficial; multimodal |

No se dispone de datos de comparativas frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce una degradacion medible: KL de 0,0768 y top-1 del 90,14 % frente a BF16, lo que implica aproximadamente un 10 % de desacuerdo top-1 en la distribucion de tokens; puede afectar a tareas sensibles a la precision como matematicas o codigo.
- Aunque el pipeline declarado es `image-text-to-text`, la model card indica que los pesos son solo de texto, por lo que no debe asumirse soporte de vision en esta conversion.
- El campo de idiomas no esta poblado; no hay garantia documentada de rendimiento en castellano ni en otros idiomas distintos del ingles.
- El formato MLX es exclusivo de Apple silicon; no es portable a GPU NVIDIA, AMD ni a entornos Linux con CUDA.
- El recuento de parametros del repositorio no esta verificado por Hugging Face y no debe usarse para inferir el tamano de los pesos ni la VRAM; el dato fiable es el tamano del repo (14,5 GB).
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que los pesos fueron convertidos y cuantizados por Xylolabs y remite a un archivo `NOTICE` con avisos adicionales que conviene revisar antes de produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, requiere validacion en aplicaciones criticas.
- El modelo fue recuantizado el 2026-12-02; versiones anteriores del archivo tenian una KL de 0,1531, el doble de la actual, por lo que conviene verificar la fecha de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks detallados: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-MLX-4bit/blob/main/BENCHMARKS.md
