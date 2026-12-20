# vwdubb/DaisyRose-27B-Basalt

## Resumen

DaisyRose-27B-Basalt es un pack de inferencia en formato `.basalt` (23,7 GB) que empaqueta una cuantizacion NVFP4 del modelo DaisyRose-27B (base RadixArk/DaisyRose-27B), un fine-tune RL de Qwen3.8-27B denso. Lo publica el usuario vwdubb para el motor de inferencia jesdga95/basalt, y no guarda relacion con RadixArk ni con los autores de Basalt. El modelo base conserva la arquitectura `qwen3_5`: 64 capas con atencion hibrida 3:1 entre Gated DeltaNet y atencion completa, ventana de contexto de 262.144 tokens, encoder de vision y cabeza MTP.

El pack integra en un unico fichero el tokenizador, los pesos en GGUF (21,2 GiB) con planos NVFP4 en MLP y head, codigos FP8 de GDN y atencion sin modificar, embeddings en BF16, normas en F32, la capa MTP en Q8_0, el tower de vision en BF16 y un drafter de bloques DFlash2 (z-lab/Qwen3.8-27B-DFlash2) para decodificacion especulativa. Su relevancia practica es que permite servir un modelo de 27B con vision y contexto completo de 262.144 tokens en una maquina de memoria unificada de 128 GB (verificado en DGX Spark), usando KV cache int8 a 33 KiB por posicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido `qwen3_5`: 64 capas, 3:1 Gated DeltaNet / atencion completa; incluye cabeza MTP y encoder de vision |
| Parametros totales | 27B (denominacion del modelo; no se detalla el desglose) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (MLP y head), FP8 (codigos GDN y atencion), BF16 (embeddings y tower de vision), F32 (normas), Q8_0 (capa MTP); KV cache int8 opcional a 33 KiB/posicion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propio con 9 secciones; incluye GGUF de 21,2 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `qwen3_5` en variante densa de 27B y 64 capas, con una proporcion 3:1 entre capas Gated DeltaNet (atencion lineal por estado recurrente) y capas de atencion completa. Incluye una cabeza MTP (multi-token prediction) y un encoder de vision independiente. El fine-tune de RadixArk es exclusivamente de RL y mantiene intactos arquitectura, tokenizador, plantilla de chat, encoder de vision y cabeza MTP; no se han publicado detalles sobre el dataset, el numero de tokens ni el algoritmo de RL en la informacion disponible.

El pack anade dos piezas tecnicas destacables. Primero, la cuantizacion NVFP4 generada con Model Optimizer en modo `MIXED_PRECISION`, donde los parametros `A_log` y `dt_bias` de GDN ya estaban en BF16 y la conversion al contenedor Basalt es bit a bit, sin parches de tipo. Segundo, un drafter de bloques DFlash2 (z-lab/Qwen3.8-27B-DFlash2) para decodificacion especulativa, activado por defecto con ventana de 16 tokens (`--spec`). El drafter se entreno sobre estados ocultos del modelo base, por lo que la tasa de aceptacion puede ser algo menor en este fine-tune RL, aunque la salida final es exacta porque el modelo objetivo verifica cada borrador.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo de razonamiento configurable (el autor recomienda `xhigh`, valor por defecto de la plantilla).
- Comprension de imagenes mediante el encoder de vision incluido en el pack (secciones `vision/mmproj` y `vision/text_vocab` en BF16).
- Ventana de contexto muy larga: 262.144 tokens, viable en memoria unificada con KV cache int8.
- Decodificacion especulativa integrada (DFlash2) para reducir latencia en generacion autoregresiva.
- Prediccion multi-token mediante la cabeza MTP conservada del modelo base.
- Capacidades de codigo y matematicas: no se documentan explicitamente en la informacion disponible, aunque son habituales en la familia Qwen3.8.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentos largos con imagenes: el modelo puede procesar contratos, informes tecnicos o articulos de cientos de miles de tokens junto con figuras y capturas, gracias a la ventana de 262.144 tokens y al tower de vision integrado en el mismo pack.
- Asistente de codigo sobre repositorios completos: con contexto de 262.144 tokens es posible cargar arboles de proyecto extensos y mantener conversaciones multi-turno sin truncar, siempre que se valide el rendimiento real en tareas de codigo.
- Despliegue en estaciones de trabajo de memoria unificada: el pack esta verificado en DGX Spark (128 GB), donde los pesos de ~16 GiB mas drafter y tower de vision dejan margen para el KV cache int8; encaja en entornos de desarrollo locales con aceleracion GPU.
- Razonamiento de alta profundidad en modo `xhigh`: adecuado para tareas de planificacion, analisis de casos limite o resolucion de problemas donde interesa una cadena de razonamiento extensa antes de responder.
- Servicio de inferencia de baja latencia con decodificacion especulativa: el drafter DFlash2 activado por defecto acelera la generacion en el motor Basalt, util en aplicaciones interactivas con requisitos de tiempo de respuesta.
- Pipeline de evaluacion comparativa de cuantizaciones: al ser una conversion bit a bit de un checkpoint NVFP4, sirve para medir el impacto de NVFP4 y del drafter frente al modelo en BF16 en tareas propias.
- Procesamiento multimodal por lotes: clasificacion o resumen de imagenes acompanadas de texto extenso en un unico modelo, sin necesidad de orquestar un VLM separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pesos de aproximadamente 16 GiB en el contenedor Basalt (GGUF de 21,2 GiB en disco), mas drafter DFlash2 y tower de vision; el KV cache int8 consume 33 KiB por posicion, de modo que el contexto completo de 262.144 tokens requiere del orden de 8,6 GiB adicionales.
- GPU recomendadas: el autor verifica el servicio en DGX Spark (128 GB de memoria unificada). No se indican modelos concretos de GPU dedicada; por tamano, cabria esperar compatibilidad con GPUs de 24 GB o superiores en cuantizaciones reducidas, pero no esta documentado.
- Cabe en GPU de consumo: no disponible; el pack esta pensado para el motor Basalt con soporte NVFP4, lo que limita el hardware compatible.
- Opciones de despliegue: motor jesdga95/basalt version 0.9.0 o superior (`basalt serve --model DaisyRose-27B-NVFP4.basalt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificacion especulativa con DFlash2 (ventana por defecto de 16) esta pensada para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DaisyRose-27B-Basalt | 27B denso | 262.144 | `.basalt` (NVFP4) | Apache-2.0 | Pack para motor Basalt con vision y drafter DFlash2 |
| RadixArk/DaisyRose-27B-NVFP4 | 27B denso | 262.144 | NVFP4 (Model Optimizer) | Apache-2.0 | Checkpoint origen del pack; sin drafter ni contenedor Basalt |
| z-lab/Qwen3.8-27B-DFlash2 | Drafter | No aplica | No disponible | No disponible | Drafter de bloques usado por el pack oficial de Qwen3.8-27B en Basalt |
| Qwen3.8-27B (base) | 27B denso | 262.144 | No disponible | No disponible | Modelo base de la familia; el pack oficial de Basalt existe segun la model card |

## Limitaciones y advertencias

- El pack no es oficial: lo publica vwdubb y no tiene afiliacion con RadixArk ni con los autores de Basalt; la reproducibilidad depende de la version v0.9.0 del conversor.
- Requiere el motor Basalt 0.9.0 o superior; el formato `.basalt` no es portable a otros runtimes sin reconversion.
- El drafter DFlash2 se entreno sobre estados ocultos del modelo base, no del fine-tune RL, por lo que la tasa de aceptacion especulativa puede ser inferior; la exactitud de la salida no se ve afectada.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de alucinacion en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del drafter por separado.
- El uso de NVFP4 implica hardware con soporte para ese formato; en GPUs sin soporte nativo el rendimiento puede degradarse o no ser viable.
- El modelo esta orientado a razonamiento con esfuerzo `xhigh` por defecto, lo que incrementa el consumo de tokens y la latencia en aplicaciones interactivas si no se ajusta la configuracion de muestreo (temperatura 1.0, top_p 0.95, top_k 20 recomendados).
- El contexto completo de 262.144 tokens solo es practico con KV cache int8 y memoria suficiente; sin cuantizar el KV cache los requisitos crecen de forma significativa.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/DaisyRose-27B-Basalt
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/DaisyRose-27B-NVFP4
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
