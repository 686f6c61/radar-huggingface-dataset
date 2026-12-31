# veripazari/ufakzeka-1-GGUF

## Resumen

ufakzeka-1 GGUF es la version cuantizada en formato GGUF del modelo ufakai/ufakzeka-1, un modelo de lenguaje conversacional en turco de 151 millones de parametros (182.492.928 pesos completos segun los metadatos del Hub) entrenado desde cero por ufakai. Esta publicacion concreta la mantiene veripazari como archivo para el ecosistema de IA en turco, respetando la licencia Apache 2.0 y los metadatos del modelo original. El modelo esta disenado para conversacion basica en turco y aritmetica de columnas en un solo paso, no como asistente generalista.

La relevancia de esta ficha radica en que documenta un modelo pequeno, de codigo abierto y entrenado especificamente para turco, un idioma con relativamente pocos modelos nativos de este tamano. Incluye una innovacion tecnica notable: un pre-tokenizador propio (patron Qwen2 sin la regla de contracciones inglesas) que se integro en llama.cpp el 18 de septiembre de 2026, lo que permite ejecutarlo con versiones recientes de llama.cpp sin parches.

La arquitectura es la estandar de Qwen3, con tokenizer BPE a nivel de bytes entrenado sobre turco. El repositorio ocupa 0.6 GB e incluye dos cuantizaciones: f16 (367 MB) y q8_0 (196 MB). No se publica una version de 4 bits porque, segun el autor, degradaba la perplejidad un 5 % y alteraba las respuestas greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (estandar Qwen3) |
| Parametros totales | 151 millones (182.492.928 pesos segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16 (367 MB) y q8_0 (196 MB); no se publica 4-bit |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de Qwen3, segun indica la model card. El tokenizer es un BPE a nivel de bytes entrenado sobre turco, con un pre-tokenizador basado en el patron de Qwen2 pero sin la regla de contracciones inglesas (`'s`, `'d`, `'m`, `'ll`, etc.). Esta decision evita que sufijos turcos separados por apostrofo, como en "Ankara'da" o "Ali'den", se fragmenten de forma distinta a la vista durante el entrenamiento.

El modelo fue entrenado desde cero por ufakai, segun el titulo del informe tecnico (arXiv:2609.25081). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El pre-tokenizador se incorporo a la rama master de llama.cpp el 18 de septiembre de 2026 (commit dc85f89), de modo que las compilaciones posteriores ejecutan el modelo directamente. Las versiones anteriores requieren aplicar el parche `llama.cpp-ufakzeka-pretok.patch` incluido en el repositorio, preparado sobre el commit b49650a del 17 de septiembre de 2026.

## Capacidades

- Generacion de texto conversacional en turco, orientada a intercambios breves.
- Aritmetica de columnas en un solo paso (el autor recomienda al menos 420 tokens nuevos para operaciones aritmeticas).
- Razonamiento de un solo turno; no mantiene razonamiento multi-paso fiable.
- Soporte de conversacion multi-turno basico, aunque con perdida de coherencia en historiales largos.
- No tiene capacidad de generar codigo, segun el propio autor.
- No dispone de tool calling ni function calling documentados.
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al turco; no se documenta soporte de otros idiomas.

## Casos de uso

- Prototipado de chatbots en turco: el modelo puede mantener conversaciones cortas en turco con un coste de inferencia minimo (196 MB en q8_0), adecuado para validar pipelines de dialogo antes de escalar a modelos mayores.
- Investigacion sobre tokenizacion turca: su pre-tokenizador especifico permite estudiar el impacto de la segmentacion de sufijos con apostrofo en la perplejidad y en la calidad de las respuestas, comparando con el patron Qwen2 estandar.
- Educacion y demostraciones de LLM de bajo coste: al caber en cualquier CPU o GPU consumer, sirve para ensenar conceptos de cuantizacion, muestreo (temperature 0.3, top_p 0.9, top_k 40) y despliegue con llama.cpp en entornos academicos.
- Generacion de texto turco de formato corto: puede producir respuestas breves o completar plantillas en turco para tareas de bajo riesgo donde no se requiera precision factual.
- Pruebas de integracion de llama.cpp: el modelo y su parche de pre-tokenizador son un caso de prueba util para validar compilaciones de llama.cpp que soporten tokenizers personalizados.
- Evaluacion de aritmetica basica en modelos pequenos: con la configuracion de muestreo recomendada (sin DRY ni repeticion penalty), permite reproducir experimentos de aritmetica de columnas en un solo paso.
- Archivado y preservacion de modelos turcos: el repositorio de veripazari documenta en turco el modelo original y facilita su acceso a la comunidad, sirviendo como referencia historica del ecosistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente a transformers:

| Metrica | f16 | q8_0 |
|---|---|---|
| Tamano del archivo | 367 MB | 196 MB |
| Tokenizacion | Identica | Identica |
| Diferencia media de logits | 0.002 nats | 0.03 nats |
| Cambios top-1 en 34 posiciones muestreadas | 0 | 1 |
| Respuestas greedy identicas en 8 prompts | 8 de 8 | 8 de 8 |

Ademas, la model card indica que una cuantizacion de 4 bits de un checkpoint anterior empeoraba la perplejidad un 5 % y alteraba las respuestas greedy. Tambien menciona que renombrar el pre-tokenizador a `qwen2` eleva la perplejidad de 15.4 a 19.0 en una muestra turca de unos 3.500 caracteres y cambia dos de seis respuestas greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en f16 (367 MB de pesos) y menos de 0.5 GB en q8_0 (196 MB), mas el overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Cabe en RTX 4090, RTX 3090, RTX 3060 e incluso en GPUs integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: llama.cpp (compilacion posterior al 18 de septiembre de 2026 o con el parche incluido en el repo). Ollama y LM Studio podran ejecutarlo cuando publiquen una version de llama.cpp que incluya el cambio del pre-tokenizador.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de muestreo recomendada por el autor: `llama-cli -m ufakzeka-1-q8_0.gguf --temp 0.3 --top-k 40 --top-p 0.9 --min-p 0 --repeat-penalty 1.0 --dry-multiplier 0 -n 520`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio autor describe el modelo como un modelo de investigacion de 151M parametros, no como un asistente; no se han encontrado en la informacion disponible alternativas turcas del mismo tamano con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El autor lo califica explicitamente como modelo de investigacion, no como asistente: puede inventar informacion que no posee.
- No puede escribir codigo.
- Puede perder la respuesta aritmetica correcta en un turno posterior.
- Puede confundir quien es quien tras una historia larga (degradacion en contextos conversacionales extensos).
- Su conocimiento no llega mas alla del verano de 2026.
- El pre-tokenizador requiere llama.cpp actualizado (posterior al 18 de septiembre de 2026) o aplicar el parche incluido; versiones antiguas fallan con `unknown pre-tokenizer type: 'ufakzeka'`.
- Renombrar el pre-tokenizador a `qwen2` degrada la perplejidad y cambia respuestas, por lo que no se recomienda.
- La cuantizacion de 4 bits no se publica por perdida de calidad documentada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.
- El modelo solo soporta turco; no se documenta soporte de otros idiomas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/veripazari/ufakzeka-1-GGUF
- Modelo base: https://huggingface.co/ufakai/ufakzeka-1
- Repositorio GGUF original: https://huggingface.co/ufakai/ufakzeka-1-GGUF
- Informe tecnico: https://arxiv.org/abs/2609.25081
- Plataforma del compilador: https://veripazari.com.tr
