# sophiloop/gemma-4-26B-A4B-it-GGUF

## Resumen

`gemma-4-26B-A4B-it-GGUF` es un espejo (mirror) del repositorio `ggml-org/gemma-4-26B-A4B-it-GGUF`, publicado por el usuario `sophiloop` en Hugging Face. No se trata de un modelo entrenado por este autor, sino de una copia byte a byte de los ficheros originales, mantenida para que la aplicacion SoPhi Companion pueda descargarlos desde una fuente controlada. El modelo subyacente es la variante instruct de Gemma 4 en formato 26B-A4B, es decir, una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y en torno a 4.000 millones activos por token, segun la nomenclatura del identificador.

El repositorio pesa 14,6 GB y los metadatos del Hub registran 25.233.142.046 parametros totales (25,23B). El formato de pesos es GGUF, orientado a inferencia con llama.cpp y derivados, lo que facilita su ejecucion en hardware de consumo mediante cuantizacion. La licencia declarada es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, aunque el autor remite a la pagina upstream para la model card y la licencia originales.

Su relevancia practica radica en que ofrece una fuente alternativa de los ficheros GGUF de Gemma 4 26B-A4B-it, util para despliegues que necesiten controlar el origen de las descargas o evitar dependencias de un unico repositorio. No obstante, al ser un espejo sin model card propia, la documentacion tecnica completa debe consultarse en el repositorio original de ggml-org.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), segun nomenclatura 26B-A4B; detalles no disponibles en la model card del espejo |
| Parametros totales | 25.233.142.046 (25,23B) |
| Parametros activos | ~4B (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en formato GGUF; variantes concretas no listadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 14,6 GB |
| Pipeline | no disponible |
| Etiquetas | gguf, endpoints_compatible, conversational, region:us |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura mas alla del identificador `26B-A4B`, que indica un modelo de mezcla de expertos con aproximadamente 26.000 millones de parametros totales y alrededor de 4.000 millones activos por token. Esto implica que, en cada paso de inferencia, solo se activa una fraccion de los parametros, lo que reduce el coste computacional respecto a un modelo denso del mismo tamano total. El sufijo `-it` indica que se trata de una variante ajustada para instrucciones (instruction-tuned).

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.), ya que la model card del espejo remite a la pagina upstream sin reproducir esa informacion. El repositorio es una copia byte a byte del commit `1ca99aae748b4b01f609fa51eb23682ee5f00b85` de `ggml-org/gemma-4-26B-A4B-it-GGUF`.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta `conversational` del repositorio.
- Compatibilidad con endpoints de inferencia, segun la etiqueta `endpoints_compatible`.
- Formato GGUF, lo que permite ejecucion local con llama.cpp y herramientas compatibles.
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling, agentes, multilingue o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: al estar en formato GGUF, el modelo puede ejecutarse con llama.cpp o interfaces compatibles (Ollama, LM Studio) en equipos con GPU de consumo, aprovechando la arquitectura MoE para reducir el coste por token.
- Integracion en la aplicacion SoPhi Companion: el proposito declarado del espejo es servir como fuente controlada de descarga para esta aplicacion, garantizando disponibilidad y trazabilidad de los ficheros.
- Entornos con requisitos de procedencia de artefactos: equipos que necesiten descargar pesos desde un repositorio propio o auditado pueden usar este espejo en lugar del upstream, manteniendo la integridad byte a byte.
- Prototipado de asistentes conversacionales: la etiqueta `conversational` y la variante `-it` lo orientan a dialogos multi-turno, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Inferencia en servidores con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere que puede exponerse mediante APIs compatibles con el ecosistema Hugging Face, aunque no se detallan los backends soportados.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite integrar el modelo en aplicaciones comerciales sin obligaciones de atribucion mas alla de las estandar de la licencia, siempre que se verifiquen los terminos del repositorio upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio GGUF pesa 14,6 GB, lo que da una referencia del espacio en disco; la VRAM necesaria dependera de la cuantizacion concreta y de la longitud de contexto, que no se documentan.
- GPU recomendadas: no disponible. Al tratarse de un modelo MoE de ~25B totales y ~4B activos, es plausible su ejecucion en GPU de consumo de gama alta (por ejemplo, RTX 4090 con 24 GB) con cuantizaciones adecuadas, pero no hay datos confirmados en la informacion proporcionada.
- Cabe en GPU de consumo: probable con cuantizacion, aunque no confirmado por falta de especificaciones de cuantizacion y contexto.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, servidores GGUF). vLLM y TGI no estan confirmados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar este modelo con alternativas concretas (parametros activos, contexto, benchmarks o licencia de otros modelos). La comparativa queda como no disponible.

## Limitaciones y advertencias

- Es un espejo, no un modelo original: la model card del repositorio no contiene documentacion tecnica propia y remite al upstream; cualquier dato no listado aqui debe verificarse en `ggml-org/gemma-4-26B-A4B-it-GGUF`.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que no aporta senales de validacion comunitaria.
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene confirmar que el repositorio upstream mantiene la misma licencia y condiciones.
- Al ser una copia byte a byte de un commit concreto, no recibira actualizaciones automaticas del modelo original; cualquier mejora upstream requerira una nueva sincronizacion.
- La ausencia de datos sobre cuantizaciones disponibles y longitud de contexto limita la planificacion de recursos en produccion.

## Enlaces

- Repositorio del espejo: https://huggingface.co/sophiloop/gemma-4-26B-A4B-it-GGUF
- Repositorio upstream: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF
- Commit upstream referenciado: https://huggingface.co/ggml-org/gemma-4-26B-A4B-it-GGUF/tree/1ca99aae748b4b01f609fa51eb23682ee5f00b85
