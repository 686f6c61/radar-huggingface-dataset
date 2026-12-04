# pranil00/ONIX-h2o-danube2-1.8b-base-GGUF

## Resumen

ONIX-h2o-danube2-1.8b-base-GGUF es una cuantizacion en formato GGUF (Q5_K_M) del modelo base h2o-danube2-1.8b-base, publicado por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversion de pesos del modelo original de H2O.ai a un formato optimizado para inferencia en CPU y GPU de consumo mediante llama.cpp y Ollama.

El modelo subyacente, h2o-danube2-1.8b-base, es un transformer decoder-only de aproximadamente 1.830 millones de parametros desarrollado por H2O.ai, disenado para generacion de texto y como base para fine-tuning. Esta version cuantizada reduce el peso de los pesos a 1,21 GB (frente a los aproximadamente 3,6 GB en FP16), lo que permite ejecutarlo en hardware muy modesto.

La relevancia de esta ficha es acotada: el repositorio no aporta informacion sobre el entrenamiento del modelo original, no documenta idiomas soportados y no incluye resultados de benchmarks. Su interes practico reside en ofrecer una via sencilla de desplegar un modelo de 1.8B en local con Ollama o llama.cpp, no en capacidades de vanguardia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base h2o-danube2-1.8b-base) |
| Parametros totales | 1.831.201.280 (1,83B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (unica disponible en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base usa safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo original h2o-danube2-1.8b-base de H2O.ai, un transformer decoder-only de 1,83B parametros. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base; esos datos deberian consultarse en la model card de h2oai/h2o-danube2-1.8b-base.

La unica innovacion tecnica documentada en este repositorio es la conversion de pesos a GGUF con cuantizacion Q5_K_M, realizada segun el autor "en Apple Silicon Metal" y verificada mediante llama.cpp. El resultado es un fichero de 1,21 GB que preserva la estructura de tensores del modelo original en precision reducida (5 bits por peso en la mayoria de tensores, con mezcla de precisiones segun el esquema K-quant).

## Capacidades

- Generacion de texto autoregresiva (modelo "base", no ajustado por instrucciones).
- Continuacion de prompts y completado de texto libre.
- Base para fine-tuning posterior sobre tareas especificas.
- Compatible con endpoints y con el ecosistema llama.cpp / Ollama.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Al ser un modelo base sin alineamiento, no cabe esperar comportamiento conversacional fiable sin ajuste adicional.

## Casos de uso

- Prototipado local de generacion de texto: permite probar un modelo de 1,8B en un portatil con Ollama (`ollama run pranil00/ONIX-h2o-danube2-1.8b-base-GGUF`) sin necesidad de GPU dedicada.
- Fine-tuning como base: al ser un modelo base pequeno, sirve como punto de partida para ajuste supervisado en tareas de dominio (clasificacion, extraccion, resumen) con coste computacional bajo.
- Relleno y autocompletado en editores: su tamano reducido permite inferencia de baja latencia en CPU para sugerencias de texto cortas.
- Experimentacion educativa: util para estudiar el flujo de cuantizacion GGUF y el despliegue con llama.cpp en entornos docentes.
- Generacion de datos sinteticos a pequena escala: puede producir borradores de texto que luego se filtran o corrigen con un modelo mayor.
- Pruebas de integracion en pipelines CI: verificar que un servicio de inferencia basado en llama.cpp funciona correctamente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,5-2 GB con la cuantizacion Q5_K_M (fichero de 1,21 GB mas overhead de contexto y runtime).
- Cabe en GPU de consumo muy basicas (por ejemplo, GTX 1650 de 4 GB, RTX 3050 de 8 GB) e incluso en CPU con suficiente RAM.
- GPU recomendadas para mayor throughput: RTX 3060/4060 o superiores; no requiere A100 ni H100.
- Despliegue: llama.cpp (`llama-cli`), Ollama, y cualquier runtime compatible con GGUF (koboldcpp, LM Studio). vLLM y TGI no consumen GGUF de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia interactiva en CPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-h2o-danube2-1.8b-base-GGUF (este) | 1,83B | no disponible | Apache 2.0 | GGUF Q5_K_M | Cuantizacion de comunidad, sin benchmarks |
| h2oai/h2o-danube2-1.8b-base | 1,83B | no disponible | Apache 2.0 | safetensors | Modelo original de H2O.ai |
| Modelos ~1-2B de otras familias (p. ej. TinyLlama, Qwen2-1.5B) | ~1-2B | variable | variable | safetensors/GGUF | Alternativas de tamano similar; datos concretos no disponibles en esta ficha |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue ordenes de forma fiable ni mantiene conversaciones coherentes sin fine-tuning.
- Riesgo elevado de alucinacion y de texto incoherente en contextos largos, agravado por el tamano reducido.
- No hay informacion sobre sesgos; al desconocerse la composicion del dataset de entrenamiento, no pueden evaluarse.
- Idiomas soportados no documentados; el rendimiento en castellano es incierto.
- Longitud de contexto no disponible; no debe asumirse una ventana amplia.
- Repositorio de comunidad con 0 descargas y 0 likes: no hay evidencia de uso ni validacion independiente mas alla de la verificacion declarada por el autor.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero conviene verificar los terminos en la model card original de H2O.ai.
- La cuantizacion Q5_K_M introduce perdida de precision respecto al modelo en FP16; no se han publicado evaluaciones de la degradacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-h2o-danube2-1.8b-base-GGUF
- Modelo base: https://huggingface.co/h2oai/h2o-danube2-1.8b-base
- llama.cpp (runtime GGUF): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
