# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B con el adaptador "Pi" de Harness Hub fusionado en los pesos. Lo publica el usuario netprojects, no el equipo de Qwen, y se distribuye bajo licencia Apache 2.0. El resultado es un paquete de aproximadamente 35,15 GB de pesos que conserva la cabeza de vision y la cabeza MTP (multi-token prediction) en BF16, mientras que el resto del modelo se cuantiza a 4 bits mediante una asignacion de precision denominada LayerFit.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y 3B parametros activos por token, segun indica el nombre. Los safetensors del repositorio suman 56.823.261.843 parametros reales, lo que refleja la estructura MoE con muchos expertos totales. El pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantizacion experimental, con cero descargas y cero likes en el momento de la consulta, publicado en diciembre de 2026. El propio autor indica que solo se han realizado pruebas de humo (smoke tests) y que no hay benchmarks ni afirmaciones de mejora de rendimiento. Es util para quien quiera ejecutar Qwen4-35B-A3B con el adaptador Pi en un Mac con suficiente memoria unificada, pero no debe tratarse como un modelo validado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con cabeza de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 (safetensors); 35B nominales segun nombre |
| Parametros activos | 3B (A3B, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), con vision y cabeza MTP en BF16; tabla n-gram 4-bit mapeada en memoria |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), ~35,15 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 35B parametros nominales y 3B activos, segun la nomenclatura A3B. Sobre ese base, el autor ha fusionado el adaptador "all-effort Pi" de Harness Hub (commit fc5d7b65) en los pesos de Qwen4 con pesos MTP actualizados (commit e45bb952). La fusion se realizo en BF16 sobre las 40 proyecciones de atencion antes de cuantizar, y la asignacion LayerFit mantiene en BF16 tanto la torre de vision como la cabeza MTP, cuantizando el resto a 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base ni en el adaptador. El adaptador Pi parece ser un ajuste de comportamiento (el nombre "all-effort" sugiere un modo de esfuerzo maximo), pero la model card no detalla su naturaleza ni sus datos. La innovacion tecnica destacable es la cuantizacion selectiva LayerFit combinada con una tabla n-gram de 4 bits mapeada en memoria para el runner local, que reduce la huella de memoria en Apple Silicon.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline conversational).
- Entrada de imagen y texto (image-text-to-text), con torre de vision conservada en BF16.
- Razonamiento y codigo: heredados del modelo base Qwen4, aunque no verificados en esta cuantizacion.
- Tool calling / function calling: el autor indica que el paquete paso una prueba de llamada a herramienta estructurada con continuacion de resultado.
- Prediccion multi-token (MTP): la cabeza MTP se conserva en BF16, aunque la inferencia MTP no fue probada segun el autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de esfuerzo "Pi" del adaptador Harness Hub: no documentado en detalle.

## Casos de uso

- Ejecucion local en Apple Silicon: el paquete MLX 4-bit permite cargar un MoE de 35B nominales en un Mac con memoria unificada alta (a partir de 64 GB recomendado), usando el runner `run_qwen4.py` incluido en la guia del autor.
- Prototipado de asistentes multimodales: al conservar la torre de vision en BF16, sirve para probar flujos image-text-to-text en local sin depender de la nube.
- Pruebas de tool calling en local: el autor valido una llamada a herramienta estructurada con continuacion, por lo que puede usarse para experimentar con pipelines de agentes en un Mac.
- Evaluacion de adaptadores Pi: util para investigadores que quieran comparar el comportamiento del adaptador Harness Hub frente al modelo base Qwen4 en tareas de razonamiento.
- Desarrollo de runners MLX: el paquete sirve como caso de prueba para runners que implementen cuantizacion LayerFit y tablas n-gram mapeadas en memoria.
- Experimentacion con MTP: aunque no probada, la cabeza MTP en BF16 permite investigar decodificacion multi-token en entornos MLX.
- Docencia y demos offline: al ser un paquete local con licencia Apache 2.0, puede usarse en talleres sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente "Smoke tests only; no benchmarks or claims of improved Pi performance". Las unicas pruebas reportadas son: una prueba de texto, una prueba de vision sintetica y una llamada a herramienta estructurada con continuacion de resultado. La especulacion esta desactivada en el runner y la inferencia MTP no fue probada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~35,15 GB de pesos en 4 bits, mas overhead del runner y de la tabla n-gram; se recomienda un Mac con al menos 64 GB de memoria unificada para margen operativo.
- GPU recomendadas: Apple Silicon (serie M). El formato MLX no esta pensado para GPU NVIDIA; no se indica compatibilidad con A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en el sentido habitual; requiere Apple Silicon con memoria unificada alta. No se documenta soporte para GPUs de consumo NVIDIA.
- Opciones de despliegue: runner propio `run_qwen4.py` con dependencias oMLX 0.8.5 (Python y processor) segun la guia del autor. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 56,8B totales / 3B activos | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 0 descargas |
| harness-hub/Qwen4-35B-A3B-pi-adapted (base) | 35B nominales / 3B activos | no disponible | safetensors BF16 | no disponible en la informacion | Hugging Face |
| Qwen/Qwen4-35B-A3B (base original) | 35B nominales / 3B activos | no disponible | safetensors | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas. La comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Modelo experimental: cero descargas y cero likes; el autor solo reporta pruebas de humo.
- Sin benchmarks: no hay evidencia de calidad ni de que el adaptador Pi mejore el rendimiento.
- Inferencia MTP y cliente Pi no probados; la especulacion esta desactivada en el runner.
- Solo Apple Silicon: el formato MLX no es portable a GPU NVIDIA ni a entornos de servidor convencionales.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible; no se debe asumir una ventana concreta.
- Riesgo de alucinacion: inherente al modelo base, no evaluado en esta cuantizacion.
- Sesgos: no documentados; se heredan del modelo base y del adaptador, sin analisis publicado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias; conviene verificar la licencia del modelo base y del adaptador por separado.
- Artefacto de terceros: publicado por netprojects, no por Qwen ni por Harness Hub; la trazabilidad de la fusion y cuantizacion depende de la documentacion del autor.
- Fecha de publicacion en diciembre de 2026 y actualizacion en el mismo dia; posible falta de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted/tree/fc5d7b652f820183ebbefd03e344e5bfc17a3d53
- Modelo Qwen4 original con pesos MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Guia de ejecucion Qwen4 del autor: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
