# netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo harness-hub/Qwen3.8-27B-pi-adapted, una adaptacion del Qwen3.8-27B de 27.000 millones de parametros orientada al agente de programacion pi. La publica netprojects (Paris Michalas) mediante su tecnica LayerFit, que reparte el presupuesto de bits de forma no uniforme entre capas en lugar de aplicar la misma precision a todas ellas. El resultado ocupa 13,1 GB en disco y esta pensado para Macs con 24 GB de memoria unificada.

El modelo es multimodal (image-text-to-text), conserva la torre de vision en bf16, mantiene una ventana de contexto de 262K tokens e incluye la cabeza de prediccion multi-token (MTP) del modelo base cuantizada a 8 bits, lo que permite decodificacion especulativa con el propio modelo como draft. Se distribuye en formato MLX estandar, por lo que es cargable con mlx-lm, mlx-vlm y LM Studio en Apple Silicon.

Su relevancia radica en que demuestra que una cuantizacion agresiva a 3 bits puede conservar buena parte del comportamiento del modelo original cuando el reparto de precision se hace por capas: segun el autor, LayerFit 3-bit alcanza un 88,8 % de acuerdo top-1 con bf16 frente al 84,5 % de un 3-bit estandar, con un error KL un 38 % menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques de atencion lineal (tag qwen3_5), multimodal con torre de vision y cabeza MTP |
| Parametros totales | 27B (segun el nombre del modelo base; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | 3-bit mixta por capas (LayerFit), torre de vision en bf16, cabeza MTP en 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), 13,1 GB en disco |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B-pi-adapted, una adaptacion de Qwen3.8-27B para el agente de programacion pi publicada por harness-hub. La arquitectura combina bloques de atencion estandar con bloques de atencion lineal (el tag qwen3_5 apunta a la familia Qwen3.5), incorpora una torre de vision para entrada de imagenes y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa usando el propio modelo como draft model.

Sobre esa base, netprojects aplica LayerFit: mide la degradacion que sufre cada componente (MLP, atencion y atencion lineal de cada capa, ademas de embeddings y cabeza de salida) al bajar a pocos bits y reparte el presupuesto de bits donde mas ayuda. La receta de bits es la que LayerFit encontro para el Qwen3.8-27B base y se revalido sobre este modelo; los detalles estan en `layerfit-recipe.json`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento (etiquetas think) activable y desactivable.
- Generacion de codigo y resolucion de problemas matematicos.
- Entrada de imagenes (image-text-to-text) mediante la torre de vision, conservada en bf16.
- Soporte de tool calling y function calling, verificado por el autor en 3 de 3 pruebas.
- Uso como agente de programacion (adaptacion pi) con razonamiento multi-paso.
- Decodificacion especulativa mediante la cabeza MTP incluida a 8 bits.
- Capacidades multilingues: el harness de evaluacion incluye pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, pero no se detalla la lista de idiomas soportados.

## Casos de uso

- Asistente de programacion local en Mac: integrado en el agente pi o en LM Studio, el modelo puede resolver tareas de edicion de codigo y tool calling sin salir del equipo, gracias a sus 13,1 GB de pesos y su ventana de 262K tokens.
- Analisis de imagenes con contexto largo: la torre de vision en bf16 permite describir o razonar sobre capturas, diagramas o documentos escaneados junto a prompts extensos.
- Generacion de codigo en pipelines de desarrollo: el soporte de tool calling verificado permite conectarlo a herramientas de ejecucion, tests o control de versiones en flujos automatizados.
- Razonamiento matematico asistido: el modelo obtiene 45/50 en GSM8K-50 con el modo de pensamiento desactivado, adecuado para calculos encadenados en entornos offline.
- Prototipado de agentes multi-paso: la cabeza MTP acelera la generacion en tareas de varios pasos donde la latencia importa, usando el propio modelo como draft.
- Evaluacion y experimentacion en investigacion: al ser una cuantizacion reproducible con receta publicada (`layerfit-recipe.json`), sirve para estudiar el impacto de la precision mixta por capas frente a cuantizaciones uniformes.
- Despliegue en portatiles Apple Silicon de 24 GB: permite ejecutar un modelo de 27B multimodal en hardware de consumo con margen para macOS y prompts largos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Acuerdo top-1 con bf16 (LayerFit 3-bit) | 88,8 % |
| Acuerdo top-1 con bf16 (3-bit estandar) | 84,5 % |
| Error KL (LayerFit 3-bit) | 0,0896 |
| Error KL (3-bit estandar) | 0,1435 |
| GSM8K-50, thinking off | 45/50 |
| Tool call y coding | 3/3 (pass) |
| Thinking | 2/2 (pass) |
| Entrada de imagen | misma torre de vision que el build de 4 bits (verificado alli) |

El harness de comparacion usa solo los pesos de lenguaje frente a la fusion bf16 de harness-hub/Qwen3.8-27B-pi-adapted, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. Para los resultados del publicador del modelo base, se remite a la card de Qwen3.8-27B-pi-adapted.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,1 GB de pesos; el autor recomienda 24 GB de memoria unificada para dejar margen a macOS y prompts largos.
- GPU recomendadas: Apple Silicon con 24 GB o mas (Mac con chip M-series); no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs de 24 GB; existe una variante 2-bit de 9,1 GB para 16 GB (solo texto) y una 2.5-bit de 11,5 GB como opcion "stretch" para 16 GB.
- Opciones de despliegue: mlx-lm, mlx-vlm y LM Studio; la decodificacion especulativa se lanza con `--draft-kind mtp` usando el propio modelo como draft.
- Latencia y throughput: no disponible. El autor sugiere para el modo stretch en 16 GB cerrar aplicaciones y ampliar el limite de memoria GPU con `sudo sysctl iogpu.wired_limit_mb=12800`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit | 27B | 262K | 3-bit LayerFit, MLX | Apache-2.0 | Hugging Face, 72 descargas |
| Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit | 27B | 262K | 4-bit LayerFit, MLX (16,5 GB) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-pi-adapted-MLX-6bit / 8bit | 27B | 262K | 6-bit / 8-bit MLX | Apache-2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-pi-adapted | 27B | no disponible | bf16 | Apache-2.0 | Hugging Face |

La comparativa natural es con los otros builds de la misma familia LayerFit: el 3-bit sacrifica algo de fidelidad frente al 4-bit y el 6-bit, pero es el unico que cabe comodamente en un Mac de 24 GB. Frente al modelo base en bf16, la diferencia medida es el 88,8 % de acuerdo top-1 y un KL de 0,0896. No se dispone de datos de benchmarks frente a modelos de otros autores.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion medible: un 11,2 % de desacuerdo top-1 con bf16 y un error KL de 0,0896 en el harness del autor.
- Los benchmarks publicados son reducidos (GSM8K-50, pruebas de 2 o 3 casos) y no constituyen una evaluacion exhaustiva.
- El modelo esta limitado a Apple Silicon y al ecosistema MLX; no es directamente utilizable en vLLM, TGI o llama.cpp.
- La lista de idiomas soportados no esta publicada; el harness menciona varios idiomas pero sin detalle.
- El recuento de parametros (27B) procede del nombre del modelo y no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la card; al ser una adaptacion para un agente de programacion, conviene validar las salidas de codigo y tool calls en produccion.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Cloud, al equipo Qwen ni a harness-hub; LayerFit es marca registrada de NetProjects.
- El modo "stretch" en Macs de 16 GB requiere ajustes manuales de memoria y prompts cortos, con riesgo de inestabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-pi-adapted
- Variante 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2bit
- Variante 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-2.5bit
- Variante 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-LayerFit-MLX-4bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen3.8-27B-pi-adapted-MLX-8bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
