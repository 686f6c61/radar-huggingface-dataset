# SpaceB-Lab/Qwen3.5-9B-DFlash2

## Resumen

Qwen3.5-9B-DFlash2 es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por SpaceB-Lab. No es un modelo generativo autonomo: su funcion es proponer los siguientes tokens durante la inferencia del modelo objetivo Qwen/Qwen3.5-9B, que los verifica, de modo que cada token emitido procede del modelo grande y el borrador solo acelera la decodificacion. Se distribuye con licencia Apache-2.0 y pesos en safetensors BF16.

El modelo parte de z-lab/Qwen3.5-9B-DFlash y ha sido reconvertido a la arquitectura DFlash2 y reentrenado sobre respuestas generadas por Qwen/Qwen3.5-9B a partir de prompts propios. Su relevancia radica en que permite reducir la latencia de decodificacion de un modelo de 9B sin alterar la distribucion de salida, integrandose en el motor Splash.

Aunque la nomenclatura lo asocia a un modelo de 9B, el borrador tiene 1.470.621.184 parametros reales (segun safetensors) y 2,94 GB en BF16. La model card no documenta longitud de contexto del modelo objetivo, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo draft para decodificacion especulativa, layout DFlash2DraftModel (6 capas, hidden size 4096, FFN 12288, 32 cabezas de query y 8 de KV de 128 dimensiones, ventana deslizante de 2048 tokens) |
| Parametros totales | 1.470.621.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante interna de 2048 tokens en el borrador) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 2,94 GB) |

## Arquitectura y entrenamiento

El borrador emplea el layout `DFlash2DraftModel`, el mismo que carga el motor Splash (referencia incoai/Qwen3.8-27B-DFlash2). Consta de 6 capas con hidden size de 4096, FFN de 12288, 32 cabezas de query y 8 de KV de 128 dimensiones, y una ventana de atencion deslizante de 2048 tokens. Lee las capas 1, 5, 9, 13, 17, 21, 25 y 29 del modelo objetivo, es decir, consume representaciones intermedias de Qwen3.5-9B para condicionar sus propuestas.

El entrenamiento parte de los pesos de z-lab/Qwen3.5-9B-DFlash (revision 5fc3b3d474760f18c516db87d84c37edbfd3ede6), convertidos a DFlash2 y reentrenados sobre respuestas escritas por Qwen/Qwen3.5-9B a prompts propios del autor. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la propia decodificacion especulativa: el borrador propone varios tokens y el modelo objetivo los valida, garantizando que la salida final sea la del modelo grande.

## Capacidades

- Decodificacion especulativa: propone los siguientes tokens para que Qwen3.5-9B los verifique, acelerando la generacion sin modificar la distribucion de salida.
- Integracion con el motor Splash mediante el comando `splash serve` con `--draft-model`.
- Compatibilidad con Qwen/Qwen3.5-9B y sus fine-tunes, segun la model card.
- Lectura de activaciones intermedias de 8 capas del modelo objetivo (1, 5, 9, 13, 17, 21, 25 y 29).
- No es un modelo de chat ni de instrucciones: no genera respuestas de forma autonoma ni soporta tool calling por si mismo.
- Capacidades multilingues: no disponibles.
- No se documentan modos de razonamiento, vision ni audio.

## Casos de uso

- Aceleracion de inferencia de Qwen3.5-9B en produccion: desplegar el par modelo objetivo + borrador con Splash para reducir la latencia por token en servicios de generacion de texto.
- Servidores de chat de baja latencia: al validar el objetivo cada token propuesto, se mantiene la calidad del modelo grande mientras disminuye el tiempo de respuesta percibido.
- Fine-tunes de Qwen3.5-9B: la model card indica compatibilidad con variantes ajustadas, por lo que sirve para acelerar dominios especializados derivados del mismo modelo base.
- Despliegue en GPU de consumo: con 2,94 GB en BF16, el borrador anade una huella de memoria moderada sobre el modelo objetivo, lo que facilita su uso en entornos con VRAM limitada frente a alternativas de mayor tamano.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: permite medir la tasa de aceptacion de tokens y el speedup frente a la decodificacion autoregresiva estandar en Qwen3.5-9B.
- Pipelines de generacion por lotes: en cargas con muchos tokens de salida, el ahorro por token se acumula y mejora el throughput agregado del servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de aceptacion de tokens, speedup medido ni comparaciones con otros borradores.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,94 GB adicionales en BF16 para el borrador, que se suman a la memoria del modelo objetivo Qwen3.5-9B y a la cache KV.
- GPU recomendadas: no especificadas en la informacion disponible; el requisito real lo marca el modelo objetivo.
- GPU de consumo: el borrador por si solo cabe en cualquier GPU consumer con mas de 3 GB libres, pero el conjunto con Qwen3.5-9B depende de la cuantizacion del objetivo.
- Despliegue: motor Splash, con soporte para Qwen3.5-9B en el pull request incoai/splash#1083. Requiere el modelo objetivo en formato GGUF mediante `--model-dir` y el borrador en safetensors mediante `--draft-model`.
- Latencia y throughput: no disponibles; no se publican mediciones de speedup ni de tasa de aceptacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpaceB-Lab/Qwen3.5-9B-DFlash2 | 1.470.621.184 | no disponible (ventana interna de 2048) | Borrador especulativo para Qwen3.5-9B | Apache-2.0 | Hugging Face, via Splash |
| z-lab/Qwen3.5-9B-DFlash | no disponible | no disponible | Borrador especulativo (modelo de partida) | Apache-2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Borrador DFlash2 para Qwen3.8-27B | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa entre estos borradores.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto a Qwen3.5-9B y el motor Splash; no puede usarse para generacion directa.
- Requiere una build especifica de Splash (pull request incoai/splash#1083), que puede no estar fusionada ni ser estable.
- La model card no documenta sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del ingles; los sesgos heredados del modelo objetivo no se mitigan en el borrador.
- La ventana deslizante interna de 2048 tokens limita el contexto que el borrador observa; el contexto maximo efectivo del conjunto no se especifica.
- No se publican tasas de aceptacion ni speedup, por lo que el beneficio real en produccion debe medirse antes de adoptarlo.
- Aunque la licencia es Apache-2.0, el uso comercial del conjunto depende tambien de la licencia y condiciones del modelo objetivo Qwen3.5-9B y de los terminos de Splash.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceB-Lab/Qwen3.5-9B-DFlash2
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-9B-DFlash
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia de layout DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Pull request de Splash: https://github.com/incoai/splash/pull/1083
