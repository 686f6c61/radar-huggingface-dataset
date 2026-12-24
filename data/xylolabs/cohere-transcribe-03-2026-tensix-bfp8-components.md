# Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components

## Resumen

Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components es una distribucion preparada de pesos del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-03-2026, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es una publicacion de los pesos por componentes del reconocedor original, reorganizados en el formato que consumen los operadores del NPU y empaquetados en safetensors.

El repo contiene unicamente la carpeta `components-bfp8/` (4,23 GB), con el frontend, 48 capas de encoder, 8 capas de decoder y la cabeza de prediccion. Los operandos se reparten asi: 494 operandos BFP8 cuyos valores exactos se almacenan en BF16, 1.258 operandos nativos en BF16 y 135 operandos estaticos en FP32. El identificador de repository corresponde a un snapshot cuantizado del modelo base y esta etiquetado para coreano e ingles con pipeline de automatic-speech-recognition.

Su relevancia actual es la portabilidad del modelo original hacia hardware alternativo: permite validar y desplegar un ASR encoder-decoder de buena profundidad (48+8 capas) sobre Tensix sin depender de GPUs de NVIDIA o AMD, y sirve como referencia para construir adaptadores de inferencia. El uso requiere un adaptador de integracion que respete el layout y la preparacion de cada operando (incluido el escalado de query plegado y la normalizacion por lotes), junto con `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (48 capas de encoder, 8 de decoder, frontend y head); pesos por componentes para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (valores exactos almacenados en BF16), BF16 nativo, FP32 para operandos estaticos |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La distribucion sigue la arquitectura del modelo base CohereLabs/cohere-transcribe-03-2026: un reconocedor automatico del habla encoder-decoder con frontend de extraccion de caracteristicas, 48 capas de encoder, 8 capas de decoder y cabeza de salida. Los pesos se han descompuesto en 1.752 operandos (494 BFP8, 1.258 BF16 nativos y 135 estaticos FP32) que reproducen el comportamiento numerico del modelo original bajo el esquema de precision por bloques de Tensix.

No se ha publicado informacion sobre el dataset de entrenamiento, el numero de tokens de audio, ni tecnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones de inferencia (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible. La unica preparacion documentada es la cuantizacion a BFP8 y la conservacion del layout original, con escalado de query plegado y normalizacion por lotes.

## Capacidades

- Reconocimiento automatico del habla en coreano e ingles, con salida de texto a partir de audio.
- Inferencia por componentes: permite cargar y ejecutar de forma individual capas del encoder (`iter_component(folder, "encoder_00")`) o del decoder.
- Precision mixta configurable segun operando: BFP8 para los operandos principales, BF16 y FP32 para operandos que requieren mayor rango dinamico.
- Compatible con el ecosistema PyTorch y safetensors para la carga de tensores.
- Soporte de descarga selectiva de ficheros mediante `hf download --include "components-bfp8/*"`.
- Pensado para ejecucion en Tenstorrent Tensix (Wormhole y Blackhole) mediante `tensix-runner`.
- No dispone de tool calling, modo de razonamiento, vision ni capacidades de audio generativo en la informacion disponible.

## Casos de uso

- Transcripcion de audio en coreano e ingles sobre hardware Tenstorrent: el modelo permite transcribir voz a texto en entornos con NPU Tensix, evitando depender de GPUs de NVIDIA para ASR.
- Validacion de portabilidad de modelos: sirve como referencia para comprobar que un encoder-decoder de 48+8 capas se ejecuta correctamente en Tensix y comparar la salida con la del modelo base en PyTorch.
- Prototipos de inferencia edge con NPU: al empaquetar los pesos en operandos BFP8/BF16/FP32 por capa, los desarrolladores pueden cargar solo las capas necesarias para pruebas aisladas de una capa del encoder o del decoder.
- Integracion en pipelines de subtitulado: configurar un servicio de subtitulos en coreano e ingles usando la salida del decoder y el frontend del modelo.
- Investigacion en cuantizacion BFP8: los 494 operandos BFP8 almacenados en BF16 permiten estudiar la perdida de precision frente al modelo original en cada capa.
- Desarrollo de adaptadores de inferencia personalizados: el codigo de carga `load_components.py` expone la API por la que un desarrollador debe implementar la preservacion de layout, escalado de query plegado y normalizacion por lotes.
- Benchmarking en hardware alternativo: permite medir latencia y throughput de un ASR de referencia en Tensix Blackhole o Wormhole para comparar con soluciones basadas en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto, ya que el objetivo es Tensix; el repo ocupa 4,2 GB en disco. Para cargar todos los operandos en memoria hace falta al menos 4,23 GB, y el modelo base no esta documentado aqui.
- GPU recomendadas: no es un modelo pensado para GPU; su ejecucion se documenta en Tenstorrent Tensix (Wormhole y Blackhole).
- Ejecucion en consumer GPU: no disponible en la informacion proporcionada.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) y el Model Zoo de Xylolabs; la carga se realiza con PyTorch y safetensors. No hay instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components | no disponible | no disponible | ko, en | Apache 2.0 | safetensors (componentes BFP8/BF16/FP32) |
| CohereLabs/cohere-transcribe-03-2026 | no disponible | no disponible | ko, en (segun etiquetas del repo) | Apache 2.0 | safetensors |
| Modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa de rendimiento frente a alternativas; el modelo base CohereLabs/cohere-transcribe-03-2026 es la referencia directa y la unica conocida.

## Limitaciones y advertencias

- Es un paquete de pesos por componentes y no un modelo autocontenido: requiere un adaptador de integracion que preserve el layout de cada operando, el escalado de query plegado y la normalizacion por lotes. Su uso directo con `transformers` o `pipeline` no esta documentado.
- Solo cubre coreano e ingles; el rendimiento en otros idiomas no disponible.
- Es un snapshot cuantizado del modelo base; puede haber desviaciones numericas respecto al original, especialmente en los operandos BFP8.
- Riesgo de alucinacion relevante: al ser un modelo encoder-decoder generativo de texto a partir de audio, puede producir transcripciones incorrectas en audio ruidoso o con habla no soportada.
- No se ha documentado sesgo por acento, genero o hablantes no nativos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `CODE_LICENSE` para las condiciones del cargador.
- El repositorio es un proyecto comunitario independiente de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a sus titulares.
- Repositorio con 26 descargas y 1 like: la adopcion es muy baja, por lo que la documentacion y el soporte comunitario son limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Cohere-Transcribe-03-2026-Tensix-BFP8-Components
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/cohere-transcribe-03-2026-tenstorrent-tensix/
- Repositorio de inferencia `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP8/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
