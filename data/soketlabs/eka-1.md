# soketlabs/EKA-1

## Resumen

EKA-1 es un modelo de lenguaje causal desarrollado por Soket Labs en el marco de Project EKA, con financiación de la IndiaAI Mission. Está especializado en matematicas, codigo y razonamiento (MCR) y se distribuye con licencia Apache 2.0. Su interes principal reside en la arquitectura: RASLNet (Recursive Attentive Sparse Latent Network), un diseno hibrido que combina bloques Mamba-2, capas de mezcla de expertos latente (Latent MoE) y atencion multi-latente (MLA) en un unico decoder de 52 capas.

El modelo cuenta con 26.300 millones de parametros totales, de los cuales solo 3.600 millones se activan por token gracias al enrutamiento disperso de expertos (128 expertos, top-6). Esta relacion permite un coste de inferencia propio de un modelo mucho mas pequeno, ventaja que se acentua con contextos largos porque la mayoria de capas son Mamba-2 y mantienen un estado de tamano fijo independientemente de la longitud de entrada. La ventana de contexto es de 65.536 tokens.

Un aspecto diferencial es su tokenizador Unigram de 256.000 entradas, disenado para lenguas morfologicamente ricas (lenguas indias y del Sur Global), donde segmenta las palabras por fronteras morfologicas naturales. El modelo se entreno con 8,93 billones de tokens en total (preentrenamiento, mid-training, annealing y SFT); la fase de aprendizaje por refuerzo aun no se ha ejecutado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RASLNet (hibrida: Mamba-2 + Latent MoE + MLA), decoder causal de 52 capas |
| Parametros totales | 26.300.483.392 (26,3B) |
| Parametros activos | 3,6B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (pesos en BF16; tag llama.cpp sugiere conversion a GGUF, sin detalle) |
| Idiomas soportados | no disponible (tokenizador optimizado para lenguas indias y del Sur Global) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 52,6 GB) |

## Arquitectura y entrenamiento

RASLNet intercala tres tipos de bloque en 52 capas: 23 capas Mamba-2 (estado de 128 dimensiones, 64 cabezas, kernel de convolucion 4), 23 capas de Latent MoE (128 expertos, tamano intermedio 1.856, tamano latente 1.344, top-6 expertos activados por token y un experto compartido de 3.712) y 6 capas con MLA (32 cabezas de atencion, rango LoRA de query 512, de clave-valor 256, dimension de cabeza 128, RoPE de 64 dimensiones). El patron de disposicion es `MEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEMEM*EMEMEMEME`, donde M es Mamba-2, E es MoE y * es MLA. La dimension oculta es 2.688, la activacion SiLU, y las embeddings y la cabeza LM no estan atadas (vocabulario de 256.000). La model card menciona tambien prediccion multi-token (Multi-Token Prediction), aunque el texto disponible se corta en ese punto.

El entrenamiento se realizo en tres fases: 6,52 billones de tokens de preentrenamiento, 629.990 millones de tokens de mid-training y annealing (7,15 billones combinados) y 1,78 billones de tokens de SFT, sumando 8,93 billones. No se ha aplicado RLHF ni DPO: la fase de aprendizaje por refuerzo esta pendiente para una futura version. La innovacion estructural clave es la combinacion de eficiencia de secuencia (Mamba-2), activacion condicional de parametros (MoE latente) y modelado contextual por atencion (MLA) en un mismo decoder.

## Capacidades

- Generacion de texto conversacional y continuacion de texto con plantilla de chat (`apply_chat_template`).
- Razonamiento, matematicas y generacion de codigo como dominios objetivo declarados del modelo (MCR).
- Procesamiento de contextos largos de hasta 65.536 tokens con coste de estado constante en las capas Mamba-2.
- Tokenizacion morfologicamente consciente para lenguas indias y del Sur Global, con mejor representacion de raices, casos y terminaciones verbales.
- Prediccion multi-token (mencionada en la model card, sin detalle completo en la informacion disponible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo esta entrenado especificamente para codigo y puede integrarse en pipelines de revision, autocompletado o generacion de tests; su coste de inferencia de 3,6B parametros activos lo hace viable en servicios con alta concurrencia.
- Asistencia matematica y resolucion de problemas: adecuado para tutoria automatica, generacion de ejercicios y verificacion de derivaciones, gracias a su entrenamiento orientado a matematicas y razonamiento.
- Procesamiento de documentos largos: con 65.536 tokens de contexto puede resumir o extraer informacion de informes, expedientes o bases de codigo completas en una sola pasada.
- Aplicaciones para lenguas indias: el tokenizador de 256.000 entradas segmenta por morfemas, lo que mejora tareas de traduccion, normalizacion y generacion en hindi, tamil, telugu y otras lenguas aglutinantes.
- Despliegue en hardware limitado: al activar solo 3,6B parametros por token, puede servirse con menos VRAM que un denso de 26B equivalente, lo que facilita su uso en entornos con GPUs de gama media-alta.
- Chatbot especializado en dominios tecnicos: su formato conversacional y su ventana de contexto permiten mantener dialogos multi-turno con historial extenso sin degradacion por truncamiento.
- Investigacion en arquitecturas hibridas: como implementacion abierta de RASLNet, sirve de base para estudiar el equilibrio entre SSM, MoE y atencion en modelos de escala media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos completos en BF16: aproximadamente 52,6 GB, por lo que la inferencia en precision nativa requiere al menos una GPU de 80 GB (A100, H100) o reparto en varias GPUs.
- Con cuantizacion a 8 bits, la huella estimada ronda los 26-28 GB; a 4 bits, en torno a 14-16 GB, lo que permitiria ejecucion en una RTX 4090 (24 GB) o en una RTX 3090 con cuantizacion de 4 bits.
- GPU recomendadas: A100 80 GB o H100 para BF16 con contexto completo; RTX 4090 o L40S para cuantizaciones reducidas.
- Despliegue: transformers con `trust_remote_code=True`; vLLM mediante un hotpatch proporcionado por el autor (vLLM 0.31.0, `--max-model-len 65536`, `--gpu-memory-utilization 0.90`); el tag llama.cpp sugiere soporte de conversion a GGUF, aunque no se detalla en la informacion disponible. Soporte nativo de vLLM en curso.
- Latencia y throughput: no disponibles. La model card afirma que la ventaja de velocidad frente a modelos de tamano similar crece con la longitud de contexto, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Arquitectura | Licencia |
|---|---|---|---|---|
| EKA-1 | 26,3B / 3,6B | 65.536 | Hibrida Mamba-2 + MoE + MLA | Apache 2.0 |
| Alternativas densas de ~27B | ~27B / 27B | variable | Transformer denso | variable |
| Alternativas MoE de escala media | no disponible | no disponible | MoE transformer | no disponible |

No se dispone de datos de benchmarks ni de especificaciones verificadas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa fiable. La comparacion cualitativa relevante es estructural: frente a un denso de 26-27B, EKA-1 reduce el coste por token a un tercio aproximadamente y mantiene estado constante en la mayoria de capas, a costa de una implementacion menos estandar (custom code, soporte de vLLM aun en forma de parche).

## Limitaciones y advertencias

- No ha pasado por RLHF ni DPO; el alineamiento depende unicamente del SFT, lo que puede traducirse en respuestas menos ajustadas a preferencias humanas y mayor propension a formatos inconsistentes.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimar su fiabilidad factual.
- La model card no declara lista de idiomas soportados; el enfasis en lenguas indias no garantiza un rendimiento homogeneo en castellano u otras lenguas.
- Requiere `trust_remote_code=True` y contiene codigo personalizado (`custom_code`), lo que implica revisar el codigo remoto antes de desplegarlo en produccion.
- El soporte de vLLM es un hotpatch no oficial; actualizaciones de vLLM pueden romper la compatibilidad hasta que se integre el soporte nativo.
- No hay informacion sobre sesgos, datos de entrenamiento filtrados ni evaluaciones de seguridad.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de fase RL y de benchmarks hace recomendable una evaluacion propia antes de usarlo en produccion critica.
- El tokenizador de 256.000 entradas aumenta el coste de la capa de salida y puede penalizar tareas en lenguas para las que no fue optimizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soketlabs/EKA-1
- Web del proyecto: https://soket.ai/project-eka
- Acceso anticipado a futuras versiones: https://soket.ai/early-access
- Informe tecnico: https://soket.ai/reports/eka-1-technical-report.pdf
