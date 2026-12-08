# Xylolabs/granite-4.2-30b-Tensix-BFP4

## Resumen

Granite-4.2-30b-Tensix-BFP4 es una cuantizacion del modelo ibm-granite/granite-4.2-30b realizada por Xylolabs, optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una distribucion de pesos reempaquetados en formato block floating point de 4 bits (bfloat4_b) para las capas de atencion y MLP, manteniendo el resto en bf16. El resultado es un checkpoint de 17,651 GB empaquetado frente a los 58,6 GB del repositorio completo, con una divergencia media de KL de 0,09391 respecto a BF16 sobre 16.216 posiciones de texto en ingles y coreano.

El modelo base, desarrollado por IBM, es un transformer denso de 29.276.770.304 parametros (aproximadamente 29,3 mil millones) orientado a generacion de texto, con soporte declarado para doce idiomas: ingles, aleman, espanol, frances, japones, portugues, arabe, checo, italiano, coreano, neerlandes y chino. La licencia es Apache 2.0 tanto para el modelo base como para esta cuantizacion.

Su relevancia actual radica en que permite ejecutar un modelo de casi 30 mil millones de parametros en hardware de inferencia alternativo a las GPU, reduciendo el peso en memoria aproximadamente a un tercio del original. Esta pensado para desarrolladores que despliegan sobre aceleradores Tenstorrent mediante tt-metal, ttnn y tt-forge, no para inferencia convencional en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base granite-4.2-30b); cuantizacion block floating point para Tensix |
| Parametros totales | 29.276.770.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP; resto en bf16); referencia comparativa Q4_K_M |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta bfp4/, con quant4.json e index de safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de IBM con 29,3 mil millones de parametros. Esta distribucion no entrena el modelo desde cero: aplica una cuantizacion post-entrenamiento de tipo block floating point (BFP4) sobre los pesos del modelo base. Segun la model card, las capas de atencion y MLP se almacenan en bfloat4_b, mientras que el resto de tensores permanece en bf16. El repositorio incluye utilidades para empaquetar y verificar las matrices en la NPU (pack_tensix.py y verify_grid.py), asi como un fichero quant4.json que describe el formato por capa.

La innovacion tecnica principal es el empaquetado nativo para el formato de tile de Tensix (ttnn.TILE_LAYOUT) y la verificacion de ida y vuelta contra los valores originales en float. La evaluacion de calidad se realiza mediante divergencia KL frente a BF16 sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, con y sin plantilla de chat, fijando un limite de KL media de 1,5 veces la referencia Q4_K_M. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO).

## Capacidades

- Generacion de texto en doce idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh).
- Inferencia cuantizada en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Compatibilidad con transformers para carga en bf16 con device_map automático.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones multi-turno.
- Empaquetado y verificacion de matrices en formato de tile de Tensix.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal. Permite servir un modelo de 29,3 mil millones de parametros en Wormhole o Blackhole con un peso empaquetado de 17,651 GB, liberando GPU para otras tareas y aprovechando el formato nativo bfloat4_b de la NPU.
- Investigacion en cuantizacion BFP4: el checkpoint sirve como referencia reproducible para estudiar el impacto de block floating point de 4 bits en un modelo grande, con metrica de KL documentada frente a BF16 y Q4_K_M.
- Generacion de texto multilingue en produccion: con soporte para doce idiomas, puede emplearse en pipelines de resumen, redaccion o traduccion asistida donde el hardware disponible sea Tensix.
- Chatbot de atencion al cliente: la plantilla de chat y el formato de conversacion permiten gestionar dialogos multi-turno; la ventana de contexto concreta no esta documentada en la informacion disponible.
- Evaluacion comparativa de precision: util para equipos que necesitan medir la degradacion real (KL media 0,09391) antes de adoptar cuantizacion de 4 bits en un modelo de casi 30 mil millones de parametros.
- Prototipado en hardware no-GPU: investigadores sin acceso a A100/H100 pueden experimentar con un modelo de esta escala sobre NPU Tenstorrent usando el flujo de empaquetado incluido.
- Verificacion de integridad de pesos: los scripts pack_tensix.py y verify_grid.py permiten auditar que el empaquetado en la NPU reproduce exactamente los valores originales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 17,651 GB |
| Tamano del repositorio completo | 58,6 GB |
| KL media frente a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat) |
| Limite de KL aceptado | 1,5 veces la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en memoria: aproximadamente 17,651 GB empaquetado en BFP4; la carga en transformers en bf16 requiere del orden de 58 GB, por lo que no cabe en GPU de consumo.
- GPU recomendadas para la ruta transformers: A100 80 GB, H100 80 GB o configuraciones multi-GPU con device_map automático.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; la ruta BFP4 esta pensada para NPU Tensix, no para GPU.
- Aceleradores objetivo: Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Opciones de despliegue: transformers (bf16), ttnn/tt-metal (BFP4 en Tensix). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| granite-4.2-30b-Tensix-BFP4 (este) | 29,3 B | no disponible | BFP4 + bf16 | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-4.2-30b | 29,3 B | no disponible | bf16 original | Apache 2.0 | GPU/CPU |
| Referencia Q4_K_M | 29,3 B | no disponible | 4 bits tipo GGUF | Apache 2.0 | CPU/GPU (llama.cpp) |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la model card; no se dispone de datos de rendimiento de tareas para establecer comparaciones cuantitativas con otras alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce degradacion medible: KL media de 0,09391 frente a BF16, aunque dentro del limite declarado de 1,5 veces Q4_K_M.
- El checkpoint esta disenado para NPU Tensix; su uso en GPU requiere cargar en bf16, con el coste de memoria asociado (del orden de 58 GB).
- No se documentan en la informacion disponible la longitud de contexto, el soporte de tool calling ni capacidades de agente.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; se heredan los del modelo base.
- La evaluacion de calidad se limita a ingles y coreano; el resto de idiomas declarados no tienen metrica de KL publicada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por los cambios introducidos respecto al modelo base.
- El repositorio ha sido renombrado (antes granite-4.2-30b-Tenstorrent-Tensix-BFP4) y los ficheros se han movido a bfp4/; scripts o rutas antiguas pueden fallar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
