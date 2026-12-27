# Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix

## Resumen

Wan2.2 UMT5 for Tenstorrent Tensix es un paquete de pesos del codificador de texto UMT5 extraido de Wan-AI/Wan2.2-TI2V-5B-Diffusers, preparado por Xylolabs para su ejecucion en aceleradores Tensix (Wormhole y Blackhole) de Tenstorrent. No se trata de un modelo de generacion de video completo, sino de un componente concreto del pipeline texto-a-video: el text encoder que convierte las instrucciones textuales en embeddings que alimentan el modelo de difusion.

El repositorio distribuye unicamente los pesos del text encoder en formato BF16/FP32 (11,36 GB en la carpeta `text-encoder-bf16/`) junto con un cargador (`load_components.py`) y la configuracion necesaria para adaptarlo a la arquitectura Tensix. El objetivo es permitir que el pipeline de Wan2.2 TI2V-5B pueda ejecutarse sobre hardware Tenstorrent, una alternativa no-GPU a las soluciones habituales basadas en NVIDIA.

Es relevante ahora porque amplia el ecosistema de inferencia de modelos generativos de video hacia aceleradores especializados (NPU) distintos de CUDA, y porque Wan2.2 es una familia reciente de modelos texto-a-video de 5B parametros con licencia Apache 2.0, lo que facilita la experimentacion en produccion y en investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo UMT5 (extraido de Wan2.2-TI2V-5B-Diffusers) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (no se documentan cuantizaciones de menor precision) |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP32), con cargador `load_components.py` para Tensix |

## Arquitectura y entrenamiento

El componente corresponde al codificador de texto UMT5 (UniMax T5) que forma parte del pipeline de Wan2.2 TI2V-5B. UMT5 es un transformer encoder basado en T5 con tokenizador multilingue, usado para mapear la instruccion en lenguaje natural a embeddings que condicionan el proceso de difusion del modelo de video. Los pesos publicados son los del text encoder original de Wan, adaptados al formato y a las convenciones matriciales (NK, con transposicion del operando derecho) que exige el backend Tensix.

No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni procesos de RLHF/DPO. Tampoco se describen innovaciones tecnicas propias de Xylolabs mas alla del empaquetado de pesos, el cargador modular y la adaptacion de convenciones matriciales; el trabajo de Xylolabs se centra en la portabilidad a Tenstorrent Tensix (Wormhole, Blackhole), no en el entrenamiento del modelo.

## Capacidades

- Codificacion de texto multilingue a embeddings para condicionar generacion de video (texto-a-video) dentro del pipeline Wan2.2 TI2V-5B.
- Carga modular por chunks: el cargador `iter_component` permite transmitir solo las primeras 4.096 filas de la matriz de embeddings, lo que facilita la carga por streaming.
- Compatibilidad con el formato tensorial NK y transposicion de operando derecho requerida por Tensix.
- Integracion con PyTorch y safetensors para inspeccion y carga de pesos.
- No se documentan capacidades de generacion de texto autonomo, tool calling, agentes, vision ni audio: es un componente de codificacion de texto, no un LLM generalista.

## Casos de uso

- Ejecucion de texto-a-video sobre hardware Tenstorrent: sirve como text encoder dentro del pipeline Wan2.2 TI2V-5B cuando el despliegue se realiza en NPU Tensix (Wormhole/Blackhole) en lugar de GPU NVIDIA.
- Validacion de portabilidad de modelos generativos: permite comprobar que los pesos UMT5 originales se cargan y producen embeddings coherentes tras la adaptacion NK, como paso previo a la integracion completa del pipeline.
- Investigacion sobre aceleradores no-CUDA: util para experimentos que comparan el rendimiento y la precision del text encoder en Tensix frente a integraciones en GPU.
- Desarrollo de adaptadores personalizados: el cargador expone iteradores de chunks, lo que permite construir cargadores ad hoc que concatenen embeddings en orden de filas y aporten arquitectura y tokenizador propios.
- Pruebas de streaming de pesos: el ejemplo de quickstart limita la lectura a las primeras 4.096 filas, util para validar carga incrementada en entornos con memoria limitada.
- Integracion en pipelines de inferencia de video en produccion: como eslabon de un sistema mas amplio, alimenta embeddings de texto multilingues para la generacion de clips a partir de prompts en distintos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad, latencia ni throughput; ademas, al tratarse de un componente de codificacion de texto, las evaluaciones tipicas de texto-a-video no son directamente aplicables al paquete por si solo.

## Requisitos de hardware

- VRAM/ memoria de acelerador: el repo ocupa 11,36 GB en BF16/FP32. El tamaño exacto de memoria necesaria para inferencia no esta documentado.
- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Wormhole y Blackhole, segun la model card.
- GPU consumer: no es el destino previsto; no se documenta compatibilidad ni requisitos con GPUs NVIDIA/AMD.
- Opciones de despliegue: carga con PyTorch y safetensors mediante `load_components.py`, usando el cargador `iter_component` y streaming por chunks. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2 UMT5 for Tenstorrent Tensix (este repo) | Text encoder UMT5 empaquetado para Tensix | no disponible | no disponible | Apache 2.0 | Hugging Face, 51 descargas, 0 likes |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | Pipeline completo texto-a-video (5B) | 5B (pipeline completo) | no disponible | Apache 2.0 | Hugging Face (base model) |
| google/umt5-xxl | Text encoder UMT5 original | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible; no hay datos de rendimiento ni de parametros del text encoder empaquetado.

## Limitaciones y advertencias

- Es un componente, no un modelo autonomo: no genera video ni texto por si mismo; requiere el resto del pipeline Wan2.2 TI2V-5B y un tokenizador y arquitectura compatibles.
- No se documentan sesgos conocidos, pero al ser un encoder UMT5 hereda los sesgos del modelo base y de sus datos de entrenamiento, no descritos aqui.
- Riesgo de alucinacion: no aplica directamente a la generacion de texto, pero los embeddings producidos condicionan la fidelidad del video generado.
- Dependencia de convenciones matriciales Nk y transposicion del operando derecho: una implementacion incorrecta del adaptador puede producir resultados erroneos.
- Restricciones de licencia: Apache 2.0 (compatible con uso comercial), pero deben respetarse las notas de licencia de Wan (`UPSTREAM_LICENSE_NOTE.txt`) y `NOTICE` con atribuciones a Wan y Google UMT5.
- El proyecto es una comunidad independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent.
- No hay benchmarks publicados que permitan garantizar la equivalencia numerica con el text encoder original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/wan2.2-ti2v-5b-tenstorrent-tensix/
- Repositorio tenstorrent/tt-metal: https://github.com/tenstorrent/tt-metal
- Modelo base Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Release original de Google UMT5: https://huggingface.co/google/umt5-xxl
- Repositorio del cargador tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
