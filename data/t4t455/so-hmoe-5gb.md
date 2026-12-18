# t4t455/so-hmoe-5gb

## Resumen

SO-HMoE 5GB es un paquete de despliegue publicado por el usuario t4t455 que envuelve el modelo base Qwen/Qwen2.5-7B-Instruct en una arquitectura de "mixture of experts" auto-orquestada. El paquete reúne un núcleo cuantizado en GGUF (IQ4_XS, ~4 GB), un conjunto de adaptadores LoRA con roles diferenciados (comandante, mediadores de departamento, expertos estrechos, fábrica de microagentes, auditor de seguridad y aprendiz de reflexión), un bloque de voz con STT (Whisper tiny) y TTS (Piper en ruso) y un manifiesto JSON que describe el contrato de orquestación.

El modelo resuelve el problema de disponer de un sistema agéntico autocontenido y portable en Windows con GPU AMD vía Vulkan, sin dependencias de un motor propietario: los archivos son autosuficientes y el manifiesto define roles, prompts, esquemas de parseo y reglas de interrupción. Es relevante ahora como ejemplo de empaquetado reproducible de un sistema multi-rol sobre un LLM abierto, aunque sus adaptadores LoRA están declarados como estructuralmente neutros (matriz B a cero), por lo que el comportamiento efectivo es el del Qwen2.5-7B-Instruct base con especialización guiada por prompts de sistema.

La arquitectura subyacente es un transformer decoder-only de 7.000 millones de parámetros con ventana de contexto de 32.768 tokens (según la especificación de Qwen2.5-7B-Instruct), sobre el que se superpone una capa de orquestación jerárquica por roles ("pozos" aislados con reinicio de contexto entre ellos y protocolo de relevo baton_v1/baton_v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con capa de orquestacion jerarquica MoE simulada por roles y LoRA |
| Parametros totales | 7.000 millones (modelo base Qwen2.5-7B-Instruct); recuento sin verificar en el repo |
| Parametros activos | No aplica como MoE real; los adaptadores LoRA son r=8 y estan en estado neutro (B=0) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-7B-Instruct); el sistema reinicia contexto entre "pozos" |
| Tipos de cuantizacion | IQ4_XS (GGUF del nucleo); adaptadores en safetensors (PEFT) y GGUF |
| Idiomas soportados | Ruso (ru) e ingles (en); el bloque TTS es especifico para ruso (ru_RU-irina-medium) |
| Licencia | Apache 2.0 (con la salvedad de la licencia de Qwen Research para el modelo base) |
| Formato de pesos | GGUF (nucleo y adaptadores), safetensors (adaptadores PEFT), ONNX (TTS Piper), GGML (STT Whisper) |

## Arquitectura y entrenamiento

El nucleo es Qwen2.5-7B-Instruct, un transformer decoder-only con atención por grupos (GQA) y RoPE, entrenado por Alibaba Qwen con un corpus multilingue de varios billones de tokens (dato no detallado en la informacion proporcionada) y ajustado con instrucciones y preferencias. El empaquetado de t4t455 añade una capa de orquestacion descrita en `so_hmoe_manifest.json` y duplicada en los metadatos KV del GGUF con prefijo `so_hmoe.*`: define roles, prompts de sistema para cada "pozo", esquemas de parseo, reglas de interrupcion de emergencia y formato de microagentes.

El protocolo de relevo entre roles es `baton_v1`/`baton_v2`, inmutable y registrable, con escalado de emergencia si se pierde. Cada rol opera en un "pozo" aislado cuyo contexto se reinicia al terminar, transfiriendo solo el relevo. Los adaptadores LoRA (r=8) cubren commander_voice_router, department_mediators (codigo, diseno, analitica, traduccion), narrow_experts, microagent_factory, security_auditor y reflection_learner. El autor declara explicitamente que estos adaptadores son estructuralmente validos pero neutros (B=0), de modo que la especializacion efectiva proviene de los prompts de sistema y no de los pesos. No se documentan datos de entrenamiento adicionales, RLHF ni DPO propios del empaquetado.

## Capacidades

- Generacion de texto, razonamiento y respuesta a instrucciones en ruso e ingles, heredadas de Qwen2.5-7B-Instruct.
- Orquestacion multi-rol mediante manifiesto: comandante, mediadores de departamento, expertos estrechos, fabrica de microagentes, auditor de seguridad y aprendiz de reflexion.
- Protocolo de relevo entre roles (`baton_v1`/`baton_v2`) con registro y escalado de emergencia.
- Ciclo de seguridad Zero-Trust con reglas de interrupcion de emergencia definidas en el manifiesto.
- Reinicio de contexto entre "pozos" para contener el crecimiento del historial.
- Reconocimiento de voz (STT) con Whisper tiny multilingual en formato GGML via whisper.cpp.
- Sintesis de voz (TTS) en ruso con Piper (voz ru_RU-irina-medium, ONNX).
- Compatibilidad con llama.cpp y Vulkan para inferencia en Windows con GPU AMD.
- Soporte de adaptadores LoRA en dos formatos (PEFT safetensors y GGUF) para carga en llama.cpp.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistente agentico local en Windows con GPU AMD: el paquete se despliega con `llama-server` y Vulkan, cargando el nucleo IQ4_XS y los adaptadores GGUF, lo que permite ejecutar un flujo multi-rol sin servicios en la nube y con un consumo de VRAM moderado (~5 GB).
- Atencion al cliente automatizada en ruso: el bloque STT (Whisper tiny) transcribe la entrada de voz, el nucleo Qwen2.5-7B-Instruct gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y el bloque TTS Piper sintetiza la respuesta en ruso.
- Enrutamiento de tareas entre departamentos: los mediadores de departamento (codigo, diseno, analitica, traduccion) reciben la tarea via relevo `baton_v1`/`baton_v2`, aplican su prompt de sistema y devuelven el resultado al comandante, lo que resulta util para pipelines de trabajo con separacion de responsabilidades.
- Generacion y validacion de codigo con auditoria de seguridad: el rol security_auditor aplica un ciclo Zero-Trust con reglas de interrupcion de emergencia, adecuado para revisiones previas a integracion en CI/CD cuando se requiere un control adicional sobre las salidas.
- Creacion dinamica de microagentes: la fabrica de microagentes genera equipos y cadenas de tareas bajo demanda, util en escenarios de investigacion donde el flujo no se conoce de antemano.
- Traduccion ru-en y en-ru en entornos sin conectividad: el modelo base es multilingue y el paquete incluye los recursos de voz en ruso, lo que permite montar un puesto de traduccion asistida completamente offline.
- Aprendizaje por reflexion: el adaptador reflection_learner comprime la experiencia acumulada en reglas de una base de reflexion, aplicable a sistemas que necesitan retener lecciones entre sesiones sin reentrenar el nucleo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5 GB para el nucleo IQ4_XS (~4 GB de pesos) mas overhead de contexto y adaptadores; el paquete completo ocupa 0,6 GB en el repo pero el GGUF del nucleo se declara de ~4,0 GB.
- GPU recomendadas: cualquier GPU AMD con soporte Vulkan en Windows (objetivo declarado del paquete); tambien compatible con GPU NVIDIA via llama.cpp.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB de VRAM o mas (por ejemplo, RTX 3060 12 GB, RX 6600 8 GB) con cuantizacion IQ4_XS.
- Opciones de despliegue: llama.cpp (`llama-server -m so-hmoe-5gb.gguf -ngl 99`), carga de adaptadores con `--lora adapters/<rol>/adapter.gguf`, whisper.cpp (`whisper-cli`) para STT y Piper para TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-HMoE 5GB (t4t455) | 7B (base Qwen2.5-7B-Instruct) | 32.768 tokens | Sin benchmarks publicados; adaptadores LoRA neutros (B=0) | Apache 2.0 (con salvedad Qwen Research) | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens | Benchmarks publicados por Qwen (no incluidos aqui) | Apache 2.0 / Qwen Research | Hugging Face, ampliamente usado |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Benchmarks publicados por Meta | Llama 3.1 Community License | Hugging Face y ecosistema amplio |
| Mistral 7B Instruct v0.3 | 7B | 32.768 tokens | Benchmarks publicados por Mistral | Apache 2.0 | Hugging Face y ecosistema amplio |

## Limitaciones y advertencias

- Los adaptadores LoRA son estructuralmente validos pero neutros (B=0): con ellos cargados, el modelo se comporta como el Qwen2.5-7B-Instruct base. La especializacion por rol depende exclusivamente de los prompts de sistema definidos en el manifiesto.
- El "MoE" del nombre no es una arquitectura de mezcla de expertos real con parametros activos reducidos: es una orquestacion jerarquica de roles sobre un unico transformer de 7B. No debe esperarse el ahorro de computo de un MoE genuino.
- El motor de reproduccion especializado que consume el manifiesto no esta incluido en el paquete; el autor indica que el stack estandar (llama.cpp con Vulkan) es compatible, pero la orquestacion completa requiere implementar el contrato descrito en `so_hmoe_manifest.json`.
- El bloque TTS es especifico para ruso (ru_RU-irina-medium); no hay voces para otros idiomas en el paquete.
- El modelo base esta orientado a ruso e ingles; el rendimiento en castellano no esta documentado y puede ser inferior.
- Riesgo de alucinacion inherente a un LLM de 7B en cuantizacion IQ4_XS; el ciclo Zero-Trust y el auditor de seguridad son mecanismos de mitigacion declarados, no verificados con benchmarks.
- La licencia Apache 2.0 del empaquetado convive con la licencia de Qwen Research del modelo base; conviene revisar las condiciones de uso comercial del modelo base antes de produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia publica de validacion independiente del paquete.
- No se documentan datos de entrenamiento, RLHF ni DPO propios del empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/t4t455/so-hmoe-5gb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- llama.cpp (despliegue GGUF y Vulkan): https://github.com/ggml-org/llama.cpp
- whisper.cpp (STT): https://github.com/ggml-org/whisper.cpp
- Piper TTS: https://github.com/rhasspy/piper
