# pebble-labs/Pebble-25M

## Resumen

Pebble-25M es un modelo de lenguaje de pequeno tamano (25,7 millones de parametros) publicado por el colectivo pebble-labs, derivado del modelo base `bascilly-ai/Pebble-25M` mediante un fine-tuning. La arquitectura declarada en las etiquetas del repositorio es Mamba2, un modelo de espacio de estados (SSM) en lugar de un transformer clasico, lo que en principio ofrece un coste de inferencia lineal con la longitud de secuencia y un consumo de memoria mas predecible que la atencion cuadratica.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors y requiere codigo personalizado (`custom_code`) para su carga, ya que la arquitectura Mamba2 no forma parte de las implementaciones estandar de transformers. Su tamano lo situa en la categoria de modelos ultra-ligeros, pensados para ejecucion en CPU, dispositivos de borde o entornos con restricciones severas de memoria.

La model card publicada es extremadamente escasa: unicamente atribuye el credito al modelo base de bascilly AI y no aporta informacion sobre datos de entrenamiento, capacidades, idiomas o evaluacion. Cualquier uso en produccion deberia ir precedido de una evaluacion propia, dado que no existe documentacion tecnica que respalde su comportamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba2 (modelo de espacio de estados, segun etiquetas del repositorio) |
| Parametros totales | 25.731.894 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `custom_code` para la carga) |

## Arquitectura y entrenamiento

La unica informacion arquitectonica disponible proviene de las etiquetas del repositorio, que identifican el modelo como Mamba2. Mamba2 es una evolucion de los modelos de espacio de estados selectivos que sustituye la atencion por un mecanismo de recurrencia con parametros dependientes de la entrada, con un coste de computo y memoria lineal respecto a la longitud de la secuencia. Esto lo hace atractivo para secuencias largas y despliegues con poca memoria, aunque no se dispone de confirmacion independiente sobre la configuracion exacta (numero de capas, dimension del estado, cabezas) ni sobre el tokenizador empleado.

No se ha publicado informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de fases de ajuste supervisado o preferencias (RLHF/DPO), ni sobre innovaciones adicionales como decodificacion especulativa. El modelo es un fine-tuning del checkpoint `bascilly-ai/Pebble-25M`, pero se desconoce que datos se emplearon en ese ajuste y con que objetivo.

## Capacidades

- Generacion de texto autoregresiva: capacidad esperable por tratarse de un modelo de lenguaje, aunque no verificada ni documentada por el autor.
- Razonamiento y matematicas: no disponible; no hay evaluacion publicada.
- Generacion de codigo: no disponible; no hay evidencia de entrenamiento especifico en codigo.
- Tool calling / function calling: no disponible; no se documenta soporte de plantillas de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponible; no se declaran.
- Eficiencia en secuencias largas: potencialmente favorable por la arquitectura Mamba2, si bien el contexto maximo no esta documentado.

## Casos de uso

- Clasificacion y etiquetado de texto en el borde: con 25,7 M de parametros el modelo puede ejecutarse en CPU o en microcontroladores con memoria limitada, lo que permite tareas de filtrado o categorizacion local sin enviar datos a la nube.
- Experimentacion academica con arquitecturas SSM: util como banco de pruebas de bajo coste para estudiar el comportamiento de Mamba2 a pequena escala, comparar con transformers del mismo tamano o validar pipelines de entrenamiento.
- Prototipado rapido de asistentes conversacionales: sirve para validar interfaces y flujos de producto antes de migrar a un modelo mayor, gracias a su baja latencia y a su reducido espacio en disco (0,1 GB de repositorio).
- Generacion de texto auxiliar en entornos offline: por ejemplo, completado de campos, resumenes muy cortos o respuestas plantilla en aplicaciones de escritorio o moviles sin conectividad.
- Base para fine-tuning especifico de dominio: al ser Apache 2.0 y de tamano reducido, es viable reentrenarlo con presupuesto modesto para dominios acotados (soporte tecnico, formularios, textos regulatorios).
- Educacion y docencia: adecuado para demostrar el funcionamiento interno de un modelo de lenguaje y de una arquitectura de espacio de estados en cursos y talleres, donde el coste de inferencia es un factor critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision fp32 el modelo ocupa aproximadamente 103 MB de pesos; en fp16 unos 51 MB; en int8 unos 26 MB. A ello hay que sumar el estado recurrente y el cache de activaciones, no cuantificados en la documentacion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria es suficiente; el modelo no requiere A100 ni H100. Una RTX 4090 o una RTX 3060 quedan ampliamente sobredimensionadas.
- GPU de consumo: cabe en practicamente cualquier GPU de consumo e integrada, e incluso en CPU sin aceleracion dedicada.
- Opciones de despliegue: no verificadas. Al requerir `custom_code`, es probable que necesite `trust_remote_code=True` en transformers; no hay evidencia de soporte en llama.cpp, Ollama, vLLM o TGI, dado que Mamba2 no esta integrado en la mayoria de estos motores.
- Latencia y throughput: no disponibles. Por su tamano, la latencia por token deberia ser de pocos milisegundos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pebble-25M (pebble-labs) | 25,7 M | Mamba2 | no disponible | Apache 2.0 | Hugging Face, requiere custom code |
| bascilly-ai/Pebble-25M | 25,7 M (modelo base) | Mamba2 | no disponible | no disponible | Hugging Face |
| Modelos transformer de ~25 M (p. ej. variantes pequenas de GPT-2) | 20-30 M | Transformer | 1024 tokens tipicamente | variable (MIT, Apache) | Amplia, integrados en transformers |

No se dispone de datos de rendimiento comparativo entre estas alternativas. La ventaja principal de Pebble-25M frente a transformers del mismo tamano es teorica (coste lineal en secuencias largas), pero carece de evaluacion que la respalde.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card no describe datos de entrenamiento, idiomas ni capacidades, lo que impide anticipar su comportamiento.
- Riesgo elevado de alucinacion y de texto incoherente: con 25,7 M de parametros la capacidad de generar contenido factual es muy limitada, incluso en modelos bien entrenados.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos de genero, raza, idioma o dominio.
- Cobertura idiomatica incierta: no se declaran idiomas; el castellano no esta confirmado.
- Dependencia de codigo personalizado: la carga requiere `custom_code`, lo que implica revisar y confiar en el codigo del repositorio antes de ejecutarlo, con el riesgo de seguridad asociado.
- Sin soporte conocido en motores de inferencia estandar: la integracion en vLLM, llama.cpp, Ollama o TGI no esta verificada y podria no ser posible sin trabajo adicional.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero al derivar de un modelo base cuyas condiciones no se detallan, conviene verificar la licencia del checkpoint original `bascilly-ai/Pebble-25M` antes de desplegarlo.
- No apto para produccion sin evaluacion previa: la ausencia de benchmarks y de documentacion desaconseja su uso en aplicaciones criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pebble-labs/Pebble-25M
- Modelo base: https://huggingface.co/bascilly-ai/Pebble-25M
- Paper de Mamba2 (referencia arquitectonica, no enlazado en la model card): no disponible en la informacion proporcionada
- Blog, repositorio o demo del autor: no disponible en la informacion proporcionada
