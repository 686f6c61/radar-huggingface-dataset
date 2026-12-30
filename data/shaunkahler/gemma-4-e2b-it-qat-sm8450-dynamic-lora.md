# shaunkahler/Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA

## Resumen

Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA es un artefacto de despliegue para inferencia en dispositivo (on-device) desarrollado por Shaun Kahler, que adapta el modelo base google/gemma-4-E2B-it-qat-mobile-transformers para ejecutarse sobre la NPU Hexagon v69 del Snapdragon 8 Gen 1 (SM8450), como el del Samsung Galaxy S22. Su aportacion principal es permitir adaptadores LoRA de rango 8 intercambiables en tiempo de ejecucion sobre un grafo compilado de la NPU, sin necesidad de recompilar el artefacto de despliegue. El modelo resuelve un problema concreto de ingenieria: en compilacion para NPU movil el grafo, los layouts de tensores y las interfaces del acelerador quedan fijos, de modo que cambiar de LoRA obligaba a recomponer y recompilar.

El artefacto ocupa 2,59 GB (2,41 GiB) en formato `.litertlm`, aproximadamente un 13 % menos que el bundle QAT de referencia para SM8450 de 2,97 GB, y expone dos firmas de grafo (`prefill_128` y `decode`) con una capacidad de contexto de referencia de 4.096 tokens entre prompt y generacion. La inferencia es hibrida NPU/CPU, con la proyeccion de vocabulario en CPU, y se apoya en LiteRT-LM 0.17.1 y Qualcomm QNN 2.50.0. Es relevante ahora porque demuestra que los adaptadores LoRA pueden tratarse como datos suministrados en tiempo de ejecucion incluso cuando el modelo esta cuantizado y compilado para una NPU, un patron aplicable a personalizacion por usuario o por tarea en movil.

El proyecto es trabajo independiente de ingenieria de IA aplicada, publicado el 30 de diciembre de 2026, con licencia Apache 2.0 y cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cuantizado (base Gemma 4 E2B-it mobile QAT) compilado para NPU; no disponible el detalle de atencion o capas del backbone |
| Parametros totales | No disponible (el identificador sugiere la variante E2B; no se publica cuenta de parametros) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens de referencia entre prompt y generacion |
| Tipos de cuantizacion | QAT (quantization-aware training) del modelo base; salidas de cache KV en INT8 en los contextos QNN; adaptadores LoRA en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); los adaptadores se empaquetan en buffers `a.raw` y `b.raw` |
| Objetivo de hardware | Snapdragon 8 Gen 1 (SM8450), NPU Hexagon v69; dispositivo de referencia Samsung Galaxy S22 |
| Runtime | LiteRT-LM 0.17.1 (commit LiteRT `9fe5be45564c868408e6514c8aabb83e211a0911`), Qualcomm QNN 2.50.0 |
| Tamano del artefacto | 2,59 GB (2,41 GiB); repositorio de 2,6 GB |
| Firmas de grafo | `prefill_128`, `decode` |
| Interfaz de adaptador | Rango 8, 50 pares de proyeccion, 5,36 MB de buffers float32 empaquetados |
| Proyecciones objetivo | Q en capas 0-34; V en capas 0-14 |
| Ejecucion | Hibrida NPU/CPU, con proyeccion de vocabulario en CPU |
| Libreria | litert-lm |
| Flujo de pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo no se entrena desde cero: es un artefacto de adaptacion y compilacion sobre el backbone Gemma 4 E2B-it en su variante mobile QAT publicada por Google. La representacion cuantizada del backbone se preserva junto con el particionado de grafo orientado a hardware. Sobre ese grafo compilado, el proyecto expone dos buffers float32 little-endian reemplazables de forma independiente en ambas firmas de inferencia (`prefill_128` y `decode`), que implementan la correccion LoRA (alpha/r)·B·A para cada matriz de proyeccion. Los buffers son A con forma `[50, 8, 1536]` (2.457.600 bytes) y B con forma `[724992]` (2.899.968 bytes).

Una parte sustancial del trabajo ha sido la reparacion del wrapper de grafo LiteRT/QNN. Los contextos QNN compilados exponen puertos de salida internos intercalados con las salidas de cache KV, y el wrapper declara ahora los 49 descriptores de tensores INT8 adicionales en su posicion correcta, con nombres, formas, tipos de dato y metadatos de cuantizacion coincidentes. En la particion `decode` se pasa de 31 a 66 salidas y en `prefill` de 30 a 44, anadiendo 32.768 bytes de metadatos sin alterar los contextos compilados del acelerador, las firmas de grafo, las entradas y salidas originales ni el tokenizador.

El empaquetador incluido acepta un directorio PEFT con `adapter_config.json` y `adapter_model.safetensors`, valida rango 8, alpha 16, nombres de tensores compatibles y las 100 formas de matriz. El orden de proyeccion es Q para las capas 0-34, con V inmediatamente despues de Q en las capas 0-14. Las formas son A `[8, 1536]`, B de Q `[2048, 8]` o `[4096, 8]` cuando el indice de capa modulo 5 es 4, y B de V `[256, 8]` o `[512, 8]` en el mismo caso. El packer aplica la escala alpha/r = 2 una sola vez sobre B y concatena A y B en orden de proyeccion.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion disponible; el modelo base ya viene instruido (sufijo `-it`) por Google.

## Capacidades

- Generacion de texto en ingles con el modelo base Gemma 4 E2B-it, incluyendo respuestas instruidas segun su plantilla de chat.
- Gestion de conversaciones de hasta 4.096 tokens totales entre prompt y generacion, con cache KV en dos fases (`prefill_128` y `decode`).
- Personalizacion mediante adaptadores LoRA de rango 8 intercambiables en tiempo de ejecucion: sustituir el adaptador cambia el comportamiento sin recompilar el artefacto.
- Ejecucion con adaptador deshabilitado (buffers a cero) como linea base reproducible, con verificacion mediante checksum del primer buffer de logits.
- Inferencia hibrida NPU/CPU sobre Android arm64, con proyeccion de vocabulario en CPU.
- Tokenizacion y plantilla de chat delegadas al tokenizador original de Gemma 4 E2B-it.
- No disponible: tool calling, function calling, modo de pensamiento explicito, vision, audio, capacidades de agente o razonamiento multi-paso documentado.

## Casos de uso

- Personalizacion de asistente en movil por usuario: el mismo modelo compilado de 2,59 GB puede cambiar de adaptador (rango 8, 5,36 MB empaquetados) para ajustar estilo o dominio sin recompilar el grafo QNN; el coste de cambio es cargar dos buffers float32.
- Prototipado de LoRA en dispositivo: el packer valida y convierte adaptadores PEFT estandar (`adapter_config.json` y `adapter_model.safetensors`) a buffers `a.raw`/`b.raw`, lo que permite entrenar en servidor y desplegar en un Galaxy S22 mediante el runner de despacho directo.
- Pruebas de regresion de adaptadores: el runner `--compare` ejecuta linea base sin adaptador, con adaptador y linea base restaurada, comparando salidas y checksum de logits; util en pipelines de CI para verificar que un adaptador nuevo no degrada el modelo.
- Aplicaciones de asistencia de texto en ingles con requisitos de privacidad: al ejecutarse integramente en NPU/CPU local con LiteRT-LM, los datos del usuario no salen del telefono, con un contexto de 4.096 tokens adecuado para tareas de resumen, redaccion o preguntas cortas.
- Investigacion sobre adaptadores dinamicos en NPU: la interfaz de buffers reemplazables y la reparacion de descriptores INT8 sirven como referencia para portar LoRA runtime a otros backends QNN con puertos intercalados.
- Evaluacion de cuantizacion QAT en hardware real: el factor de rebalanceo opcional del packer permite experimentos numericos contra el runtime cuantizado, midiendo el impacto de la escala LoRA sobre un modelo QAT movil.
- Integracion en aplicaciones Android mediante Python arm64 nativo (por ejemplo Termux) con las librerias QNN 2.50.0 y LiteRT-LM 0.17.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La validacion documentada es funcional, no de calidad: pruebas en un Galaxy S22 fisico mostraron salida distinta con el adaptador activo y restauracion de la linea base al desactivarlo; el artefacto publicado coincide en checksum con el modelo probado en dispositivo; y la validacion estatica confirmo los 49 descriptores de tensor reparados y la preservacion de los contextos QNN compilados.

## Requisitos de hardware

- VRAM o memoria estimada: no disponible como cifra de inferencia; el artefacto serializado ocupa 2,41 GiB (2,59 GB) y los adaptadores anaden 5,36 MB de buffers float32, mas el estado del runtime LiteRT-LM y la cache KV.
- GPU o acelerador recomendado: NPU Hexagon v69 de Qualcomm Snapdragon 8 Gen 1 (SM8450); dispositivo de referencia Samsung Galaxy S22.
- Compatibilidad con GPU de consumo: no estaba en el alcance del proyecto; el artefacto `.litertlm` esta compilado para QNN 2.50.0, por lo que no es portable a A100, H100, RTX 4090 ni otros aceleradores sin recompilacion.
- Opciones de despliegue: LiteRT-LM 0.17.1 con librerias QNN 2.50.0 en Android arm64, mediante el runner de despacho directo incluido en `runtime/` y el script `runtime/run.sh`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Entorno: Python arm64 nativo en Android (por ejemplo Termux) con una raiz de runtime que contenga las librerias QNN y LiteRT de distribuciones autorizadas.
- Latencia y throughput: no disponibles; no se publican numeros de tokens por segundo ni tiempos de prefill.

## Comparativa con modelos similares

| Aspecto | Este artefacto (SM8450 Dynamic LoRA) | Bundle QAT de referencia SM8450 | Gemma 4 E2B-it mobile QAT (Transformers) |
|---|---|---|---|
| Naturaleza | Artefacto `.litertlm` compilado con LoRA dinamica | Bundle `.litertlm` QAT para SM8450 | Modelo base en formato Transformers |
| Tamano | 2,59 GB (2,41 GiB) | 2,97 GB | No disponible |
| Contexto | 4.096 tokens | No disponible | No disponible |
| Adaptadores | LoRA rango 8 intercambiables en runtime (50 pares) | No disponible | Adaptadores PEFT estandar |
| Hardware objetivo | NPU Hexagon v69, SM8450 | NPU Hexagon v69, SM8450 | CPU o GPU con PyTorch/JAX |
| Licencia | apache-2.0 | No disponible | No disponible |
| Disponibilidad | Repositorio de 2,6 GB, 0 descargas, 0 likes | Referencia comunitaria citada por el autor | Repositorio de Google en Hugging Face |

La idea diferenciadora frente al bundle de referencia es el ahorro de tamano (aproximadamente 13 %) y la capacidad de cambiar de adaptador sin recompilar; frente al modelo base en Transformers, el artefacto pierde portabilidad pero gana ejecucion en la NPU del telefono.

## Limitaciones y advertencias

- Solo texto y solo en ingles segun la metadata y la model card; no se declara soporte multilingue.
- Capacidad de contexto limitada a 4.096 tokens totales entre prompt y generacion, inferior a la de modelos de servidor; las entradas largas deben truncarse o resumirse.
- Riesgo de alucinacion heredado del modelo base: no se publican evaluaciones de fidelidad, tasas de alucinacion ni benchmarks de calidad.
- No hay datos sobre sesgos del backbone en esta ficha; deben evaluarse contra la documentacion de Gemma 4 E2B-it.
- Licencia Apache 2.0 declarada en el repositorio del adaptador, pero el uso en produccion debe atenerse tambien a los terminos del modelo base de Google, que no se transcriben en la informacion disponible.
- Portabilidad muy restringida: el artefacto depende de LiteRT-LM 0.17.1, QNN 2.50.0, el commit exacto de LiteRT y la NPU Hexagon v69; no funciona en otros SoC sin recompilacion.
- Los adaptadores deben cumplir estrictamente rango 8, alpha 16 y los nombres y formas esperados (Q en capas 0-34 y V en capas 0-14 con las variantes por indice de capa modulo 5); un adaptador fuera de esas formas sera rechazado por el packer.
- El flujo recomendado incluye tokenizar en un entorno con Transformers antes de ejecutar en el dispositivo, lo que anade un paso fuera del telefono.
- El proyecto tiene cero descargas y cero likes y fue publicado el mismo dia de la consulta: no hay evidencia de uso en produccion por terceros ni de mantenimiento continuado.
- Los datos de rendimiento en dispositivo se limitan a pruebas cualitativas en un Galaxy S22; no hay medidas de latencia o throughput.

## Enlaces

- [Hugging Face: shaunkahler/Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA](https://huggingface.co/shaunkahler/Gemma-4-E2B-it-QAT-SM8450-Dynamic-LoRA)
- [Modelo base: google/gemma-4-E2B-it-qat-mobile-transformers](https://huggingface.co/google/gemma-4-E2B-it-qat-mobile-transformers)
