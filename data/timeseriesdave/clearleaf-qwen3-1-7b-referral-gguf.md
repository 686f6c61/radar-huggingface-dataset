# TimeSeriesDave/clearleaf-qwen3-1.7b-referral-GGUF

## Resumen

Clear Leaf Qwen3 1.7B (referral reading) es un ajuste fino mediante LoRA del modelo Qwen/Qwen3-1.7B, publicado por el usuario TimeSeriesDave en formato GGUF cuantizado a 8 bits (Q8_0). No se trata de un asistente general ni de un modelo medico: es un componente especializado disenado para una unica tarea dentro de la aplicacion Clear Leaf de admision de derivaciones (referrals), consistente en extraer datos de las lineas de un documento que las reglas escritas de la aplicacion no han podido interpretar.

El modelo parte de la arquitectura transformer densa de Qwen3 con 1.720.574.976 parametros y se distribuye exclusivamente como GGUF de 1,83 GB, pensado para ejecutarse con Ollama. Su entrenamiento se realizo sobre 2.482 peticiones de entrenamiento y 241 de validacion, generadas a partir de 2.000 derivaciones ficticias (datos sinteticos), sin datos reales de pacientes y sin modelo profesor.

Su relevancia es acotada pero ilustrativa: demuestra un patron de especializacion extrema donde un modelo pequeno de 1,7B, ajustado con LoRA rango 16 y ejecutado en una GPU de portatil de 8 GB, mejora la tasa de extraccion de un pipeline basado en reglas del 84,3 % al 91,3 % en un conjunto de prueba de 25 derivaciones sinteticas. Es un caso de estudio de integracion de un LLM como complemento de un sistema determinista, no como sustituto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3), ajuste fino con LoRA rango 16 sobre todas las capas lineales |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits) unicamente; el base se entreno a 16 bits sin cuantizar |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (clearleaf-1.7b-Q8_0.gguf, 1,83 GB); incluye Modelfile-Q8_0 para Ollama |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer denso Qwen3 de 1,7B. El entrenamiento consistio en un LoRA de rango 16 aplicado a todas las capas lineales, partiendo del modelo base en 16 bits sin cuantizacion. Los datos se capturaron desde el propio codigo de peticiones de la aplicacion sobre 2.000 derivaciones ficticias generadas, produciendo 2.482 peticiones de entrenamiento y 241 de validacion; no se uso modelo profesor ni datos reales de pacientes. El entrenamiento duro 137 minutos en una RTX 4070 Laptop con 8 GB, con 2 pasadas.

Tras el ajuste, el adaptador se fusiono con el modelo base, se convirtio a GGUF con llama.cpp y se cuantizo a 8 bits (Q8_0). El diseno de inferencia es deliberadamente restringido: la aplicacion invoca el modelo con el modo de razonamiento desactivado (thinking off), un unico prompt corto y temperatura cero, mostrando como maximo 24 lineas no interpretadas por las reglas, y solo puede rellenar huecos sin sobrescribir valores ya detectados. Ademas, todo valor devuelto debe aparecer literalmente en la linea citada o se descarta.

## Capacidades

- Extraccion de informacion (information extraction) sobre lineas de texto de derivaciones medicas que las reglas deterministas no han podido interpretar.
- Relleno de campos en blanco a partir de texto libre, con restriccion de no sobrescribir valores existentes.
- Generacion de texto conversacional heredada del modelo base Qwen3 (pipeline text-generation, etiqueta conversational), aunque no evaluada fuera del pipeline de la aplicacion.
- Capacidad multilingue limitada al ingles; no se ha validado en otros idiomas.
- No soporta de forma documentada tool calling, function calling ni razonamiento multi-paso orientado a agentes.
- No dispone de vision, audio ni otras modalidades.
- El modo de razonamiento (etiquetas think) del base existe, pero la aplicacion lo desactiva explicitamente en produccion.

## Casos de uso

- Extraccion de campos en admision de derivaciones medicas: el modelo se usa como capa de respaldo tras las reglas, rellenando unicamente los campos que estas no lograron leer, con verificacion literal de cada valor contra la linea citada.
- Procesamiento de faxes y documentos con formato irregular: al recibir solo las lineas no interpretadas (hasta 24 por peticion), resulta adecuado para layouts australianos con direcciones y fechas en formatos variados que rompen los patrones rigidos.
- Pipeline hibrido reglas + LLM en entornos con recursos limitados: cabe completo en una GPU de 8 GB (RTX 4070 Laptop) con latencias de 1 a 1,5 segundos por derivacion, lo que permite integrarlo en flujos de ingesta casi en tiempo real.
- Prototipado de sistemas de extraccion con datos sinteticos: sirve como referencia metodologica para entrenar y evaluar extractores especializados sin exponer datos reales de pacientes.
- Despliegue local con Ollama: el paquete incluye Modelfile-Q8_0 y un nombre de modelo fijo (clearleaf-qwen3-1.7b:q8) que la aplicacion espera, facilitando la replicacion del entorno.
- Investigacion sobre ajuste fino eficiente: ejemplo reproducible de LoRA rango 16 con 2.482 muestras y 137 minutos de entrenamiento en hardware de consumo para una tarea de extraccion estrecha.
- Validacion de arquitecturas de salvaguarda: el diseno (temperatura cero, thinking off, verificacion literal, prohibicion de sobrescritura) es un patron aplicable a otros dominios regulados donde se requiere trazabilidad de cada valor extraido.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al pipeline completo de la aplicacion (reglas + modelo + comprobaciones), no al modelo aislado, sobre 25 derivaciones sinteticas y 242 detalles, con intervalos de confianza Wilson al 95 %.

| Configuracion | Correctos | Erroneos | En blanco | Precision |
|---|---|---|---|---|
| Solo reglas, sin modelo | 204 | 0 | 38 | 84,3 % (79,2-88,3) |
| Reglas + este modelo (por defecto) | 221 | 0 | 21 | 91,3 % (87,1-94,3) |
| Reglas + Qwen3 1.7B sin ajustar (antes de una regla posterior) | 206 | 2 | 34 | no disponible |
| Reglas + este modelo (misma prueba) | 215 | 0 | 27 | no disponible |

Frente al modelo sin ajustar, el ajuste gano 10 detalles y perdio 1 (prueba exacta de McNemar, p = 0,012). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para el GGUF Q8_0 (1,83 GB de pesos mas overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor lo ejecuto en una RTX 4070 Laptop de 8 GB, donde cabe completamente.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores; tambien en CPU mediante llama.cpp u Ollama, con mayor latencia.
- Opciones de despliegue: Ollama (soporte oficial via Modelfile-Q8_0) y llama.cpp (formato GGUF nativo). vLLM y TGI no estan documentados para este artefacto.
- Latencia y throughput: 1 a 1,5 segundos por derivacion en una RTX 4070 Laptop (8 GB), segun el autor. No se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clear Leaf Qwen3 1.7B (este) | 1,72B | no disponible | Extraccion de informacion especializada (LoRA) | Apache 2.0 | GGUF Q8_0 en Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,72B | no disponible | Asistente general | Apache 2.0 | Multiples formatos en Hugging Face |
| Otros ajustes Qwen3 1.7B para extraccion | ~1,72B | no disponible | Extraccion generica | variable | no disponible |

La comparacion directa con alternativas especializadas en extraccion de derivaciones no esta disponible en la informacion proporcionada. El unico contraste cuantificado es contra el propio modelo base sin ajustar, descrito en la seccion de benchmarks.

## Limitaciones y advertencias

- Todos los documentos de entrenamiento y prueba son sinteticos; el rendimiento sobre derivaciones reales, escaneos o escritura manuscrita es desconocido.
- El conjunto de prueba es muy pequeno (25 derivaciones, 242 detalles); diferencias de pocos detalles pueden ser ruido estadistico.
- Las reglas de la aplicacion se escribieron observando las 25 derivaciones de prueba, por lo que la contribucion de las reglas a las metricas es optimista.
- Las puntuaciones corresponden al pipeline completo (reglas, modelo y comprobaciones), no al modelo de forma aislada.
- Solo ingles, con layouts, direcciones y fechas de estilo australiano; no se ha validado en otros idiomas ni formatos regionales.
- No es un modelo medico: no diagnostica, no triajea y no ofrece consejo clinico. No debe usarse en contexto clinico sin validacion propia y revision humana de cada resultado.
- Fuera del pipeline de la aplicacion (temperatura cero, thinking off, prompt corto, verificacion literal) el modelo no ha sido probado y nada impide que devuelva valores incorrectos.
- El riesgo de alucinacion se mitiga en el diseno original mediante la verificacion de que cada valor aparezca literalmente en la linea citada, pero esa salvaguarda no forma parte del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento fuera del caso de uso previsto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TimeSeriesDave/clearleaf-qwen3-1.7b-referral-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Ollama: https://ollama.com
- llama.cpp (herramienta de conversion a GGUF, referenciada en la model card): no disponible enlace directo
- Paper o blog del autor: no disponible
- Repositorio de la aplicacion Clear Leaf: no disponible
- Demo: no disponible
