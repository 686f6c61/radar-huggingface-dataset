# sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA

## Resumen

LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA es un modelo publicado en Hugging Face por el usuario sebast242. Por el propio identificador se deduce que se trata de una variante derivada de la familia Qwen, con un tamano nominal de 35B parametros, sometida a un proceso de "abliteration" (eliminacion o atenuacion de las capas de rechazo aprendidas durante el alineamiento) y posteriormente cuantizada en formato IQ4, presumiblemente GGUF de 4 bits para inferencia en llama.cpp. El sufijo "SC117" y "STRATA" no tiene documentacion publica asociada.

La model card no aporta informacion sustantiva: no se especifican arquitectura, datos de entrenamiento, licencia, idiomas ni pipeline. La ficha se limita a la etiqueta `region:us`, cero descargas y un unico "like", lo que indica una publicacion reciente y practicamente sin validacion por parte de la comunidad. Creado y actualizado el 2026-12-09, no hay historial de versiones.

Por tanto, esta ficha describe lo que puede inferirse razonablemente del nombre y del ecosistema habitual de este tipo de publicaciones, marcando explicitamente como "no disponible" todo aquello que no consta. Cualquier uso en produccion exige verificar directamente los pesos y la configuracion del repositorio antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso derivado de Qwen, sin confirmar) |
| Parametros totales | 35B (segun el identificador; no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4 (cuantizacion de 4 bits tipo IQ, segun el identificador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | presumiblemente GGUF por el esquema de cuantizacion IQ4; no confirmado |

## Arquitectura y entrenamiento

No hay informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO o similares. El termino "LOOPED" en el nombre sugiere algun tipo de modificacion estructural basada en capas recurrentes o compartidas (loop layers), pero no existe documentacion que lo confirme ni que detalle como se aplico.

El componente "ABLITERATED" indica que el modelo ha pasado por un proceso de abliteration, una tecnica que identifica la direccion en el espacio de activaciones asociada al rechazo de peticiones y la proyecta fuera de los pesos, con el objetivo de eliminar las negativas aprendidas durante el alineamiento. Este proceso suele degradar parcialmente la coherencia y la seguridad del modelo y no viene acompanado, en este caso, de ninguna evaluacion publicada. El sufijo "SC117-XS-STRATA" no tiene explicacion en el repositorio.

## Capacidades

- Generacion de texto y razonamiento general: presumiblemente heredadas de la base Qwen, sin verificar.
- Generacion de codigo y matematicas: probable por la familia de origen, no confirmado.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Comportamiento tras abliteration: se espera una menor tasa de rechazos ante peticiones sensibles, a costa de posible perdida de calidad y alineamiento.

## Casos de uso

- Investigacion sobre abliteration: comparar el comportamiento del modelo frente a su base Qwen original para medir el efecto de la proyeccion de la direccion de rechazo en tareas controladas.
- Experimentacion local en hardware de consumo: la cuantizacion IQ4 permitiria, en teoria, ejecutar un modelo de 35B en GPUs con 24 GB de VRAM o en configuraciones con offload a RAM, aunque el rendimiento real no esta medido.
- Generacion de texto creativo sin filtros: escenarios donde se busca un modelo con menor tasa de negativas, asumiendo la responsabilidad de moderar la salida por otras vias.
- Prototipado de pipelines con llama.cpp: usar el GGUF como pieza de prueba en herramientas de inferencia local (llama.cpp, Ollama, LM Studio) para validar integraciones.
- Evaluacion de cuantizaciones IQ4: analizar la degradacion de calidad respecto a pesos en mayor precision en tareas de razonamiento y codigo.
- Docencia y demostraciones: ilustrar en un entorno controlado que es la abliteration y como afecta al comportamiento de un LLM alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en IQ4: aproximadamente 18-22 GB para 35B parametros en 4 bits, mas overhead de contexto y cache KV; cifra orientativa, no medida.
- GPU recomendadas: RTX 4090 (24 GB) para caber en una sola tarjeta; A100 40/80 GB o H100 para mayor contexto y throughput.
- Cabe en GPU de consumo: probablemente en RTX 4090 y RTX 3090 (24 GB) con contexto moderado; en tarjetas de 16 GB requeriria offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y, si se dispone de pesos sin cuantizar, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA | 35B (segun nombre) | no disponible | no disponible | Hugging Face, sin descargas |
| Qwen2.5-32B-Instruct (referencia de familia) | 32B | 128K (segun model card oficial) | Apache 2.0 (segun model card oficial) | Ampliamente disponible |
| Modelos abliterated de la comunidad (p. ej. variantes de Llama o Qwen) | variable | variable | habitualmente heredada de la base | Hugging Face |

La comparativa es orientativa: no hay datos verificables de este modelo concreto que permitan contrastar rendimiento, contexto o licencia con alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial; hay que contactar con el autor o inspeccionar el repositorio.
- La abliteration degrada el alineamiento de seguridad y puede aumentar la probabilidad de contenido danino; requiere moderacion externa en produccion.
- Riesgo elevado de alucinacion y de perdida de coherencia tras la modificacion de pesos, sin datos que lo cuantifiquen.
- Cero descargas y un unico "like": sin validacion de la comunidad, posible publicacion de prueba o incompleta.
- La cuantizacion IQ4 introduce perdida adicional de precision respecto a los pesos originales.
- No hay garantia de que el repositorio contenga pesos funcionales ni de que el nombre refleje el contenido real.
- Fecha de creacion futura respecto a los modelos Qwen publicos conocidos: conviene verificar la procedencia y autenticidad de los pesos antes de ejecutarlos.

## Enlaces

- Hugging Face: https://huggingface.co/sebast242/LOOPED-ABLITERATED-QWEN4-35B-SC117-IQ4-XS-STRATA
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
