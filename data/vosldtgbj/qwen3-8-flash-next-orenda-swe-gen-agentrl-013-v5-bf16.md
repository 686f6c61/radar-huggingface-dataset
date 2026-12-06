# vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16

## Resumen

Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16 es un ajuste fino mediante aprendizaje por refuerzo del modelo base Qwen/Qwen3.8-Flash-Next, publicado por el usuario vosldtgbj dentro del experimento Orenda (exp_013_qwen38_swe_gen). El modelo está especializado en tareas de ingeniería de software agéntica: generación y resolución de problemas de código en entornos aislados con verificación automática. Se distribuye como export completo de inferencia en safetensors BF16, con 179.999.981.459 parámetros totales (aproximadamente 180.000 millones) y un repositorio de 360 GB.

La relevancia de esta ficha es acotada y debe interpretarse con cautela: se trata de una política intermedia de un ciclo de RL (5 actualizaciones AdamW), no de un modelo evaluado de forma independiente. Según la model card, en el momento de la publicación no se habían ejecutado benchmarks independientes, y los recuentos de verificadores descritos corresponden exclusivamente a los datos de entrenamiento. Por tanto, cualquier uso en producción debería ir precedido de una evaluación propia.

Arquitectónicamente hereda del checkpoint upstream una arquitectura denominada `qwen4_exp`, con tronco de texto y router MoE entrenables, y componentes congelados (tabla de lookup n-gram PLE, indexadores QSA, pesos de visión y predicción multi-token). El contexto de entrenamiento fue de 262.144 tokens. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4_exp` (transformer con mezcla de expertos, herencia del checkpoint upstream) |
| Parametros totales | 179.999.981.459 (~180B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (usado en entrenamiento; contexto nativo del upstream no disponible) |
| Tipos de cuantizacion | no disponible (el export publicado es BF16) |
| Idiomas soportados | en (inglés) |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next (fijado al commit `812d96e10a0dd82b69d749e68693698cf6c36daa`) y aplica un ciclo de RL síncrono y colocado (colocated) orientado a agentes de ingeniería de software. El entrenamiento se ejecutó sobre 48 GPU NVIDIA H200 con Miles y Megatron para la actualización del modelo BF16, y Miles y SGLang para la generación de rollouts. Se empleó un objetivo de estilo "MiMo-V2.6 Equation 1" con recompensas centradas por tarea, ratios de importancia por token y Rollout Routing Replay. Hiperparámetros: AdamW con learning rate 1e-6, sin warmup, betas (0.9, 0.98), epsilon 1e-8, weight decay 0.1 y gradient clipping 1.0. El tronco de texto y el router MoE fueron entrenables; quedaron congelados la tabla de lookup n-gram PLE, los indexadores QSA, los pesos de visión y el componente de predicción multi-token.

Los datos de entrenamiento provienen de cinco datasets de Harbor Hub con tareas de generación de software por lenguaje: `abundant/swe-gen-js` (998 tareas elegibles), `abundant/swe-gen-rust` (1.000), `abundant/swe-gen-go` (995), `abundant/swe-gen-java` (1.000) y `abundant/swe-gen-cpp` (998), sumando 4.991 tareas elegibles. Los rollouts se ejecutaron con Mini-SWE-Agent v2, OpenCode, Claude Code y Codex en entornos aislados (Harbor y AgentENV), con recompensas binarias proporcionadas por verificadores. La configuración de muestreo fue xhigh thinking budget, temperatura 1.0, top-p 0.95 y top-k 20. Este checkpoint concreto refleja 5 actualizaciones AdamW: la primera ventana usó 176 trayectorias y la actualización final 16 trayectorias de un único grupo de tareas (1 aprobada por el verificador, 15 fallidas). El linaje incluye un padre inmediato V4 del mismo autor.

## Capacidades

- Generación de código y resolución de tareas de ingeniería de software en JavaScript, Rust, Go, Java y C++ (los lenguajes presentes en los datasets de entrenamiento).
- Razonamiento agéntico multi-paso en entornos aislados, con ejecución de comandos y verificación automática.
- Modo de pensamiento extendido ("xhigh thinking budget") heredado de la configuración de rollouts.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque los pesos de visión permanecieron congelados durante el ajuste.
- Soporte de tool calling / function calling: no disponible explícitamente en la información; el entrenamiento con agentes sugiere uso de herramientas, pero no se documenta la interfaz.
- Capacidades multilingües: limitadas al inglés según la model card.
- Predicción multi-token: componente presente en la arquitectura, congelado en este ajuste.

## Casos de uso

- Resolución automática de issues de repositorios: el modelo puede recibir un problema descrito en lenguaje natural y un contexto de código de hasta 262.144 tokens para proponer un parche, aprovechando su entrenamiento con verificadores binarios sobre tareas reales de SWE.
- Agente de CI/CD para corrección de tests: integrado en un pipeline, puede ejecutar el conjunto de pruebas, interpretar fallos y generar correcciones iterativas en un bucle agéntico, dado su entrenamiento con Mini-SWE-Agent v2 y entornos aislados.
- Migración y refactorización multi-lenguaje: su cobertura de JavaScript, Rust, Go, Java y C++ permite abordar tareas de traducción de código entre estos lenguajes o actualizaciones de dependencias con verificación posterior.
- Generación de pruebas unitarias: el modelo puede producir tests para código existente y validarlos ejecutándolos, un flujo alineado con el bucle de recompensa por verificador usado en entrenamiento.
- Asistente de revisión de código en pull requests: con contexto largo, puede analizar diffs extensos y señalar regresiones potenciales, aunque requiere validación humana por el riesgo de alucinación.
- Automatización de tareas de mantenimiento de bajo riesgo: actualizaciones de código repetitivas (renombrados, ajustes de API) en entornos controlados donde el coste de un fallo es bajo y existe verificación automática.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que la evaluación independiente de benchmarks estaba pendiente en el momento de la publicación del checkpoint, y que los recuentos de verificadores descritos corresponden a los datos de entrenamiento, no a una evaluación de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 360 GB solo para pesos (180B parámetros × 2 bytes), más memoria para KV cache y activaciones; se requiere un nodo multi-GPU.
- GPU recomendadas: el entrenamiento usó 48 NVIDIA H200; para inferencia se necesitan múltiples H200, H100 (80 GB) o A100 (80 GB). El número mínimo realista es de 8 GPU de 80 GB para BF16, y más para contexto largo.
- Cabe en GPU de consumo: no. Un modelo de 180B en BF16 no cabe en ninguna GPU consumer actual (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: SGLang (usado en el run original con 12 motores de inferencia) y cualquier runtime que soporte la arquitectura `qwen4_exp`; es necesario cargar tokenizer y chat template del mismo export. Compatibilidad con vLLM, llama.cpp u Ollama: no disponible.
- Latencia y throughput: no disponible. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16 | ~180B | 262.144 (entrenamiento) | qwen-community-1.0 | Hugging Face (0 descargas, 0 likes) | Checkpoint RL intermedio, sin benchmarks publicados |
| Qwen/Qwen3.8-Flash-Next (upstream) | no disponible | no disponible | qwen-community-1.0 | Hugging Face | Modelo base; capacidades generales, sin especialización SWE documentada |
| Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V4-BF16 | ~180B (presumible) | no disponible | qwen-community-1.0 | Hugging Face | Padre inmediato del V5; 4 actualizaciones previas |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sin evaluación independiente: la model card confirma que no se habían ejecutado benchmarks al publicar; el rendimiento real es desconocido.
- Entrenamiento muy corto: solo 5 actualizaciones AdamW con 176 trayectorias totales, y la actualización final con 1 acierto de 16 intentos. El ajuste puede ser marginal o inestable.
- Riesgo de alucinación: al ser un modelo generativo de código sin verificación integrada, puede producir parches sintácticamente válidos pero incorrectos; requiere ejecución de tests.
- Idiomas: solo inglés declarado; el uso en castellano no está soportado oficialmente.
- Sesgos: no documentados; al entrenarse sobre tareas de generación de software, puede heredar sesgos de los datasets de Harbor Hub y del modelo base.
- Licencia: Qwen Community License 1.0 con cláusulas adicionales; es necesario revisar `LICENSE` antes de uso comercial. La licencia "other" en los tags remite a ese fichero.
- Componentes congelados: visión, predicción multi-token, PLE y QSA no se ajustaron, por lo que sus capacidades son las del upstream sin especialización.
- Repositorio sin tracción: 0 descargas y 0 likes; no hay evidencia de uso en producción ni comunidad de validación.
- Requisitos de despliegue elevados: 360 GB de pesos BF16 y arquitectura `qwen4_exp` limitan los runtimes compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint padre V4: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V4-BF16
- Licencia: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16/blob/main/LICENSE
- Procedencia del entrenamiento: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16/blob/main/training_provenance.json
- Checksums: https://huggingface.co/vosldtgbj/Qwen3.8-Flash-Next-Orenda-SWE-Gen-AgentRL-013-V5-BF16/blob/main/SHA256SUMS
- Papers, blogs o demos adicionales: no disponible
