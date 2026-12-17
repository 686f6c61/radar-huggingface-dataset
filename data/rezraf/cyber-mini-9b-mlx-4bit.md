# rezraf/Cyber-Mini-9B-MLX-4bit

## Resumen

Cyber-Mini-9B-MLX-4bit es una exportación cuantizada a 4 bits en formato MLX del modelo rezraf/Cyber-Mini-9B, un modelo denso de 9.400 millones de parámetros especializado en ciberseguridad defensiva y desarrollado por el usuario rezraf. Está pensado para ejecutarse en Apple Silicon (M1/M2/M3/M4) con memoria unificada de 8 a 16 GB, y ocupa 5,57 GiB en disco. El modelo base se construye sobre XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (licencia MIT) y hereda arquitectura Qwen 3.5 con capacidades multimodales (image-text-to-text).

La relevancia de esta variante radica en su reducido tamaño y su licencia MIT completa, que permite uso comercial sin restricciones, algo poco común en modelos especializados en seguridad ofensiva/defensiva. La cuantización MLX 4-bit con group-size 64 y sin tabla PLE externa facilita el despliegue local en portátiles Apple sin depender de GPU dedicadas, lo cual es útil para auditorías de seguridad en entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen 3.5 (familia MiMo-V2.6-Distill-Qwen-9B) |
| Parametros totales | 9.4B (según model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (q-bits 4, q-group-size 64) |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9.400 millones de parámetros derivado de XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, que a su vez pertenece a la familia Qwen 3.5. La model card menciona metodología de entrenamiento "Frozen-GDN zero-loop" y un conjunto de evaluación estrictamente reservado (held-out), pero no se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Los datasets citados en la model card incluyen DSFFGFG456/fable-5-coding-and-debugging-traces (CC BY 4.0), nuhmanpk/rook-secops-decisions (Apache 2.0), nvidia/OpenCodeReasoning, open-r1/OpenR1-Math-220k, Archangel-system/glaive-function-calling-v2-openai-native, HuggingFaceTB/smoltalk, secbench-hf/SecBench y SecLog-Bench-216 (CC BY 4.0).

La variante MLX-4bit aplica cuantización de 4 bits con tamaño de grupo 64 y elimina la tabla PLE externa (ZERO PLE) presente en otros miembros de la familia, lo que reduce el peso total a 5,57 GiB y permite ejecución en memoria unificada de Apple Silicon. La arquitectura soporta entrada de imagen y texto (pipeline image-text-to-text), aunque no se detalla el codificador visual empleado.

## Capacidades

- Generación de texto conversacional en inglés y ruso.
- Procesamiento de entradas multimodales image-text-to-text (imagen y texto).
- Razonamiento sobre código y depuración (entrenado con trazas de coding and debugging).
- Razonamiento matemático (dataset OpenR1-Math-220k).
- Soporte de function calling / tool calling (dataset glaive-function-calling-v2).
- Capacidades de ciberseguridad defensiva: auditoría AppSec, remediación de vulnerabilidades, detección Blue Team (YARA, Sigma, triaje SOC), según el uso previsto declarado.
- Modo conversacional multi-turno.
- Capacidad de razonamiento multi-paso orientada a agentes (inferida del soporte de function calling; no se detalla explícitamente).

## Casos de uso

- Auditoría de código en local: revisar repositorios Python en busca de vulnerabilidades (por ejemplo, verificación JWT con alg=none o confusión de claves) sin enviar código a servicios externos, aprovechando que el modelo cabe en un MacBook Air con 8-16 GB de memoria unificada.
- Triaje SOC y generación de reglas Sigma/YARA: el modelo puede redactar y revisar reglas de detección a partir de descripciones de incidentes, dado su entrenamiento con rook-secops-decisions y SecLog-Bench-216.
- Asistente de remediación de vulnerabilidades en pipelines de CI/CD: integrado mediante function calling para sugerir parches y validar cambios en pull requests, con la ventaja de la licencia MIT para uso comercial.
- Análisis de capturas de pantalla o diagramas de arquitectura: la capacidad image-text-to-text permite adjuntar diagramas de red o capturas de configuración y pedir análisis de superficie de ataque.
- Generación y depuración de código seguro: entrenado con trazas de coding and debugging, puede asistir en la escritura de código con prácticas de seguridad (sanitización de entradas, gestión de secretos).
- Formación y concienciación en seguridad: conversaciones multi-turno en inglés o ruso para explicar conceptos de ciberseguridad o simular escenarios de análisis defensivo.
- Despliegue en entornos air-gapped: al ejecutarse íntegramente en Apple Silicon sin dependencias de red, es adecuado para laboratorios de seguridad con requisitos de confidencialidad.

## Benchmarks y rendimiento

La model card proporciona resultados del modelo base Cyber-Mini-9B (no específicamente de la variante MLX-4bit, aunque se citan métricas de la familia):

| Benchmark | Resultado | Notas |
|---|---|---|
| SecBench EN (BF16 base) | 80,5% (+4,0%) | Modelo base Cyber-Mini-9B |
| SecBench EN (Q5_K_M GGUF) | 94,8% Rook | Variante GGUF, no MLX |
| Python (Q5_K_M GGUF) | 9/12 | Variante GGUF |
| Loops (BF16) | 0/18 | Modelo base |
| Loops (Q5_K_M GGUF) | 0/12 | Variante GGUF |
| SecBench EN (Q4_K_M GGUF) | 83,0% | Variante GGUF de la familia 35B, no de este modelo |

No se han publicado resultados de benchmarks específicos para la variante MLX-4bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,57 GiB de pesos; con overhead de contexto y KV cache, se recomienda un mínimo de 8 GB de memoria unificada y 16 GB para contextos largos.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (MacBook Air, Mac mini, MacBook Pro). No está pensado para GPU NVIDIA/AMD, ya que el formato es MLX.
- Cabe en consumer hardware: sí, en cualquier Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: mlx-vlm (librería oficial indicada), con el comando `python -m mlx_vlm.generate --model rezraf/Cyber-Mini-9B-MLX-4bit`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual (sería necesario usar la variante GGUF del mismo autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rezraf/Cyber-Mini-9B-MLX-4bit | 9,4B denso | No disponible | MLX 4-bit (5,57 GiB) | MIT | Hugging Face |
| rezraf/Cyber-Mini-9B (base) | 9,4B denso | No disponible | BF16 | MIT | Hugging Face |
| rezraf/Cyber-Mini-9B-GGUF | 9,4B denso | No disponible | GGUF Q5_K_M (6,70 GiB) / Q8_0 (8,87 GiB) | MIT | Hugging Face |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B | No disponible | safetensors | MIT | Hugging Face |

La ventaja de la variante MLX-4bit frente a la GGUF es la integración nativa con Apple Metal y mlx-vlm; frente a la base BF16, reduce el peso de ~18 GB a 5,57 GiB a costa de precisión de cuantización.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de Qwen 3.5 y entrenarse con datasets de seguridad, puede presentar sesgos hacia terminología y patrones de seguridad occidentales.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; en tareas de ciberseguridad, las recomendaciones deben validarse manualmente antes de aplicarse en producción.
- Limitaciones de contexto o idioma: solo se declaran inglés y ruso; no hay soporte confirmado para español. La longitud de contexto no está disponible.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones, pero los datasets de entrenamiento tienen licencias propias (CC BY 4.0, Apache 2.0) que pueden requerir atribución.
- Uso previsto restringido: la model card declara uso estrictamente defensivo (auditoría AppSec, remediación, Blue Team); el uso ofensivo no está respaldado por el autor.
- Cuantización 4-bit: puede degradar el rendimiento en tareas de razonamiento complejo o generación de código comparado con BF16; no hay benchmarks específicos de esta variante.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon; para otros entornos debe usarse la variante GGUF o el modelo base.
- El recuento de parámetros no está verificado por Hugging Face (según metadatos de la plataforma).

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Modelo base: https://huggingface.co/rezraf/Cyber-Mini-9B
- Variante GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Modelo origen (MiMo-V2.6-Distill-Qwen-9B): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Familia completa Qwen4-35B-A3B-Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX-4bit de la familia 35B: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante GGUF de la familia 35B: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante REAP192 MLX-4bit: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
- Dataset coding/debugging: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Dataset rook-secops-decisions: https://huggingface.co/datasets/nuhmanpk/rook-secops-decisions
- Dataset SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
