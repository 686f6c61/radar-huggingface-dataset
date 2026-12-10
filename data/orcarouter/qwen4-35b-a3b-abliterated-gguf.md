# orcarouter/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una version cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario orcarouter. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo eliminadas del espacio de activaciones para reducir las negativas del modelo ante determinadas peticiones, y distribuida exclusivamente en formato GGUF para su uso con llama.cpp y entornos de inferencia local.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros nominales (el repositorio declara 56.376.690.560 parametros reales en safetensors, probablemente contando todos los expertos) y aproximadamente 3.000 millones de parametros activos por token, disenado para tareas de razonamiento, generacion de codigo y flujos agenticos. Los tags indican soporte para ingles y chino, capacidades de tool calling y modo de razonamiento.

Su relevancia actual radica en que ofrece una alternativa sin censura y ejecutable en hardware de consumo mediante cuantizaciones GGUF (incluye ficheros con imatrix), con una licencia Apache 2.0 que permite uso comercial. El repositorio tiene acceso restringido: es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 56.376.690.560 (reales en safetensors); 35B nominales en la nomenclatura |
| Parametros activos | Aproximadamente 3B por token (segun el sufijo A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con variantes imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con enrutamiento disperso: de los 35.000 millones de parametros nominales, solo unos 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. Los tags del repositorio confirman especializacion en razonamiento, codigo y uso agentico, ademas de soporte de tool calling.

La variante abliterated se obtiene mediante tecnicas de ablacion de direcciones en el espacio de activaciones del modelo original, orientadas a eliminar el comportamiento de rechazo aprendido durante el alineamiento. Esta intervencion se aplica sobre los pesos del modelo base y posteriormente se cuantiza a GGUF, con ficheros generados mediante imatrix para preservar la calidad en tasas de compresion agresivas. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento con modo de pensamiento (etiquetas think) heredado del modelo base.
- Generacion y comprension de codigo en multiples lenguajes de programacion.
- Soporte de tool calling y function calling, segun los tags del repositorio.
- Capacidades agenticas para razonamiento multi-paso y ejecucion de tareas encadenadas.
- Comportamiento sin censura (uncensored) gracias a la ablacion de direcciones de rechazo.
- Ejecucion local mediante llama.cpp y runtimes compatibles con GGUF.
- Compatibilidad con endpoints de API (tag endpoints_compatible).

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un IDE o CLI para autocompletar, explicar y refactorizar codigo, ejecutandose en una estacion de trabajo con GPU de consumo gracias a su naturaleza MoE con solo 3B parametros activos.
- Automatizacion agentica en pipelines de CI/CD: con soporte de tool calling, puede invocarse desde orquestadores para analizar fallos de build, proponer parches y encadenar pasos de razonamiento multi-paso.
- Procesamiento de documentacion tecnica en ingles y chino: util para equipos que trabajan con documentacion bilingue y necesitan resumenes o traduccion tecnica sin depender de servicios en la nube.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento de un modelo sin las capas de rechazo, comparandolo con el modelo base en tareas de evaluacion de sesgos y robustez.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material editorial donde el modelo base aplicaria filtros de contenido.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp, los datos no salen de la infraestructura del usuario, lo que resulta adecuado para sectores regulados.
- Prototipado rapido de asistentes conversacionales: la cuantizacion GGUF permite arrancar un servidor de inferencia en minutos con Ollama o llama.cpp para validar productos antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dependera de la cuantizacion elegida; el repositorio ocupa 128 GB en total, por lo que las variantes individuales van desde aproximadamente 20 GB (Q4) hasta mas de 70 GB (Q8), aunque los niveles exactos no estan disponibles.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones mas altas; RTX 4090 (24 GB) viable con cuantizaciones Q4 o inferiores.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas usando cuantizaciones agresivas; en GPUs con menos VRAM puede ejecutarse parcialmente con offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con la API de llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF | 35B nominales (56,4B reales) | ~3B | No disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B nominales | ~3B | No disponible | Apache 2.0 | Safetensors |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La ablacion de rechazo puede degradar la coherencia en tareas que requieren juicio etico o moderacion, y aumenta el riesgo de generar contenido inapropiado en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta garantizado.
- Acceso restringido en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargar.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original, especialmente en cuantizaciones bajas.
- Aunque la licencia Apache 2.0 permite uso comercial, el despliegue de una variante abliterated exige politicas de moderacion propias para cumplir normativas de contenido.
- No se dispone de datos sobre longitud de contexto maxima, lo que limita la planificacion de cargas con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
