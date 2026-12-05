# Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix

## Resumen

Wan2.2-TI2V-5B-Tenstorrent-Tensix es una redistribucion parcial de los pesos del codificador de texto UMT5 pertenecientes al modelo de generacion de video Wan2.2-TI2V-5B de Wan-AI, preparada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El repositorio no contiene el pipeline completo de video: se omiten el DiT (Diffusion Transformer), el VAE y el resto de componentes, y solo se publican los pesos del text-encoder en `text-encoder-bf16/`, con un total de 11,36 GB en BF16/FP32.

Se trata, por tanto, de un artefacto de componentes de modelo (tag `model-components`) orientado a integracion en inferencia sobre hardware Tensix, no de un modelo autónomo listo para generar video. La relevancia actual reside en que permite portar la fase de codificacion de prompts del pipeline Wan2.2 a NPUs de Tenstorrent, un paso necesario para desplegar text-to-video en hardware alternativo a GPU sin reentrenar el codificador.

La licencia es Apache 2.0, heredada tanto del bundle Wan fijado como del release original de Google UMT5, e incluye ficheros `NOTICE` y `UPSTREAM_LICENSE_NOTE.txt` que documentan procedencia y cambios. El loader de Xylolabs (`load_components.py`) se distribuye bajo Apache 2.0 en `CODE_LICENSE`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UMT5 (text encoder del pipeline Wan2.2-TI2V-5B); DiT y VAE omitidos |
| Parametros totales | no disponible (solo se publican pesos del text-encoder; 11,36 GB en BF16/FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (no se documentan otras) |
| Idiomas soportados | multilingue (UMT5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga via PyTorch y `load_components.py`) |

## Arquitectura y entrenamiento

El componente publicado corresponde al codificador de texto UMT5 del modelo base Wan-AI/Wan2.2-TI2V-5B-Diffusers, un transformer encoder multilingue derivado del release de Google UMT5. El repositorio no describe el proceso de entrenamiento del modelo original ni aporta datos sobre tokens, composicion del dataset o etapas de alineacion (RLHF/DPO); esa informacion debe consultarse en la model card del modelo base Wan2.2 y en la de google/umt5-xxl.

La innovacion tecnica del artefacto es de empaquetado y despliegue: los pesos se organizan en chunks de embedding accesibles mediante `iter_component(folder, "embedding.000000")`, de modo que un adaptador puede concatenar los fragmentos en orden de filas y cargar solo las primeras 4.096 filas de embedding de forma streaming. El adaptador debe respetar la convencion de matrices NK con transposicion del operando derecho y aportar la arquitectura y el tokenizer por separado. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni modos de pensamiento.

## Capacidades

- Codificacion de prompts de texto multilingues para el pipeline de generacion de video Wan2.2-TI2V-5B.
- Carga por streaming de subconjuntos de embeddings (por ejemplo, las primeras 4.096 filas) sin descargar el repositorio completo.
- Integracion en flujos de inferencia sobre NPU Tensix (Wormhole, Blackhole) mediante adaptador propio.
- Soporte de pesos en BF16 y FP32 para el componente de text-encoder.
- No incluye generacion de video por si mismo: el DiT y el VAE estan omitidos.
- No se documentan tool calling, function calling, capacidades de agente ni modo de razonamiento multi-paso.

## Casos de uso

- Portado del text-encoder de Wan2.2 a NPU Tenstorrent: usar `text-encoder-bf16/` junto con un adaptador que concatene chunks en orden de filas y respete la convencion NK para ejecutar la codificacion de prompts sobre Wormhole o Blackhole.
- Prototipado de pipelines text-to-video en hardware no-GPU: cargar solo el encoder en la NPU y mantener el DiT y el VAE en otro backend, reduciendo la dependencia de GPU para la fase de texto.
- Validacion de precision BF16 frente a FP32 en Tensix: comparar las salidas del encoder en ambos formatos para decidir el dtype de produccion en el pipeline completo.
- Carga selectiva en entornos con memoria limitada: usar el streaming de las primeras 4.096 filas de embedding para pruebas rápidas de tokenizacion y alineacion de indices sin descargar los 11,36 GB.
- Integracion en tooling interno de conversion: emplear `load_components.py` como referencia para escribir adaptadores equivalentes a otros componentes del bundle Wan.
- Auditoria de licencias y procedencia: reutilizar los ficheros `NOTICE` y `UPSTREAM_LICENSE_NOTE.txt` para documentar el uso de pesos derivados de Wan y UMT5 en productos bajo Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el componente ocupa 11,36 GB en disco (BF16/FP32); la memoria en NPU depende del adaptador y del subconjunto de embeddings cargado.
- NPU objetivo: Tenstorrent Tensix (Wormhole, Blackhole), segun la model card.
- GPU: no se documenta soporte GPU para este empaquetado concreto; el modelo base Wan2.2 puede ejecutarse en GPU, pero este repositorio solo publica el text-encoder preparado para Tensix.
- Cabe en consumer GPU: no aplica a este artefacto; el componente esta pensado para NPU Tensix.
- Despliegue: PyTorch y safetensors con `load_components.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix | Text-encoder UMT5 para Tensix | no disponible (11,36 GB) | no disponible | Apache 2.0 | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers | Pipeline text-to-video completo | no disponible | no disponible | Apache 2.0 | Hugging Face |
| google/umt5-xxl | Text encoder UMT5 | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a procedencia y licencia porque la informacion proporcionada no incluye parametros, contexto ni resultados de benchmarks de ninguno de los tres.

## Limitaciones y advertencias

- El repositorio no es un modelo autonomo: sin DiT, VAE, arquitectura y tokenizer no puede generar video.
- Requiere un adaptador externo que concatene chunks, respete la convencion NK y aporte tokenizer y arquitectura.
- Solo se documentan pesos en BF16/FP32; no hay versiones cuantizadas a 4 u 8 bits.
- No se publican datos de sesgos, alucinacion ni evaluacion multilingue del encoder.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse `NOTICE`, `UPSTREAM_LICENSE_NOTE.txt` y `CODE_LICENSE` y citarse los releases originales de Wan y Google UMT5.
- El repositorio fue renombrado el 2026-11-27 (antes Wan2.2-UMT5-Tenstorrent-Tensix-Components); enlaces antiguos pueden fallar.
- Sin descargas ni likes registrados en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- UMT5 original: https://huggingface.co/google/umt5-xxl
- Loader: https://huggingface.co/Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix/blob/main/text-encoder-bf16/load_components.py
- Licencia: https://huggingface.co/Xylolabs/Wan2.2-TI2V-5B-Tenstorrent-Tensix/blob/main/LICENSE
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Repositorio de codigo Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
