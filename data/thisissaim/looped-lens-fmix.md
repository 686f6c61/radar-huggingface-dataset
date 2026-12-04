# thisissaim/looped-lens-fmix

## Resumen

Looped-lens-fmix es un conjunto de pesos publicados por el usuario thisissaim (bajo el nombre de equipo "Team Miss Chanandler Bong") para el NDIF Looped Lens Challenge. No se trata de un modelo de lenguaje generativo, sino de una "lente" de interpretabilidad mecanística: un artefacto de sondeo (probe) entrenado sobre las activaciones internas de un modelo base denominado "Inkling 2 Mini" para leer y decodificar información en posiciones concretas de sus capas.

El artefacto se denomina Block-Mixed Looped Run-On Lens con identificador `fmix_r32` y se distribuye como un único fichero de pesos `stream_alt_final.safetensors` de 2,13 MB. La model card es extremadamente escueta y no documenta arquitectura del modelo base, datos de entrenamiento, idiomas ni resultados de evaluación, por lo que la mayor parte de las especificaciones habituales quedan como no disponibles.

Su relevancia es acotada y de nicho: sirve a investigadores que trabajan en interpretabilidad de transformers y que participan o replican el challenge citado. No es un modelo desplegable para tareas de generación, sino un componente para analizar representaciones internas en las visitas de capa indicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad (probe) sobre modelo base "Inkling 2 Mini"; no disponible el detalle de la arquitectura base |
| Parametros totales | no disponible (fichero de pesos de 2,13 MB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos publicados en fp16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`stream_alt_final.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es una lente de bucle (looped lens) con mezcla de bloques, identificada como `fmix_r32`. Se compone de tensores por visita `v`, concretamente `v{v}.gamma`, `v{v}.down`, `v{v}.up` y `v{v}.bias`, en precisión fp16. Las visitas documentadas son `[26, 28, 29, 34, 36, 38, 41]`, correspondientes a la Pass 2 y Pass 3 del esquema de lectura, con `read_position` canónico sobre el último token. La estructura gamma/down/up/bias sugiere una transformación afín de baja dimensionalidad (proyección down/up con ganancia gamma y sesgo) aplicada sobre las activaciones del modelo base en cada visita.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO, algo por otra parte impropio de este tipo de artefactos. Tampoco se documenta ninguna innovación técnica más allá de la propia mezcla de bloques y el esquema de lectura por visitas.

## Capacidades

- Lectura de activaciones internas del modelo base Inkling 2 Mini en las visitas de capa 26, 28, 29, 34, 36, 38 y 41.
- Sondeo sobre la posición del último token (`read_position` canónico) en Pass 2 y Pass 3.
- Mezcla de bloques (`fmix`) con proyección de rango 32.
- No es un modelo generativo: no produce texto, no razona, no genera código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Investigación en interpretabilidad mecanística: usar la lente para proyectar activaciones de capas intermedias y finales de Inkling 2 Mini y analizar qué información es linealmente decodificable en cada visita.
- Replicación del NDIF Looped Lens Challenge: cargar los pesos para reproducir los resultados del equipo y compararlos con otras lentes del mismo challenge.
- Análisis de representaciones por capa: comparar las visitas 26 a 41 para estudiar cómo evoluciona la información a lo largo de las pasadas 2 y 3.
- Auditoría de sesgos internos: aplicar la lente sobre prompts controlados para detectar direcciones latentes asociadas a atributos concretos en el modelo base.
- Docencia y formación: emplear el artefacto como ejemplo práctico de construcción de probes lineales de bajo rango sobre transformers.
- Validación de pipelines de interpretabilidad: integrar la lente en herramientas de análisis de activaciones para verificar la coherencia de las lecturas en el último token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM para el artefacto: despreciable (2,13 MB en fp16).
- VRAM para el modelo base Inkling 2 Mini: no disponible, al no documentarse su tamaño.
- GPU recomendadas: no disponibles; dependen íntegramente del modelo base sobre el que se aplica la lente.
- Compatibilidad con GPU de consumo: el artefacto en sí cabe en cualquier GPU; el modelo base es el factor limitante y no está especificado.
- Opciones de despliegue: carga directa de safetensors con bibliotecas de tensores (PyTorch, safetensors); no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| looped-lens-fmix (este) | Lente de interpretabilidad | no disponible (2,13 MB) | no disponible | MIT | Hugging Face |
| Otras lentes del NDIF Looped Lens Challenge | Lentes de interpretabilidad | no disponible | no disponible | no disponible | no disponible |
| Modelos base tipo Inkling 2 Mini | Modelo de lenguaje | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La model card no documenta el modelo base, los datos de entrenamiento ni los resultados, lo que impide evaluar su fiabilidad.
- Al ser una lente de interpretabilidad, sus lecturas no son interpretaciones causales garantizadas y pueden reflejar correlaciones espurias.
- Riesgo de sobreinterpretación: las proyecciones de baja dimensionalidad pueden capturar información no semántica.
- Dependencia estricta del modelo base Inkling 2 Mini y de las visitas de capa concretas; no es reutilizable con otros modelos.
- Idiomas soportados no documentados.
- Licencia MIT permite uso comercial del artefacto, pero no aclara los derechos sobre el modelo base ni sobre los datos subyacentes.
- Sin descargas ni validación comunitaria (0 descargas, 0 likes en el momento de la consulta), lo que reduce la confianza en su reproducibilidad.
- No apto para producción en tareas de generación, clasificación o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/thisissaim/looped-lens-fmix
- NDIF Looped Lens Challenge: no disponible en la información proporcionada.
