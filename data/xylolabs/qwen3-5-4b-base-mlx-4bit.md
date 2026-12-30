# Xylolabs/Qwen3.5-4B-Base-MLX-4bit

## Resumen

Qwen3.5-4B-Base-MLX-4bit es una cuantizacion en 4 bits, en formato MLX, del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs. Su proposito es ofrecer los pesos del modelo original en un formato optimizado para Apple silicon, de modo que pueda ejecutarse con `mlx-lm` sobre memoria unificada en equipos Mac con un tamanho de repositorio de 2,5 GB.

El modelo subyacente es un Qwen3.5 de 4B de parametros en su variante base (no instruida), con capacidad image-text-to-text declarada en la etiqueta de pipeline, y esta cuantizado a 4 bits por Xylolabs. Segun la model card, el objetivo de la publicacion es mantener la fidelidad respecto a la referencia BF16: frente al 8-bit de la misma casa (4,61 GB, KL de 0,00078 y 90,35% top-1), la version 4-bit ocupa 2,51 GB con una KL de 0,02990 en WikiText-2 y un top-1 del 90,35%.

Es relevante ahora porque aparece el 1 de diciembre de 2026 y su ultima actualizacion es del 30 de diciembre de 2026, con incorporacion de un drafter MTP de 8 bits de 140 MB para decodificacion especulativa en `oMLX >= 0.8.6rc1`, lo que permite acelerar la generacion en hardware Apple sin salir del ecosistema MLX. La licencia es Apache-2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base Qwen/Qwen3.5-4B-Base, familia Qwen3.5) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se debe inferir del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX), con variante hermana de 8-bit publicada por el mismo autor; drafter MTP de 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria: mlx); fichero adicional `model-mtp.safetensors` de 140 MB |

Otros datos: tamano del repositorio 2,5 GB; tipo de modelo base; etiqueta de pipeline image-text-to-text; descargas 401; likes 0.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: se conoce su denominacion (Qwen3.5-4B-Base), que pertenece a la familia Qwen3.5 de Alibaba y que el autor lo clasifica como `base-model`. La model card no proporciona datos sobre composicion del dataset, numero de tokens de entrenamiento, ni si hubo etapas de RLHF, DPO o instruccion; el modelo base no esta ajustado por instrucciones.

En lo que respecta a la cuantizacion, Xylolabs publica esta version en 4 bits para Apple silicon, ejecutable con `mlx-lm`. La parte tecnica destacable documentada es la decodificacion especulativa mediante MTP (multi-token prediction): el 20 de diciembre de 2026 se anadio un drafter `model-mtp.safetensors` de 140 MB con 29 tensores `language_model.mtp.*`, que se activa con `mtp_enabled = true` en `oMLX >= 0.8.6rc1`. La model card publica una evaluacion de fidelidad de la cuantizacion frente a la referencia BF16 en terminos de divergencia KL y acuerdo top-1 (ver benchmarks).

## Capacidades

- Generacion de texto autoregresiva a partir de un modelo base (sin ajuste de instrucciones), incluida la continuacion de prompts.
- Entrada de texto e imagen: la etiqueta de pipeline declarada es image-text-to-text.
- Conversacional por etiqueta, aunque al ser un modelo base el formato conversacional depende de la aplicacion.
- Decodificacion especulativa con MTP en `oMLX >= 0.8.6rc1` (drafter de 8 bits incluido).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, uso de agentes y razonamiento multi-paso: no documentados en la informacion proporcionada.
- Modo pensamiento o etiquetas think: no documentado.

## Casos de uso

- Inferencia local en Mac: ejecutar el modelo con `mlx_lm.generate` o mediante `omlx serve` sobre memoria unificada Apple, aprovechando el formato MLX y el peso reducido de 2,5 GB.
- Prototipado de aplicaciones image-text-to-text: usar el pipeline declarado para construir prototipos de descripcion o analisis de imagenes con generacion de texto en un entorno local.
- Investigacion en cuantizacion: reproducir los experimentos de fidelidad (KL y top-1 frente a BF16) comparando esta variante de 4 bits con la de 8 bits, con los CSV y graficas publicados por el autor.
- Evaluacion de decodificacion especulativa: medir el efecto del drafter MTP de 140 MB en `oMLX >= 0.8.6rc1` sobre la latencia de generacion con el modelo base.
- Fine-tuning experimental en Apple silicon: partir de un modelo base de 4B en formato MLX como punto de partida para tareas de continuacion de texto o ajuste especifico.
- Canalizacion para agentes de codigo: emplear el prompt de inicio rapido de la model card para que un agente de programacion configure `mlx-lm` y lance el modelo desde cero.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K y similares no aparecen).

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,51 GB | 0,02990 | 90,35 % | 0,03332 | 90,46 % |
| Xylolabs MLX 8-bit | 4,61 GB | 0,00078 | 97,77 % | 0,00078 | 98,19 % |

La model card enlaza un CSV completo de recursos (`accuracy-by-size.csv`) y un `BENCHMARKS.md` con las comparativas y graficas de KL y acuerdo top-1. La tabla de hardware de la model card recomienda esta variante de 4 bits para Apple silicon con 128, 256 y 512 GB de memoria unificada con 32K de contexto.

## Requisitos de hardware

- El repositorio ocupa 2,5 GB; la tabla del autor indica archivo de 4 bits de 2,5 GB para Apple silicon con 128, 256 o 512 GB de memoria unificada y 32K de contexto.
- El drafter MTP ocupa 140 MB adicionales y requiere `oMLX >= 0.8.6rc1`.
- GPU recomendadas: no disponibles en la informacion proporcionada; el despliegue documentado es sobre Apple silicon con MLX.
- Cabe en hardware de consumo: si, los pesos de 2,5 GB estan pensados para equipos Mac con memoria unificada; no se documentan requisitos para GPU NVIDIA/AMD.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), `oMLX` (`omlx serve --model-dir`) y la descarga con `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo menciona la decodificacion especulativa MTP como optimizacion sin cifras.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Cuantizacion | Contexto | Licencia | Notas |
|---|---:|---|---:|---|---|
| Xylolabs/Qwen3.5-4B-Base-MLX-4bit | 2,51 GB | 4-bit MLX | 32K | Apache-2.0 | KL 0,02990 en WikiText-2; 90,35 % top-1 |
| Xylolabs/Qwen3.5-4B-Base-MLX-8bit | 4,61 GB | 8-bit MLX | No disponible | Apache-2.0 | KL 0,00078; 97,77 % top-1 |
| Qwen/Qwen3.5-4B-Base (referencia BF16) | No disponible | BF16 | No disponible | Apache-2.0 | Referencia de fidelidad de las anteriores |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria fuera de la familia del propio autor y del modelo base.

## Limitaciones y advertencias

- Modelo base: no esta ajustado por instrucciones, por lo que no es adecuado como asistente conversacional sin ajuste o plantilla adecuada.
- Perdida de fidelidad por la cuantizacion a 4 bits: la divergencia KL frente a BF16 es de 0,02990 frente a 0,00078 en 8 bits, con un acuerdo top-1 del 90,35 % frente al 97,77 %.
- Idiomas soportados no documentados en la informacion disponible.
- No hay datos publicados de benchmarks de tareas estandar ni de comportamiento en tool calling, agentes o razonamiento multi-paso.
- El recuento de parametros no esta verificado; el tamano de pesos no debe usarse para inferir el numero de parametros ni la VRAM necesaria en otras plataformas.
- El despliegue documentado se limita a MLX/Apple silicon; las opciones en Linux/GPU no estan cubiertas.
- Licencia Apache-2.0, con los cambios respecto al modelo base listados en `NOTICE`, que conviene revisar antes de uso comercial.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; como modelo base, la responsabilidad de mitigacion recae en la aplicacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Variante de 8 bits del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio de assets de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros citados en la model card: `accuracy-by-size.csv`, `BENCHMARKS.md`, `NOTICE`
