# Samrish2009/SAM-AI-Reasoning-v2

## Resumen

Nexis-v2 (publicado en Hugging Face como `Samrish2009/SAM-AI-Reasoning-v2`) es un ajuste fino por refuerzo del modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, desarrollado por Samrish bajo la etiqueta Parallax. El modelo se presenta como un motor de razonamiento "autoentrenado" mediante Group Relative Policy Optimization (GRPO) con recompensas verificables (RLVR) sobre ocho dominios procedimentales: matemáticas de Vieta, código con análisis AST, rejillas ARC, lógica SMT con Z3, cálculo simbólico con SymPy, memoria de C con AddressSanitizer y recuperación de contexto largo tipo BABILong.

El objetivo declarado es reducir la alucinación en tareas de razonamiento formal mediante verificadores deterministas que puntúan cada trayectoria paso a paso, en lugar de depender de un modelo juez. Se distribuye como adaptador PEFT sobre el modelo base, con pesos en safetensors y un tamaño de repositorio de 1,3 GB.

Por su tamaño (1.500 millones de parámetros) y su licencia Apache 2.0, es un candidato para experimentación en entornos con recursos limitados, aunque su adopción real es todavía muy baja (62 descargas y ningún "like" en el momento de la consulta) y no hay resultados de benchmarks publicados que respalden las capacidades que declara el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B vía DeepSeek-R1-Distill-Qwen-1.5B), ajuste fino con GRPO/RLVR |
| Parametros totales | 1.500 millones (modelo base); el repositorio contiene un adaptador PEFT |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors del adaptador) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT, librería `peft`) |

## Arquitectura y entrenamiento

El modelo parte de `DeepSeek-R1-Distill-Qwen-1.5B`, un destilado de DeepSeek-R1 sobre la base Qwen2.5-1.5B, por lo que conserva la arquitectura transformer decoder-only de Qwen2.5 con atención de múltiples cabezas, RoPE y normalización RMSNorm. Sobre esa base, el autor aplica un entrenamiento de refuerzo con GRPO (Group Relative Policy Optimization) y recompensas verificables, sin indicar el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del proceso.

La innovación declarada es el uso de ocho "fronteras verificables" como fuente de recompensa: problemas de matemáticas con identidades de Vieta, generación de código evaluada mediante árboles sintácticos (AST), rejillas de ARC, demostraciones de lógica SMT con Z3, cálculo simbólico con SymPy, análisis de memoria en C con AddressSanitizer y tareas de recuperación de contexto largo inspiradas en BABILong. El entrenamiento se realizó, según la model card, en dos GPU Tesla T4 alquiladas por API. No se documenta si hubo una fase previa de SFT, DPO o RLHF adicional, ni se detalla la metodología de filtrado de trayectorias.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento paso a paso (etiquetas think heredadas del destilado de R1).
- Razonamiento matemático orientado a problemas algebraicos y simbólicos (Vieta, SymPy).
- Generación y verificación de código, con énfasis declarado en análisis estático mediante AST.
- Razonamiento lógico formal con verificación SMT (Z3).
- Resolución de tareas de tipo ARC-AGI (razonamiento abstracto sobre rejillas).
- Recuperación de información en contextos largos (BABILong).
- Corrección autónoma de errores a nivel de paso, según el autor.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).
- Soporte de agentes multi-paso: el autor menciona integración con Lean 4, scaffolds de SWE-bench y entornos interactivos ARC-AGI-3, sin detalles técnicos.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Tutoría de matemáticas simbólicas: el modelo puede resolver y explicar paso a paso problemas algebraicos y de cálculo, aprovechando el entrenamiento con verificadores SymPy y Vieta para reducir errores de cálculo intermedio.
- Generación de código con revisión estática: integrado en un pipeline que valide la salida con un analizador AST, puede producir funciones y comprobar su estructura sintáctica antes de fusionarlas en un repositorio.
- Asistente de depuración de C: dado su entrenamiento con AddressSanitizer, puede emplearse para proponer correcciones a errores de memoria en fragmentos de código C, siempre con validación humana posterior.
- Razonamiento lógico formal: útil como generador de borradores de demostraciones o restricciones que luego se validan con Z3 o Lean 4 en un flujo híbrido.
- Experimentación académica con RLVR: por su tamaño reducido y licencia permisiva, sirve como banco de pruebas para estudiar técnicas de refuerzo con recompensas verificables en una sola GPU.
- Procesamiento de documentos largos: su herencia de Qwen2.5 permite manejar contextos de decenas de miles de tokens para tareas de resumen o extracción, aunque la ventana efectiva de este ajuste no está documentada.
- Prototipado de agentes en entornos de bajo presupuesto: al caber en GPU de consumo, permite iterar sobre scaffolds de agentes sin costes de infraestructura elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB en FP16 para los pesos del modelo base de 1.500 millones de parámetros, más el adaptador PEFT (1,3 GB en el repositorio, que incluye optimizador y estados de entrenamiento). En cuantización de 4 bits se puede reducir a unos 1-1,5 GB, aunque no se publican GGUF oficiales.
- GPU recomendadas: Tesla T4 (la usada en el entrenamiento), RTX 3060 12 GB, RTX 4090, A100. Cabe holgadamente en cualquier GPU de consumo con 6 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060 Ti, RTX 4090 y similares.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador sobre el modelo base; conversión manual a GGUF para llama.cpp u Ollama; vLLM y TGI son compatibles tras fusionar el adaptador con el modelo base (`merge_and_unload`).
- Latencia y throughput estimados: no disponibles. En una T4, un modelo de 1.500 millones en FP16 suele generar del orden de 20-40 tokens por segundo, pero es una estimación genérica no verificada para este ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nexis-v2 (SAM-AI-Reasoning-v2) | 1.500 M | no disponible | Apache 2.0 | Hugging Face, 62 descargas | Adaptador PEFT con GRPO/RLVR, sin benchmarks |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.500 M | 32.768 tokens | MIT | Hugging Face, ampliamente usado | Modelo base; benchmarks publicados por DeepSeek |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens | Apache 2.0 | Hugging Face, muy popular | Base original, sin entrenamiento RL específico |
| DeepSeek-R1-Distill-Qwen-7B | 7.000 M | 32.768 tokens | MIT | Hugging Face | Misma familia, mayor capacidad a costa de más VRAM |

## Limitaciones y advertencias

- No hay benchmarks publicados: las capacidades declaradas (verificación formal, cero alucinación) no están respaldadas por evaluaciones independientes.
- El modelo solo declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Riesgo de alucinación persistente: aunque el entrenamiento use verificadores deterministas, en inferencia no se ejecutan esos verificadores, por lo que la salida puede contener errores no detectados.
- La afirmación de "zero hallucination" de la model card es una declaración de marketing, no un resultado medido.
- El repositorio contiene un adaptador PEFT, no pesos completos: requiere cargar el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` por separado.
- La model card mezcla nombres (Nexis-v2, SAM-AI-Reasoning-v2, Parallax) y menciona integraciones (Lean 4, SWE-bench, ARC-AGI-3) sin documentación técnica que las respalde.
- Adopción muy baja (62 descargas, 0 likes): no hay evidencia de la comunidad sobre su calidad o estabilidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base tiene licencia MIT, compatible; conviene revisar los términos del destilado de DeepSeek antes de desplegar en producción.
- El entrenamiento en dos T4 con alquiler por API sugiere un presupuesto limitado; es probable que el ajuste sea superficial respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Samrish2009/SAM-AI-Reasoning-v2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo original Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Repositorio DeepSeek-R1: https://github.com/deepseek-ai/DeepSeek-R1
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Documentación de PEFT: https://huggingface.co/docs/peft
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
