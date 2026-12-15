# yassinsolim/Inkling-2-Mini-Caldera

## Resumen

Inkling-2-Mini-Caldera es un paquete de pesos cuantizados en formato `.basalt` del modelo base `thinkingmachines/Inkling-2-Mini` de Thinking Machines Lab, adaptado por el usuario `yassinsolim` para ejecutarse en GPUs AMD mediante Caldera, el port a ROCm/HIP de Basalt. El paquete esta pensado para GPUs RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior, e incluye en un unico archivo los pesos del modelo, el codificador de vision, el tokenizador, la plantilla de chat y un drafter especulativo DSpark.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) segun las etiquetas del repositorio, aunque la model card no detalla el numero de parametros totales ni activos. El pack aplica cuantizacion NVFP4 en las capas 0-19 y MXFP8 en las capas 20-23 de los expertos, capas densas en Q8_0 y el drafter DSpark en BF16, lo que reduce el peso total a 19,6 GB. En tarjetas donde el contexto largo excede la VRAM disponible, los expertos MoE menos usados se descargan automaticamente a la RAM del sistema.

Su relevancia es practica: permite ejecutar un modelo MoE con vision y decodificacion especulativa en hardware AMD de consumo y gama profesional, un nicho historicamente mal cubierto por el ecosistema de inferencia, mediante un servidor compatible con la API de OpenAI. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun etiquetas del repo; detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en el modelo base; el ejemplo de configuracion usa `max-context: 8192` |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), Q8_0 (capas densas), BF16 (drafter DSpark), KV cache en FP8 (configurable) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo unico autocontenido de 19,6 GB) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Libreria | basalt (runtime Caldera) |
| Hardware objetivo | AMD RDNA 2 / RDNA 3 / RDNA 3.5 / RDNA 4 con ROCm 7.x+ |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, de Thinking Machines Lab. La informacion disponible solo indica que se trata de un modelo MoE con capacidad de vision (el pack incluye codificador de vision) y que incorpora un drafter especulativo DSpark para decodificacion especulativa. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de alineamiento.

La innovacion tecnica de este repositorio concreto no esta en el entrenamiento sino en el empaquetado y la inferencia: un unico archivo `.basalt` agrupa pesos, vision encoder, tokenizador, plantilla de chat y drafter; la cuantizacion es mixta por capas (NVFP4 en las primeras 20 capas de expertos, MXFP8 en las cuatro ultimas); y el runtime Caldera implementa offload automatico de expertos MoE a RAM del sistema cuando el contexto largo supera la VRAM, lo que permite ejecutar el modelo en tarjetas de 16 GB o mas con penalizacion de latencia en los expertos descargados. La decodificacion especulativa con DSpark en BF16 busca compensar parcialmente esa penalizacion y acelerar la generacion.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante plantilla de chat incluida en el pack.
- Procesamiento de imagenes: el paquete incluye el codificador de vision del modelo base.
- Razonamiento y codigo: capacidades heredadas del modelo base, sin detalle publicado en este repositorio.
- Decodificacion especulativa integrada mediante el drafter DSpark en BF16.
- Servidor con endpoint compatible con la API de OpenAI (`/v1/chat/completions`).
- KV cache configurable en FP8 para reducir huella de memoria en contexto largo.
- Offload automatico de expertos MoE a RAM del sistema para contextos que exceden la VRAM.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD de consumo: el pack esta disenado para RDNA 2/3/3.5/4 con ROCm 7.x+, de modo que un usuario con una RX 7900 XTX (24 GB) o similar puede ejecutar el modelo completo en GPU, y con 16 GB puede hacerlo con offload de expertos a RAM.
- Servidor de chat compatible con OpenAI: el binario `basalt serve` expone `/v1/chat/completions`, lo que permite conectar clientes, SDKs y frameworks existentes sin adaptadores propios.
- Procesamiento de documentos con imagenes: al incluir el codificador de vision, el modelo puede recibir imagenes dentro de conversaciones, util para extraccion de informacion de capturas, diagramas o documentos escaneados.
- Evaluacion y benchmarking de hardware AMD: el binario `basalt-bench` permite medir throughput y latencia del modelo en una GPU concreta, util para comparar RDNA 2 frente a RDNA 3/4 o para validar configuraciones de cuantizacion.
- Prototipado de agentes con decodificacion especulativa: el drafter DSpark incluido reduce la latencia de generacion token a token, relevante en bucles de razonamiento multi-paso donde cada llamada es corta.
- Despliegue en entornos con VRAM limitada y contexto largo: el offload automatico de expertos menos usados a RAM permite mantener ventanas de contexto mayores que la VRAM disponible, a costa de latencia adicional en los expertos descargados.
- Investigacion sobre cuantizacion mixta NVFP4/MXFP8: el pack sirve como referencia reproducible de cuantizacion por capas en un MoE, comparando capas tempranas en NVFP4 con capas tardias en MXFP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la existencia de `basalt-bench` para medir rendimiento localmente, sin cifras publicadas.

## Requisitos de hardware

- VRAM minima: 24 GB o mas para ejecucion completa en GPU; 16 GB o mas con offload de expertos a RAM del sistema (segun la tabla de archivos de la model card).
- GPUs soportadas: AMD RDNA 2, RDNA 3, RDNA 3.5 y RDNA 4 con ROCm 7.x o superior. No se menciona soporte para NVIDIA ni Apple Silicon en este repositorio.
- Tamano del archivo de pesos: 19,6 GB en disco (`.basalt` unico).
- KV cache: configurable en FP8; el ejemplo de configuracion fija `max-context: 8192`.
- Opciones de despliegue: runtime Caldera (port ROCm/HIP de Basalt), compilado con CMake y Ninja (`-DBASALT_MODELS=all`). El servidor expone API compatible con OpenAI en el puerto configurado (8080 en el ejemplo).
- Latencia y throughput: no disponible; se recomienda ejecutar `basalt-bench --model <archivo>.basalt` para obtener cifras en el hardware concreto.
- Requisito de software: ROCm 7.x+, CMake, Ninja y el cliente `hf` para descargar el pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-Caldera | no disponible (MoE) | no disponible (ejemplo: 8192) | `.basalt` (NVFP4/MXFP8/Q8_0) | AMD ROCm (RDNA 2-4) | Apache-2.0 |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |
| `jesdga/Inkling-2-Mini-Basalt` | no disponible | no disponible | `.basalt` (Basalt original) | no disponible | Apache-2.0 |

La comparativa se limita a las variantes del mismo modelo base presentes en la informacion proporcionada. No se dispone de datos de rendimiento ni de especificaciones detalladas de parametros y contexto para establecer comparaciones cuantitativas con modelos de la misma categoria.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinacion ni evaluaciones de seguridad del modelo base.
- No se especifican los idiomas soportados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (14 de diciembre de 2026), por lo que no existe validacion comunitaria del pack.
- El soporte esta restringido a GPUs AMD con ROCm 7.x+; no hay builds para CUDA ni para otros backends en este repositorio.
- El offload de expertos a RAM reduce la VRAM necesaria pero incrementa la latencia; el rendimiento real con 16 GB dependera del ancho de banda de memoria del sistema.
- La cuantizacion mixta NVFP4/MXFP8 puede degradar la calidad frente al modelo base en BF16; no se publican evaluaciones comparativas de calidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y de los componentes de terceros (Basalt, Caldera).
- El formato `.basalt` y el runtime Caldera son especificos de este ecosistema; no son compatibles con vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre tool calling, agentes ni modo de razonamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yassinsolim/Inkling-2-Mini-Caldera
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Caldera (ROCm/HIP): https://github.com/yassinsolim/caldera
- Basalt (runtime original): https://github.com/jesdga95/basalt
- Pack Basalt de referencia: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
