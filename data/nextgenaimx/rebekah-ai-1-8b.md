# nextgenaimx/Rebekah-AI-1.8B

## Resumen

Rebekah AI 1.8B es un modelo de lenguaje de tipo edge, publicado por Next GenAi Mexico S.A. de C.V. bajo licencia Apache 2.0. Segun la model card, se trata de un modelo preentrenado desde cero ("clean-room", sin pesos base de terceros) sobre una arquitectura propietaria denominada `RebekahAIForCausalLM`, orientada a flujos de trabajo con agentes, ejecucion determinista de herramientas y diagnostico de infraestructura Linux en el propio dispositivo, sin dependencia de APIs en la nube.

El modelo cuenta con 2.008.139.776 parametros totales segun los pesos en safetensors publicados en el repositorio (4,0 GB), aunque la model card declara 1.873.922.048 parametros activos. Emplea 28 bloques transformer con atencion de consultas agrupadas (GQA), hidden size de 2048 y una ventana de contexto de 8192 tokens con RoPE. Su vocabulario es de 65.536 tokens BPE a nivel de byte, con tokens nativos para tool calling.

Su relevancia actual radica en la propuesta de "IA soberana": pesos abiertos, entrenamiento propio y despliegue local en hardware modesto, con enfasis declarado en tareas de administracion de sistemas y agentes. No obstante, la informacion publica es escasa, el modelo tiene un volumen de descargas muy bajo (34) y no se documentan detalles del dataset de entrenamiento ni del proceso de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `RebekahAIForCausalLM` (transformer decoder-only propietario, 28 bloques, hidden size 2048, SwiGLU 8064, GQA con 16 cabezas de consulta y 8 de clave/valor) |
| Parametros totales | 2.008.139.776 (segun safetensors); la model card declara 1.873.922.048 parametros activos |
| Parametros activos | no disponible (no es MoE segun la informacion publicada) |
| Longitud de contexto | 8192 tokens (RoPE) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors; no se documentan GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y `custom_code`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con 28 bloques, hidden size de 2048, capa intermedia SwiGLU de 8064 y atencion de consultas agrupadas (16 cabezas de consulta, 8 de clave/valor). El vocabulario de 65.536 tokens BPE a nivel de byte incluye tokens especificos para tool calling, y la ventana de contexto es de 8192 tokens posicionales mediante RoPE. El modelo se carga con clases de modelado propias (`RebekahAIForCausalLM`), por lo que la model card advierte de que forzar arquitecturas genericas de terceros degrada la fidelidad de la inferencia.

Segun el autor, el preentrenamiento se realizo desde cero ("100% sovereign ground-up pretraining, zero base weights") por The Data Factory Mexico. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y espanol.
- Razonamiento matematico basico (la model card reporta GSM8K y ARC Challenge).
- Generacion de codigo, con enfasis en Python (HumanEval reportado).
- Tool calling y function calling nativo, con tokens dedicados en el vocabulario.
- Flujos agenticos y razonamiento multi-paso orientados a ejecucion de herramientas.
- Diagnostico de infraestructura Linux y administracion de sistemas en el dispositivo.
- Despliegue edge de baja latencia sin dependencia de APIs en la nube.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Diagnostico de servidores Linux: el modelo puede interpretar salidas de comandos como `df`, `dmesg` o `systemctl status` y proponer acciones correctivas, gracias a su entrenamiento declarado en administracion de sistemas y su contexto de 8192 tokens para volcar logs extensos.
- Agentes de automatizacion de infraestructura: con tool calling nativo, puede encadenar llamadas a herramientas (reinicio de servicios, consulta de metricas) en pipelines de operaciones, manteniendo la ejecucion en local.
- Asistente de terminal en el propio dispositivo: al ser un modelo de 2B parametros, cabe en equipos de desarrollo y permite autocompletar comandos y explicar errores sin enviar datos a la nube.
- Generacion de codigo en entornos con requisitos de soberania de datos: su licencia Apache 2.0 y el despliegue local permiten integrarlo en CI/CD o IDE sin exponer el codigo a terceros.
- Atencion al cliente en espanol e ingles: puede gestionar conversaciones multi-turno de dominio acotado dentro de su ventana de contexto, aunque su conocimiento general es limitado (MMLU 51,2%).
- Clasificacion y extraccion de informacion en logs y tickets: su contexto de 8192 tokens permite procesar documentos tecnicos medianos y devolver respuestas estructuradas mediante tool calling.
- Prototipado de agentes en hardware de consumo: sirve como banco de pruebas para orquestaciones agenticas antes de migrar a modelos mayores.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark / metrica | Rebekah-AI-1.8B | Qwen 2.5 1.5B | Llama 3.2 1B | SmolLM2 1.7B | Gemma 2 2B |
|---|---|---|---|---|---|
| HumanEval (Python Pass@1) | 58,4% | 52,4% | 37,2% | 45,1% | 41,5% |
| GSM8K (5-shot) | 62,8% | 60,5% | 44,3% | 51,2% | 56,8% |
| MMLU (5-shot) | 51,2% | 55,8% | 49,3% | 50,1% | 52,2% |
| ARC Challenge (25-shot) | 55,6% | 54,1% | 48,2% | 53,0% | 53,2% |
| Systems & Tool Execution | 76,4% | 48,2% | 41,0% | 44,6% | 47,3% |
| Throughput (NVIDIA L4) | 1240 tok/s | 1150 tok/s | 1350 tok/s | 1180 tok/s | 940 tok/s |

Nota: la metrica "Systems & Tool Execution" no corresponde a un benchmark estandar reconocido y no se detalla su metodologia. Los resultados deben tratarse con cautela al no existir evaluacion independiente.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 4 GB solo para pesos, mas overhead de activaciones y cache KV (unos 6-8 GB en total para contexto completo).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2-2,5 GB; en 4 bits, en torno a 1,2-1,5 GB (estimaciones teoricas, ya que no se publican pesos cuantizados).
- GPU recomendadas: NVIDIA L4 (referencia del autor para throughput), A10, A100 o H100 para despliegues concurrentes; RTX 4090, RTX 3090, RTX 4060 Ti de 16 GB y RTX 3060 de 12 GB para uso individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB si se cuantiza, aunque el modelo requiere `trust_remote_code=True`.
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True` es la via documentada. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y al no publicarse pesos GGUF no se puede usar directamente en llama.cpp u Ollama sin conversion previa.
- Latencia y throughput: 1240 tok/s en NVIDIA L4 segun el autor; no hay datos de latencia por peticion ni de rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Rebekah-AI-1.8B | 2,0B | 8192 | 51,2% | 58,4% | Apache 2.0 | Hugging Face (34 descargas) |
| Qwen 2.5 1.5B | 1,5B | 32.768 | 55,8% | 52,4% | Apache 2.0 | Hugging Face, amplio ecosistema |
| Llama 3.2 1B | 1,2B | 131.072 | 49,3% | 37,2% | Llama 3.2 Community License | Hugging Face, ecosistema amplio |
| SmolLM2 1.7B | 1,7B | 8192 | 50,1% | 45,1% | Apache 2.0 | Hugging Face, ecosistema amplio |
| Gemma 2 2B | 2,6B | 8192 | 52,2% | 41,5% | Gemma Terms of Use | Hugging Face |

Rebekah AI 1.8B destaca en las cifras declaradas por el autor en HumanEval y en tareas de sistemas, pero queda por debajo de Qwen 2.5 1.5B en MMLU y ofrece una ventana de contexto cuatro veces menor que Qwen 2.5 y muy inferior a la de Llama 3.2 1B. Su ecosistema y adopcion son mucho menores que los de las alternativas.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni proceso de alineamiento (RLHF/DPO), lo que aumenta el riesgo de respuestas inapropiadas o no alineadas.
- Riesgo de alucinacion elevado en conocimiento general: MMLU del 51,2%, por debajo de varios modelos de su tamano.
- Contexto limitado a 8192 tokens, insuficiente para documentos largos o conversaciones muy extensas.
- Solo soporta ingles y espanol; no se documenta calidad en otros idiomas.
- Requiere `trust_remote_code=True` y clases de modelado propietarias, lo que implica ejecutar codigo del autor y complica la integracion con frameworks estandar.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, e incluyen metricas no estandar.
- Volumen de adopcion muy bajo (34 descargas, 1 like), sin comunidad ni soporte documentado; no recomendable como dependencia critica en produccion sin evaluacion propia.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el dataset de entrenamiento impide descartar problemas de procedencia de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nextgenaimx/Rebekah-AI-1.8B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
