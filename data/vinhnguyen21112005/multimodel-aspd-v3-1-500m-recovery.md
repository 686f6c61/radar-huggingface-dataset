# VinhNguyen21112005/multimodel-ASPD-v3.1-500M-recovery

## Resumen

Multimodel ASPD v3.1 (recovery de 500M) es un checkpoint de investigación publicado por el usuario VinhNguyen21112005 en Hugging Face. No es un modelo de lenguaje listo para usar, sino el estado final original de un entrenamiento de descomposición de parámetros ASPD sobre tres modelos base: google/gemma-2-2b-it, HuggingFaceTB/SmolLM2-1.7B-Instruct e ibm-granite/granite-3.3-2b-instruct. El checkpoint corresponde al paso 61.036, con 500.006.912 anclas alineadas aceptadas y cero anclas repetidas.

El artefacto incluye payloads de PyTorch Distributed Checkpoint propiedad del modelo, estado del optimizador, estado de RNG y scheduler por rango, estado de stream y bases de datos SQLite de recuperación. El repositorio ocupa 42,0 GB y está etiquetado con los términos `interpretability`, `aspd` y `pytorch`. La licencia declarada es `gemma`, lo que implica que el uso queda sujeto a los Gemma Terms of Use, mientras que SmolLM2 y Granite se distribuyen bajo Apache 2.0 por sus publicadores originales.

Su relevancia es exclusivamente de investigación en interpretabilidad y descomposición de parámetros entre modelos. No es un modelo autónomo de Transformers y no debe tratarse como tal: requiere el código de entrenamiento original y las revisiones fijadas de configuración y tokenizador para su restauración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de descomposición ASPD sobre tres modelos base; no es un modelo Transformers autónomo) |
| Parametros totales | No disponible (el nombre indica 500M; el checkpoint declara 500.006.912 anclas alineadas aceptadas, no parámetros del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use); modelos base SmolLM2 y Granite bajo Apache 2.0 |
| Formato de pesos | PyTorch Distributed Checkpoint (payloads DCP, optimizador, RNG/scheduler por rango, estado de stream y bases SQLite); no es un checkpoint estándar de Transformers |

## Arquitectura y entrenamiento

El artefacto es el checkpoint final original del paso 61.036 de un entrenamiento de descomposición de parámetros ASPD sobre tres modelos: Gemma 2 2B IT, SmolLM2 1.7B Instruct y Granite 3.3 2B Instruct. El autor indica que se trata de la descomposición original de tres modelos, con 500.006.912 anclas alineadas aceptadas y cero anclas repetidas. La ejecución de origen utilizó el commit 5ca3b43 del repositorio ntvinh2005/multimodel-ASPD y el trabajo de Slurm 50921024.

No se proporcionan detalles sobre la arquitectura interna del mecanismo ASPD, la composición del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO. El manifiesto canónico del checkpoint tiene SHA-256 `735cd57374090db7c0145315d01d9f447799a77a37941d66e4bbeafa412b4969`. La restauración requiere descargar una revisión fijada del Hub tras la aparición de `checkpoint/COMPLETE` y `SHA256SUMS`, verificar con `sha256sum -c SHA256SUMS`, renombrar el directorio `checkpoint/` como `step-000061036` y usar las revisiones coincidentes de configuración y tokenizador.

## Capacidades

- No es un modelo de inferencia: no se ha publicado ninguna capacidad de generación de texto, razonamiento, código, matemáticas o visión para este checkpoint.
- No hay soporte documentado de tool calling ni function calling.
- No hay soporte documentado de agentes ni razonamiento multi-paso.
- No hay información sobre capacidades multilingües.
- El propósito declarado es la investigación en interpretabilidad y descomposición de parámetros ASPD.
- Incluye estado completo de entrenamiento (optimizador, RNG, scheduler, stream y bases SQLite) para reanudar o analizar la ejecución original.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: el checkpoint permite reanudar o auditar la ejecución original de ASPD en el paso 61.036 usando el código del commit 5ca3b43 y las revisiones fijadas de los tres modelos base.
- Análisis de descomposición de parámetros entre modelos: los payloads DCP y las bases SQLite de recuperación permiten estudiar cómo se distribuyen las anclas alineadas entre Gemma 2 2B, SmolLM2 1.7B y Granite 3.3 2B.
- Auditoría de integridad de entrenamientos distribuidos: el manifiesto SHA-256 y `SHA256SUMS` permiten verificar la integridad de un checkpoint DCP de 42 GB con estado de RNG y scheduler por rango.
- Investigación sobre alineación de anclas: el registro de 500.006.912 anclas aceptadas sin repetición sirve como caso de estudio de metodologías de alineación a gran escala.
- Docencia y formación en sistemas distribuidos: el artefacto ilustra el formato de PyTorch Distributed Checkpoint con estado de optimizador, stream y recuperación SQLite.
- Base para trabajos derivados de interpretabilidad: investigadores pueden partir de este checkpoint para diseñar experimentos de descomposición o comparación entre los tres modelos base, siempre que dispongan del código y las revisiones correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto no es un modelo de inferencia y no se ha publicado requisito de VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; requiere PyTorch Distributed Checkpoint y el código de entrenamiento original del repositorio ntvinh2005/multimodel-ASPD.
- Almacenamiento: el repositorio ocupa 42,0 GB, por lo que se necesita espacio en disco suficiente para el checkpoint completo, el estado del optimizador y las bases SQLite.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Multimodel ASPD v3.1 500M recovery | No disponible (checkpoint de descomposición sobre tres modelos de 2B/1.7B/2B) | No disponible | No disponible | gemma (con componentes Apache 2.0) | Checkpoint DCP de investigación, no modelo Transformers |
| google/gemma-2-2b-it | 2B | No disponible en la información | No disponible en la información | Gemma Terms of Use | Modelo Transformers en Hugging Face |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,7B | No disponible en la información | No disponible en la información | Apache 2.0 | Modelo Transformers en Hugging Face |
| ibm-granite/granite-3.3-2b-instruct | 2B | No disponible en la información | No disponible en la información | Apache 2.0 | Modelo Transformers en Hugging Face |

La comparativa directa no es posible: el artefacto es un checkpoint de entrenamiento ASPD, no un modelo de inferencia comparable en parámetros, contexto o rendimiento con los tres modelos base que referencia.

## Limitaciones y advertencias

- No es un modelo de inferencia: no puede cargarse con `AutoModelForCausalLM` ni con pipelines estándar de Transformers; requiere PyTorch Distributed Checkpoint y el código de entrenamiento original.
- La carga de checkpoints de PyTorch implica datos de serialización de confianza; debe verificarse el origen y la integridad con `sha256sum -c SHA256SUMS` antes de cargarlo.
- La licencia `gemma` impone los Gemma Terms of Use; el uso comercial queda sujeto a dichos términos y a las condiciones de los componentes Apache 2.0 de SmolLM2 y Granite.
- No se han publicado datos sobre sesgos, alucinación, idiomas soportados ni limitaciones de contexto, porque el artefacto no se ha evaluado como modelo de lenguaje.
- El nombre del repositorio indica "500M", pero el checkpoint declara 500.006.912 anclas alineadas aceptadas; no debe confundirse el número de anclas con el número de parámetros del modelo.
- El tamaño de 42,0 GB y la inclusión de optimizador, RNG, scheduler y bases SQLite lo hacen inadecuado para despliegue en producción o en hardware de consumo.
- No hay información sobre el dataset de entrenamiento, el número de tokens ni fases de alineación (RLHF/DPO).
- La fecha de creación del repositorio (2026-12-18) y el origen del autor deben considerarse al evaluar la reproducibilidad del experimento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VinhNguyen21112005/multimodel-ASPD-v3.1-500M-recovery
- Código de entrenamiento (commit 5ca3b43): https://github.com/ntvinh2005/multimodel-ASPD/tree/5ca3b43326d77d4d46fa8605394c5e726f5b48b9
- Gemma 2 2B IT (revisión fijada): https://huggingface.co/google/gemma-2-2b-it/tree/299a8560bedf22ed1c72a8a11e7dce4a7f9f51f8
- SmolLM2 1.7B Instruct (revisión fijada): https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct/tree/31b70e2e869a7173562077fd711b654946d38674
- Granite 3.3 2B Instruct (revisión fijada): https://huggingface.co/ibm-granite/granite-3.3-2b-instruct/tree/707f574c62054322f6b5b04b6d075f0a8f05e0f0
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
