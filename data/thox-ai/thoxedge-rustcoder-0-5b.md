# Thox-ai/ThoxEdge-RustCoder-0.5B

## Resumen

ThoxEdge-RustCoder-0.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-Coder-0.5B-Instruct desarrollado por Thox.ai, orientado a la completación de código en Rust. Se trata de un LoRA de rango 32 fusionado en los pesos base, entrenado sobre un corpus público de código Rust bajo licencia Apache-2.0 compuesto por 74.606 ejemplos filtrados que producen código. El modelo forma parte de la familia THOX Edge y está pensado para servir completación de Rust barata en el nivel más bajo de enrutamiento de la pila ThoxRoute.

Con 494 millones de parámetros (aproximadamente 0,5B), el modelo se posiciona como una opción de despliegue local y de bajo coste, no como un codificador de Rust de altas prestaciones. El propio autor lo describe explícitamente como un modelo que "no es un buen programador de Rust"; las cifras publicadas son una medición de delta con el mismo arnés de evaluación que el modelo base, no una comparación con líderes del sector.

La relevancia actual del modelo reside en su enfoque *local-first* y en su disponibilidad en múltiples formatos (safetensors y GGUF Q8_0), además de su publicación en Ollama, lo que facilita su integración en entornos de desarrollo sin dependencia de servicios en la nube. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA rango 32 fusionado |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 publicado; safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen2, un transformer decoder-only con atención causal estándar, heredada de Qwen2.5-Coder-0.5B-Instruct. Sobre esta base se aplicó un ajuste fino mediante LoRA de rango 32, que posteriormente se fusionó en los pesos base para producir un checkpoint único. El corpus de entrenamiento consiste en 74.606 ejemplos filtrados de código Rust procedentes de un corpus público bajo licencia Apache-2.0, orientados a la producción de código.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. La model card indica que no se reclama ningún entrenamiento más allá del descrito. Una particularidad técnica destacable es que una gran parte de los parámetros del modelo reside en la capa de embeddings, que no se cuantiza de forma agresiva; por ello, la escalera de GGUF del modelo abarca solo unos 260 MB y no cabe en los dispositivos más pequeños de THOX.

## Capacidades

- Generación de texto y completación de código, con especialización en Rust.
- Completación de funciones Rust a partir de descripciones en lenguaje natural, con prompting adecuado.
- Modo chat conversacional (chat mode) y modo completación (completion mode).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Completación de código Rust en el editor: el modelo puede generar el cuerpo completo de funciones Rust a partir de una descripción en lenguaje natural, integrándose en extensiones de editor o servidores de lenguaje para autocompletado local sin latencia de red.
- Asistencia en pipelines de CI/CD para Rust: dado su bajo coste computacional, puede desplegarse en runners para sugerir correcciones o completar fragmentos de código en revisiones automatizadas, siempre con revisión humana.
- Enrutamiento de bajo coste en la pila ThoxRoute: el modelo sirve como nivel más bajo de enrutamiento para tareas de completación de Rust que no requieren un modelo de mayor tamaño, reduciendo el coste por petición.
- Desarrollo local en entornos con recursos limitados: su tamaño de 0,5B y su build GGUF Q8_0 (aproximadamente 531 MB) permiten ejecutarlo en portátiles y estaciones de trabajo sin GPU dedicada, usando Ollama o llama.cpp.
- Prototipado rápido de herramientas de análisis de código Rust: investigadores pueden usarlo como baseline ligero para experimentos de completación de código antes de escalar a modelos mayores.
- Educación y formación en Rust: el modelo puede generar ejemplos de funciones Rust para materiales docentes, con la advertencia de que requiere revisión humana por su limitada precisión.
- Evaluación comparativa de fine-tunes: sirve como caso de estudio de cómo un LoRA de rango 32 sobre un modelo de 0,5B mejora métricas de ejecución en un dominio específico (Rust), útil para investigaciones sobre eficiencia de ajuste fino.

## Benchmarks y rendimiento

Evaluación MultiPL-E HumanEval-Rust, 156 problemas, ejecutados (cada generación se compila y se ejecutan sus aserciones), decodificación greedy, ambos modelos evaluados en el mismo trabajo:

| Modelo | Modo completación | Modo chat |
|---|---|---|
| Modelo base | 21,15% (33/156) | 25,64% (40/156) |
| ThoxEdge-RustCoder-0.5B | 25,64% (40/156) | 28,21% (44/156) |
| Delta | +4,49 pp | +2,57 pp |

El suelo de ruido del arnés es de aproximadamente ±1 problema (±0,64 pp); ambos deltas lo superan, y cualquier diferencia inferior a 1,5 pp debe tratarse como empate. El ensamblaje es deliberadamente generoso (una respuesta de solo cuerpo o de función completa pasa si cualquiera de las dos funciona), por lo que estas cifras no son comparables con las tablas de clasificación publicadas de MultiPL-E; la medición relevante es el delta entre filas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precisión original (safetensors de 988 MB); aproximadamente 0,5-0,6 GB en GGUF Q8_0 (531 MB).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; también puede ejecutarse en CPU.
- Opciones de despliegue: transformers, llama.cpp, Ollama (`ollama run thox-ai/thoxedge-rustcoder-0.5b`), text-generation-inference (según tags), endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MultiPL-E HumanEval-Rust (chat) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxEdge-RustCoder-0.5B | 0,5B | no disponible | 28,21% | Apache-2.0 | Hugging Face, Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | no disponible | 25,64% | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| DeepSeek-Coder-1.3B-Instruct | 1,3B | no disponible | no disponible | DeepSeek License | Hugging Face |

La comparativa se limita a modelos de tamaño similar; no se dispone de resultados de benchmarks de los alternativos en la información proporcionada, por lo que la comparación de rendimiento no puede establecerse más allá del delta frente al base.

## Limitaciones y advertencias

- El propio autor advierte que el modelo "no es un buen programador de Rust"; los resultados absolutos (28,21% en MultiPL-E HumanEval-Rust) son bajos y no aptos para producción sin revisión humana.
- Riesgo de alucinación en la generación de código: puede producir funciones sintácticamente plausibles pero incorrectas o inseguras.
- Sensibilidad al prompting: la redacción del prompt afecta drásticamente al rendimiento (2,56% con "Complete the Rust code. Output only the missing code." frente a 28,21% con la formulación recomendada).
- Limitación de idioma: solo inglés según la model card; no se garantiza soporte de otros idiomas.
- Longitud de contexto no documentada; puede ser insuficiente para archivos Rust grandes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el corpus de entrenamiento también es Apache-2.0; no se identifican restricciones adicionales.
- Uso fuera de alcance: decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana; control no supervisado de dispositivos físicos sin paso de confirmación.
- El modelo no cabe en los dispositivos más pequeños de THOX debido al tamaño de su capa de embeddings, que no se cuantiza de forma agresiva.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxEdge-RustCoder-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Ollama: `ollama run thox-ai/thoxedge-rustcoder-0.5b` (no se proporciona URL directa)
- Repositorio de descarga: `hf download Thox-ai/ThoxEdge-RustCoder-0.5B --local-dir ./ThoxEdge-RustCoder-0.5B`
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
