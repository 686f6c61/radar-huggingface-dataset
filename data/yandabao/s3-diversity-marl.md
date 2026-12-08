# yandabao/s3-diversity-marl

## Resumen

s3-diversity-marl es una colección de checkpoints publicada por el usuario yandabao para dos entornos de aprendizaje por refuerzo multiagente (MARL) construidos sobre modelos Qwen. No se trata de un modelo único, sino de un repositorio que agrupa el modelo base, los checkpoints tras ajuste supervisado (SFT) y los checkpoints tras RL multiagente con distintos objetivos de equipo, para dos tareas: exploración coordinada de laberintos y razonamiento matemático. Los agentes son equipos de cuatro copias del mismo LLM que se coordinan a través de un tablón de mensajes compartido (el arnés s3).

El modelo base es Qwen/Qwen3-1.7B para la tarea de laberintos y Qwen/Qwen3.5-4B-Base para la de matemáticas. La propuesta central es estudiar cómo distintos objetivos de equipo (normal, media de recompensa, policrómico y de diversidad) afectan a la coordinación y a la diversidad de estrategias, penalizando en todos los casos el coste de tokens del protocolo de comunicación.

Es relevante para investigadores en RL multiagente y en coordinación de LLMs, porque publica checkpoints intermedios comparables (antes de SFT, tras SFT y tras RL) y objetivos alternativos, aunque el repositorio es grande (116,3 GB), tiene cero descargas y parte del material auxiliar (datos de SFT, código) es privado y requiere solicitud de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelos base Qwen3-1.7B y Qwen3.5-4B-Base) |
| Parametros totales | 1,7 mil millones (laberintos) y 4 mil millones (matematicas) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; compatibles con las cuantizaciones habituales de transformers/vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas completas de modelo Hugging Face; bfloat16) |

## Arquitectura y entrenamiento

Cada checkpoint es un modelo Qwen completo (decoder-only transformer) que se usa como política de un agente dentro de un equipo de cuatro copias. El entrenamiento tiene dos fases. Primero un SFT sobre el protocolo de comunicación: en laberintos, 50 actualizaciones sobre demostraciones de equipo guionizadas (con variantes de control: solo, sin mensajería, y con desempate por primera puerta); en matemáticas, 45 actualizaciones sobre 1.637 historias guiadas del protocolo. Después, RL multiagente con distintos objetivos de equipo, todos multiplicados por el mismo coste de tokens del arnés s3.

Los objetivos de equipo son: `team`/`any_len` (éxito si acierta cualquier miembro), `mean` (proporción de miembros que aciertan), `poly`/`poly_len` (proporción de aciertos por proporción de estrategias distintas completadas con éxito) y `div` (mitad éxito de equipo, mitad diversidad de estrategias). En matemáticas, los agentes publican un CLAIM del método que usarán y un REPORT con su respuesta. Los runs de matemáticas usan 8 problemas × 8 equipos × 4 agentes por paso y una tasa de aprendizaje de 1e-6. Dos detalles técnicos: el `generation_config.json` de las carpetas de matemáticas lista tanto `<|endoftext|>` como `<|im_end|>` como tokens de fin, y los checkpoints de SFT y RL no contienen los 15 tensores `mtp.*` del modelo base (hay que injertarlos desde `math/base` para usar decodificación especulativa MTP en vLLM).

## Capacidades

- Generación de texto y razonamiento dentro del protocolo de comunicación multiagente (mensajes en un tablón compartido).
- Coordinación de equipo: los agentes comparten información sobre puertas tomadas, ramas agotadas o métodos propuestos.
- Razonamiento matemático en el entorno Polaris, con declaración de método (CLAIM) y respuesta (REPORT).
- Exploración de laberintos con decisiones de puerta y gestión de ramas agotadas.
- Diversidad de estrategias: los objetivos `poly` y `div` entrenan explícitamente a los equipos para completar estrategias distintas con éxito.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en RL multiagente: comparar checkpoints antes y después de SFT y de RL con distintos objetivos para estudiar el efecto de la función de recompensa sobre la coordinación y la diversidad.
- Estudio de protocolos de comunicación entre LLMs: usar el arnés s3 y los checkpoints de laberintos para analizar qué mensajes emergen y cómo reducen el coste de tokens.
- Reproducción de experimentos de diversidad: emplear los runs `poly` y `div` como línea base para medir si un objetivo policrómico mejora la tasa de éxito fuera de distribución (los resultados reportados indican 87%/76% frente a 34%/0% del MARL normal en el escenario A).
- Evaluación de robustez fuera de distribución: los escenarios de test (un solo exit, o sin exit tras la familia fácil) sirven para probar la generalización de políticas coordinadas.
- Razonamiento matemático colaborativo: usar los checkpoints de `math/rl` para estudiar cómo el reparto de métodos entre agentes afecta a la precisión en problemas Polaris.
- Servido de políticas con vLLM: descargar una carpeta concreta con `hf download` y apuntar vLLM a ella para desplegar el agente en un bucle de simulación.
- Docencia y divulgación: los checkpoints intermedios permiten mostrar paso a paso cómo evoluciona una política de LLM bajo RL.

## Benchmarks y rendimiento

Los resultados publicados en la model card se limitan al éxito de equipo fuera de distribución en laberintos:

| Escenario | Objetivo | Exito de equipo (dos semillas) | SFT inicial |
|---|---|---|---|
| A (un solo exit) | MARL normal | 34% / 0% | 98% |
| A (un solo exit) | policrómico | 87% / 76% | 98% |
| B (sin exit tras la familia fácil) | MARL normal | 70% / 0% | no disponible |
| B (sin exit tras la familia fácil) | media de recompensa | 62% / 6% | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de laberintos (1,7B en bfloat16) requiere aproximadamente 3,4 GB de pesos; el de matemáticas (4B en bfloat16) unos 8 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB para el modelo de 1,7B; 16-24 GB para el de 4B en bfloat16. A100 y H100 son adecuadas para servir equipos de cuatro agentes en paralelo.
- Cabe en GPU de consumo: sí, el modelo de 1,7B en una RTX 3060/4060 de 12 GB o superior; el de 4B en una RTX 4090 de 24 GB.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder`) y vLLM (descargando la carpeta con `hf download` y apuntando vLLM a ella). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| s3-diversity-marl (laberintos) | 1,7B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| s3-diversity-marl (matematicas) | 4B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base (base) | 4B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables con otros modelos MARL de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de propósito general: los checkpoints están especializados en los entornos de laberinto y matemáticas Polaris; su uso fuera de esos entornos no está validado.
- Repositorio de 116,3 GB: conviene descargar solo las subcarpetas necesarias con `--include`.
- Partes del material auxiliar son privadas: el dataset de SFT (`yandabao/s3-diversity-marl-sft-data`) y el código (GitHub `yandaboa/socialrl`, rama `s3-trainer-modes`) requieren solicitud de acceso, lo que dificulta la reproducción completa.
- Faltan checkpoints: los runs `team` de laberintos, los runs `poly` y `div` del escenario A con todos los dead ends como exits, y `A6_div_s1` no se conservaron y habría que reentrenarlos.
- Los checkpoints de matemáticas no incluyen los tensores `mtp.*`; sin injertarlos desde `math/base` no se puede usar decodificación especulativa MTP en vLLM.
- Sin el `generation_config.json` de las carpetas de matemáticas, vLLM no se detiene al final del turno (`<|im_end|>`).
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está pensado para investigación en MARL y no se ha validado en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yandabao/s3-diversity-marl
- Dataset de SFT (privado, acceso bajo solicitud): https://huggingface.co/datasets/yandabao/s3-diversity-marl-sft-data
- Código (privado, rama `s3-trainer-modes`): https://github.com/yandaboa/socialrl
- Modelo base laberintos: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base matemáticas: https://huggingface.co/Qwen/Qwen3.5-4B-Base
