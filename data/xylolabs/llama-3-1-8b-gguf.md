# Xylolabs/Llama-3.1-8B-GGUF

## Resumen

Llama-3.1-8B-GGUF es una distribucion cuantizada del modelo base meta-llama/Llama-3.1-8B, publicada por Xylolabs en formato GGUF para su ejecucion con llama.cpp. No se trata de un modelo nuevo ni de un ajuste fino: es una conversion de los pesos originales de Meta a un formato optimizado para inferencia local, acompanada de una unica cuantizacion Q4_K_M de 4,921 GB. El modelo base es un transformer denso de 8.030.261.312 parametros con una ventana de contexto nativa de 128.000 tokens.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 8B en GPUs de consumo con 24 GB de VRAM manteniendo 64K de contexto, o en hardware con 32 GB o mas para el contexto completo de 128K. El autor documenta la perdida de calidad frente a BF16 mediante divergencia KL y precision top-1, lo que facilita evaluar el impacto de la cuantizacion antes de desplegar.

Al ser una cuantizacion del modelo base (no instruct), sus capacidades son las del modelo preentrenado de Meta: continuacion de texto, no dialogo por turnos ni seguimiento de instrucciones sin un ajuste posterior. La licencia es la Llama 3.1 Community License, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Llama 3.1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (64K en GPUs de 24 GB segun el autor) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en, ko (segun metadatos del autor) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | GGUF (archivo Llama-3.1-8B-Q4_K_M.gguf, 4,921 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B de Meta, un transformer denso con atencion por cabezas agrupadas (GQA) y tokenizador BPE de 128.256 entradas, disenado para contexto largo de 128.000 tokens. Xylolabs no ha reentrenado ni ajustado el modelo: la model card indica explicitamente que se limitaron a convertir los pesos originales a GGUF y cuantizarlos. Por tanto, no hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion proporcionada; esos datos corresponden a la release original de Meta y no se reproducen aqui.

La innovacion tecnica de esta ficha es la cuantizacion Q4_K_M y su evaluacion. El autor publica metricas de divergencia frente a BF16: KL de 0,029846 en WikiText-2 con precision top-1 del 92,162%, y KL de 0,026917 en un conjunto held-out con top-1 del 91,716%. Estos valores permiten estimar la degradacion esperada antes de adoptar el archivo. La model card enlaza a un build concreto de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) y recomienda usar esa version o una posterior.

## Capacidades

- Generacion y continuacion de texto en modo completion, segun el ejemplo de la model card con `llama-completion` y `-no-cnv`.
- Razonamiento y conocimiento general heredados del modelo base Llama 3.1 8B.
- Capacidad de codigo y matematicas en la medida en que el modelo base las soporta, sin ajuste instruct adicional.
- Soporte multilingue limitado segun los metadatos del autor: ingles y coreano.
- Contexto largo de hasta 128.000 tokens, con 64K documentados en GPUs de 24 GB.
- No incluye modo thinking, vision, audio ni tool calling nativo como capacidades declaradas en esta publicacion.
- Al ser un modelo base, no esta optimizado para seguir instrucciones ni para conversacion multi-turno sin plantilla o ajuste posterior.

## Casos de uso

- Continuacion de texto y generacion de borradores: el modelo puede completar prefijos largos en `prompt.txt` mediante `llama-completion`, adecuado para tareas de redaccion asistida por lotes donde no se requiere dialogo.
- Procesamiento de documentos largos en local: con 64K de contexto en una RTX 4090 o 3090, permite resumir o extraer informacion de contratos, informes o transcripciones sin enviar datos a la nube.
- Base para ajuste fino (fine-tuning) posterior: al ser un modelo base cuantizado en GGUF, sirve como referencia de evaluacion o como punto de partida para comparar antes de entrenar una version instruct propia.
- Evaluacion de cuantizacion en pipelines de investigacion: las metricas KL y top-1 publicadas permiten usar este archivo como caso de estudio reproducible de perdida de calidad Q4_K_M frente a BF16.
- Inferencia en hardware de consumo: el archivo de 4,9 GB cabe en GPUs de 8-12 GB para contextos cortos, lo que habilita pruebas de concepto en estaciones de trabajo sin aceleradores de datacenter.
- Despliegue en Apple Silicon y equipos unificados: la tabla del autor cubre Mac Studio M5 Max y M5 Ultra con 128-512 GB de memoria unificada para contexto completo de 128K.
- Generacion de texto en coreano e ingles: util para tareas bilingues acotadas a esos dos idiomas declarados.

## Benchmarks y rendimiento

Los unicos datos publicados son metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros).

| Metrica | WikiText-2 | Held-out |
|---|---:|---:|
| KL divergence | 0,029846 | 0,026917 |
| Precision top-1 | 92,162% | 91,716% |
| Tamano del archivo | 4,921 GB | 4,921 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para el archivo Q4_K_M, mas memoria para KV cache segun la longitud de contexto.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB) con contexto de 64K; RTX 5090 (32 GB) con contexto de 128K.
- GPU profesionales y de datacenter: RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB), todos con contexto de 128K segun el autor.
- Equipos con memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 GB y 512 GB), con contexto de 128K.
- Opciones de despliegue: llama.cpp con el build indicado (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) o posterior; el formato GGUF es compatible con otros runners basados en ggml, aunque la model card solo documenta llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-GGUF (Q4_K_M) | 8,03B | 128K | GGUF Q4_K_M | Llama 3.1 Community | Hugging Face, 971 descargas |
| meta-llama/Llama-3.1-8B (original) | 8,03B | 128K | safetensors BF16 | Llama 3.1 Community | Hugging Face, oficial de Meta |
| Otras cuantizaciones GGUF de Llama 3.1 8B | 8,03B | 128K | GGUF (multiples quants) | Llama 3.1 Community | Hugging Face, varios autores |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de otros desarrolladores. No disponible para comparaciones de capacidad con modelos de la competencia.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene dialogos multi-turno de forma fiable sin plantilla o ajuste adicional.
- La cuantizacion Q4_K_M introduce una perdida medible de calidad (KL de ~0,03 y top-1 de ~92% frente a BF16); en tareas sensibles a la precision puede ser insuficiente.
- Solo se publica un archivo Q4_K_M; no hay opciones Q5, Q6, Q8 ni cuantizaciones de mayor fidelidad en este repositorio.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado y puede ser inferior.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluacion de factualidad publicada en esta ficha.
- Sesgos conocidos del modelo base Llama 3.1 de Meta; no se documentan mitigaciones adicionales en esta publicacion.
- Licencia Llama 3.1 Community License: uso comercial permitido con condiciones (incluida la clausula de "Built with Llama" y la politica de uso aceptable en USE_POLICY.md); es necesario revisar los terminos antes de desplegar en produccion.
- El repositorio tiene 0 likes y 971 descargas en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion comunitaria.
- La model card recomienda un commit concreto de llama.cpp; versiones mas antiguas pueden no cargar el archivo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF
- Modelo base original: https://huggingface.co/meta-llama/Llama-3.1-8B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-GGUF/blob/main/LICENSE
- Politica de uso aceptable: USE_POLICY.md en el repositorio
- Benchmark completo: BENCHMARKS.md en el repositorio
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
