# typhoon-ai/typhoon-ocr2-2b-eagle3

## Resumen

Typhoon OCR V2 2B EAGLE-3 es una cabeza borrador (draft head) opcional para el modelo de OCR y parseo de documentos Typhoon OCR V2 2B, desarrollada por Typhoon AI (SCB 10X). No es un modelo autonomo: se ejecuta siempre junto al modelo base para acelerar la generacion de texto mediante decodificacion especulativa en vLLM. En cada paso propone los siguientes 3 tokens, que el modelo base verifica en una sola pasada forward.

La relevancia practica esta en el ahorro de coste y latencia en pipelines de digitalizacion documental: en las pruebas del autor, la generacion pasa de 1 token por paso a unos 3,5, con una aceleracion de entre 1,9 y 2,6 veces segun la carga, manteniendo la precision practicamente intacta sobre MDPBench (320 paginas en ingles y tailandes).

El repositorio contiene unicamente los pesos de la cabeza borrador (641.498.880 parametros en safetensors, bfloat16, 1,3 GB). La arquitectura es una capa transformer que lee estados ocultos de las capas 2, 12 y 21 del modelo base, con un vocabulario de borrador de los 32.000 tokens mas frecuentes. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-3 draft head: una capa transformer que lee estados ocultos de las capas 2, 12 y 21 del modelo base |
| Parametros totales | 641.498.880 (cabeza borrador; no incluye el modelo base Typhoon OCR V2 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (configuracion recomendada de vLLM para el modelo base) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), con config.json y config.py para vLLM |
| Libreria | vLLM (probado con vLLM 0.33.0) |
| Modelo base | typhoon-ai/typhoon-ocr2-2b |
| Tokens de borrador por paso | 3 (num_speculative_tokens: 3) |
| Tamano del repo | 1,3 GB |
| Descargas | 213 |

## Arquitectura y entrenamiento

La cabeza borrador sigue el metodo EAGLE-3 y se entreno con la libreria `speculators` (entrenamiento online). Consta de una unica capa transformer que consume los estados ocultos de las capas 2, 12 y 21 de Typhoon OCR V2 2B y predice sobre un vocabulario de borrador restringido a los 32.000 tokens mas frecuentes. En cada paso propone 3 tokens que el modelo base valida en una sola pasada forward.

El entrenamiento uso 20.000 imagenes de pagina y prompts muestreados de los datos de SFT y GRPO de Typhoon OCR V2, con peso extra en parseo JSON de pagina completa y en paginas en tailandes. Las respuestas se generaron con el propio Typhoon OCR V2 2B en decodificacion greedy, de modo que la cabeza aprende a predecir las salidas del modelo base; tras filtrar salidas en bucle o vacias quedaron 19.543 conversaciones. Se entrenaron 5 epocas con learning rate 1e-4, secuencias de hasta 16.384 tokens y una sola GPU H100. Sobre conversaciones reservadas, el primer, segundo y tercer token propuesto son correctos el 92 %, 84 % y 76 % de las veces respectivamente.

## Capacidades

- Aceleracion de la decodificacion de Typhoon OCR V2 2B mediante decodificacion especulativa EAGLE-3 en vLLM.
- Propuesta de 3 tokens por paso con validacion por el modelo base; en promedio salen 3,5 tokens por paso y se acepta el 82 % de los tokens propuestos.
- No aporta capacidades propias de OCR, vision ni generacion: hereda todas las del modelo base (parseo de documentos, salida JSON, texto en ingles y tailandes).
- No soporta tool calling, agentes ni modo thinking de forma autonoma; el modo thinking se desactiva en la configuracion recomendada (`enable_thinking: false`).
- No funciona con Transformers, llama.cpp (GGUF), Ollama ni MLX.

## Casos de uso

- Digitalizacion masiva de documentos en produccion: procesar lotes de paginas escaneadas con vLLM y la cabeza borrador reduce el tiempo de generacion entre 1,9 y 2,6 veces, lo que abarata el coste por pagina en pipelines de ingestion documental.
- Extraccion de JSON de pagina completa: el entrenamiento dio peso extra al parseo JSON completo, por lo que la aceleracion es especialmente util en flujos que emiten estructuras JSON largas por cada pagina.
- Procesamiento de documentos en tailandes e ingles: el modelo base cubre ambos idiomas y la cabeza se entreno con enfasis en paginas tailandesas, adecuado para back offices bilingues.
- Servicio de OCR con latencia baja en GPU H100: con un unico request a la vez se pasa de 380 a 962 tokens/s, util para APIs interactivas de extraccion de texto.
- Procesamiento por lotes de gran volumen: en MDPBench, 320 paginas en lotes de hasta 200 pasan de 149 s a 57 s, adecuado para tareas nocturnas de digitalizacion.
- Reduccion de coste en despliegues con GPU no saturada: la ganancia es mayor cuando la GPU no esta plenamente cargada, por lo que encaja en servicios con carga moderada o variable.

## Benchmarks y rendimiento

Datos publicados por el autor (vLLM 0.33.0, modo compilado por defecto, una GPU H100, decodificacion greedy, 3 tokens de borrador):

| Escenario | Sin cabeza borrador | Con cabeza borrador | Aceleracion |
|---|---:|---:|---:|
| 30 paginas, un request a la vez | 380 tokens/s | 962 tokens/s | 2,5x |
| 30 paginas, 16 requests simultaneos | 1.297 tokens/s | 2.403 tokens/s | 1,9x |
| MDPBench, 320 paginas en lotes de hasta 200 | 149 s | 57 s | 2,6x (aproximado, ejecuciones en dias distintos) |

Precision en MDPBench (320 paginas en ingles y tailandes):

| MDPBench | Sin cabeza borrador | Con cabeza borrador | Cambio (intervalo 95 %) |
|---|---:|---:|---:|
| Global | 79,8 | 79,5 | -0,3 (-1,2 a +0,6) |
| Paginas en ingles | 78,5 | 77,7 | -0,8 (-2,0 a +0,1) |
| Paginas en tailandes | 81,1 | 81,3 | +0,2 (-1,1 a +1,7) |
| Paginas con bucles de repeticion | 2 | 2 | sin cambio |

La salida es identica en 191 de las 320 paginas; en la mayoria del resto difiere solo en unos pocos caracteres. Los tres intervalos incluyen cero, por lo que el autor no encuentra un cambio claro de precision.

## Requisitos de hardware

- Requiere ejecutar el modelo base Typhoon OCR V2 2B junto a la cabeza borrador; la VRAM necesaria es la del modelo base mas el overhead de la cabeza (1,3 GB de pesos en bfloat16).
- GPU de referencia en las mediciones: una H100. No se publican mediciones en otras GPU.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Despliegue exclusivamente con vLLM (probado con 0.33.0), en modo servidor (`vllm serve`) u offline (`LLM`). No compatible con Transformers, llama.cpp, Ollama ni MLX.
- Configuracion recomendada: `--max-model-len 40960`, `--limit-mm-per-prompt '{"image": 1}'`, `--mm-processor-kwargs '{"min_pixels": 2048, "max_pixels": 16777216}'`, `--default-chat-template-kwargs '{"enable_thinking": false}'` y `--speculative-config '{"method": "eagle3", "model": "typhoon-ai/typhoon-ocr2-2b-eagle3", "num_speculative_tokens": 3}'`.
- Throughput medido: 962 tokens/s con un request y 2.403 tokens/s con 16 requests concurrentes en H100.
- La ganancia disminuye a medida que crece el numero de requests concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia |
|---|---|---|---|---|
| typhoon-ai/typhoon-ocr2-2b-eagle3 | 641 M (cabeza borrador) | 40.960 | Aceleracion especulativa de Typhoon OCR V2 2B | Apache 2.0 |
| typhoon-ai/typhoon-ocr2-0.8b-eagle3 | no disponible | no disponible | Aceleracion especulativa de Typhoon OCR V2 0.8B | no disponible |
| typhoon-ai/typhoon-ocr2-2b (modelo base) | 2 B (nominal) | 40.960 | OCR y parseo de documentos | Apache 2.0 |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada; la comparacion se limita a funcion, tamano y licencia.

## Limitaciones y advertencias

- Solo funciona con vLLM, probado con la version 0.33.0; otras versiones pueden requerir una configuracion distinta.
- Entrenada exclusivamente para Typhoon OCR V2 2B; no funciona con Typhoon OCR V2 0.8B ni con otros modelos (para el 0.8B existe typhoon-ai/typhoon-ocr2-0.8b-eagle3).
- No es un modelo autonomo: sin el modelo base no genera nada.
- Las salidas pueden diferir ligeramente de la decodificacion sin cabeza borrador; si se necesita una coincidencia exacta con una ejecucion previa, no debe usarse.
- La aceleracion es aproximada en el caso de MDPBench (ejecuciones en dias distintos) y se reduce con alta concurrencia.
- Sesgos, riesgo de alucinacion y limitaciones de idioma heredados del modelo base; no se documentan sesgos especificos de la cabeza borrador.
- Licencia Apache 2.0, que permite uso comercial, pero sujeto a los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-eagle3
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Version para el modelo 0.8B: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-eagle3
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Libreria de entrenamiento speculators: https://github.com/vllm-project/speculators
- Paper de referencia: arxiv:2611.27494
