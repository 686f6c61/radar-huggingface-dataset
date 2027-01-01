# yusuf1789/gemma-4-E4B-tr-agent-rl-v3

## Resumen

Gemma 4 E4B TR-Agent-RL v3 es un ajuste fino del modelo base google/gemma-4-E4B-it desarrollado por el usuario yusuf1789, orientado a mejorar las capacidades de razonamiento agentico, tool calling y generacion de codigo en turco e ingles. El modelo parte de la arquitectura Gemma 4 de Google y aplica un pipeline de entrenamiento sin SFT (Zero-SFT) basado en DPO con regularizacion KL seguido de RLVR (Reinforcement Learning with Verifiable Rewards) mediante DAPO y GRPO con cinco recompensas programaticas.

La propuesta principal es especializar un modelo de ~4B de parametros en tareas de agente (function calling, instrucciones multi-restriccion, razonamiento matematico de varios pasos y programacion verificable) manteniendo el rendimiento del modelo base y mejorando el soporte del turco. El autor reporta mejoras sobre el modelo base de Google en los cinco benchmarks evaluados y resultados comparables o superiores a Qwen3.5-4B en tareas de instrucciones y tool calling. Es relevante porque demuestra que el RL con verificadores programaticos puede aplicarse a modelos pequenos y abiertos para tareas agenticas, sin necesidad de una fase previa de SFT.

El modelo tiene una ventana de contexto nativa de 128K tokens, se distribuye en safetensors (BF16) junto con adaptadores LoRA y cuantizaciones GGUF, y su licencia es la Gemma License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, modelo base google/gemma-4-E4B-it) |
| Parametros totales | No disponible (el ID indica E4B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (131.072) |
| Tipos de cuantizacion | Publicadas Q8_0, Q6_K, Q5_K_M y Q4_K_M en el repo GGUF; el repo principal en BF16 |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Gemma License (gemma) |
| Formato de pesos | safetensors (BF16) + GGUF; incluye adaptador LoRA en adapters/lora_agent_rl_v3 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer del modelo base google/gemma-4-E4B-it, sin modificaciones estructurales: el ajuste se realiza mediante adaptadores LoRA (rango r=32, BF16) y fusion de pesos. El pipeline de entrenamiento tiene tres etapas declaradas: (1) una etapa de DPO puro con mezcla lineal de pesos LoRA (0,55 x When2Call EN DPO + 0,45 x DPO hibrido EN+TR) sobre el modelo base; (2) una etapa de GRPO con tres recompensas verificables (IFEval, MBPP, LeetCode, GSM8K y When2Call) seguida de una etapa DAPO-GRPO con cuatro recompensas; y (3) una etapa final a precision completa en BF16 con G=8, 180 pasos, beta=0,025, lr=6e-6 y DAPO Clip-Higher con epsilon_high=0,28.

Los datos de la etapa final combinan 380 ejemplos de LeetCode (facil y medio), 170 de MBPP, 500 prompts de instrucciones multi-restriccion de Nemotron-RL-instruction_following, 450 prompts en turco de razonamiento, tool calling y rechazo (EVREN), 250 de GSM8K y 250 de When2Call. Las recompensas son verificadores programaticos: ejecucion de subprocess con credito parcial para codigo, evaluador exacto de lm_eval para IFEval, y verificadores linguisticos, de esquema y de rechazo para turco. Se incluye una penalizacion anti-rambling y un bono de concision que, segun el autor, reduce las truncaciones del 50% al 12-16%.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Generacion de codigo con verificacion en Python; los benchmarks reportados cubren LeetCode y MBPP mediante HumanEval y HumanEval+.
- Tool calling y function calling (evaluado con BFCL v3, incluido ignorado de herramientas irrelevantes).
- Razonamiento multi-paso y matematico (GSM8K).
- Seguimiento de instrucciones multi-restriccion (IFEval con prompt strict e instruct strict).
- Comportamiento agentico: razonamiento multi-paso, llamadas a herramientas y rechazo cuando procede, con evaluacion especifica en turco (Turkish Agentic Tool Suite).
- Soporte de truncacion reducida gracias a la penalizacion de concision incorporada en el entrenamiento.

## Casos de uso

- Agentes conversacionales en turco: el modelo mantiene conversaciones multi-turno con contexto de 128K tokens y esta entrenado con prompts especificos de razonamiento y tool calling en turco, lo que lo hace adecuado para asistentes de atencion al cliente o back-office en empresas turcas.
- Automatizacion de function calling en produccion: su rendimiento en BFCL v3 (84,67% de media) permite integrarlo en pipelines que deciden cuando llamar a APIs externas y cuando rechazar peticiones fuera de dominio (92% en irrelevance).
- Generacion de codigo asistida en IDE o CI: su rendimiento en HumanEval (87,2% pass@1) y HumanEval+ (84,1%) lo hace util para autocompletado de funciones Python, generacion de tests o revisiones basicas de codigo en pipelines de integracion continua.
- Razonamiento matematico y resolucion de problemas: con GSM8K como parte del entrenamiento, puede emplearse en herramientas educativas o de calculo asistido donde se necesita exponer pasos intermedios.
- Instructive following en agentes de flujo: los altos resultados en IFEval (80,78% prompt strict, 86,09% instruct strict) lo hacen adecuado para sistemas que deben obedecer restricciones de formato, longitud o contenido en las respuestas.
- Asistentes de investigacion con contexto largo: la ventana de 128K permite procesar documentos extensos, resumirlos y hacer preguntas sobre ellos en un solo pase sin estrategias de chunking.
- Notes de produccion: la disponibilidad de GGUF Q4_K_M y Q5_K_M permite desplegar el modelo en hardware de consumo para prototipos o inferencia local en estaciones de trabajo.

## Benchmarks y rendimiento

El autor publica resultados evaluados con llama.cpp `llama-server` en Q8_0 con temperatura 0,0 sobre los mismos prompts y verificadores para todos los modelos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

| Benchmark | TR-Agent-RL v3 | Gemma 4 E4B-it | Qwen3.5-4B (no-think) | NVIDIA-Nemotron-3-Nano-4B |
|---|---:|---:|---:|---:|
| Global-MMLU (tr, 300) | 73,33% | 72,67% | 55,33% | 44,67% |
| IFEval Prompt Strict (541) | 80,78% | 77,63% | 80,59% | 72,09% |
| IFEval Inst Strict (834) | 86,09% | 83,57% | 86,09% | 71,82% |
| BFCL v3 Avg (300) | 84,67% | 84,33% | 79,00% | N/A |
| HumanEval pass@1 (164) | 87,2% | 84,1% | 87,8% | 91,5% |
| HumanEval+ pass@1 (164) | 84,1% | 82,3% | 84,1% | 86,6% |
| Turkish Agentic Tool Suite (10) | 10/10 | 5/10 | No disponible | No disponible |

Desglose de BFCL v3 reportado por el autor: live_simple 79,0%, live_multiple 83,0%, irrelevance 92,0%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato del modelo. Como referencia orientativa del repo, este ocupa 16,2 GB en safetensors BF16; las cuantizaciones GGUF publicadas (Q8_0, Q6_K, Q5_K_M, Q4_K_M) reducen el peso, aunque no se han publicado cifras concretas de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para un modelo de ~4B de parametros en BF16 se requieren tarjetas con al menos ~10-12 GB de VRAM; con cuantizacion Q4_K_M podria caber en GPUs de consumo de 8 a 12 GB (estimacion general, no verificada por el autor).
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`) es el motor usado por el autor en las evaluaciones; tambien hay repositorio GGUF para `llama.cpp`/Ollama. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Global-MMLU (tr) | BFCL v3 | HumanEval+ | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| TR-Agent-RL v3 (este) | ID E4B (no verificado) | 128K | 73,33% | 84,67% | 84,1% | Gemma License | safetensors + GGUF |
| Gemma 4 E4B-it (base) | ID E4B | 128K | 72,67% | 84,33% | 82,3% | Gemma License | Hugging Face |
| Qwen3.5-4B (no-think) | 4B | No disponible | 55,33% | 79,00% | 84,1% | No disponible | No disponible |
| NVIDIA-Nemotron-3-Nano-4B | 4B | No disponible | 44,67% | N/A | 86,6% | No disponible | No disponible |

El modelo supera al base de Google en los cinco benchmarks declarados y en la Turkish Agentic Tool Suite (10/10 frente a 5/10). Frente a Qwen3.5-4B, el autor reporta ventaja en BFCL v3 (+5,67 puntos) y turco MMLU (+18 puntos), empate en HumanEval+ (84,1%) y ligera desventaja nominal en HumanEval (87,2% frente a 87,8%).

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado en la informacion disponible; al ser un modelo ajustado sobre Gemma 4 hereda los sesgos del base.
- Riesgo de alucinacion: no cuantificado por el autor; los benchmarks de tool calling y codigo no miden tasas de alucinacion.
- Idiomas: el ajuste se centra en turco e ingles; el rendimiento en otros idiomas no esta evaluado y no se garantiza.
- Licencia: Gemma License, no open source pura. El uso comercial esta sujeto a las clausulas de la Gemma Terms of Use, que el usuario debe revisar antes de desplegar en producto.
- Contexto: aunque la ventana declarada es de 128K, las evaluaciones publicadas (Global-MMLU, IFEval, BFCL, HumanEval) se realizan con prompts cortos, por lo que el rendimiento en contextos muy largos no esta verificado.
- Produccion: la evaluacion se realizo con Q8_0 y temperatura 0,0; el rendimiento en cuantizaciones agresivas (Q4_K_M) o con temperatura mayor puede degradar las puntuaciones.
- Procedencia: el autor del modelo es un usuario individual con 0 descargas y 0 likes en el momento de redactar; los resultados de benchmark son reportados por el autor y no han sido replicados de forma independiente.
- El modelo no fue entrenado con SFT: aunque el autor destaca esto como ventaja, puede implicar comportamientos menos alineados con formatos conversacionales estandar que modelos SFT+RLHF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl-v3
- Repositorio GGUF: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl-v3-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Etapa DPO previa: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-tool-dpo
- Etapa RL previa: https://huggingface.co/yusuf1789/gemma-4-E4B-tr-agent-rl
- Datasets referenciados: newfacade/LeetCodeDataset, google-research-datasets/mbpp, nvidia/Nemotron-RL-instruction_following, openai/gsm8k, nvidia/When2Call (todos en Hugging Face)
- Repositorio de llama.cpp (motor de evaluacion): https://github.com/ggml-org/llama.cpp
