# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto intermedio de un entrenamiento mas largo: concretamente, los pesos correspondientes al paso 3.000 de un calendario de 9.976 pasos, dentro de una ejecucion identificada como NR_RUN=srrwsillong, brazo IL, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del modelo sugiere que el ajuste se ha realizado sobre el entorno WebShop (un benchmark de agentes para compras en linea), con un tamano de lote de 4 y una variante de entrenamiento etiquetada como IL (probablemente imitation learning). El autor solo publica los pesos: el estado del optimizador permanece en la maquina de entrenamiento, y el directorio resume/ contiene la configuracion exacta, los hashes del dataset y el commit de git.

Por su naturaleza, no es un modelo de proposito general listo para produccion, sino un checkpoint de investigacion para reproducir o continuar un experimento de aprendizaje por imitacion sobre agentes. Su relevancia es acotada: sirve a quienes quieran inspeccionar el efecto del ajuste en el paso 3.000 o reanudar el entrenamiento con el mismo estado. La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer denso), con 3.606.752.256 parametros y licencia Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el autor no lo confirma) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer denso de 3.606.752.256 parametros. El autor no documenta cambios arquitectonicos; se asume que la topologia es identica a la del modelo base y que el ajuste modifica unicamente los pesos. El checkpoint corresponde al paso 3.000 de un calendario de 9.976 pasos, con tamano de lote 4 (bs4) y brazo IL, dentro de la ejecucion srrwsillong del repositorio imagined-experience. El nombre del modelo y la etiqueta IL apuntan a aprendizaje por imitacion sobre trayectorias del entorno WebShop, aunque la model card no detalla la composicion del dataset ni el numero de tokens vistos.

No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Tampoco se especifica si el ajuste congela capas o entrena el modelo completo. El directorio resume/ del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esa informacion no se reproduce en la model card. Al ser un checkpoint intermedio, no debe considerarse una version final ni evaluada del modelo.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, segun el modelo base.
- Posible especializacion en tareas de agente dentro del entorno WebShop (seleccion de productos, navegacion de catalogo, compra), derivada del ajuste por imitacion, aunque no verificada en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base Llama 3.2 3B Instruct lo soporta, pero el ajuste puede haber alterado ese comportamiento.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Reproduccion de experimentos de aprendizaje por imitacion: cargar el checkpoint en el paso 3.000 y comparar su comportamiento con el modelo base y con checkpoints posteriores del mismo entrenamiento.
- Reanudacion del entrenamiento: usar los pesos junto con el estado del optimizador conservado en la maquina de entrenamiento y la configuracion de resume/ para continuar el calendario hasta el paso 9.976.
- Investigacion sobre agentes en WebShop: evaluar si el ajuste mejora la seleccion de productos y la finalizacion de compras frente al modelo base sin ajustar.
- Analisis de la evolucion del entrenamiento: inspeccionar como cambian las respuestas y las metricas del agente entre el paso 3.000 y checkpoints posteriores.
- Docencia y divulgacion: ilustrar el proceso de fine-tuning de un modelo de 3B para tareas de agente con un ejemplo reproducible y de bajo coste computacional.
- Pruebas de infraestructura de despliegue: validar pipelines de inferencia (vLLM, llama.cpp, TGI) con un checkpoint de 3B antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB.
- Cuantizacion a 8 bits: alrededor de 3,6 GB de pesos; a 4 bits: alrededor de 1,8 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 (RTX 3060 Ti, RTX 3070, RTX 4060 Ti) y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.606.752.256 | 128.000 tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.800.000.000 aprox. | 128.000 tokens | MIT | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento publicados para este checkpoint que permitan comparar calidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 9.976), no una version final; su calidad no ha sido evaluada ni validada por el autor.
- No se publican datos de evaluacion, benchmarks ni ejemplos de uso; no hay evidencia de que el ajuste mejore al modelo base.
- Solo se publican los pesos: sin el estado del optimizador ni la configuracion de resume/, no es posible reanudar el entrenamiento de forma exacta.
- Riesgo de alucinacion y sesgos heredados de Llama 3.2 3B Instruct, agravado por la falta de evaluacion especifica.
- Idiomas soportados no documentados; no se recomienda su uso en produccion multilingue sin validacion previa.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta, que incluyen restricciones y obligaciones de atribucion.
- El nombre del modelo sugiere una especializacion en WebShop; fuera de ese entorno, su comportamiento puede degradarse respecto al modelo base.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.3000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
