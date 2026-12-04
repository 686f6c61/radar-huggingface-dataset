# RedHatAI/starcoder2-3b-quantized.w8a16

## Resumen

StarCoder2-3b-quantized.w8a16 es una version cuantizada a INT8 del modelo StarCoder2-3b de BigCode, publicada por RedHatAI (originalmente Neural Magic) el 1 de agosto de 2024. El modelo base StarCoder2-3b es un transformer decoder-only de 3.181 millones de parametros entrenado especificamente para generacion de codigo sobre el dataset The Stack v2. Esta version cuantizada reduce el peso de los pesos de 16 a 8 bits, disminuyendo el espacio en disco y los requisitos de VRAM aproximadamente un 50% sin perdida apreciable de precision en HumanEval.

La relevancia de esta ficha radica en que permite desplegar un modelo de generacion de codigo de 3B parametros en GPUs de consumo con un rendimiento practicamente identico al modelo original (HumanEval pass@1 de 31.0 frente a 30.7 del no cuantizado). Es una opcion atractiva para autocompletado de codigo, generacion en IDE y pipelines de integracion continua donde el coste de inferencia y la latencia son criticos.

Es importante senalar que no es un modelo de instrucciones: no responde bien a comandos conversacionales del tipo "escribe una funcion que...". Esta disenado para continuar codigo dado un contexto (prompt), lo que condiciona su uso a tareas de completado y generacion condicionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StarCoder2 (transformer decoder-only) |
| Parametros totales | 3.181.366.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el calibrado uso secuencias de 8.192 tokens) |
| Tipos de cuantizacion | INT8 (W8A16, GPTQ simetrico per-channel) |
| Idiomas soportados | no disponible (entrenado principalmente en codigo y lenguaje natural asociado) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base StarCoder2-3b es un transformer decoder-only con atencion causal, entrenado por BigCode sobre The Stack v2, un corpus de codigo fuente multimillonario en tokens que cubre cientos de lenguajes de programacion. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset mas alla de la referencia a The Stack v2. No se especifica en la informacion disponible si hubo fases de RLHF o DPO; el modelo esta orientado a completado de codigo, no a seguir instrucciones.

La innovacion tecnica de esta variante es la cuantizacion de pesos: se aplica el algoritmo GPTQ (con factor de damping del 1% y 256 secuencias de 8.192 tokens aleatorios como calibracion) sobre las capas lineales de los bloques transformer, excluyendo el lm_head. Se usa cuantizacion simetrica per-channel, donde un escalar por dimension de salida mapea la representacion INT8 a punto flotante. El resultado es un modelo W8A16 (pesos INT8, activaciones FP16) generado con la libreria llm-compressor del ecosistema vLLM.

## Capacidades

- Generacion y completado de codigo en multiples lenguajes de programacion (el modelo base fue entrenado sobre The Stack v2).
- Relleno de codigo (fill-in-the-middle) segun el formato de entrenamiento del modelo base.
- Generacion de texto tecnico y documentacion asociada al codigo.
- No es un modelo de instrucciones: no sigue comandos conversacionales de forma fiable.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en IDE: el modelo continua fragmentos de codigo dado un contexto, por lo que encaja en editores tipo VS Code o JetBrains mediante un servidor de inferencia compatible con la API de OpenAI (vLLM lo soporta). Su tamano de 3B permite latencias bajas en una sola GPU.
- Generacion de tests unitarios a partir de funciones existentes: se le pasa el codigo de la funcion como prompt y el modelo genera casos de prueba, aprovechando su entrenamiento sobre repositorios reales.
- Documentacion automatica de funciones y modulos: dado un bloque de codigo, el modelo produce docstrings y comentarios explicativos coherentes con el estilo del lenguaje.
- Traduccion entre lenguajes de programacion: con un prompt que incluya el codigo origen y una indicacion de lenguaje destino, el modelo puede generar la version equivalente, util en migraciones parciales.
- Asistente de refactorizacion en pipelines de CI/CD: integrado como paso que sugiere parches o mejoras sobre diffs, con validacion posterior por tests automatizados.
- Generacion de codigo boilerplate en scaffolding de proyectos: plantillas de clases, configuraciones y estructuras repetitivas donde el modelo completa patrones conocidos.
- Despliegue en entornos con VRAM limitada: al ocupar aproximadamente la mitad que el modelo FP16, permite servir generacion de codigo en GPUs de consumo o en instancias cloud economicas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | starcoder2-3b (FP16) | starcoder2-3b-quantized.w8a16 | Recuperacion |
|---|---|---|---|
| HumanEval pass@1 | 30.7 | 31.0 | 101.0% |
| HumanEval pass@10 | 44.9 | 46.0 | 102.4% |
| HumanEval+ pass@1 | 26.6 | 26.4 | 99.2% |
| HumanEval+ pass@10 | 39.2 | 39.6 | 101.0% |

La evaluacion se realizo con la configuracion de generacion del Big Code Models Leaderboard (temperatura 0.2, 50 muestras, batch size 16) usando el motor vLLM y el fork de evalplus de Neural Magic.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,2 GB para los pesos INT8 mas overhead de activaciones y cache KV; en la practica, unos 4-6 GB segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA A100, H100, L40S para produccion de alto throughput; RTX 4090, RTX 3090, RTX 4080 para despliegue individual.
- Cabe en GPUs de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; tambien en GPUs con 8 GB con contextos moderados.
- Opciones de despliegue: vLLM es el backend recomendado por el autor (soporta serving compatible con OpenAI); tambien transformers con el formato compressed-tensors. No se documenta soporte explicito de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/starcoder2-3b-quantized.w8a16 | 3,18B | no disponible | 31.0 | bigcode-openrail-m | Hugging Face |
| bigcode/starcoder2-3b (FP16) | 3,18B | no disponible | 30.7 | bigcode-openrail-m | Hugging Face |
| Otros modelos de codigo de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con alternativas de la misma categoria no puede completarse con los datos proporcionados; solo se dispone de la comparacion directa con el modelo base sin cuantizar.

## Limitaciones y advertencias

- No es un modelo de instrucciones: los comandos conversacionales no funcionan bien; requiere prompts en formato de continuacion de codigo.
- Riesgo de alucinacion: puede generar APIs, funciones o imports inexistentes; se recomienda validacion con tests y linters antes de usar el codigo en produccion.
- Sesgos conocidos: al entrenarse sobre repositorios publicos, puede reproducir sesgos, codigo de baja calidad o patrones inseguros presentes en el corpus.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada en la informacion disponible; el calibrado uso 8.192 tokens, pero no se confirma como limite operativo.
- Restricciones de licencia: bigcode-openrail-m impone obligaciones de atribucion y condiciones de uso comercial que deben revisarse antes de desplegar en producto.
- Caveat de produccion: la cuantizacion INT8 puede degradar ligeramente tareas fuera de HumanEval; conviene evaluar en el dominio concreto antes de adoptarlo.
- El modelo se publico originalmente bajo el namespace neuralmagic y ahora figura como RedHatAI; verificar la version y los artefactos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/starcoder2-3b-quantized.w8a16
- Modelo base: https://huggingface.co/bigcode/starcoder2-3b
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Paper de HumanEval: https://arxiv.org/abs/2107.03374
- Paper de HumanEval+: https://arxiv.org/abs/2305.01210
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Big Code Models Leaderboard: https://huggingface.co/spaces/bigcode/bigcode-models-leaderboard
- Fork de evalplus de Neural Magic: https://github.com/neuralmagic/evalplus
