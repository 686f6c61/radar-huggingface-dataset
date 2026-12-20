# Xylolabs/Mistral-7B-Instruct-v0.3-tt-model

## Resumen

Mistral-7B-Instruct-v0.3-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base mistralai/Mistral-7B-Instruct-v0.3 sobre un unico chip Tenstorrent Blackhole. No es un modelo entrenado desde cero, sino una distribucion empaquetada con pesos en formato bfp8 (block floating point de 8 bits) y las herramientas necesarias para servirlo mediante el gestor tt-model de Tenstorrent.

El modelo subyacente es un transformer decoder-only de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens, ajustado con instrucciones para seguir conversaciones, usar herramientas y generar codigo. La relevancia de este paquete concreto reside en que traslada esa carga de trabajo a aceleradores Blackhole de Tenstorrent, una alternativa a las GPU convencionales, mediante cuantizacion bfp8 y kernels especificos del chip.

La ficha se centra en los datos disponibles en la model card y en las etiquetas del repositorio; cualquier dato no documentado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.000 millones (7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el modelo base) |
| Tipos de cuantizacion | bfp8 (block floating point 8 bits), empaquetado en bfp8-packed |
| Idiomas soportados | no disponible en la model card (el modelo base es multilingue: ingles, frances, italiano, aleman, espanol) |
| Licencia | Apache-2.0 (tanto el codigo del bundle como los pesos) |
| Formato de pesos | bfp8-packed, distribuido mediante tt-model-manager (no GGUF ni safetensors estandar) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo Mistral-7B-Instruct-v0.3: un transformer decoder-only con atencion de ventana deslizante, normalizacion RMSNorm, activacion SwiGLU y tokenizador SentencePiece con vocabulario ampliado respecto a versiones anteriores. Fue entrenado por Mistral AI con datos de texto multilingues y posteriormente ajustado con instrucciones (SFT y preferencias), lo que le permite seguir el formato de chat Mistral y usar herramientas.

Sobre esa base, Xylolabs construye un bundle de despliegue para Tenstorrent Blackhole. El paquete incluye pesos cuantizados en bfp8 empaquetado, un servidor que formatea mensajes OpenAI chat con la plantilla Mistral del checkpoint y un launcher basado en tensix-runner y tensix-kernels. El repositorio indica que el servidor procesa una generacion cada vez, sin batching concurrente documentado. No se documentan detalles adicionales de entrenamiento, datos ni innovaciones tecnicas propias del bundle.

## Capacidades

- Generacion de texto en formato conversacional siguiendo la plantilla Mistral instruct.
- Razonamiento basico y resolucion de problemas matematicos sencillos (la model card incluye un ejemplo de comprobacion con "What is 17 * 24?").
- Generacion de codigo y explicaciones tecnicas, heredadas del modelo base.
- Soporte de tool calling y function calling segun la model card del modelo base.
- Capacidades multilingues segun el modelo base (no detalladas en esta ficha).
- Servicio mediante API compatible con mensajes de chat OpenAI a traves de tt-model serve.
- Despliegue en un unico chip Blackhole con pesos bfp8.

## Casos de uso

- Inferencia local en aceleradores Tenstorrent: el paquete permite servir Mistral-7B-Instruct sobre un chip Blackhole sin GPU, util en entornos con hardware Tenstorrent disponible.
- Asistentes conversacionales autoalojados: el servidor expone una API de chat compatible con el formato OpenAI, lo que facilita integrarlo en aplicaciones internas con la plantilla Mistral ya configurada.
- Generacion de codigo en pipelines internos: el modelo base mantiene capacidades de programacion y tool calling, adecuadas para tareas de autocompletado y refactorizacion acotadas.
- Prototipos de agentes de un solo hilo: al procesar una generacion cada vez, encaja en flujos secuenciales donde no se requiere batching concurrente.
- Evaluacion de hardware Blackhole: el ejemplo `tt-model check --no-tools "What is 17 * 24?"` sirve como prueba rapida de puesta en marcha y verificacion del entorno.
- Investigacion sobre cuantizacion bfp8: el bundle permite medir el comportamiento de Mistral-7B-Instruct con pesos bfp8 en Blackhole frente a otras cuantizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Un chip Tenstorrent Blackhole (el paquete esta orientado a Blackhole, con referencias a P150 y QuietBox2 en las etiquetas).
- Plataforma x86-64 con Linux; el script install.sh configura TT-NN 0.83.0 y SFPI 7.96.0.
- Pesos en bfp8-packed, lo que reduce el espacio respecto a fp16, aunque no se documenta la VRAM ni la memoria exacta requerida.
- No cabe en GPU consumer ni en GPU convencionales: el formato y los kernels son especificos de Tenstorrent.
- Despliegue mediante tt-model (tt-model pull y tt-model serve) con tensix-runner y tensix-kernels.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-Instruct-v0.3-tt-model (este) | 7B | 32.768 tokens | bfp8-packed, chip Blackhole | Apache-2.0 | Hugging Face, via tt-model |
| mistralai/Mistral-7B-Instruct-v0.3 | 7B | 32.768 tokens | safetensors, GPU/CPU | Apache-2.0 | Hugging Face |
| Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix | 7B | 32.768 tokens | pesos Tensix (bfp8-packed referenciado) | Apache-2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes no esta documentada en la informacion disponible.

## Limitaciones y advertencias

- El servidor procesa una generacion cada vez; no se documenta soporte de batching concurrente, lo que limita el throughput en produccion.
- Dependencia estricta de hardware Tenstorrent Blackhole y de versiones concretas de software (TT-NN 0.83.0, SFPI 7.96.0); no es portable a GPU sin reconvertir pesos.
- Los pesos estan en bfp8-packed, formato no estandar; herramientas habituales como llama.cpp, vLLM u Ollama no los consumen directamente.
- Riesgo de alucinacion y sesgos propios de un modelo de 7B ajustado con instrucciones; no se documentan evaluaciones de seguridad en esta ficha.
- Idiomas soportados no detallados en la model card; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache-2.0 permite uso comercial, pero el bundle depende de componentes de terceros (tt-model-manager, tensix-runner, tensix-kernels) cuyas condiciones deben revisarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-tt-model
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Pesos Tensix de referencia: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tenstorrent-Tensix/tree/b664fed664e181bb77927cdf6782918b6cdfd73c/bfp8-packed
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eabf478dc37db5707bebb437646cad58eba2d7b6
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/be7b4e29f02362d2dd1900a6bf79036f4742c750
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
