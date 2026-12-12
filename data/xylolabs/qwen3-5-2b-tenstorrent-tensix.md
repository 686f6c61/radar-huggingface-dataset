# Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix

## Resumen

Qwen3.5-2B-Tenstorrent-Tensix es una version cuantizada del modelo multimodal Qwen/Qwen3.5-2B, publicada por Xylolabs y optimizada para su ejecucion sobre aceleradores NPU de Tenstorrent con arquitectura Tensix (Wormhole y Blackhole). El modelo base lo desarrolla el equipo Qwen de Alibaba, y esta variante aplica una cuantizacion de punto flotante por bloques (block-floating-point, formato bfloat4_b) sobre las capas DeltaNet, de atencion y MLP, manteniendo el resto de pesos en bf16 o float32.

El objetivo es permitir desplegar un modelo de 2B parametros con capacidades de imagen-texto en hardware de inferencia de bajo consumo de Tenstorrent, un ecosistema alternativo a las GPU tradicionales. La cuantizacion a 4 bits por bloque reduce el espacio de pesos a 2,6 GB en el repositorio, con una divergencia media de KL de 0,0577 frente a la referencia en BF16, lo que da una idea cuantitativa de la perdida de fidelidad introducida.

La relevancia actual radica en que demuestra una ruta practica de cuantizacion para NPUs Tensix mediante el pipeline tensix-bfp-gptq y el runtime tensix-runner, con licencia Apache 2.0 heredada del modelo base. Al tratarse de un artefacto de despliegue mas que de un modelo entrenado desde cero, su interes es principalmente de infraestructura: comprobar como se comporta Qwen3.5-2B bajo compresion BFP4 en silicio Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen3.5-2B (con capas DeltaNet, atencion y MLP); pesos empaquetados como tiles Tensix |
| Parametros totales | 2B (heredados del modelo base Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b con block-floating-point) en DeltaNet, atencion y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado como tiles Tensix (tensix_pack.json, quant4.json); descomprimible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B pertenece a la familia Qwen3.5, orientada a agentes multimodales nativos, e incorpora capas DeltaNet junto con mecanismos de atencion y MLP convencionales. Esta variante no reentrena el modelo: aplica una cuantizacion post-entrenamiento de punto flotante por bloques (BFP4) sobre las capas DeltaNet, de atencion y MLP, dejando el resto de tensores en bf16 o float32. El resultado se almacena como bytes de tiles Tensix, un formato especifico de la NPU que debe cargarse mediante el runtime tensix-runner.

La innovacion tecnica principal es el pipeline tensix-bfp-gptq, que produce pesos empaquetados directamente consumibles por TT-NN y permite desempaquetarlos a un checkpoint bf16 compatible con Transformers. El autor reporta una divergencia media de KL de 0,0577 respecto a la referencia BF16, metrica que cuantifica la degradacion introducida por la cuantizacion. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-2B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con entrada multimodal.
- Soporte de conversaciones multi-turno.
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos declarados.
- Inferencia optimizada para NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tensix-runner.
- Posibilidad de desempaquetar a bf16 para su uso con Transformers en GPU convencionales.
- Soporte de tool calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar el modelo en aceleradores Wormhole o Blackhole para tareas de generacion texto-imagen sin depender de GPU NVIDIA, usando tensix-runner como runtime.
- Prototipado de pipelines multimodales en entornos de bajo consumo: al ocupar 2,6 GB empaquetado, encaja en escenarios con restricciones de memoria y energia sobre NPU.
- Evaluacion de cuantizacion BFP4: servir como referencia para medir el impacto de la compresion a 4 bits comparando la divergencia KL frente a la version bf16.
- Investigacion en formatos de pesos para NPU: estudiar el empaquetado en tiles Tensix y el desempaquetado a bf16 para integrar modelos en cadenas de herramientas propias.
- Asistentes conversacionales ligeros en ingles o coreano: usar el modelo para tareas de dialogo de dominio acotado donde el tamano de 2B sea suficiente.
- Descripcion de imagenes y respuesta a preguntas visuales: aprovechar el pipeline image-text-to-text para tareas de captioning o VQA en despliegues sobre Tensix.
- Banco de pruebas de portabilidad: validar el flujo download, run y unpack del ecosistema Xylolabs antes de migrar modelos de mayor tamano.

## Benchmarks y rendimiento

La informacion disponible solo incluye la metrica de fidelidad de cuantizacion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 | 0,0577 |
| Tamano empaquetado (bfp4-packed) | 2,600 GB |

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta sobre NPU Tensix. El repositorio empaquetado ocupa 2,6 GB.
- GPU recomendadas: no disponible para esta variante; el modelo esta pensado para NPUs Tenstorrent Wormhole y Blackhole.
- Compatibilidad con GPU de consumo: no confirmada para el formato empaquetado; el desempaquetado a bf16 podria ejecutarse en GPU convencionales, pero no se especifican requisitos.
- Opciones de despliegue: tensix-runner (version e4361257 o posterior) para NPU; desempaquetado a bf16 con tensix_bfp.packed para Transformers.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix | 2B | no disponible | BFP4 | Apache 2.0 | NPU Tenstorrent Tensix |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | bf16 | Apache 2.0 | GPU/CPU convencionales |
| Otras variantes cuantizadas de Qwen3.5-2B | 2B | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa con alternativas de la misma categoria (modelos de 2B multimodales) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0577 frente a BF16, lo que implica cierta perdida de fidelidad en las respuestas.
- El modelo solo declara soporte para ingles y coreano; el rendimiento en castellano no esta garantizado.
- Requiere hardware Tenstorrent Tensix y el runtime tensix-runner (e4361257 o posterior); no es un artefacto listo para GPU convencionales sin desempaquetado previo.
- El formato empaquetado en tiles Tensix es especifico del ecosistema y no es directamente cargable por Transformers.
- Riesgo de alucinacion inherente a modelos de 2B parametros, no cuantificado en la informacion disponible.
- Sesgos conocidos del modelo base no documentados en la informacion proporcionada.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene revisar el NOTICE por los cambios introducidos respecto al modelo base.
- El repositorio tiene pocas descargas (100) y ningun like, por lo que su validacion por la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3.5-2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
