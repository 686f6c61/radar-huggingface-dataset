# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Gemma 4 E2B es un modelo multimodal any-to-any desarrollado por Google (Gemma Team), publicado en 2026. Esta ficha concreta es una cuantizacion del modelo base realizada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El modelo original esta pensado para tareas de generacion de texto, razonamiento y procesamiento multimodal con un tamano compacto de aproximadamente 5.500 millones de parametros totales.

La relevancia de esta variante reside en su formato de pesos: utiliza block floating point (BFP4 y BFP8) en lugar de cuantizacion entera tradicional, un formato nativo de los tensores Tensix. Esto permite desplegar el modelo en hardware de inferencia de bajo consumo de Tenstorrent con perdida de calidad controlada y medida. El repositorio empaqueta dos variantes (bfp4 y bfp8) en carpetas separadas, con tamanos empaquetados de 6,778 GB y 7,556 GB respectivamente.

La model card es escueta en cuanto a capacidades, idiomas y datos de entrenamiento, por lo que buena parte de las especificaciones del modelo base no estan disponibles en la informacion proporcionada. Lo que si se documenta con rigor es el proceso de cuantizacion: la divergencia KL respecto a BF16 se mide sobre 8.176 posiciones de texto en ingles y coreano, con un limite de calidad fijado en 1,5 veces la KL de la referencia Q4_K_M de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal any-to-any (detalles no disponibles) |
| Parametros totales | 5.525.831.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b), BFP8 (atencion y MLP bfloat8_b), BF16, Q4_K_M (referencia) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json y pack_tensix.py para empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B, un modelo multimodal any-to-any de Google descrito en el informe tecnico arXiv:2607.02770. La informacion proporcionada no detalla la arquitectura interna (atencion, capas, mecanismo de mezcla de expertos o componentes multimodales), el volumen de tokens de entrenamiento ni el proceso de alineacion (RLHF/DPO). Tampoco se especifica si emplea innovaciones como decodificacion especulativa o atencion lineal.

Lo que si esta documentado es el proceso de cuantizacion post-entrenamiento realizado por Xylolabs. Se trata de un esquema de block floating point compatible con los tensores Tensix: en la variante bfp4, las capas MLP se almacenan en bfloat4_b y la atencion en bfloat8_b, mientras que el resto de pesos permanece en bf16. En la variante bfp8, atencion y MLP usan bfloat8_b. El repositorio incluye scripts (`pack_tensix.py` y `verify_grid.py`) para empaquetar las matrices en el layout TILE de ttnn y verificar la ida y vuelta de los valores empaquetados contra los originales en float.

## Capacidades

- Generacion de texto autoregresiva: la model card indica explicitamente que se trata del modelo preentrenado, que continua texto y no dispone de plantilla de chat.
- Procesamiento multimodal any-to-any: el pipeline_tag del repositorio es any-to-any, aunque la model card no detalla que modalidades concretas cubre.
- Cuantizacion orientada a inferencia en NPU: los pesos estan preparados para ejecutarse en aceleradores Tenstorrent Tensix mediante ttnn.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion de calidad cubre ingles y coreano.
- Capacidades especiales (thinking mode, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: el caso de uso principal es desplegar Gemma 4 E2B sobre aceleradores Wormhole o Blackhole usando tt-metal/ttnn, aprovechando el formato BFP nativo de los tensores Tensix para reducir el uso de memoria y el ancho de banda.
- Continuacion de texto y generacion libre: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de completado de texto, generacion de borradores y experimentacion con prompts en bruto.
- Evaluacion de cuantizacion: la variante bfp4, con una KL media de 0,03708 frente a BF16, sirve para estudiar el compromiso entre tamano (6,778 GB) y fidelidad en pipelines de compresion de modelos.
- Prototipado en entornos con memoria limitada: la variante bfp8 (7,556 GB) ofrece una KL de 0,00151, muy cercana a BF16, y es adecuada cuando se necesita mayor fidelidad sin renunciar al formato Tensix.
- Investigacion en formatos block floating point: el repositorio incluye herramientas de empaquetado y verificacion que permiten reproducir y auditar el proceso de cuantizacion sobre matrices individuales.
- Integracion en pipelines de transformers: la model card muestra como cargar los pesos con AutoModelForCausalLM y AutoTokenizer en bfloat16 con device_map auto, lo que permite usarlos como referencia en CPU o GPU antes de portarlos a Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica reportada es la divergencia KL media respecto a BF16, medida sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,778 | 0,03708 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 7,556 | 0,00151 |
| BF16 | Referencia google/gemma-4-E2B | 9,29 | 0 |
| Q4_K_M | Referencia llama.cpp | 3,428 | 0,10733 |

El limite de calidad declarado es una KL media de 1,5 veces la de la referencia Q4_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano empaquetado es de 6,778 GB (bfp4) y 7,556 GB (bfp8), y la referencia BF16 ocupa 9,29 GB.
- GPU recomendadas: el destino principal no son GPU, sino aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Para la carga en transformers se usa device_map auto con dtype bfloat16.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada; el formato BFP esta pensado para Tensix, no para GPU convencionales.
- Opciones de despliegue: ttnn (tt-metal), tt-forge, transformers (carga en bf16) y llama.cpp solo como referencia de cuantizacion Q4_K_M.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP | 5.525.831.235 | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (149 descargas) |
| google/gemma-4-E2B | 5.525.831.235 | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) | 5.525.831.235 | no disponible | Cuantizacion entera 4 bits | Apache 2.0 | llama.cpp |

No se dispone de datos de rendimiento comparativo (benchmarks de tarea) para establecer diferencias de calidad mas alla de la KL reportada.

## Limitaciones y advertencias

- Es el modelo preentrenado: no tiene plantilla de chat ni alineacion conversacional, por lo que no debe usarse directamente como asistente sin ajuste adicional.
- La cuantizacion BFP4 introduce una divergencia medible (KL media 0,03708 frente a BF16); en tareas sensibles a la fidelidad conviene usar bfp8 (KL 0,00151) o BF16.
- La evaluacion de calidad se limita a texto en ingles y coreano; el comportamiento en castellano no esta medido.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial; conviene revisar el fichero NOTICE del repositorio para conocer los cambios respecto al modelo base.
- El despliegue esta condicionado al hardware Tenstorrent Tensix; el uso en GPU convencionales requiere cargar los pesos en bf16 y no aprovecha el formato BFP.
- El repositorio es reciente (creado en noviembre de 2026) y tiene pocas descargas, por lo que la madurez del ecosistema de herramientas asociado es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
