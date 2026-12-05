# vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V3-BF16

## Resumen

Qwen3.8-Flash-Next Orenda SWE-Gen Agent RL 013 V3 (BF16) es un checkpoint de ajuste fino mediante aprendizaje por refuerzo (RL) sobre el modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario vosldtgbj dentro del experimento Orenda `exp_013_qwen38_swe_gen`. El objetivo del entrenamiento es especializar al modelo base en tareas de ingenieria de software agéntica: resolución de problemas de programación en entornos aislados con verificación binaria automática.

El modelo conserva la arquitectura del checkpoint original (`qwen4_exp`), con 179.999.981.459 parámetros totales en precisión BF16 y un repositorio de 360 GB. El entrenamiento se realizó con Miles, SGLang y Megatron sobre 48 GPU NVIDIA H200, aplicando un objetivo estilo MiMo-V2.6 Equation 1 con recompensas centradas por tarea, ratios de importancia por token y Rollout Routing Replay. Se trata de la tercera política (V3) de la serie, tras solo 3 actualizaciones AdamW.

Es relevante por dos motivos: por un lado, documenta un pipeline completo de RL síncrono y colocado para agentes de software sobre un modelo de gran tamano con mezcla de expertos; por otro, expone explícitamente la procedencia del entrenamiento, los conjuntos de tareas usados y los recuentos de verificación. No obstante, el autor indica que no se ha realizado evaluación independiente con benchmarks en este checkpoint, por lo que su rendimiento real fuera del bucle de entrenamiento no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp (transformer con mezcla de expertos, según pesos y runtime requerido) |
| Parametros totales | 179.999.981.459 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usada durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (export en BF16) |
| Idiomas soportados | en |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 360 GB |
| Modelo base | Qwen/Qwen3.8-Flash-Next (commit 812d96e10a0dd82b69d749e68693698cf6c36daa) |
| Modelo padre inmediato | Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V2-BF16 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-Flash-Next, un transformer con mezcla de expertos (MoE) identificado en el ecosistema como arquitectura `qwen4_exp`. Durante el ajuste RL se mantuvieron entrenables el tronco de texto y el router MoE, mientras que se congelaron la tabla de búsqueda n-gram PLE, los indexadores QSA, los pesos de visión y el componente de predicción multi-token. Esto indica que el modelo base incorpora módulos de visión y de decodificación especulativa o predicción multi-token, aunque el checkpoint exportado se presenta con pipeline de generación de texto y etiqueta `image-text-to-text`.

El entrenamiento consistió en un run de RL síncrono y colocado para agentes de ingeniería de software. Los rollouts se generaron con Miles y SGLang, y la actualización de pesos se hizo con Miles y Megatron en BF16 sobre 48 GPU NVIDIA H200. El objetivo sigue un estilo MiMo-V2.6 Equation 1 con recompensas centradas dentro de cada tarea, ratios de importancia por token y Rollout Routing Replay. Hiperparámetros: learning rate AdamW de 1e-6 sin warmup, betas (0.9, 0.98), epsilon 1e-8, weight decay 0.1 y clipping de gradiente 1.0. Los rollouts usaron presupuesto de pensamiento `xhigh`, contexto de 262.144 tokens, temperatura 1.0, top-p 0.95 y top-k 20.

Las tareas provienen de cinco datasets de Harbor Hub (`abundant/swe-gen-js`, `swe-gen-rust`, `swe-gen-go`, `swe-gen-java`, `swe-gen-cpp`), con 4.991 tareas elegibles congeladas. Los agentes ejecutores fueron Mini-SWE-Agent v2, OpenCode, Claude Code y Codex, asignados de forma independiente a cada slot de rollout. Cada tarea contaba con un verificador que otorgaba recompensa binaria. Este checkpoint concreto (V3) refleja 3 actualizaciones AdamW; la última usó 64 trayectorias de 4 grupos de tareas, y las tres primeras acumularon 144 trayectorias. En la ventana final, 45 trayectorias pasaron el verificador y 19 fallaron.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de pensamiento extendido (`xhigh` thinking budget) durante el entrenamiento.
- Resolución de tareas de ingeniería de software en múltiples lenguajes: JavaScript, Rust, Go, Java y C++ (según los datasets de entrenamiento).
- Ejecución de flujos agénticos multi-paso dentro de entornos aislados, con herramientas de edición de ficheros, ejecución de comandos y tests.
- Compatibilidad con arneses de agente tipo Mini-SWE-Agent v2, OpenCode, Claude Code y Codex.
- Soporte de contexto largo: hasta 262.144 tokens.
- Capacidad multimodal latente (etiqueta `image-text-to-text` y pesos de visión presentes pero congelados), aunque no se documenta su uso tras el ajuste.
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Reparación automática de bugs en repositorios: el modelo puede recibir un issue, inspeccionar el código, proponer un parche y validarlo ejecutando la suite de tests del proyecto, aprovechando su contexto de 262.144 tokens para cargar ficheros relevantes.
- Generación de parches para lenguajes concretos (JS, Rust, Go, Java, C++): el ajuste RL se realizó sobre datasets específicos por lenguaje, por lo que es adecuado para tareas de SWE-gen en esos ecosistemas.
- Agente de CI/CD correctivo: integrado en un pipeline que detecta fallos de test y lanza al modelo como agente para producir un commit de corrección, con verificación automática antes de fusionar.
- Migración y refactorización guiada por tests: el modelo puede iterar sobre cambios estructurales mientras ejecuta los tests existentes como señal de verificación, replicando el bucle de recompensa binaria del entrenamiento.
- Evaluación de arneses de agente: útil como política de referencia en experimentos de RL para SWE, comparando el comportamiento entre Mini-SWE-Agent v2, OpenCode, Claude Code y Codex.
- Investigación en RL para código: sirve como checkpoint intermedio (V3 de una serie) para estudiar dinámicas de entrenamiento con recompensas centradas por tarea y Rollout Routing Replay.
- Asistente de revisión de código en contexto largo: puede analizar diffs extensos y repositorios completos dentro de la ventana de contexto para señalar regresiones potenciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación independiente con benchmarks aún no se había realizado en este checkpoint, y que los recuentos de verificación descritos corresponden a los datos de entrenamiento, no a una evaluación held-out.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB solo para pesos (179.999.981.459 parámetros × 2 bytes), más overhead de activaciones y KV cache; se requiere un nodo multi-GPU.
- GPU recomendadas: el entrenamiento usó 48 NVIDIA H200; para inferencia en BF16 se necesitan al menos 8 GPU de 80 GB (H100/H200/A100 80GB) con tensor parallelism, o más según el runtime.
- Cabe en GPU consumer: no en BF16. Requeriría cuantización agresiva (no documentada) para acercarse a configuraciones de 4×RTX 4090/5090, y aun así es dudoso por el tamano total.
- Opciones de despliegue: SGLang (usado en el entrenamiento con 12 motores de inferencia), transformers con soporte para la arquitectura `qwen4_exp`. vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Orenda SWE-Gen Agent RL 013 V3 (este) | 180B | 262.144 | Agente SWE vía RL | qwen-community-1.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.8-Flash-Next (base) | 180B (mismo checkpoint) | 262.144 (según uso en entrenamiento) | Propósito general | qwen-community-1.0 | Hugging Face |
| Orenda SWE-Gen Agent RL 013 V2 | 180B | 262.144 | Agente SWE vía RL (checkpoint previo) | qwen-community-1.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación independiente: no hay benchmarks publicados; el rendimiento fuera del bucle de entrenamiento es desconocido.
- Entrenamiento muy corto: solo 3 actualizaciones AdamW sobre 144 trayectorias iniciales; el efecto del RL puede ser limitado y sobreajustado a los grupos de tareas concretos usados.
- Idiomas: únicamente inglés según la model card; no se garantiza comportamiento en castellano u otros idiomas.
- Riesgo de alucinación: inherente a los modelos generativos; en tareas de código puede producir parches plausibles pero incorrectos, por lo que la verificación con tests es imprescindible.
- Sesgos: no documentados por el autor; al derivar de Qwen3.8-Flash-Next hereda los sesgos del modelo base.
- Licencia: Qwen Community License 1.0, con posibles restricciones para uso comercial; es necesario revisar el fichero LICENSE incluido.
- Arquitectura poco común (`qwen4_exp`): requiere runtimes que la soporten; no hay confirmación de soporte en vLLM, llama.cpp u Ollama.
- Repositorio de 360 GB: descarga y despliegue costosos; descargas y likes nulos en el momento de la consulta, lo que sugiere escasa validación por la comunidad.
- Pesos de visión y módulos PLE/QSA congelados: las capacidades multimodales no se han ajustado y su comportamiento no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V3-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint padre (V2): https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V2-BF16
- Fichero de licencia: LICENSE (incluido en el repositorio)
- Procedencia del entrenamiento: training_provenance.json (incluido en el repositorio)
- Checksums: SHA256SUMS (incluido en el repositorio)
