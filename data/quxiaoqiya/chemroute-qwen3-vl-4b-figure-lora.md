# quxiaoqiya/ChemRoute-Qwen3-VL-4B-figure-lora

## Resumen

ChemRoute-Qwen3-VL-4B-figure-lora es un adaptador LoRA congelado, desarrollado por el usuario quxiaoqiya, que especializa el modelo multimodal Qwen3-VL-4B-Instruct para el análisis de figuras y pies de figura en el ámbito de la química y la ciencia de materiales. No es un modelo autónomo: requiere descargar por separado los pesos base de Qwen3-VL-4B-Instruct y cargar el adaptador mediante PEFT. Su función es transformar una imagen científica junto con su pie de figura en un objeto JSON compacto con metadatos estructurados.

El adaptador predice campos como la relevancia y el tipo de figura, la estructura de paneles, las fuentes de evidencia, los objetivos de extracción, las banderas de calidad y, opcionalmente, cajas delimitadoras de regiones. Está pensado como componente de un servicio interno denominado ChemRoute figure-analysis, no como un producto generalista. El repositorio tiene un tamaño de 0,0 GB (solo pesos del adaptador) y registra 52 descargas y 3 likes en el momento de la consulta.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especialización vertical de un VLM de 4B parámetros mediante LoRA; por otro, advierte de que las métricas publicadas proceden de conjuntos de desarrollo y validación muy pequeños (115 y 16 ejemplos), por lo que no permiten extrapolar rendimiento a dominios científicos nuevos. La licencia del adaptador es Apache 2.0, pero el uso del modelo base queda sujeto a su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL-4B-Instruct (image-text-to-text) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (adaptador); el modelo base se rige por su propia licencia |
| Formato de pesos | safetensors (adapter_model.safetensors), cargado con PEFT |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-VL-4B-Instruct, un modelo vision-language de tipo image-text-to-text. La especialización se realiza mediante LoRA (Low-Rank Adaptation) congelada, de modo que los pesos base permanecen intactos y solo se entrenan las matrices de bajo rango. El checkpoint seleccionado es `formal-lr1e-4-seed42::checkpoint-30`, lo que indica una tasa de aprendizaje de 1e-4, semilla 42 y selección en el paso 30. La selección del adaptador se hizo sobre un split de validación de 16 ejemplos, separados por familia de artículos para evitar filtración entre publicaciones.

Los datos de entrenamiento proceden de anotaciones humanas: un split de desarrollo congelado de 115 ejemplos de figuras y un split de validación de 16 ejemplos. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset. Se rechazó otro candidato entrenado con un delta de anotación, que no está representado por este adaptador. El contrato de tarea (prompt congelado y esquema JSON) se distribuye junto con el adaptador para que las aplicaciones mantengan la interfaz estable. Las cajas delimitadoras usan coordenadas enteras de 0 a 1000 con origen en la esquina superior izquierda.

## Capacidades

- Análisis de figuras científicas de química y ciencia de materiales junto con su pie de figura.
- Predicción de un objeto JSON compacto con relevancia y tipo de figura.
- Detección de estructura de paneles dentro de una figura compuesta.
- Identificación de fuentes de evidencia y objetivos de extracción.
- Emisión de banderas de calidad sobre la figura o el pie.
- Generación opcional de cajas delimitadoras de regiones en coordenadas 0-1000.
- Procesamiento multimodal imagen-texto mediante el procesador del modelo base.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni audio en la información disponible.

## Casos de uso

- Enrutamiento de figuras en pipelines de revisión bibliográfica: el adaptador clasifica cada figura por tipo y relevancia, lo que permite descartar automáticamente figuras no informativas antes de pasarlas a un extractor más costoso.
- Extracción estructurada de metadatos para bases de datos de materiales: el JSON de salida con objetivos de extracción y fuentes de evidencia se puede volcar a un esquema relacional para indexar gráficos y tablas de artículos.
- Control de calidad de figuras en preprints: las banderas de calidad permiten marcar figuras con pies ambiguos o paneles mal etiquetados para revisión humana.
- Localización de regiones de interés: las cajas delimitadoras en coordenadas 0-1000 permiten recortar paneles concretos y enviarlos a un OCR o a un modelo de visión especializado.
- Asistencia a revisores y editores: el adaptador resume la estructura de paneles y las fuentes de evidencia de una figura, lo que acelera la comprobación de que el pie describe lo que muestra la imagen.
- Prototipado de asistentes de laboratorio: al ser un adaptador LoRA sobre un VLM de 4B, se puede desplegar en una GPU de consumo para experimentar con flujos de análisis de figuras antes de invertir en modelos mayores.
- Integración en servicios de documentación técnica: el contrato JSON congelado facilita versionar la interfaz de salida y validar el esquema en producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tasa de parseo JSON (40 ejemplos ciegos) | 1,0 |
| Tasa de validez de esquema (40 ejemplos ciegos) | 0,675 |
| Exactitud de tarea en ciega | No calculada (sin respuestas de referencia en el host de entrenamiento) |
| Tamano del split de desarrollo | 115 ejemplos |
| Tamano del split de validacion | 16 ejemplos |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores proceden de una ejecución ciega de 40 ejemplos y no establecen rendimiento en dominios científicos nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un VLM de 4B en bfloat16, se requiere espacio para los pesos base más el adaptador y las activaciones de visión.
- GPU recomendadas: no declaradas en la model card; el entorno de origen usó PyTorch 2.6.0+cu124, lo que sugiere GPU NVIDIA con CUDA 12.4.
- GPU de consumo: no se confirma compatibilidad; un modelo de 4B en bfloat16 puede caber en GPU de consumo con VRAM suficiente, pero debe verificarse en el entorno destino.
- Opciones de despliegue: carga mediante Transformers, PEFT y Accelerate; el repositorio incluye `infer.py` para inferencia de una sola imagen. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Dependencias declaradas: PyTorch 2.6.0+cu124, Transformers 4.57.1, PEFT 0.17.1, Accelerate 1.7.0, Pillow 11.3.0, huggingface-hub 0.36.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemRoute-Qwen3-VL-4B-figure-lora | Adaptador sobre base de 4B | No disponible | Figuras de química y materiales | Apache 2.0 (adaptador) | Hugging Face, 52 descargas |
| Qwen3-VL-4B-Instruct | 4B | No disponible | VLM generalista | La del modelo base | Hugging Face |
| Alternativas de VLM especializados en ciencia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o VLMs científicos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin los pesos base de Qwen3-VL-4B-Instruct no funciona, y el uso del base queda sujeto a su licencia.
- El JSON de salida puede ser inválido o incorrecto; la tasa de validez de esquema en la prueba ciega fue de 0,675, es decir, aproximadamente un tercio de las salidas no cumplió el esquema.
- No debe tratarse como fuente de hechos experimentales verificados; las conclusiones científicas y las cajas delimitadoras deben revisarse contra la figura original.
- Los conjuntos de desarrollo y validación son muy pequeños (115 y 16 ejemplos) y están separados por familia de artículos; no se establece rendimiento en dominios o publicaciones nuevas.
- No se calculó la exactitud de tarea en la prueba ciega por falta de respuestas de referencia.
- Los idiomas soportados no están declarados.
- La revisión del modelo base está fijada en `ebb281ec70b05090aa6165b016eac8ec08e71b17`; los pesos base no se rehashearon durante el empaquetado.
- El código de ejemplo no ha sido validado de forma independiente contra una copia recién descargada del Hub.
- El identificador del adaptador en los ejemplos de carga (`quxiaoqiya/ChemRoute-20260817`) difiere del ID del repositorio (`quxiaoqiya/ChemRoute-Qwen3-VL-4B-figure-lora`), lo que puede provocar errores de resolución; conviene verificar cuál es el publicado.
- No se documentan sesgos conocidos ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0 del adaptador.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/quxiaoqiya/ChemRoute-Qwen3-VL-4B-figure-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
