# simpledirect/Vinci-Prova-7B-1.0-GGUF

## Resumen

Vinci-Prova-7B-1.0-GGUF es la distribucion en formato GGUF cuantizado del modelo simpledirect/Vinci-Prova-7B-1.0, un modelo de lenguaje de 7.248.023.552 parametros desarrollado por simpledirect. El repositorio contiene cuatro builds del mismo modelo base: una conversion sin cuantizar en f16 y tres niveles de cuantizacion K-quant y entero de 8 bits (Q4_K_M, Q5_K_M, Q8_0), pensados para ejecucion local mediante llama.cpp y herramientas compatibles.

La relevancia de esta publicacion es mas metodologica que de rendimiento: la model card es explicitamente conservadora y advierte de que ningun archivo GGUF del repositorio ha sido evaluado. Todas las mediciones publicadas por el autor corresponden a los pesos sin cuantizar del repositorio principal, no a estas builds, por lo que no se ofrece ninguna puntuacion por nivel de cuantizacion ni recomendacion de que archivo usar. El trabajo se enmarca en una linea de investigacion sobre transferencia de personaje ("character transfer"), documentada en el informe tecnico Vinci Technical Report No. 1 y su continuacion, el No. 2.

El modelo se distribuye bajo licencia Apache 2.0, con un tamano de repositorio de 31,7 GB, lo que refleja la suma de las cuatro variantes. La informacion publica disponible no detalla arquitectura interna, composicion del dataset de entrenamiento ni idiomas soportados, por lo que en esta ficha esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no aplica (no se ha documentado una arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (sin cuantizar), Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); pesos originales en el repositorio base |
| Modelo base | simpledirect/Vinci-Prova-7B-1.0 |
| Tamano del repositorio | 31,7 GB |
| Descargas | 130 |
| Compatibilidad con endpoints | si (tag endpoints_compatible) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base en la documentacion disponible: no se especifica si se trata de un transformer denso, un hibrido con capas de atencion lineal, un MoE o cualquier otra variante. Tampoco se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado.

Lo que si documenta el autor es el marco de investigacion: el modelo forma parte de un estudio sobre transferencia de personaje recogido en el Vinci Technical Report No. 1, publicado con licencia CC BY 4.0, y en un seguimiento de 1 de septiembre de 2026 (Technical Report No. 2) que aplico la misma receta congelada a tres familias de modelos y no logro establecer portabilidad general entre linajes. Esta segunda entrega no modifica las mediciones del primer informe. Los archivos GGUF de este repositorio son conversiones del modelo base y no incorporan cambios de arquitectura ni de entrenamiento; su unica transformacion es la cuantizacion de pesos.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` del repositorio indica uso previsto en dialogos multi-turno.
- Transferencia de personaje: el modelo esta disenado y evaluado en el contexto de replicar un personaje concreto ("Vinci with Vero"), segun la documentacion del autor.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integracion con infraestructura de inferencia gestionada.
- Ejecucion local: las builds GGUF permiten inferencia en CPU y GPU consumer mediante llama.cpp y derivados.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Despliegue local de un asistente conversacional: la variante Q4_K_M permite ejecutar un modelo de 7B en equipos con GPU consumer, usando llama.cpp u Ollama como runtime, sin dependencia de servicios en la nube.
- Prototipado de personajes conversacionales: dado el enfoque del modelo en transferencia de personaje, resulta adecuado para experimentar con agentes de chat que mantengan una voz y estilo consistentes en conversaciones largas.
- Evaluacion de degradacion por cuantizacion: el repositorio ofrece cuatro niveles del mismo modelo, lo que permite al equipo de desarrollo medir empiricamente como afecta cada tier a la calidad, ya que el autor no publica esas mediciones.
- Integracion en aplicaciones de escritorio o edge: el formato GGUF y la licencia Apache 2.0 facilitan incrustar el modelo en herramientas locales sin obligaciones de redistribucion del codigo propietario.
- Investigacion sobre fidelidad de personaje: util como artefacto reproducible para contrastar los resultados del Technical Report No. 1 y del No. 2 en condiciones de cuantizacion.
- Servicio de inferencia autogestionado: la compatibilidad con endpoints y el formato GGUF permiten montar un servidor propio (por ejemplo, con llama.cpp server o vLLM cuando soporte GGUF) para cargas de trabajo conversacionales de baja concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que ningun archivo GGUF del repositorio ha sido evaluado y que todas las mediciones del autor corresponden a los pesos sin cuantizar del repositorio principal, cuyos valores no se reproducen en la informacion proporcionada. No se dispone por tanto de cifras de MMLU, HumanEval, GSM8K ni de ninguna otra prueba para este modelo ni para sus cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun el tamano de cada archivo GGUF de un modelo de 7,25B parametros):
  - Q4_K_M: en torno a 4,5-5 GB.
  - Q5_K_M: en torno a 5,5-6 GB.
  - Q8_0: en torno a 8-9 GB.
  - f16: en torno a 14,5 GB.
- GPU recomendadas: RTX 3060 de 12 GB o superior para Q4_K_M y Q5_K_M; RTX 4070 Ti, RTX 4080 o RTX 4090 para Q8_0 con margen de contexto; A100 o H100 para f16 con contextos largos y mayor concurrencia.
- Cabe en GPU consumer: si, todas las variantes cuantizadas caben en tarjetas de 8 GB o mas, salvo f16, que requiere 16 GB o mas de VRAM para evitar offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama.cpp server y otros runtimes compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan los pesos originales del repositorio base.
- Latencia y throughput: no disponible. El autor no publica mediciones de velocidad para ninguna de las builds.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo ni identificacion de arquitectura que permitan emparejarlo con alternativas concretas de la misma categoria. Como referencia estructural, cualquier modelo denso de aproximadamente 7.000 millones de parametros con cuantizaciones GGUF equivalentes seria comparable en requisitos de hardware, pero no se dispone de cifras para establecer una comparacion de calidad.

## Limitaciones y advertencias

- Ningun archivo GGUF del repositorio ha sido evaluado: el autor advierte que la cuantizacion altera el comportamiento del modelo y no puede indicar en que direccion ni en que magnitud para cada tier.
- No existe una clasificacion de calidad entre Q4_K_M, Q5_K_M y Q8_0 publicada por el autor, ni un tier recomendado.
- La presencia de un archivo en el repositorio no constituye una afirmacion de rendimiento ni de paridad con los pesos sin cuantizar.
- El Technical Report No. 2 no logro establecer portabilidad general del metodo de transferencia de personaje entre linajes de modelos, lo que limita las conclusiones que pueden extrapolarse del enfoque.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene verificar las condiciones de los pesos del repositorio base y las obligaciones de atribucion.
- Para produccion, es recomendable validar cada tier de cuantizacion con un conjunto de evaluacion propio antes de desplegarlo, dado que no existen mediciones oficiales por archivo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/simpledirect/Vinci-Prova-7B-1.0-GGUF
- Modelo base: https://huggingface.co/simpledirect/Vinci-Prova-7B-1.0
- Vinci Technical Report No. 1 (CC BY 4.0): https://www.getsimpledirect.com/research/papers/prova-character-transfer
- Vinci Technical Report No. 2: https://www.getsimpledirect.com/research/papers/character-transfer-across-three-model-families
