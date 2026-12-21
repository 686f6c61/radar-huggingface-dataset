# OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8

## Resumen

NemoChonk-Flash-422B-A24B-Preview-HINT8 es un pack cuantizado del modelo Mistral 5 Flash Preview de Mistral (repositorio `mistralai/NemoChonk-Flash-422B-A24B-Preview`), publicado por el usuario OpensourceWTF. El modelo original es un transformer de mezcla de expertos (MoE) con 422,1 mil millones de parámetros totales y 24,1 mil millones activos por token. Este repositorio aplica una cuantización propia denominada HINT8 (Hadamard int8) a 413 tensores de pesos de capas lineales del tronco de texto, mientras que los expertos enrutados se conservan intactos en su formato original MXFP4 de 4 bits.

El pack ocupa 243,8 GB (frente a los 258,3 GB del release original) y se distribuye en la rama `hint8-gptq`, no en `main`. Es un lanzamiento en estado de vista previa: no existe todavía ningún runtime publicado capaz de ejecutar el pack, y el plugin `nemochonk` en desarrollo para CommunityServe (mlx-serve en Apple silicon) solo puede cargarlo para medir divergencia KL, sin generar texto ni servir peticiones. La relevancia actual es limitada y experimental: sirve como referencia de investigación sobre cuantización int8 con transformada de Hadamard en modelos MoE de gran escala, pero no es desplegable en producción con las herramientas estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HINT8 (Hadamard int8, pesos y activaciones int8) en 413 tensores del tronco de texto; MXFP4 (4 bits) en los expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | HINT8 con códigos int8 elegidos por GPTQ (no es formato de checkpoint de AutoGPTQ ni de transformers); MXFP4 para expertos; safetensors presumiblemente, no confirmado |
| Tamano del repositorio | 243,8 GB (rama `hint8-gptq`) |
| Modelo base | mistralai/NemoChonk-Flash-422B-A24B-Preview |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 422,1B parámetros totales y 24,1B activos. Incluye un codificador de visión y una capa de predicción multi-token (MTP), ambos conservados sin cambios en el pack pero no utilizados por el plugin de inferencia. La cuantización HINT8 se aplica exclusivamente al tronco de texto (todas las partes del modelo de lenguaje excepto los expertos enrutados): 413 tensores de capas lineales pasan a int8 mediante una transformada de Hadamard y redondeo GPTQ. Los expertos enrutados, que concentran la mayor parte del tamaño del modelo, se mantienen byte a byte en MXFP4 porque HINT8 los agrandaría.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la documentación proporcionada. La innovación técnica destacable del pack es el formato HINT8, con kernels int8 para GPU Apple M5-family desarrollados en el repositorio TurboNAX, y el uso de GPTQ únicamente para seleccionar los códigos int8, no como formato de checkpoint estándar.

## Capacidades

- Generación de texto: el modelo base es text-generation, pero el pack en su estado actual no puede generar texto con ningún runtime publicado.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base Mistral 5 Flash Preview, no verificadas en el pack.
- Tool calling / function calling: no disponible en la documentación del pack.
- Agentes y razonamiento multi-paso: no disponible en la documentación del pack.
- Capacidades multilingües: no disponibles.
- Visión: el codificador de visión se conserva en el pack, pero el plugin no lo usa y la evaluación KL no lo prueba.
- Predicción multi-token (MTP): la capa se conserva, pero no se utiliza ni se evalúa.
- Modo de pensamiento (etiquetas think): no disponible.
- Evaluación de fidelidad: el plugin puede cargar el pack y medir divergencia KL frente al release, pero no servir peticiones.

## Casos de uso

- Investigación en cuantización de modelos MoE: el pack permite reproducir la medición de divergencia KL (0,001627 nats de media parcial) frente al release en f32, útil para estudiar el impacto de int8 con transformada de Hadamard en modelos de 422B parámetros.
- Desarrollo de kernels int8 en Apple silicon: los kernels del repositorio TurboNAX para GPU M5-family pueden probarse contra este pack como caso de carga real de gran tamaño.
- Evaluación de formatos de cuantización alternativos: comparar HINT8 frente a MXFP4 en el tronco de texto, con la advertencia de que la KLD es parcial (18 de 36 ventanas de 8.192 tokens de RedPajama).
- Referencia para ingeniería de runtimes: implementar soporte HINT8 en servidores como mlx-serve o similares, usando el pack como banco de pruebas de carga y layout de tensores.
- Análisis de licencias en modelos derivados: el pack sirve para estudiar cómo se aplican las cláusulas de la Mistral 5 Ecosystem Open-Weight License a derivados cuantizados.
- Benchmarking interno de infraestructura: medir tiempos de carga de 243,8 GB y consumo de memoria en máquinas Apple silicon de gama alta, sin expectativa de throughput de generación.
- No es adecuado para atención al cliente, generación de código en producción, pipelines CI/CD ni despliegues con vLLM, llama.cpp o transformers, porque ninguno de esos runtimes implementa HINT8.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Mean KLD (parcial) del pack | 0,001627 nats | KL(P_ref ‖ P_model) sobre vocabulario completo, 18 de 36 ventanas de 8.192 tokens de RedPajama |
| Mean KLD del release en BF16 | 0,001318 nats | Error solo de aritmética BF16 en las mismas ventanas |
| Tamano del pack | 243,8 GB | Frente a 258,3 GB del release |
| Velocidad de inferencia | no disponible | El autor declara no tener cifras de velocidad |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La KLD es parcial y está medida sobre el texto de selección usado para elegir ajustes de cuantización, por lo que puede ser ligeramente optimista respecto a un conjunto de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el pack ocupa 243,8 GB en disco y requiere cargar pesos int8 del tronco más expertos MXFP4, lo que implica del orden de cientos de GB de memoria en el estado actual.
- GPU recomendadas: no disponibles para el pack; el plugin en desarrollo apunta a GPU Apple M5-family mediante kernels TurboNAX.
- Cabe en consumer GPU: no, por el tamaño del modelo (422,1B parámetros totales, 243,8 GB de pesos).
- Opciones de despliegue: transformers, vLLM y llama.cpp no implementan HINT8 y no pueden ejecutar el pack. El único runtime en desarrollo es el plugin `nemochonk` para CommunityServe (mlx-serve en Apple silicon), no publicado, que solo puntúa KLD.
- Latencia y throughput: no disponibles; el autor indica explícitamente que no tiene números de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-HINT8 (este pack) | 422,1B totales / 24,1B activos | no disponible | KLD parcial 0,001627 nats; sin benchmarks de tareas | mistral-5-ecosystem-open-weight-license | Vista previa, sin runtime publicado |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (release original) | 422,1B totales / 24,1B activos | no disponible | Benchmarks en su model card (no disponibles aquí) | mistral-5-ecosystem-open-weight-license | Publicado por Mistral |
| Modelos MoE de ~400B con cuantización estándar (p. ej. formatos GGUF o GPTQ de AutoGPTQ) | variable | variable | no disponible | variable | Ejecutables en llama.cpp, vLLM o transformers |

La comparativa con alternativas concretas de la misma categoría no está disponible en la información proporcionada. La diferencia clave frente al release original es el tamaño (243,8 GB frente a 258,3 GB) y el formato propietario HINT8, que sacrifica compatibilidad con los runtimes estándar.

## Limitaciones y advertencias

- Estado de vista previa: ningún runtime publicado puede ejecutar el pack; el plugin `nemochonk` no está publicado y no genera texto ni sirve peticiones.
- Incompatibilidad con runtimes estándar: transformers, vLLM y llama.cpp no implementan HINT8.
- Formato no estándar: los códigos int8 los elige GPTQ, pero el pack no está en el formato de checkpoint de AutoGPTQ ni de transformers.
- KLD parcial: la evaluación cubre 18 de 36 ventanas y se hizo sobre el texto de selección usado para elegir ajustes, por lo que puede ser optimista.
- Visión y MTP no evaluados: el codificador de visión y la capa MTP se conservan pero no se usan ni se prueban.
- Solo texto: el pack está pensado para texto únicamente.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige licencia comercial separada con Mistral si el usuario o sus afiliados operan un negocio de Model as a Service o si los ingresos agregados superan 1.000 millones de dólares en cualquier periodo de 12 meses consecutivos. La Sección 3 exime el uso interno temporal para test, evaluación o benchmarking sin acceso de terceros, y el uso a través de productos oficiales de Mistral.
- Atribución obligatoria: debe mantenerse el archivo `LICENSE` con cada copia del pack; la nota de atribución es "2026 - Mistral".
- Sesgos y alucinación: no hay información específica sobre sesgos del modelo base ni del pack en la documentación disponible.
- Idiomas soportados: no disponibles.
- Longitud de contexto: no disponible.
- Sin cifras de latencia ni throughput: el autor declara no tener números de velocidad.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8
- Rama con los pesos: https://huggingface.co/OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8/tree/hint8-gptq
- Modelo base (release de Mistral): https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio TurboNAX (kernels int8 y herramientas de cuantización): https://github.com/davidtai/turbonax
- Descarga mediante CLI: `hf download OpensourceWTF/NemoChonk-Flash-422B-A24B-Preview-HINT8 --revision hint8-gptq --local-dir <dir>`
