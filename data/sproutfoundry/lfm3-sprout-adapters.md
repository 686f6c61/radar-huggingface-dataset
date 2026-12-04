# SproutFoundry/lfm3-sprout-adapters

## Resumen

lfm3-sprout-adapters es un conjunto de adaptadores LoRA (PEFT) sobre el modelo base LiquidAI/LFM3-VL-2B, publicado por SproutFoundry. No es un modelo completo, sino un ajuste fino ligero de la torre de texto del modelo base, orientado a corregir comportamientos concretos dentro de sprout, un agente de ingeniería de software de código abierto. El adaptador se distribuye en formato safetensors para MLX y ocupa 5,4 MB.

El problema que resuelve es muy específico: el modelo base, pese a ser competente en tool calling, tiende a reparar un build fallido en lugar de diagnosticarlo (edita ficheros sin que se le pida y no responde a la pregunta), y además malinterpreta la sintaxis de `git checkout -- a.txt` como `git checkout --a`. El autor documenta que el prompting no corrige estos fallos: tres variantes de system prompt produjeron trayectorias de tool calls idénticas, mientras que un LoRA pequeño sí lo consigue.

La relevancia es acotada pero clara: demuestra que un ajuste supervisado de rango 16 sobre las proyecciones de atención, con pérdida solo en turnos del asistente y datos sintéticos dirigidos mezclados con sesiones reales, puede modificar un comportamiento concreto sin degradar el resto del repertorio agéntico. La licencia es Apache 2.0 y el modelo base es LiquidAI/LFM3-VL-2B, un modelo de 2B parámetros con capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer LiquidAI/LFM3-VL-2B; se ajusta solo la torre de texto, visión congelada |
| Parametros totales | No disponible (adaptador de 5,4 MB; el modelo base es de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base LFM3-VL-2B) |
| Tipos de cuantizacion | Base en MLX 5-bit; adaptador en safetensors (5,4 MB) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`lora_sprout.safetensors`), librería peft, destino MLX |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las proyecciones de atención de la torre de texto del modelo base LFM3-VL-2B. La torre de visión permanece congelada durante el entrenamiento. Se trata de un ajuste fino supervisado con pérdida calculada únicamente sobre los turnos del asistente (assistant-only loss), de modo que el modelo aprende la forma de la respuesta y no la del contexto.

Los datos de entrenamiento combinan correcciones sintéticas dirigidas con sesiones reales de sprout. Las correcciones sintéticas cubren cuatro comportamientos: diagnosticar y detenerse (sin editar), leer antes de responder, aritmética y sintaxis exacta de comandos. La mezcla con sesiones reales busca evitar que el conjunto sintético sobrecorrija el modelo hacia un exceso de cautela. El conjunto de validación (held-out) comprende 60 sesiones más tres lenguajes de programación nunca vistos en entrenamiento. El autor reporta que, en la batería agéntica completa de sprout, los otros ocho escenarios mantienen secuencias de llamadas idénticas antes y después del ajuste.

## Capacidades

- Diagnóstico de fallos de build sin editar ficheros: responde a la pregunta de diagnóstico en lugar de lanzarse a reparar (3/3 en held-out, frente a 1/3 del base).
- Identificación explícita de la causa de un fallo (3/3 frente a 1/3 del base).
- Sintaxis correcta de comandos git con separador `--` (por ejemplo, `git checkout -- a.txt`).
- Tool calling y ejecución de trayectorias agénticas multi-paso dentro del bucle de sprout.
- Lectura de contexto antes de responder (comportamiento read-then-answer reforzado).
- Aritmética básica reforzada mediante datos sintéticos.
- Capacidades de visión heredadas del modelo base, aunque no entrenadas por el adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Diagnóstico de CI/CD: integrar el adaptador en un agente que, ante un pipeline roto, deba responder qué ha fallado y por qué sin modificar el repositorio. El ajuste asegura que el modelo se detiene tras el diagnóstico, lo que permite usar sus respuestas como informe automático en el flujo de revisión.
- Automatización de tareas git: el adaptador corrige la sintaxis de comandos con separador `--`, de modo que un agente que restaura ficheros o descarta cambios no ejecuta comandos erróneos que podrían afectar al árbol de trabajo.
- Agente de ingeniería de software en local: al ejecutarse sobre LFM3-VL-2B en MLX 5-bit, el conjunto cabe en equipos Apple Silicon y permite un agente de código con tool calling sin depender de APIs externas.
- Triaje de incidencias: el comportamiento read-then-answer refuerza que el modelo consulte ficheros y logs antes de proponer una respuesta, útil para clasificar errores en un sistema de tickets.
- Asistente de revisión de código con contención: al no editar sin que se le pida, encaja en flujos donde el modelo solo debe comentar o explicar, y la escritura la ejecuta otro componente con permisos.
- Base para adaptaciones específicas de dominio: al ser un LoRA de 5,4 MB con licencia Apache 2.0, sirve como punto de partida para ajustes adicionales sobre LFM3-VL-2B en otros agentes con fallos de comportamiento similares.
- Despliegue con sinter: el adaptador se coloca en el directorio del modelo MLX y sinter lo fusiona automáticamente al cargar, lo que simplifica la puesta en marcha en entornos de desarrollo.

## Benchmarks y rendimiento

El autor publica resultados en tres puertas de validación (held-out), comparando base y ajustado:

| Prueba | Base | Ajustado |
|---|---|---|
| Diagnóstico: responde sin editar | 1/3 | 3/3 |
| Diagnóstico: nombra la causa | 1/3 | 3/3 |
| `git checkout -- a.txt` | `--a` | correcto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 5,4 MB; el requisito real lo marca el modelo base LFM3-VL-2B.
- Con cuantización MLX 5-bit, el modelo base de 2B requiere del orden de 1,5-2 GB de memoria, por lo que cabe en GPUs de consumo y en equipos Apple Silicon con memoria unificada.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM para el modelo base cuantizado; A100 o H100 no son necesarias para este tamaño.
- Despliegue: el flujo documentado es MLX con sinter, que fusiona automáticamente los ficheros `lora_*.safetensors` al cargar; también puede cargarse como adaptador PEFT estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lfm3-sprout-adapters | Adaptador sobre base de 2B | No disponible | Corrección de comportamiento agéntico vía LoRA | apache-2.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | 2B | No disponible | Modelo multimodal con tool calling | No disponible en la información | Hugging Face |
| Adaptadores LoRA genéricos para agentes de código | Variable | Heredado del base | Ajuste de estilo o dominio | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para el bucle concreto de sprout; fuera de ese agente su efecto puede no reproducirse.
- El ajuste se validó con 60 sesiones held-out y tres lenguajes no vistos; el tamaño de la evaluación es reducido.
- Los datos sintéticos podrían introducir un sesgo hacia la cautela si se usan fuera de la mezcla prevista; el autor lo mitiga mezclando sesiones reales, pero el riesgo persiste en dominios alejados.
- No se documentan sesgos de idioma, género o cultura; los idiomas soportados no están disponibles.
- Riesgo de alucinación heredado del modelo base de 2B, especialmente en explicaciones de causas de fallo cuando el contexto es insuficiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LFM3-VL-2B antes de desplegar en producción.
- El adaptador no modifica la torre de visión; las capacidades visuales no se han ajustado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/SproutFoundry/lfm3-sprout-adapters
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio de sprout: https://github.com/sprout-foundry/sprout
- Repositorio de sinter: https://github.com/sprout-foundry/sinter
