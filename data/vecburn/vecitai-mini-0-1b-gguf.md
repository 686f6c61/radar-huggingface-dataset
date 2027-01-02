# Vecburn/VecitAI-Mini-0.1B-GGUF

## Resumen

VecitAI-Mini-0.1B es un modelo de generacion de texto de 0,1B de parametros desarrollado por Vecburn, una empresa centrada en software para analisis de datos de pruebas de encendido en caliente (hot-fire) de motores cohete. El modelo esta disenado para explicar en lenguaje llano los resultados de estas pruebas y sugerir que comprobar a continuacion, ejecutandose de forma totalmente offline y con permisos de solo lectura sobre los datos de prueba.

La presente ficha documenta la version cuantizada en GGUF, publicada en Hugging Face el 30 de diciembre de 2026 (actualizada el 31 de diciembre de 2026), con 2.988 descargas y 2 likes. Deriva del modelo base Vecburn/VecitAI-Mini-0.1B y mantiene la licencia Apache 2.0. Su relevancia actual radica en ser un modelo especializado de nicho, de tamano muy reducido y orientado a entornos con requisitos estrictos de privacidad y operacion sin conexion en el sector aeroespacial de propulsion.

Los datos disponibles sobre arquitectura, entrenamiento y rendimiento son muy limitados: la model card se centra en el proposito de negocio y no publica detalles tecnicos ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la etiqueta del repositorio indica transformers) |
| Parametros totales | 0,1B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria transformers) |
| Tamano del repositorio | 2,5 GB |
| Pipeline | text-generation |
| Modelo base | Vecburn/VecitAI-Mini-0.1B |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura en la informacion disponible. La model card no especifica si se trata de un transformer denso, un modelo de mezcla de expertos u otra variante, ni indica el numero de capas, dimensiones o mecanismos de atencion. La etiqueta de libreria es transformers y el pipeline es text-generation, lo que apunta a un modelo autoregresivo estandar, pero no hay confirmacion tecnica.

Tampoco hay informacion sobre los datos de entrenamiento: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni tecnicas de post-entrenamiento. El unico contexto disponible es funcional: el modelo esta orientado a explicar resultados de pruebas hot-fire de motores cohete y a sugerir verificaciones posteriores, en un entorno offline y de solo lectura sobre los datos.

## Capacidades

- Generacion de texto en ingles orientada a dominios tecnico-aeroespaciales.
- Explicacion en lenguaje llano de resultados de pruebas de encendido en caliente de motores cohete.
- Sugerencia de comprobaciones y verificaciones a realizar tras una prueba.
- Funcionamiento offline: no requiere conexion a internet durante la inferencia.
- Operacion de solo lectura sobre los datos de prueba (no modifica datos del equipo).
- Uso conversacional, segun la etiqueta `conversational`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles segun la informacion disponible.
- Vision, audio y modo de pensamiento: no disponible.

## Casos de uso

- Explicacion automatica de resultados de hot-fire: el modelo recibe los datos de una prueba de encendido y genera un resumen en lenguaje llano de lo ocurrido, adecuado para tecnicos que no son especialistas en analisis de senales.
- Triaje de anomalias en pruebas de propulsion: tras una prueba, el modelo propone que variables o subsistemas revisar a continuacion, reduciendo el tiempo de diagnostico manual.
- Asistente offline para equipos de banco de pruebas: al ejecutarse sin conexion, permite consultas sobre datos de prueba sin sacarlos de la red local del equipo, lo que encaja con requisitos de confidencialidad en propulsion.
- Generacion de informes de pruebas: a partir de la salida del modelo, un equipo puede montar borradores de informe o notas de incidencia para revision humana.
- Integracion en herramienta de escritorio de Vecburn: el modelo puede actuar como capa de lenguaje natural dentro del software de analisis, respondiendo preguntas del usuario sobre una prueba ya procesada por las comprobaciones fisicas de Vecburn.
- Formacion y onboarding interno: como el modelo explica resultados en terminos sencillos, puede usarse como apoyo para nuevos ingenieros que se familiarizan con patrones de fallo habituales en hot-fire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Al tratarse de un modelo de 0,1B de parametros, las estimaciones tipicas para modelos de este tamano estarian por debajo de 1 GB en cuantizaciones de 4 bits, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del modelo, aunque no hay especificaciones publicadas que lo confirmen.
- Opciones de despliegue: el repositorio distribuye pesos GGUF, por lo que es compatible con ejecutores GGUF como llama.cpp u Ollama; tambien se etiqueta como compatible con endpoints y libreria transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada, dado que VecitAI-Mini-0.1B es un modelo de nicho muy especifico. La comparativa no esta disponible.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Vecburn/VecitAI-Mini-0.1B-GGUF | 0,1B (no verificado) | no disponible | Apache 2.0 | Enfoque en pruebas hot-fire de motores cohete, offline |
| Alternativas comparables | no disponible | no disponible | no disponible | No se identifican en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se publica informacion sobre sesgos.
- Riesgo de alucinacion: un modelo de 0,1B de parametros tiene habitualmente una capacidad limitada de razonamiento y mayor propension a generar informacion incorrecta; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto: la longitud de contexto no esta especificada, lo que impide garantizar el manejo de documentos largos de resultados de prueba.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0, sin restricciones conocidas para uso comercial, pero deben respetarse las condiciones de atribucion de la licencia.
- Caveat de uso en produccion: el modelo esta pensado para explicar y sugerir, no para tomar decisiones de seguridad; debe validarse con los procedimientos de ingenieria del equipo antes de usarse en operaciones reales de propulsion.
- Alcance del recuento de parametros sin verificar: el tamano de 0,1B proviene del nombre del modelo, no de una verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Vecburn/VecitAI-Mini-0.1B-GGUF
- Sitio web de Vecburn: https://vecburn.com
- Demo: https://demo.vecburn.com
- Chat: https://chat.vecburn.com
