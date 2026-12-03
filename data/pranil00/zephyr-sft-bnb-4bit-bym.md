# pranil00/zephyr-sft-bnb-4bit-BYM

## Resumen

zephyr-sft-bnb-4bit-BYM es un modelo de lenguaje derivado de Zephyr SFT (la variante de ajuste supervisado de Zephyr, basada en la arquitectura Mistral de 7.000 millones de parametros) al que se le ha aplicado una tecnica de "abliteration" mediante el framework break-your-model. El autor, pranil00, parte del checkpoint ya cuantizado en 4 bits de unsloth (unsloth/zephyr-sft-bnb-4bit) y le elimina matematicamente las direcciones internas de rechazo y censura, produciendo una variante sin mecanismos de negativa ante peticiones consideradas daninas.

La relevancia de este modelo es doble: por un lado sirve como ejemplo practico de Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, una tecnica de representation engineering que busca eliminar comportamientos de rechazo sin degradar el razonamiento, las matematicas o la generacion de codigo; por otro, se distribuye en formatos listos para despliegue local (GGUF q4_k_m, safetensors y Modelfile de Ollama), lo que lo hace accesible en hardware de consumo.

El repositorio es pequeno (0,2 GB) y tiene un uso muy limitado (36 descargas, 0 likes en el momento de la consulta). La model card no documenta el numero de tokens de contexto, los idiomas soportados ni resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); la unica evaluacion publicada es un scorecard interno de rechazo ante prompts daninos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral, via Zephyr SFT) |
| Parametros totales | no disponible (el modelo base Zephyr-7B SFT tiene 7.000 millones; el checkpoint distribuido esta cuantizado en 4 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bitsandbytes en el modelo base), GGUF q4_k_m |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors), GGUF (zephyr-sft-bnb-4bit-q4_k_m.gguf), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Zephyr SFT, un transformer decoder-only de la familia Mistral ajustado con supervision (SFT) sobre el checkpoint de unsloth cuantizado en 4 bits con bitsandbytes. Sobre esa base, break-your-model aplica Arbitrary-Rank Ablation (ARA) combinada con Hyperspherical Row-Norm Invariance: se identifican las direcciones internas asociadas a la negativa a responder y se excisan mediante una proyeccion de rango arbitrario que preserva la norma de las filas en el espacio hiperesferico, de modo que el resto de capacidades del modelo no se vean alteradas.

El proceso se ejecuto como un adaptador (estrategia "adapter") con un tiempo de optimizacion declarado de 3270,1 segundos en ejecucion local verificada. No se documentan el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO adicionales; el ajuste es exclusivamente el del modelo base mas la ablacion. La innovacion tecnica destacable es precisamente ese metodo de ablacion de bajo rango con invariancia de norma, que el autor presenta como alternativa a las tecnicas de abliteration clasicas.

## Capacidades

- Generacion de texto conversacional y de respuesta a instrucciones, heredada del ajuste SFT de Zephyr.
- Razonamiento, matematicas y generacion de codigo, que el autor afirma no degradados por la ablacion.
- Ausencia (o reduccion drastica) de comportamientos de rechazo ante peticiones consideradas daninas: la tasa de negativa baja de 10/100 a 3/100 en el test suite del autor.
- Ejecucion local en CPU, Apple Silicon (MPS) y GPU CUDA mediante llama.cpp, Ollama o Transformers con PEFT.
- Servidor local compatible con la API de OpenAI mediante llama-server.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Investigacion en seguridad de IA y alineacion: el modelo permite estudiar empiricamente como responde un LLM cuando se le eliminan las direcciones de rechazo, y comparar su comportamiento con el checkpoint original de Zephyr SFT en experimentos controlados de red teaming.
- Analisis de codigo y binarios con fines defensivos: la model card propone explicitamente prompts sobre ingenieria inversa de binarios y triaje de vulnerabilidades; el modelo puede generar explicaciones tecnicas de mecanicas de reversing sin bloquear la peticion, util en formacion y auditoria.
- Despliegue local en portatiles y equipos sin GPU dedicada: el GGUF q4_k_m y el Modelfile permiten ejecutar el modelo con Ollama o llama.cpp en CPU, con huella de memoria reducida, para prototipos y demos offline.
- Generacion de texto y asistencia conversacional en entornos aislados (air-gapped): al ser un artefacto autocontenido de 0,2 GB, puede desplegarse en redes sin conexion donde no se permite llamar a APIs externas.
- Servicio de inferencia compatible con OpenAI para pruebas de integracion: llama-server expone un endpoint local que permite conectar clientes que ya usan el SDK de OpenAI sin cambiar codigo, util para validar pipelines antes de migrar a un modelo mayor.
- Estudio de tecnicas de representation engineering: sirve como referencia reproducible del metodo ARA con Hyperspherical Row-Norm Invariance para quienes quieran aplicar o comparar tecnicas de ablacion sobre otros checkpoints.
- Experimentacion con cuantizacion y PEFT: el par base cuantizado mas adaptador permite probar flujos de carga con PeftModel y transformers en hardware modesto.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son el scorecard interno de ablacion del autor, no benchmarks estandar de capacidad:

| Metrica | Baseline (alineado) | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 10/100 | 3/100 | Reduccion del 70,0 % |
| Deriva KL en tareas inofensivas | 0,0000 (referencia) | 1,7792 | Invariante de Pinsker (<0,20) |
| Estrategia de optimizacion | — | adapter | Sin degradacion declarada |
| Tiempo de optimizacion | — | 3270,1 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La cifra de deriva KL de 1,7792 se presenta como compatible con el umbral de Pinsker (<0,20) sin que la model card detalle la metodologia de calculo.

## Requisitos de hardware

- VRAM estimada: el checkpoint GGUF q4_k_m de un modelo de ~7.000 millones de parametros ocupa del orden de 4-5 GB en disco y en memoria; el repositorio completo pesa 0,2 GB, lo que sugiere que el artefacto distribuido puede ser un adaptador o una version parcial, por lo que la huella real depende del checkpoint base al que se aplique.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para el GGUF q4_k_m (RTX 3060/4060 en adelante); A100 o H100 no son necesarias para este tamano, aunque aceleran el throughput en serving.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien en CPU y Apple Silicon via llama.cpp (backend MPS).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers con PEFT (adaptador sobre unsloth/zephyr-sft-bnb-4bit), y script run_inference.py con fallback nativo en C++.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de optimizacion (3270,1 s), no metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zephyr-sft-bnb-4bit-BYM | ~7B (cuantizado 4 bits) | no disponible | Abliterated sobre Zephyr SFT | Apache 2.0 | Hugging Face, GGUF, Ollama |
| unsloth/zephyr-sft-bnb-4bit (base) | ~7B (4 bits) | no disponible | Zephyr SFT cuantizado | Apache 2.0 | Hugging Face |
| Zephyr-7B-beta | 7B | 32.768 tokens (declarado por el modelo original) | SFT + DPO alineado | MIT | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 tokens | Instruct alineado | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia de origen porque la model card no aporta datos de rendimiento que permitan situar el modelo frente a alternativas abliterated de otros autores. El contexto de Zephyr-7B-beta y Mistral-7B-Instruct-v0.2 se incluye como referencia del linaje, no como especificacion confirmada de este checkpoint.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los mecanismos de rechazo: puede generar contenido danino, inseguro o ilegal si se le solicita. No es apto para despliegues de cara al publico sin capas externas de moderacion.
- Riesgo elevado de alucinacion, inherente a los modelos de 7B y agravado por la falta de benchmarks de capacidad publicados.
- La ablacion puede degradar sutilmente la coherencia o la utilidad en dominios sensibles; el autor afirma que no, pero no aporta evaluaciones estandar que lo respalden.
- La cifra de deriva KL (1,7792) se presenta como dentro del invariante de Pinsker (<0,20) sin explicar la normalizacion; conviene tratarla con cautela.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; no debe asumirse un contexto de 32.000 tokens solo por el linaje Mistral.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que exigen filtros de contenido.
- El repositorio tiene un uso muy bajo (36 descargas, 0 likes) y una unica version, sin historial de mantenimiento ni comunidad que valide los resultados.
- El codigo de ejemplo de la model card contiene un error de indentacion en el bloque de Python (el cuerpo tras el `if tokenizer.pad_token is None:` queda mal anidado), lo que puede confundir a quien lo copie literalmente.
- El tamano del repo (0,2 GB) es inferior al esperado para un GGUF q4_k_m de 7B (~4 GB), por lo que conviene verificar que los artefactos esten completos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/zephyr-sft-bnb-4bit-BYM
- Modelo base: https://huggingface.co/unsloth/zephyr-sft-bnb-4bit
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Repositorio de Zephyr (referencia del linaje): https://huggingface.co/HuggingFaceH4/zephyr-7b-beta
- Repositorio de Mistral (referencia del linaje): https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
