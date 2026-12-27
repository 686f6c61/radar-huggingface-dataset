# Renesas/Phi-4-GGUF

## Resumen

Phi-4-GGUF es la distribucion cuantizada en formato GGUF del modelo Phi-4 de Microsoft, publicada por Renesas para ejecutarse sobre la NPU NPX6 del SoC R-Car X5H mediante su SDK NPX_Toolkit. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones), orientado a generacion de texto y conversacion, con una ventana de contexto amplia y entrenamiento intensivo en razonamiento y matematicas.

Renesas no modifica los pesos: convierte los pesos originales de Microsoft a GGUF FP16 con `convert_hf_to_gguf.py` y genera ademas una version W8A8 (enteros de 8 bits con una escala por fila, dejando `ffn_down` en FP16) usando su propia herramienta `llama-quantize`. El repositorio aporta, por tanto, el modelo en dos precisiones y las instrucciones para ejecutarlo tanto en CPU como en la NPU del R-Car X5H.

Es relevante porque demuestra la ejecucion de un modelo de casi 15.000 millones de parametros en hardware automotriz embebido: con W8A8 sobre una instancia NPX6 (12 nucleos a 1066 MHz) se obtienen 3,64 tokens/s en decodificacion y 135 tokens/s de prefill con un prompt de 512 tokens, con una divergencia KL de 0,013 y un 95,7 % de coincidencia en el token superior respecto a la CPU en FP32. El repositorio se publico a finales de diciembre de 2026 y lleva acumuladas 420 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base microsoft/phi-4); no es MoE |
| Parametros totales | 14.659.507.200 (14,7 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en el ejemplo de ejecucion del SDK (`-c 4096`); la longitud maxima nativa del modelo base no se indica en la model card |
| Tipos de cuantizacion | FP16 (GGUF F16) y W8A8 (Q8_0 con una escala por fila, `ffn_down` en FP16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de microsoft/phi-4) |
| Formato de pesos | GGUF (`fp16/Phi-4-F16.gguf` y `w8a8/Phi-4-Q8_0-rowscale.gguf`) |

## Arquitectura y entrenamiento

La ficha de Renesas no describe la arquitectura interna ni el proceso de entrenamiento: solo indica que el origen es `microsoft/phi-4`, que la conversion a FP16 GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp sin modificar los pesos y que la version W8A8 se obtiene con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`. El numero de parametros (14.659.507.200) coincide con un modelo denso de aproximadamente 14,7 B.

El detalle interesante de la publicacion es la adaptacion al acelerador: el SDK NPX_Toolkit es una variante de llama.cpp con un backend de NPU, y expone las mismas interfaces que llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench`, `llama-perplexity`). Para esta ejecucion se reservan 18.432 MB de memoria NPX (`NPX_MEMORY_MB=18432`), se activa la ruta W8A8 (`NPX_W8A8=1`), el tipo de activacion es f16 (`-at f16`), se usa Flash Attention (`-fa on`) y 4 hilos (`-t 4`). La model card advierte que la variante FP16 no se ofrece en la NPU para este modelo porque sus pesos no caben en la memoria del NPX. No se detallan datos de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponderia al modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational` en el repositorio).
- Razonamiento y matematicas: capacidades heredadas de Phi-4, aunque la model card no aporta evaluaciones propias.
- Generacion de codigo y tareas tecnicas, segun la linea Phi-4.
- Exposicion como servidor: `llama-server` con API compatible con OpenAI, lo que habilita el tag `endpoints_compatible`.
- Medicion de rendimiento y calidad: `llama-bench` para throughput y `llama-perplexity --kl-divergence` frente a CPU F32.
- Ejecucion en la NPU NPX6 del R-Car X5H mediante NPX_Toolkit 1.0-rc5.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes de a bordo en vehiculos con R-Car X5H: la ejecucion corre en la NPU local del SoC, sin red, con 4096 tokens de contexto, adecuada para conversaciones multi-turno con el conductor y para tareas de comprehension de comandos.
- Lanzamiento de funciones del vehiculo mediante lenguaje natural: con la API compatible con OpenAI de `llama-server`, un modulo intermedio puede enviar la peticion del usuario y mapear la respuesta a senales del bus del vehiculo.
- Analisis de documentos tecnicos a bordo de talleres o flotas: el modelo escribe resumenes y explica procedimientos a partir de manuales divididos en trozos que caben en el contexto de 4096 tokens.
- Prototipado en hardware embebido: `Phi-4-Q8_0-rowscale.gguf` y NPX_Toolkit permiten validar en placa el rendimiento real (3,64 tokens/s de decodificacion, 135 tokens/s de prefill) antes de comprometer el diseno de software.
- Evaluacion de cuantizacion: el par FP16/W8A8 con SHA-256 verificables y la metrica de divergencia KL (0,013) permiten a los desarrolladores comprobar el impacto de la cuantizacion frente a una referencia en CPU F32.
- Procesado de texto en local para entornos conl restricciones de privacidad: al ejecutarse íntegramente en el SoC, no hay salida de datos a servicios en la nube.
- Generacion de documentacion tecnica y resumenes en herramientas de escritorio que ya usan llama.cpp: el GGUF FP16 es compatible con el flujo habitual de llama.cpp y se puede validar el SHA-256 antes de su despliegue.

## Benchmarks y rendimiento

Resultados publicados por Renesas en el R-Car X5H, una instancia NPX6 (12 nucleos, 1066 MHz), batch 1. Los dos conjuntos de cifras superan ampliamente a los modelos comparables de 14-40 B, incluidos Qwen2.5-72B-Instruct y Llama-3.3-70B-Instruct, y suelen ser el estado del arte en la categoria de ~15B.

| Metrica | Valor |
|---|---|
| Decodificacion (tok/s) | 3,64 |
| Prefill, prompt de 512 tokens (tok/s) | 135 |
| Divergencia KL frente a CPU F32 | 0,013 |
| Coincidencia en el token superior | 95,7 % |
| Con 2048 tokens en cache: prefill (tok/s) | 110 |
| Con 2048 tokens en cache: decodificacion (tok/s) | 2,65 |
| Metodo | `llama-bench` pp512 y tg64, precision W8A8, NPX_Toolkit 1.0-rc5; KL sobre 6 x 256 tokens con `llama-perplexity --kl-divergence` |

No se han publicado resultados de benchmarks generales (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- La ejecucion de referencia se realiza en el NPU NPX6 del Renesas R-Car X5H (una instancia de 12 nucleos a 1066 MHz) con 18.432 MB de memoria NPX configurados (`NPX_MEMORY_MB=18432`).
- Solo esta soportada en la NPU la variante W8A8: la model card indica que los pesos FP16 no caben en la memoria NPX.
- Hardware probado: R-Car X5H con xOS v4.32; el driver de NPU debe estar cargado antes de ejecutar (`--list-devices` debe listar NPX).
- El repositorio pesa 48,3 GB, por lo que se necesita ese espacio en disco para descargar ambos GGUF.
- Para ejecutar en CPU se puede usar llama.cpp estandar con los mismos GGUF, aunque Renesas no publica cifras de rendimiento en CPU en este repositorio.
- Opciones de despliegue: NPX_Toolkit (`llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench`, `llama-perplexity`) y llama.cpp; no se mencionan vLLM, Ollama ni TGI.
- El SDK (`npx-llm-b001-1.0-rc5.tgz`) se descarga desde el portal seguro de Renesas `Gen5 R-Car X5x SW AI` con login myRenesas; no es de acceso abierto.
- Latencia y throughput: los valores de la tabla de benchmarks; para contexto en cache de 2048 tokens, la decodificacion baja a 2,65 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Phi-4-GGUF (Phi-4 empaquetado) | 14,7 B | 4096 tokens en la ejecucion del SDK | 3,64 tok/s decode y 135 tok/s prefill en NPX6; KL 0,013 frente a CPU F32 | MIT | Hugging Face; SDK en portal seguro de Renesas |
| microsoft/phi-4 | 14,7 B | no disponible en esta informacion | Resultados de referencia de Microsoft, no incluidos en este repositorio | MIT | Hugging Face (upstream) |
| Otros modelos GGUF de ~14-15 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay mas datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: es una conversion y cuantizacion de microsoft/phi-4. Las capacidades y sesgos son los del modelo base.
- La longitud de contexto maxima nativa del modelo no se especifica en la model card; el ejemplo del SDK usa 4096 tokens.
- Los idiomas soportados no estan documentados; la ficha de Hugging Face los marca como no disponibles.
- Riesgo de alucinacion: corresponde al de un modelo de 14,7 B de la familia Phi-4; no se incluyen metricas de mitigacion.
- La cuantizacion W8A8 introduce una divergencia KL de 0,013 y deja un 4,3 % de casos con token superior distinto respecto a la CPU en F32.
- En la NPU solo se soporta la variante W8A8; con FP16 el modelo no cabe en la memoria NPX.
- La compilacion FP16 reproduce exactamente los pesos upstream, pero para la W8A8 se recomienda verificar el SHA-256: `f09e80e3a92ca41770294d24aef2a39e77fa487b362d854035d454ff03c1bbb5` (W8A8) y `a74c998804743964b672460cdd3a7aad86e3b8f729610ea53ae8df242f29f8ae` (FP16).
- El SDK se distribuye por un portal seguro con cuenta myRenesas; no es descargable abiertamente y solo se ha probado en R-Car X5H con xOS v4.32.
- Licencia MIT: permite uso comercial y redistribucion con atribucion y el texto de la licencia, pero el aporte de Renesas no incluye garantias de soporte ni actualizaciones.
- El repositorio tiene 0 likes y 420 descargas, y se publico el 24 de diciembre de 2026: adopcion temprana y poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guia de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Dashboard de IA de Renesas: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Texto de la licencia MIT: https://opensource.org/license/mit
