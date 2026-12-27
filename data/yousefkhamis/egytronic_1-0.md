# YousefKhamis/Egytronic_1.0

## Resumen

Egytronic_1.0 es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.1-8B` publicado por YousefKhamis, bajo el paraguas del estudio de software Egytronic (Egipto). Se distribuye como un unico fichero GGUF en precision float16, pensado para pruebas locales con llama.cpp. El propio autor lo etiqueta como `research-experiment` y advierte explicitamente de que no es un modelo frontera ni esta listo para produccion.

El interes del lanzamiento no reside en los pesos, sino en el flujo de trabajo: es la primera ejecucion completa y publicada de un pipeline de entrenamiento, exportacion, documentacion y evaluacion por parte del laboratorio. El modelo trabaja con ingles y arabe y hereda la licencia Llama 3.1 Community License, con sus obligaciones de atribucion y politica de uso aceptable.

Con 8.030.261.248 parametros y un tamano de repositorio de 16,1 GB, el modelo es util como referencia tecnica para quien quiera inspeccionar un fine-tune pequeno sobre Llama 3.1 8B, pero no como candidato para despliegues reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de meta-llama/Llama-3.1-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del base, sin documentar en la model card) |
| Tipos de cuantizacion | float16 GGUF unicamente; el autor indica que no existen variantes cuantizadas de menor precision |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (float16) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B: un transformer denso de 8.030.261.248 parametros, con el tokenizador y el vocabulario originales del modelo base de Meta. Sobre esos pesos se aplico un ajuste fino supervisado con un conjunto de instrucciones interno publicado como `Egytronic-1.0-dataset`.

El autor no documenta en este repositorio el script de entrenamiento, los hiperparametros ni las semillas aleatorias, y senala explicitamente que esa falta de documentacion es una de las tareas pendientes del experimento. No hay informacion sobre volumen de tokens, composicion del dataset, RLHF, DPO ni sobre ninguna innovacion tecnica adicional. El unico artefacto de entrenamiento publicado es el dataset de instrucciones, descrito como pequeno y sin curar.

## Capacidades

- Generacion de texto en ingles y arabe como resultado del ajuste fino sobre instrucciones.
- Hereda las capacidades basicas del modelo base Llama 3.1 8B (razonamiento, codigo, matematicas), aunque sin mediciones propias que lo confirmen.
- No hay garantia de chat template ni soporte documentado de tool calling o function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking), vision, audio ni otras modalidades.
- No hay afinado de seguridad ni red teaming asociado al modelo.

## Casos de uso

- Evaluacion comparativa de fine-tunes sobre Llama 3.1 8B: el modelo sirve como caso de estudio de un pipeline completo (entrenamiento, exportacion GGUF, evaluacion) para quienes disenen sus propios experimentos.
- Pruebas locales de llama.cpp: el fichero float16 GGUF permite cargar el modelo en un entorno de desarrollo para validar el formato y el flujo de inferencia sin infraestructura en la nube.
- Investigacion sobre modelos arabes-ingleses: con arabe e ingles como idiomas declarados, puede emplearse para inspeccionar el comportamiento de un fine-tune pequeno en esa combinacion linguistica.
- Docencia y talleres sobre ajuste fino: la model card documenta el flujo y los artefactos, lo que facilita usarlo como material didactico en cursos de IA aplicada.
- Analisis de contaminacion y calidad de datos: al estar publicado el dataset asociado, es posible reproducir experimentos de evaluacion y estudiar el efecto de un conjunto pequeno y no curado.
- Banco de pruebas de infraestructura: el tamano de repositorio (16,1 GB) sirve para validar almacenamiento, descarga y despliegue de GGUF de 8B en float16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card incluye una tabla con las celdas marcadas como "not run" para MMLU, HellaSwag, GSM8K y WikiText-2 ppl, e indica que no se reclama ningun resultado hasta que el arnes de evaluacion del repositorio los produzca.

## Requisitos de hardware

- VRAM estimada para inferencia: al publicarse solo en float16, se necesitan aproximadamente 16 GB de VRAM para cargar los pesos, mas la memoria del contexto y del KV cache.
- GPU recomendadas: A100 40 GB o H100 80 GB para mayor holgura; en consumer, RTX 4090 (24 GB) puede cargar el modelo en float16.
- GPU consumer mas modestas (16 GB o menos) no lo cargaran en float16 sin cuantizacion adicional, que el autor no ha publicado.
- Opciones de despliegue: llama.cpp es la via prevista (el artefacto es un GGUF); no hay documentacion de vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Egytronic_1.0 | 8,03 B | no disponible | sin evaluar (tabla vacia) | Llama 3.1 Community License | GGUF float16 en Hugging Face |
| meta-llama/Llama-3.1-8B (base) | 8,03 B | segun model card de Meta | segun model card de Meta | Llama 3.1 Community License | pesos oficiales en Hugging Face |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | segun model card de Meta | segun model card de Meta | Llama 3.1 Community License | pesos oficiales en Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | segun model card de Meta | segun model card de Meta | Llama 3.2 Community License | pesos oficiales en Hugging Face |

## Limitaciones y advertencias

- Modelo de investigacion, no apto para produccion: el autor lo declara explicitamente y advierte de que las salidas no estan revisadas.
- Entrenado con un conjunto pequeno y sin curar en una unica ejecucion: cabe esperar sobreajuste, repeticiones y errores confiados.
- No evaluado: no existe ningun dato de MMLU, HellaSwag, GSM8K ni perplejidad, por lo que no se puede comparar su calidad con el modelo base.
- Sin afinado de seguridad, sin red teaming y sin soporte tecnico; no debe usarse en decisiones medicas, legales, financieras ni criticas para la seguridad.
- El documento hereda la Llama 3.1 Community License junto con la politica de uso aceptable de Meta; cualquier redistribucion debe conservar la atribucion "Built with Llama".
- Solo existe una exportacion en float16, lo que limita el despliegue en hardware con menos de 16 GB de VRAM.
- No hay garantia de chat template, ni de tool calling, agentes o capacidades multi-paso.
- Riesgo de alucinacion y sesgos heredados del modelo base, sin analisis adicional publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YousefKhamis/Egytronic_1.0
- Dataset: https://huggingface.co/YousefKhamis/Egytronic-1.0-dataset
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Sitio del estudio: https://egytronic.pages.dev/
- Trabajos: https://egytronic.pages.dev/work/
- Blog: https://egytronic.pages.dev/blog/
- Codigo: https://github.com/yk445kauod-coder
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
