# RadixArk/Beam-1.0-501B-A23B-6layer

## Resumen

Beam-1.0-501B-A23B-6layer es un recorte parcial del modelo base reflection/Beam-1.0-501B-A23B, publicado por RadixArk bajo licencia Apache 2.0. No se trata de un modelo entrenado de forma independiente, sino de una extraccion de las seis primeras capas decodificadoras del modelo original, conservando todos los expertos, los embeddings, la normalizacion final y la cabeza LM. Los metadatos de capa se han truncado a seis entradas.

El identificador del repositorio (501B-A23B) sugiere una arquitectura de mezcla de expertos con aproximadamente 501.000 millones de parametros totales y 23.000 millones activos, aunque el autor no publica especificaciones detalladas en la model card. La model card indica explicitamente que el artefacto esta destinado unicamente a CI de Miles ("For Miles CI only"), por lo que su interes practico es limitado fuera de ese contexto de pruebas.

Su relevancia actual es, por tanto, acotada: sirve como fixture de integracion para validar pipelines de carga, particionado y ejecucion con arquitecturas MoE de gran escala, pero no esta pensado para inferencia real ni para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), segun el identificador del modelo; detalles no disponibles |
| Parametros totales | 501B (segun identificador; no verificado) |
| Parametros activos | 23B (segun identificador; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | reflection/Beam-1.0-501B-A23B |
| Tamano del repositorio | 66,7 GB |
| Capas incluidas | 6 primeras capas decodificadoras (mas embeddings, final norm y LM head) |

## Arquitectura y entrenamiento

El repositorio contiene una version truncada del modelo base reflection/Beam-1.0-501B-A23B. La model card indica que se han retenido las seis primeras capas decodificadoras con todos los expertos, los embeddings, la normalizacion final y la cabeza LM, y que los metadatos de capa se han truncado a seis entradas. No se especifica el tipo exacto de atencion, el numero de cabezas, la dimension oculta ni la estrategia de enrutamiento de expertos.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF, DPO u otras). Tampoco se documentan innovaciones tecnicas adicionales. El modelo base no aparece descrito en la informacion proporcionada, por lo que no es posible detallar su proceso de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva, heredada de la arquitectura del modelo base (no verificada en este recorte).
- Razonamiento, codigo y matematicas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

Debido a que el modelo solo conserva seis capas decodificadoras, su comportamiento como generador de texto completo no esta garantizado y la model card no documenta ninguna capacidad funcional.

## Casos de uso

- Pruebas de integracion continua (CI) de Miles: el autor indica explicitamente que el modelo es "for Miles CI only", por lo que su uso previsto es validar la carga, el particionado y la ejecucion de un checkpoint MoE de gran escala en el pipeline de CI de Miles.
- Validacion de cargadores de safetensors con checkpoints truncados: util para comprobar que las herramientas de carga manejan correctamente metadatos de capa reducidos a seis entradas y pesos parciales.
- Pruebas de sharding y paralelismo de tensor/pipeline: al conservar todos los expertos y la cabeza LM, permite ejercitar rutas de codigo de reparto de pesos sin necesidad de descargar el modelo completo.
- Verificacion de compatibilidad de conversores a GGUF u otros formatos: sirve como caso de prueba para conversores que deben detectar checkpoints incompletos.
- Desarrollo de utilidades de inspeccion de checkpoints: permite probar scripts que leen configuracion, numero de capas y estructura de expertos en un modelo de gran tamano pero reducido en profundidad.
- Benchmarking de infraestructura de carga: con 66,7 GB de pesos en safetensors, es un caso realista para medir tiempos de carga y consumo de memoria en nodos de entrenamiento o inferencia.

No se recomienda su uso para generacion de texto en produccion, atencion al cliente, generacion de codigo ni ninguna tarea de inferencia real, dado que se trata de un recorte parcial destinado a CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 66,7 GB en safetensors, lo que da una cota inferior aproximada de memoria para cargar los pesos en precision de almacenamiento, pero no se especifica la precision ni el modelo completo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (66,7 GB) supera la VRAM de la mayoria de GPU de consumo actuales en una sola tarjeta.
- Opciones de despliegue: no disponible. Al ser un recorte de seis capas destinado a CI, no se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento del modelo base reflection/Beam-1.0-501B-A23B.

## Limitaciones y advertencias

- Modelo truncado: solo contiene las seis primeras capas decodificadoras; no es un modelo funcional completo y no debe usarse para inferencia real.
- Uso previsto restringido: la model card indica "For Miles CI only"; su uso fuera de ese contexto no esta respaldado por el autor.
- Parametros sin verificar: el aviso de Hugging Face indica que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Sin informacion de sesgos, alucinacion o limitaciones de idioma: no disponible.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al tratarse de un artefacto de CI no hay garantia de calidad ni soporte.
- Sin datos de entrenamiento ni de alineacion: no es posible evaluar riesgos de sesgo o de generacion de contenido danino.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/RadixArk/Beam-1.0-501B-A23B-6layer
- Modelo base: https://huggingface.co/reflection/Beam-1.0-501B-A23B
- Revision del modelo base citada en la model card: https://huggingface.co/reflection/Beam-1.0-501B-A23B/tree/26ffcbfd40e0167180348f80658bc36f33fe9b10
