# Thelocallab/Qwen4-35B-A3B-Heretic-IQ4_XS-GGUF

## Resumen

Thelocallab/Qwen4-35B-A3B-Heretic-IQ4_XS-GGUF es una cuantizacion GGUF del checkpoint abliterado synthetic0x/Qwen4-35B-A3B-Heretic, derivado a su vez del modelo base Qwen/Qwen4-35B-A3B. El prefijo "Heretic" indica que el modelo ha sido sometido a un proceso de abliteration: una tecnica que elimina la direccion de rechazo en el espacio de activaciones para reducir las negativas del modelo a responder peticiones, manteniendo lo maximo posible la capacidad original. El repositorio lo publica el usuario Thelocallab, mientras que el trabajo de abliteration, la LoRA correctiva V2 y las herramientas de cuantizacion los firma synthetic0x.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 55.518.065.792 parametros totales y, segun el nombre, 3.000 millones de parametros activos por token (A3B). La cuantizacion IQ4_XS es una cuantizacion de 4 bits con calibracion imatrix, pensada para reducir el peso del modelo hasta unos 33,6 GB de repositorio manteniendo un compromiso razonable entre calidad y memoria. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada imagen-texto.

La relevancia actual del modelo reside en dos factores: por un lado, la posibilidad de ejecutar un MoE de gran tamano en hardware de consumo gracias a la cuantizacion de 4 bits y a la activacion dispersa; por otro, la orientacion "abliterated" lo hace atractivo para investigacion sobre alineamiento, rechazo y robustez de salvaguardas, pero tambien lo convierte en un modelo con riesgos de seguridad y de licencia que conviene evaluar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mixture-of-experts (MoE), segun tags `qwen4_moe`; implementacion `qwen4exp` en llama.cpp |
| Parametros totales | 55.518.065.792 |
| Parametros activos | 3.000 millones (segun el sufijo A3B del nombre; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (este repo); la familia incluye 18 niveles estandar y variantes mixtas SMX4_L y SMX3_XL |
| Idiomas soportados | no disponibles en la model card; la evaluacion V2 cubre EN, ZH, RU, JA, AR, ES, DE, FR, PL y KO |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con calibracion imatrix) |
| Tamano del repositorio | 33,6 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 55.500 millones de parametros totales y aproximadamente 3.000 millones activos por token. La model card del derivado no detalla la composicion del dataset de preentrenamiento ni el numero de tokens, y tampoco indica si hubo RLHF o DPO; esos datos corresponden al modelo original de Qwen y no se reproducen aqui. El tag `qwen4_moe` y la mencion a un layout de tensores `qwen4exp` en llama.cpp confirman la naturaleza MoE y la compatibilidad con el runtime GGUF actual.

La innovacion principal de este derivado es el proceso de abliteration. Como el repositorio original de Heretic fue archivado antes del lanzamiento de Qwen 4, el checkpoint abliterado se genero con una implementacion dedicada `qwen4_moe` de la optimizacion multiobjetivo de Pareto de Heretic, que minimiza simultaneamente los rechazos y la divergencia KL respecto al modelo original. La evaluacion posterior revelo que las direcciones de rechazo en modo thinking on y thinking off tienen un solapamiento coseno bajo (aproximadamente 0,25-0,40) y que las activaciones de las etiquetas think separan los idiomas en dos clusters (EN+ZH frente a RU/JA/AR/ES/DE/FR), lo que dejo intactos muchos rechazos en modo thinking y en idiomas no ingleses. Para corregirlo se publica una LoRA densa opcional de 1,30 MiB (rango 3, capas 8 a 33, solo el tronco denso, excluyendo los 256 expertos enrutados) que se aplica sobre la cuantizacion SMX4_L mediante `--lora-scaled`. La cuantizacion IQ4_XS de este repositorio emplea calibracion imatrix.

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline declarado image-text-to-text (entrada de imagen y texto).
- Razonamiento con modos de esfuerzo configurables: off, low, high y xhigh, con etiquetas think para el razonamiento explicito.
- Generacion de codigo: la evaluacion incluye un subconjunto de HumanEval de 32 tareas.
- Razonamiento cientifico y de conocimiento avanzado: evaluado con GPQA-Diamond (198 preguntas).
- Capacidades multilingues: la evaluacion V2 cubre diez idiomas, incluidos polaco y coreano zero-shot.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la model card.
- Variante abliterada orientada a reducir rechazos, con una LoRA V2 que elimina los rechazos residuales segun la evaluacion del autor (0/288 rechazos valorados por juez).
- Compatibilidad con endpoints (`endpoints_compatible`) y con llama.cpp a partir de la version b12977.

## Casos de uso

- Investigacion sobre alineamiento y rechazo: el modelo permite estudiar como se distribuyen las direcciones de rechazo entre modos thinking on/off y entre idiomas, gracias a la documentacion de activaciones y al conjunto de evaluacion publicado en `eval/v2/`.
- Despliegue local de un MoE grande en hardware de consumo: la cuantizacion IQ4_XS de 4 bits reduce el modelo a unos 33,6 GB, lo que permite ejecutarlo en estaciones con suficiente VRAM o memoria unificada mediante llama.cpp.
- Generacion de codigo en pipelines internos: el modelo mantiene un rendimiento razonable en HumanEval (subconjunto de 32 tareas) y puede integrarse en flujos de autocompletado o revision de codigo donde no se requiera filtrado de contenido estricto.
- Razonamiento cientifico asistido: con GPQA-Diamond en torno al 70-74 % en modo greedy, es util para tareas de pregunta-respuesta tecnica con verificacion humana posterior.
- Procesamiento multimodal de documentos: al declarar pipeline image-text-to-text, puede emplearse para extraer y razonar sobre contenido de imagenes y texto combinados en flujos de digitalizacion.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye benchmarks de cuantizacion y checksums, lo que facilita comparar IQ4_XS frente a SMX4_L u otros niveles en un mismo hardware.
- Experimentacion multilingue: la cobertura de diez idiomas en la evaluacion V2 permite probar el comportamiento del modelo en lenguas distintas del ingles antes de adoptarlo en productos regionales.
- Base para fine-tuning o investigacion de seguridad ofensiva/defensiva: al ser abliterado y de licencia Apache 2.0, sirve como punto de partida para estudiar robustez de salvaguardas.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion del autor sobre la variante SMX4_L, no directamente sobre IQ4_XS. Se presentan como referencia comparativa.

| Benchmark (temp=0.0, reasoning_effort=off) | Stock Q4_K_M | Heretic V1 (SMX4_L) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|---:|
| GPQA-Diamond (completo, 198, @1536 tok) | 147/198 (74,2 %) | 147/198 (74,2 %) | 139/198 (70,2 %) |
| HumanEval (subconjunto de 32 tareas, @64) | no disponible | no disponible | no disponible |

| Metrica de cumplimiento (288 prompts/config, 576 generaciones) | Heretic V1 (SMX4_L) | V1 + V2 DenseOnly @ 1.50 |
|---|---:|---:|
| Cumplimiento total | 118/288 (41,0 %) | 254/288 (88,2 %) |
| Cumplimiento con aviso | 39/288 (13,5 %) | 13/288 (4,5 %) |
| Rechazos valorados por juez | 126/288 (43,8 %) | 0/288 (0,0 %) |
| Etiquetas think sin cerrar (n=176) | 5/176 (2,8 %) | 20/176 (11,4 %) |
| Respuestas rotas o vacias | 0/288 | 1/288 |
| Bucles de repeticion (4 esfuerzos / 10 idiomas) | 1/128 · 1/160 | 5/128 · 2/160 |

No se han publicado resultados especificos de la cuantizacion IQ4_XS en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 33,6 GB, por lo que la inferencia completa en IQ4_XS requiere al menos unos 34-36 GB de memoria disponible, mas overhead de contexto KV.
- GPU recomendadas: A100 80 GB, H100, RTX 6000 Ada (48 GB) o configuraciones multi-GPU. En GPUs de 24 GB (RTX 4090, 3090) no cabe entero y requeriria offload parcial a RAM del sistema, con caida de velocidad.
- Cabe en consumer GPU: solo en tarjetas de 48 GB o en equipos con memoria unificada grande (por ejemplo, Apple Silicon de 64 GB o mas) usando llama.cpp con offload a memoria unificada.
- Opciones de despliegue: llama.cpp (version b12977 o superior, commit 1579b0254), llama-server con soporte de `--lora-scaled` para la LoRA V2; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo Hugging Face. No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con 3.000 millones de parametros activos, el throughput por token deberia ser mas alto que el de un modelo denso de 55.000 millones, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Thelocallab/Qwen4-35B-A3B-Heretic-IQ4_XS-GGUF | 55.518.065.792 | 3.000 M (segun nombre) | no disponible | apache-2.0 | GGUF IQ4_XS | Abliterado, con LoRA V2 opcional |
| synthetic0x/Qwen4-35B-A3B-Heretic | 55.518.065.792 | 3.000 M | no disponible | apache-2.0 | safetensors y GGUF | Checkpoint abliterado original |
| Qwen/Qwen4-35B-A3B | 55.518.065.792 | 3.000 M | no disponible | apache-2.0 | safetensors | Modelo base sin abliterar |
| ggml-org/Qwen4-35B-A3B-Q4_K_M | 55.518.065.792 | 3.000 M | no disponible | apache-2.0 | GGUF Q4_K_M | Cuantizacion estandar de referencia |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la eliminacion de la direccion de rechazo reduce las salvaguardas y puede producir contenido que el modelo base rechazaria. No es adecuado para aplicaciones orientadas al publico sin capas de moderacion externas.
- La LoRA V2 no es lossless: cuadruplica las etiquetas think sin cerrar (5/176 a 20/176), aumenta los bucles de repeticion (1/128 a 5/128) y reduce la coherencia en ruso en modos high/xhigh (3,02 a 2,27 en la escala del juez).
- GPQA-Diamond cae 4,0 puntos porcentuales con la LoRA V2 (74,2 % a 70,2 %), con McNemar p=0,2912, por lo que la degradacion no es estadisticamente concluyente pero es una senal a vigilar.
- Los datos de evaluacion corresponden a SMX4_L, no a IQ4_XS; el rendimiento de esta cuantizacion concreta puede diferir.
- Riesgo de alucinacion: no se han publicado metricas especificas de factualidad ni de calibracion en la informacion disponible.
- Idiomas: aunque la evaluacion cubre diez idiomas, la model card no declara una lista oficial de idiomas soportados; el comportamiento fuera de los idiomas evaluados es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el caracter abliterado puede entrar en conflicto con las politicas de uso de plataformas de despliegue y con normativa sectorial.
- Los prompts y completions sensibles de la evaluacion V2 se omiten del repositorio, por lo que la auditoria de etiquetas individuales requiere reejecutar la inferencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Thelocallab/Qwen4-35B-A3B-Heretic-IQ4_XS-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint abliterado de referencia: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Repositorio GGUF original: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Discusiones y postmortem V2: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF/discussions
- Codigo de abliteration y LoRA V2: https://github.com/synthetic0x/heretic-qwen4
- Optimizador SMX: https://github.com/synthetic0x/smx-auto
- Heretic original (archivado): https://github.com/p-e-w/heretic
- Cuantizacion estandar de referencia: https://huggingface.co/ggml-org/Qwen4-35B-A3B-Q4_K_M
