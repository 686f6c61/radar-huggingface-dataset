# turkishai/ufakzeka-1-GGUF

## Resumen

ufakzeka-1 GGUF es la version cuantizada en formato GGUF del modelo ufakzeka-1, un modelo de chat en turco de 151 millones de parametros (182.492.928 pesos en los metadatos del Hub) entrenado desde cero por ufak AI. Lo publica turkishai como espejo comunitario del repositorio original ufakai/ufakzeka-1-GGUF, anadiendo unicamente la documentacion de atribucion y licencia, sin modificar los pesos. Su proposito es ofrecer un modelo pequeno de conversacion en turco ejecutable con llama.cpp en hardware muy modesto.

La arquitectura es Qwen3 estandar y el modelo dispone de un tokenizador BPE a nivel de bytes entrenado especificamente en turco, con un pre-tokenizador propio (`ufakzeka`) que evita la regla de contracciones inglesas del patron Qwen2, ya que esta fragmentaria de forma incorrecta los sufijos turcos con apostrofo como `Ankara'da`. Esta decision afecta a la compatibilidad con versiones antiguas de llama.cpp, que requieren un parche o una compilacion posterior al 18 de septiembre de 2026.

Es relevante ahora porque demuestra que un modelo de 151M puede mantener conversaciones cortas y aritmetica de columnas en un idioma de recursos medios, y porque documenta de forma transparente las diferencias numericas entre las cuantizaciones publicadas y el modelo original en transformers. No obstante, es un modelo de investigacion, no un asistente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer) |
| Parametros totales | 151M segun la model card; 182.492.928 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 y Q8_0 (no se publica ninguna cuantizacion de 4 bits) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano de los ficheros | `ufakzeka-1-f16.gguf` 367 MB; `ufakzeka-1-q8_0.gguf` 196 MB |
| Tamano del repositorio | 0,6 GB |
| Tokenizador | BPE a nivel de bytes, pre-tokenizador `ufakzeka` (patron Qwen2 sin regla de contracciones inglesas) |
| Modelo base | ufakai/ufakzeka-1 |
| Fecha de creacion | 2026-12-24 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en su configuracion estandar, segun indica la propia model card. El tokenizador es un BPE a nivel de bytes entrenado sobre turco cuyo pre-tokenizador deriva del patron Qwen2 pero elimina la regla de contracciones inglesas (`'s`, `'d`, `'m`, `'ll`), porque esa regla fragmenta de forma distinta a la del entrenamiento sufijos turcos con apostrofo como `Ankara'da` o `Ali'den`. El GGUF declara `tokenizer.ggml.pre = "ufakzeka"`; las compilaciones de llama.cpp que no reconocen ese nombre rechazan el fichero con el error `unknown pre-tokenizer type: 'ufakzeka'`. El parche `llama.cpp-ufakzeka-pretok.patch` (15 lineas en 4 ficheros) se corto contra el commit `b49650a` del 17 de septiembre de 2026 y se integro en llama.cpp el 18 de septiembre de 2026 (commit `dc85f89`). Renombrar el fichero a la regla `qwen2` haria que cargase, pero en una muestra turca con muchos apostrofos (unos 3.500 caracteres de Wikipedia) la perplejidad subio de 15,4 a 19,0 y cambiaron dos de seis respuestas greedy; por eso no se publica ningun fichero con ese cambio.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card del repositorio cuantizado no los detalla y remite a la model card del modelo original para las cifras completas de evaluacion y licencias. Si se documenta que el modelo no tiene conocimiento posterior al verano de 2026. La paridad con transformers esta medida: el fichero F16 tiene tokenizacion identica, una diferencia media de logits de 0,002 nats sin cambios en el top-1 sobre 34 posiciones muestreadas y las mismas respuestas greedy en 8 de 8 prompts; el Q8_0 tiene tokenizacion identica, 0,03 nats de diferencia media, un cambio en el top-1 sobre 34 posiciones y las mismas respuestas greedy en 8 de 8 prompts. Los checksums estan en `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional en turco, con capacidad de mantener una conversacion corta.
- Aritmetica de columnas de un solo turno, siempre que se concedan al menos 420 tokens nuevos de generacion.
- Instrucciones basicas de chat en turco mediante plantilla conversacional (etiqueta `conversational` en el Hub).
- Tokenizacion fiel de sufijos turcos con apostrofo gracias al pre-tokenizador especifico.
- No soporta tool calling ni function calling (no disponible en la informacion proporcionada).
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio.
- No escribe codigo, segun declaracion explicita de los propios autores.
- Sin capacidades multilingues: solo turco.

## Casos de uso

- Prototipado de chatbots en turco en entornos con recursos limitados: el fichero Q8_0 de 196 MB se ejecuta en CPU con llama.cpp, lo que permite validar plantillas conversacionales y flujos de integracion sin GPU.
- Experimentacion academica con modelos de idioma de baja escala: util para estudiar efectos del tokenizador en turco, ya que el repositorio documenta mediciones de perplejidad antes y despues de cambiar la regla de pre-tokenizacion.
- Pruebas de regresion de llama.cpp: el par de ficheros F16 y Q8_0, junto con las cifras de paridad frente a transformers, sirve para verificar que una compilacion concreta reproduce los logits esperados.
- Educacion e investigacion sobre entrenamiento desde cero: el modelo y su informe tecnico (arXiv:2609.25081) documentan el proceso completo de construir un modelo turco de 151M.
- Evaluacion de cuantizacion: el repositorio argumenta explicitamente por que no publica 4 bits (5 % peor en perplejidad y respuestas greedy alteradas en un checkpoint anterior), lo que lo convierte en un caso practico para discutir el equilibrio tamano-fidelidad.
- Generacion de texto turco en dispositivos perifericos o sin GPU dedicada, por ejemplo resumenes o continuaciones cortas en aplicaciones de escritorio.
- Aritmetica asistida de un turno con propositos de demostracion, configurando `--temp 0.3 --top-k 40 --top-p 0.9 --min-p 0 --repeat-penalty 1.0 --dry-multiplier 0 -n 520`, tal como recomienda la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos facilitados son las medidas de paridad frente a transformers:

| Fichero | Tamano | Tokenizacion | Diferencia media de logits | Cambios en top-1 | Respuestas greedy identicas |
|---|---|---|---|---|---|
| `ufakzeka-1-f16.gguf` | 367 MB | identica | 0,002 nats | 0 de 34 posiciones | 8 de 8 prompts |
| `ufakzeka-1-q8_0.gguf` | 196 MB | identica | 0,03 nats | 1 de 34 posiciones | 8 de 8 prompts |

## Requisitos de hardware

- En Q8_0 (196 MB de pesos) el modelo cabe con holgura en cualquier GPU de consumo y en CPU; en F16 (367 MB) sigue siendo muy ligero.
- VRAM estimada: aproximadamente 0,5-1 GB para Q8_0 contando caché KV y overhead, aunque la longitud de contexto no esta documentada y dificulta un calculo preciso.
- GPUs recomendadas: no se especifican; cualquier tarjeta con al menos 1 GB de VRAM es suficiente, y el modelo esta pensado para ejecutarse en CPU. GPU de consumo como RTX 4090, A100 o H100 quedan sobredimensionadas para este tamano.
- Opciones de despliegue: llama.cpp (requiere compilacion posterior al 18 de septiembre de 2026 o el parche `llama.cpp-ufakzeka-pretok.patch`), Ollama y LM Studio cuando incorporen un llama.cpp con el cambio. La etiqueta `endpoints_compatible` del Hub sugiere compatibilidad con endpoints tipo API, aunque no hay detalle adicional.
- Comando de referencia: `llama-cli -m ufakzeka-1-q8_0.gguf --temp 0.3 --top-k 40 --top-p 0.9 --min-p 0 --repeat-penalty 1.0 --dry-multiplier 0 -n 520`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han aportado datos comparativos en la informacion disponible. Los unicos puntos de referencia identifi­cables son los propios modelos del ecosistema ufak (ufakai/ufakzeka-1 y su espejo ufakai/ufakzeka-1-GGUF), que no son alternativas sino el modelo base y su copia.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| turkishai/ufakzeka-1-GGUF | 151M (182.492.928 pesos en metadatos) | no disponible | Apache 2.0 | GGUF (F16, Q8_0) | Espejo comunitario del modelo original |
| ufakai/ufakzeka-1 | 151M | no disponible | Apache 2.0 | no disponible | Modelo base original en transformers |
| ufakai/ufakzeka-1-GGUF | 151M | no disponible | Apache 2.0 | GGUF | Repositorio original de cuantizaciones |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo de investigacion de 151M, no un asistente: inventa hechos que no contiene y alucina con facilidad.
- No puede escribir codigo; la model card lo declara explicitamente.
- Puede perder una respuesta aritmetica correcta en el turno siguiente dentro de una conversacion.
- Puede confundir quien es quien tras una narracion larga.
- No tiene conocimiento posterior al verano de 2026.
- Solo turco: no se documenta soporte de otros idiomas.
- Compatibilidad de despliegue: las versiones de llama.cpp anteriores al 18 de septiembre de 2026 rechazan el fichero con `unknown pre-tokenizer type: 'ufakzeka'`; Ollama y LM Studio dependen de que incorporen esa version. No debe renombrarse el pre-tokenizador a `qwen2`, ya que degrada la perplejidad de 15,4 a 19,0 en muestra con apostrofos.
- Configuracion de muestreo sensible: con penalizacion de repeticion o DRY activados se suprimen digitos repetidos y se rompe la aritmetica de columnas; hay que usar `--repeat-penalty 1.0 --dry-multiplier 0`.
- Para aritmetica se deben conceder al menos 420 tokens nuevos de generacion.
- No se publica cuantizacion de 4 bits porque en un checkpoint anterior resulto un 5 % peor en perplejidad y alteraba las respuestas greedy; quien necesite 4 bits debe asumir esa perdida de calidad.
- Licencia Apache 2.0: permite uso comercial, pero se debe mantener la atribucion al trabajo original y citar a los autores (Teke, Sait Furkan, 2026).
- Este repositorio es una copia: la documentacion completa de evaluacion y licencias esta en la model card del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/ufakzeka-1-GGUF
- Repositorio original de cuantizaciones: https://huggingface.co/ufakai/ufakzeka-1-GGUF
- Modelo base: https://huggingface.co/ufakai/ufafzeka-1 (segun la model card; la URL citada en el README es https://huggingface.co/ufakai/ufakzeka-1)
- Revision enlazada por el espejo: https://huggingface.co/ufakai/ufakzeka-1-GGUF/tree/1f9d8b57da7dc8ed34e5a8d38b1ae32c7814d12a
- Informe tecnico: https://arxiv.org/abs/2609.25081
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
