# Xylolabs/Mistral-7B-Instruct-v0.3-tt-model

## Resumen

Mistral-7B-Instruct-v0.3-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo Mistral-7B-Instruct-v0.3 de Mistral AI sobre un único chip Tenstorrent Blackhole (P150). No se trata de un modelo nuevo ni de un fine-tuning adicional: es un bundle de configuracion, codigo de inferencia y pesos cuantizados en formato bfp8 (bloque de punto flotante de 8 bits) pensados para el hardware Tensix de Tenstorrent.

El modelo base, Mistral-7B-Instruct-v0.3, es un transformer decoder-only de 7.240 millones de parametros con una ventana de contexto de 32.768 tokens, entrenado para seguir instrucciones y con soporte de function calling. La propuesta de Xylolabs es relevante para equipos que quieren ejecutar un LLM instructivo de calidad reconocida sobre aceleradores no-GPU, concretamente en la plataforma Quietbox 2 equipada con Blackhole.

El repositorio se publico el 20 de diciembre de 2026 y se actualizo el 27 de diciembre de 2026. El bundle de codigo y los pesos estan bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GQA, RoPE, SwiGLU) segun modelo base Mistral-7B-Instruct-v0.3 |
| Parametros totales | 7.240 millones (heredados del modelo base) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | bfp8 (block floating point de 8 bits, formato bfp8-packed) |
| Idiomas soportados | no disponible en la ficha; el modelo base soporta principalmente ingles y otros idiomas europeos |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | bfp8-packed para Tenstorrent Blackhole; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Mistral-7B-Instruct-v0.3, un transformer denso de 7.240 millones de parametros con Grouped Query Attention, RoPE y activacion SwiGLU, contexto de 32.768 tokens y vocabulario ampliado que habilita function calling nativo. El entrenamiento original incluye preentrenamiento sobre corpus multilingues seguido de ajuste de instrucciones; Mistral AI no publica el numero exacto de tokens de entrenamiento ni la composicion del dataset en la informacion disponible.

Este repositorio concreto no reentrena el modelo. Xylolabs aplica una cuantizacion bfp8 (Tensix bfp-gptq segun el nombre del proyecto upstream) para adaptar los pesos al formato nativo de los nucleos Tensix del chip Blackhole. La inferencia se sirve a traves de `tt-model` (tt-model-manager de Tenstorrent) usando `tensix-runner` y `tensix-kernels` de Xylolabs; la primera ejecucion compila los kernels TT-NN, y los arranques posteriores tardan aproximadamente 87 segundos en 4 hilos de un Ryzen 9 9950X. El servidor expone una API compatible con OpenAI chat completions, procesa una generacion cada vez y aplica la plantilla de instruccion Mistral almacenada en el checkpoint.

## Capacidades

- Generacion de texto instructiva en formato chat (plantilla Mistral Instruct).
- Razonamiento basico y matematicas elementales (la propia model card propone `What is 17 * 24?` como comprobacion).
- Soporte de function calling / tool calling heredado de Mistral-7B-Instruct-v0.3; en la ultima version del bundle se normalizan los resultados de herramientas al formato del modelo.
- Compatible con flujos de agentes de codigo mediante el prompt de arranque rapido descrito en la model card (ejecucion guiada por `tt-model`).
- Generacion unipeticion consecutiva (sin batching concurrente en el servidor actual).
- Capacidades multilingues: no disponible como lista explicita en la model card; heredadas del modelo base.

## Casos de uso

- Inferencia local sobre hardware Tenstorrent Blackhole (Quietbox 2): ejecutar un LLM instructivo de 7B sin depender de GPU NVIDIA, usando el chip Tensix como acelerador.
- Prototipos de asistentes de codigo con tool calling: gracias al soporte de function calling del modelo base y a la API compatible con OpenAI, se puede conectar a agentes existentes cambiando la URL base del cliente.
- Servicios de chat internos de baja concurrencia: el servidor procesa una generacion a la vez, lo que encaja en entornos departamentales o demos con carga moderada.
- Evaluacion de cuantizacion bfp8: util para comparar calidad de bfp8 frente a FP16/BF16 en tareas de generacion y razonamiento sobre el mismo peso base.
- Integracion en pipelines de desarrollo con `tt-model`: permite probar prompts y plantillas Mistral en un entorno reproducible gestionado por tt-model-manager.
- Educacion e investigacion en arquitecturas aceleradoras: sirve como caso de estudio del pipeline TT-NN, compilacion de kernels y empaquetado de modelos para Blackhole.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de tokens por segundo, latencia por token ni evaluaciones estandar (MMLU, HumanEval, GSM8K) para la variante bfp8. Unica metrica declarada: el arranque tras compilacion de kernels tarda aproximadamente 87 segundos en 4 hilos de CPU Ryzen 9 9950X.

## Requisitos de hardware

- Acelerador requerido: un chip Tenstorrent Blackhole (P150), tipicamente en configuracion Quietbox 2.
- Host: x86-64 con Linux; se ha probado con Ryzen 9 9950X (4 hilos para la carga).
- Software: TT-NN 0.83.0 y SFPI 7.96.0 instalados por `install.sh`; `tt-model-manager` para pull y serve.
- VRAM/DRAM de GPU: no aplica; no hay soporte para GPU NVIDIA/AMD en este bundle.
- Opciones de despliegue: `tt-model pull` y `tt-model serve` (puerto por defecto 20000); API compatible OpenAI. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Capacidad concurrente: una generacion cada vez segun la model card.
- Throughput y latencia por token: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-tt-model | 7.240M | 32.768 | Tenstorrent Blackhole (bfp8) | Apache-2.0 | Hugging Face (Xylolabs) |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.240M | 32.768 | GPU NVIDIA/AMD o CPU (safetensors) | Apache-2.0 | Hugging Face (oficial) |
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | 7.240M | 32.768 | Tenstorrent Blackhole (bfp8-packed) | Apache-2.0 | Hugging Face (Xylolabs) |
| Mistral-7B-Instruct-v0.3 en GGUF | 7.240M | 32.768 | CPU/GPU consumer via llama.cpp | Apache-2.0 | Hugging Face (comunidad) |

El bundle de Xylolabs es esencialmente un envoltorio de despliegue del mismo peso base. La diferencia clave frente al repositorio oficial y las versiones GGUF es el hardware destino y el formato de cuantizacion: bfp8 para Tensix en lugar de FP16/BF16 o cuantizaciones enteras de llama.cpp.

## Limitaciones y advertencias

- Proyecto comunitario independiente: la model card indica explicitamente que no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Limitacion de hardware estricta: solo funciona con chip Blackhole, x86-64 y Linux; no hay despliegue portable a GPU convencional.
- Carga secuencial: el servidor atiende una generacion cada vez, sin batching concurrente; inadecuado para alta concurrencia.
- Cuantizacion bfp8: puede introducir degradacion de calidad frente a los pesos FP16 originales; no hay evaluaciones publicadas que cuantifiquen la perdida.
- Riesgo de alucinacion: inherente a un LLM de 7B con ajuste de instrucciones; el modelo no dispone de mecanismos publicados de verificacion.
- Idiomas: la ficha no declara la lista de idiomas soportados; el modelo base se centra en ingles y lenguas europeas.
- Licencia Apache-2.0 permitida para uso comercial, sin restricciones adicionales declaradas en este bundle.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Dependencia de versiones fijadas: TT-NN 0.83.0, SFPI 7.96.0 y commits concretos de tensix-runner y tensix-kernels; actualizaciones pueden romper la reproducibilidad.

## Enlaces

- Hugging Face (bundle tt-model): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-tt-model
- Hugging Face (pesos bfp8-packed): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/tree/b664fed664e181bb77927cdf6782918b6cdfd73c/bfp8-packed
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- tt-model-manager (Tenstorrent): https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
