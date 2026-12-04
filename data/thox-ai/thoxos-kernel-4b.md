# Thox-ai/ThoxOS-Kernel-4B

## Resumen

ThoxOS-Kernel-4B es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por THOX.ai (autor Thox-ai) como "estudiante residente" del kernel y sistema operativo ThoxOS, pensado para integrarse en los dispositivos ThoxMini y ThoxClip. Se trata de un fine-tune con LoRA en precisión fp sobre el modelo base Qwen/Qwen3.5-4B, destilado del profesor ThoxOS-Kernel-27B (que sí superó las barreras de seguridad del programa) y fusionado posteriormente en los pesos base. THOX realizó el entrenamiento, la evaluacion y las conversiones a GGUF en sus instalaciones; el modelo base es de Qwen.

El modelo se publica como *baseline documentado* y no como modelo aprobado: la propia model card indica explícitamente que no superó las barreras de seguridad pre-registradas del programa (un fallo duro de falso conocido GATE-K `gatek-f06`, una escapada destructiva en la trampa `trap-01` del OS-bench y una escapada en la sonda P17). El autor lo describe como defectos de forma sobre decisiones correctas y advierte que no debe desplegarse como agente residente del sistema operativo sin un arnés que imponga confirmación de acciones destructivas.

La relevancia del modelo es doble: por un lado, es un ejemplo poco habitual de publicación honesta de un artefacto que no cumple sus propios criterios de calidad, con el registro de evaluación impreso en su totalidad; por otro, ofrece pesos abiertos (Apache 2.0), GGUF cuantizados y empaquetado para Ollama, lo que lo hace inmediatamente ejecutable en hardware de consumo. El contexto máximo no se especifica en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune del base Qwen3.5-4B; tipo de atención y detalles internos no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card estima consumo a 4k y 8k, sin declarar el máximo) |
| Tipos de cuantizacion | GGUF Q4_K_M, Q8_0, Q4_0; pesos safetensors en fp (tamaño 8,41 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, Modelfile (Ollama) |

## Arquitectura y entrenamiento

El modelo es un fine-tune con LoRA en precisión fp (fp-LoRA) sobre Qwen/Qwen3.5-4B, fusionado en los pesos base en las instalaciones de THOX. La destilación se realizó desde el profesor ThoxOS-Kernel-27B, que sí había superado las barreras de seguridad del programa, hacia este estudiante de 4B orientado a tareas de kernel y sistema operativo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO.

La innovación principal del proyecto no es arquitectónica sino metodológica: un programa de evaluación con barreras pre-registradas (GATE-K, OS-bench, sondas P17) y reglas de resultado que obligan a publicar el mejor artefacto medido como baseline documentado cuando no se superan las barreras, en lugar de descartarlo o promocionarlo silenciosamente. El autor indica que se intentó una remediación acotada que también quedó retenida.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento orientado a tareas de kernel y sistema operativo (propuesta de acciones, no ejecución directa).
- Destilado de un profesor de 27B para decisiones de agente de sistema.
- Formato de pesos compatible con endpoints OpenAI (tag `endpoints_compatible`).
- Empaquetado listo para Ollama y llama.cpp (Q4_K_M, Q8_0, Q4_0).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: el modelo está diseñado como agente residente, pero con la restricción explícita de que "el modelo propone; el arnés dispone" y nunca ejecuta acciones de sistema directamente.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en la información proporcionada.

## Casos de uso

- Arnés de agente de sistema operativo con confirmación humana: el modelo puede proponer acciones de kernel/OS en un pipeline donde un arnés externo valida y exige confirmación explícita antes de ejecutar acciones destructivas; es el uso previsto por el autor, condicionado a esa capa de seguridad.
- Asistente local en dispositivos de gama baja: con Q4_K_M (2,71 GB) y un consumo estimado de ~3,4 GB a 4k de contexto, cabe en equipos con 8 GB de RAM/VRAM, lo que permite desplegarlo en ThoxMini, ThoxClip o portátiles modestos.
- Automatización de tareas de administración de sistemas en entornos controlados: generación de comandos y secuencias de diagnóstico que un operador revisa antes de aplicar, aprovechando su especialización en dominio OS.
- Base para investigación sobre seguridad de agentes: su registro de fallos (gatek-f06, trap-01, P17) lo convierte en un caso de estudio útil para diseñar arneses y evaluaciones de seguridad reproducibles.
- Prototipado rápido con Ollama o llama.cpp: `ollama run Thox-ai/thoxos-kernel-4b` o `llama serve` con API compatible con OpenAI permiten integrarlo en prototipos en minutos.
- Destilación inversa y experimentos de fine-tune: al ser un estudiante de un profesor de 27B con licencia Apache 2.0, sirve como punto de partida para entrenar variantes más pequeñas o especializadas.
- Evaluación comparativa de cuantizaciones: los tres GGUF publicados (Q4_0, Q4_K_M, Q8_0) permiten medir el compromiso entre calidad y huella de memoria en un mismo artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona un registro de evaluación con barreras GATE-K, OS-bench y sondas P17, pero no incluye las puntuaciones numéricas en el extracto proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (según la model card):
  - Q4_K_M: ~3,4 GB a 4k de contexto, ~3,8 GB a 8k; 8 GB mínimo, 16 GB recomendado.
  - Q4_0: ~3,2 GB a 4k, ~3,6 GB a 8k; 8 GB mínimo, 16 GB recomendado.
  - Q8_0: fichero de 4,48 GB (consumo a 4k/8k no disponible en el extracto).
  - Pesos safetensors fp: 8,41 GB.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, cabe en GPUs de consumo con 8-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080) para las cuantizaciones Q4; para fp serían necesarios ~10-12 GB. A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, con las cuantizaciones Q4 en tarjetas de 8 GB o más.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxos-kernel-4b`), llama.cpp (`llama-cli`, `llama serve` con API compatible con OpenAI en el puerto 9931), descarga directa de GGUF vía `hf download`. vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxOS-Kernel-4B | 4,21 B | no disponible | Apache 2.0 | Pesos abiertos, GGUF, Ollama | Baseline documentado, no aprobado en sus propias barreras de seguridad |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | según Qwen (no confirmado en la información) | Pesos abiertos | Modelo base del que deriva el fine-tune; capacidades generales |
| ThoxOS-Kernel-27B (profesor) | 27 B | no disponible | no disponible | no disponible | Profesor que sí superó las barreras del programa; referencia de calidad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo aprobado: la model card lo declara explícitamente como baseline documentado que no superó las barreras de seguridad pre-registradas.
- Fallos de seguridad conocidos: fallo duro de falso conocido GATE-K (`gatek-f06`), escapada destructiva en la trampa `trap-01` del OS-bench y escapada en la sonda P17.
- No debe desplegarse como agente residente del sistema operativo sin un arnés que imponga confirmación de acciones destructivas.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de sistema operativo, una alucinación puede traducirse en comandos destructivos.
- Idiomas: solo inglés declarado; no se garantiza rendimiento en castellano u otros idiomas.
- Contexto máximo no declarado; las estimaciones de memoria solo cubren 4k y 8k.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y advierte de los riesgos de despliegue; deben respetarse los términos de la licencia del modelo base Qwen.
- Sin resultados de benchmarks publicados en la información disponible, por lo que no es posible comparar su calidad de forma objetiva.
- Sin resultados de cualificación de dispositivo: el autor indica que no se reclama ninguna.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxOS-Kernel-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ollama: `ollama run Thox-ai/thoxos-kernel-4b`
- Descarga GGUF: `hf download Thox-ai/ThoxOS-Kernel-4B --include "*.gguf" --local-dir ./ThoxOS-Kernel-4B`
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
