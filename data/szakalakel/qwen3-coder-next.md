# Szakalakel/Qwen3-Coder-Next

## Resumen

Qwen3-Coder-Next es un modelo de lenguaje de pesos abiertos disenado especificamente para agentes de programacion y desarrollo local, publicado por el equipo Qwen (Alibaba) bajo licencia Apache 2.0. Se trata de un transformer causal con arquitectura hibrida que combina capas de atencion lineal (Gated DeltaNet) con capas de atencion completa (Gated Attention), intercaladas con capas de mezcla de expertos (MoE). Con 80.000 millones de parametros totales pero solo 3.000 millones activos por token, el modelo busca ofrecer un rendimiento comparable a modelos con entre 10 y 20 veces mas parametros activos, lo que lo hace especialmente rentable para despliegues de agentes.

La propuesta central del modelo es su orientacion a tareas de codificacion agentica: razonamiento de horizonte largo, uso complejo de herramientas y recuperacion tras fallos de ejecucion. Su ventana de contexto nativa de 262.144 tokens y su adaptabilidad a distintas plantillas de scaffold le permiten integrarse en entornos CLI e IDE como Claude Code, Qwen Code, Qoder, Kilo, Trae o Cline.

El modelo opera exclusivamente en modo no-thinking: no genera bloques con etiquetas think en su salida, lo que simplifica su integracion en pipelines de produccion donde se requiere una respuesta directa y predecible. Esta ficha se basa en la model card oficial y en los metadatos del repositorio de Hugging Face; no se dispone de resultados numericos de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Gated Attention (atencion completa) + MoE |
| Parametros totales | 79.674.391.296 (aproximadamente 80B) |
| Parametros activos | 3B |
| Parametros no-embedding | 79B |
| Longitud de contexto | 262.144 tokens (256K) nativos |
| Tipos de cuantizacion | no disponible (no especificado en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 2048 |
| Numero de capas | 48 |
| Layout hibrido | 12 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Gated Attention -> MoE)) |
| Cabezas de atencion (Gated Attention) | 16 para Q, 2 para KV; dimension de cabeza 256; RoPE dim 64 |
| Cabezas de atencion lineal (Gated DeltaNet) | 32 para V, 16 para QK; dimension de cabeza 128 |
| Expertos (MoE) | 512 totales, 10 activados, 1 compartido; dimension intermedia 512 |
| Tamano del repositorio | 159,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con 48 capas organizadas en un patron repetido 12 veces: tres bloques que combinan Gated DeltaNet (una forma de atencion lineal) con una capa MoE, seguidos de un bloque que combina Gated Attention (atencion completa) con otra capa MoE. Esta mezcla busca reducir el coste computacional del contexto largo mediante atencion lineal en la mayoria de capas, reservando la atencion completa para un subconjunto. La capa MoE cuenta con 512 expertos, de los cuales se activan 10 mas uno compartido por token, con una dimension intermedia de 512 por experto. La dimension oculta es de 2048.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento, segun indica la model card. El equipo menciona una "receta de entrenamiento elaborada" orientada a razonamiento de horizonte largo, uso complejo de herramientas y recuperacion de fallos de ejecucion, aunque no se detalla el numero de tokens de entrenamiento ni la composicion del dataset. Tampoco se especifica si se emplearon tecnicas de RLHF o DPO. La model card no incluye informacion sobre innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Generacion de texto y codigo en tareas de programacion general.
- Razonamiento de horizonte largo para tareas agenticas multi-paso.
- Uso avanzado de herramientas (tool calling / function calling), con parser dedicado `qwen3_coder` en SGLang y vLLM.
- Recuperacion ante fallos de ejecucion en tareas dinamicas de codificacion.
- Integracion con entornos CLI e IDE mediante adaptabilidad a plantillas de scaffold (Claude Code, Qwen Code, Qoder, Kilo, Trae, Cline).
- Ventana de contexto de 256K tokens para manejar repositorios y conversaciones extensas.
- Modo exclusivamente no-thinking: no genera bloques con etiquetas think.
- Capacidades multilingues: no disponible (no especificado en la model card).

## Casos de uso

- Agentes de codificacion autonomos en IDE: el modelo puede integrarse en Cline, Qoder o Trae para resolver tareas de refactorizacion multi-archivo, aprovechando sus 256K tokens de contexto para mantener visibilidad sobre el repositorio completo y su capacidad de recuperacion ante errores de compilacion.
- Automatizacion de pull requests: con tool calling y contexto largo, puede analizar diffs, ejecutar pruebas y proponer correcciones en pipelines de CI/CD, reduciendo la intervencion manual en tareas repetitivas.
- Asistentes CLI de desarrollo: su adaptabilidad a plantillas de scaffold permite desplegarlo como agente de terminal (estilo Claude Code) para generar comandos, interpretar salidas y encadenar acciones sobre el sistema de archivos.
- Migracion y modernizacion de codigo legacy: la ventana de 256K tokens permite cargar modulos completos y realizar transformaciones coherentes entre archivos, con razonamiento de horizonte largo para planificar la migracion por fases.
- Generacion de pruebas unitarias a partir de codigo existente: el modelo puede leer una base de codigo extensa y producir suites de pruebas, apoyandose en su capacidad de tool calling para ejecutar y validar los tests generados.
- Soporte tecnico asistido por agente: integrado en un backend con vLLM o SGLang, puede gestionar conversaciones multi-turno con contexto largo, consultar documentacion mediante herramientas y recuperarse de respuestas erroneas en iteraciones sucesivas.
- Desarrollo local en estaciones de trabajo: al activar solo 3B parametros por token, es viable desplegarlo en hardware mas modesto que modelos densos equivalentes, aunque el peso total de 80B sigue exigiendo planificacion de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye imagenes de benchmarks y de SWE-bench Pro, pero los valores numericos no estan accesibles en el texto proporcionado, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El repositorio pesa 159,4 GB en safetensors, lo que orienta el despliegue en precision completa hacia multiples GPU de alta gama.
- GPU recomendadas: el ejemplo oficial de SGLang y vLLM emplea tensor parallelism sobre 2 GPU (`--tp-size 2`), lo que sugiere el uso de aceleradores con memoria agregada suficiente, como A100 80GB o H100 en configuracion multi-GPU. No se especifican modelos concretos en la documentacion.
- Cabe en GPU de consumo: no disponible. El tamano total de 80B parametros hace improbable su ajuste en GPU de consumo individual en precision completa; se requeriria cuantizacion, cuyos formatos no se detallan.
- Opciones de despliegue: SGLang (>= v0.5.8) y vLLM (>= v0.15.0) con API compatible con OpenAI; para uso local la model card menciona Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers como soportados para la familia Qwen3.
- Latencia y throughput estimados: no disponibles.
- Nota practica: si se producen errores de memoria (OOM), la model card recomienda reducir la longitud de contexto a 32.768 tokens.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo generativo de codigo, puede producir APIs o funciones inexistentes.
- Limitaciones de contexto o idioma: la ventana nativa es de 256K tokens, pero la model card advierte que contextos muy largos pueden causar OOM y recomienda reducir a 32.768 si es necesario. Los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar el enlace de licencia indicado en la model card (`https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE`).
- Modo no-thinking: el modelo no genera bloques con etiquetas think, por lo que no debe esperarse razonamiento explicito en la salida; esto puede afectar a pipelines que dependan de ese formato.
- Repositorio de terceros: la ficha corresponde al repositorio `Szakalakel/Qwen3-Coder-Next`, un espejo con 0 descargas y 0 likes; para produccion conviene verificar el repositorio oficial `Qwen/Qwen3-Coder-Next`.
- Requisitos de version: SGLang >= v0.5.8 y vLLM >= v0.15.0 son necesarios; versiones anteriores pueden no soportar la arquitectura hibrida.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/Szakalakel/Qwen3-Coder-Next
- Repositorio oficial: https://huggingface.co/Qwen/Qwen3-Coder-Next
- Blog oficial: https://qwen.ai/blog?id=qwen3-coder-next
- GitHub: https://github.com/QwenLM/Qwen3-Coder
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Licencia: https://huggingface.co/Qwen/Qwen3-Coder-Next/blob/main/LICENSE
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
