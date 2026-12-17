# Xylolabs/Unlimited-SVG-Tenstorrent-Tensix

## Resumen

Unlimited-SVG-Tenstorrent-Tensix es una cuantizacion del modelo base baidu/Unlimited-SVG (commit `b6398465`) preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix mediante la pila tt-metal y TT-NN. El repositorio contiene pesos en safetensors con formato bfloat8_b de bloque (block-floating-point), de modo que las matrices lineales del decodificador caen de forma bit-exacta sobre la rejilla numerica de `ttnn.bfloat8_b`, mientras que las capas de normalizacion y los embeddings permanecen en bf16. El pipeline declarado es text-generation.

La relevancia de esta publicacion es de infraestructura mas que de modelado: permite desplegar un modelo de generacion de texto de Baidu en hardware Tenstorrent (Wormhole/Blackhole) sin reconvertir pesos en tiempo de ejecucion, algo que hasta ahora requeria herramientas externas de calibracion y cuantizacion. El autor reporta una fidelidad media de KL de 0,033672 frente a la referencia en BF16 y un Top-1 del 88,99 % en la evaluacion de calibracion.

No se dispone de datos sobre arquitectura interna, numero de parametros, longitud de contexto ni idiomas del modelo base en la informacion proporcionada; el tamano del repositorio es de 6,7 GB y la carpeta empaquetada `bfp8/` ocupa 4,232 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base baidu/Unlimited-SVG, commit `b6398465`); pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat8_b (block-floating-point, 8 bits) en capas lineales del decodificador; bf16 en normas y embeddings |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas bit-exactas sobre la rejilla `ttnn.bfloat8_b` / `ttnn.bfloat4_b`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base baidu/Unlimited-SVG (tipo de transformer, numero de capas, dimensiones ocultas ni regimen de entrenamiento). Lo que si se documenta es el proceso de cuantizacion aplicado por Xylolabs: cuantizacion post-entrenamiento con GPTQ y correccion de error tipo OBS (Optimal Brain Surgeon) sobre las matrices lineales del decodificador, forzando que los pesos resultantes coincidan exactamente con los valores representables en `ttnn.bfloat8_b` o `ttnn.bfloat4_b`. Las normas y los embeddings se mantienen en bf16 para preservar la precision en las operaciones sensibles.

El resultado se empaqueta como safetensors cargables directamente con `transformers` o con TT-NN, sin necesidad de recalibrar en el dispositivo. La carpeta publicada (`bfp8/`) declara una divergencia media de 0,033672 en KL respecto al modelo BF16 y un Top-1 del 88,99 %, metricas que el autor usa para justificar que la perdida de calidad es acotada. No se detalla el conjunto de calibracion ni el numero de muestras empleadas.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Ejecucion nativa en aceleradores Tenstorrent Tensix via tt-metal y TT-NN, con pesos prealineados a la rejilla `bfloat8_b`.
- Carga directa con `transformers` para inspeccion o ejecucion en GPU/CPU convencional.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta `bfp8/` con `tensix-runner` para servir generacion de texto en Wormhole o Blackhole sin pasar por un pipeline de cuantizacion propio, aprovechando que los pesos ya estan en la rejilla `ttnn.bfloat8_b`.
- Sustitucion de un checkpoint BF16 en inferencia con restriccion de memoria: la carpeta empaquetada ocupa 4,232 GB frente a los 6,7 GB del repositorio completo, lo que reduce la huella de memoria del decodificador con una degradacion declarada de 0,033672 en KL.
- Evaluacion comparativa de fidelidad de cuantizacion: usar el par BF16/BFP8 para medir el impacto de block-floating-point en tareas de generacion, con Top-1 del 88,99 % como referencia de partida.
- Integracion en pipelines con `transformers`: al ser safetensors estandar, el checkpoint puede cargarse en entornos Python existentes para pruebas de regresion antes de mover la carga a Tenstorrent.
- Reproduccion de experimentos de GPTQ/OBS: el repositorio enlaza `tensix-bfp-gptq`, por lo que sirve como referencia para replicar el metodo de cuantizacion sobre otros modelos base.
- Prototipado de inferencia en entornos de investigacion con aceleradores no-GPU: permite validar flujos de generacion de texto en hardware alternativo sin reescribir el codigo de carga del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,033672 |
| Top-1 | 88,99 % |
| Tamano empaquetado (`bfp8/`) | 4,232 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la carpeta `bfp8/` empaquetada ocupa 4,232 GB, por lo que la huella en memoria del decodificador sera del orden de esa cifra mas las normas y embeddings en bf16.
- GPU recomendadas: no disponible; el destino principal son aceleradores Tenstorrent Tensix (Wormhole/Blackhole), no GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el checkpoint es safetensors y puede cargarse con `transformers`, pero no se documenta el soporte de `bfloat8_b` en CUDA.
- Opciones de despliegue: TT-NN / tt-metal mediante `tensix-runner`; `transformers` para carga generica; `tensix-bfp-gptq` para el flujo de cuantizacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Unlimited-SVG-Tenstorrent-Tensix | no disponible | no disponible | bfloat8_b (block-floating-point) | MIT | Tenstorrent Tensix |
| baidu/Unlimited-SVG (base) | no disponible | no disponible | BF16 | no disponible | GPU/CPU generico |
| Otras cuantizaciones de Unlimited-SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- La licencia MIT del repositorio de cuantizacion no implica necesariamente que el modelo base baidu/Unlimited-SVG tenga la misma licencia; conviene verificar las condiciones del modelo original antes de uso comercial.
- La cuantizacion introduce una divergencia medible (KL 0,033672, Top-1 88,99 %); no es una copia exacta del BF16.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de uso en produccion ni de validacion por terceros.
- No se especifica el conjunto de calibracion ni el numero de muestras, lo que limita la reproducibilidad de las metricas declaradas.
- El soporte de `bfloat8_b` fuera de TT-NN no esta confirmado; en `transformers` sobre GPU puede requerir conversion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Unlimited-SVG-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de ejecucion: https://github.com/XylolabsInc/tensix-runner
