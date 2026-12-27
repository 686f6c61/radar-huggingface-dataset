# xiongwilee/AgentLab-v1.5-Qwen3-8B-Mixed-LoRA-MLX

## Resumen

Agent Lab v1.5 · Qwen3-8B mixed tool-agent LoRA es un adaptador LoRA de rango 16 publicado por el desarrollador independiente xiongwilee sobre el modelo base Qwen/Qwen3-8B. No es un modelo completo, sino un adaptador nativo de MLX-LM (formato único para Apple Silicon) que especializa al modelo base en un protocolo JSON de acciones para agentes de herramientas en tres dominios simulados: comercio, educación y tareas de Python. Se distribuye bajo licencia Apache-2.0 y está orientado exclusivamente a chino (zh).

El adaptador se entrenó sobre 900 trayectorias sintéticas (300 por dominio), 2.532 decisiones, dos épocas y semilla 151, con el Qwen3-8B sin cuantizar en la revisión `b968826d9c46dd6066d109eabc6255188de91218` como base. Forma parte de un estudio de investigación acompañante titulado *When Does a Tool Agent Benefit from Training? Trajectory Retrieval, Mixed LoRA, and Domain Routing in a Synthetic Three-Domain Study*, que compara este ajuste con la recuperación de ejemplos (retrieval) y otras configuraciones de entrenamiento.

Su relevancia es metodológica más que práctica: el propio autor lo describe como un adaptador de investigación para selección de tasa de aprendizaje y estudios de capacidad equiparada, con un protocolo especializado y advertencias explícitas sobre su uso en producción. El repositorio pesa 0,2 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16, escala 20, sin dropout) sobre Qwen3-8B; LoRA aplicado a las siete proyecciones lineales de las 36 capas del transformer |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8.000 millones de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B; no especificada en la información) |
| Tipos de cuantizacion | No disponible (el adaptador se entrenó sobre Qwen3-8B sin cuantizar; el formato es MLX-LM) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador MLX-LM nativo (no safetensors ni GGUF; requiere MLX y MLX-LM en Apple Silicon) |

## Arquitectura y entrenamiento

El adaptador se aplica a las siete proyecciones lineales de las 36 capas del transformer de Qwen3-8B con rango 16, escala 20 y sin dropout. El entrenamiento utilizó técnicas de LoRA estándar sobre pesos sin cuantizar, con una función de pérdida personalizada de tipo *completion-only* (solo se computa la pérdida sobre las completaciones del asistente, no sobre el prompt ni las observaciones). El autor indica que el *config* corrige metadatos por defecto de rutas y conjuntos de datos procedentes de la CLI de entrenamiento.

Los datos de entrenamiento son 900 trayectorias sintéticas generadas de forma controlada (300 por dominio: comercio, educación y tareas de Python), con 2.532 decisiones, dos épocas, tamaño de lote de cuatro, optimizador Adam, tasa de aprendizaje 0,00002 y semilla 151. El paper acompaña reporta resultados para otros tamaños de entrenamiento y promedios sobre tres semillas. El checkpoint publicado corresponde a la ejecución de desarrollo. No se menciona RLHF ni DPO; el entrenamiento es de ajuste supervisado sobre trayectorias sintéticas generadas por un controlador simplificado.

## Capacidades

- Generación de acciones en formato JSON según un protocolo de agente especializado en tres dominios (comercio, educación y Python).
- Seguimiento de trayectorias de múltiples pasos con observaciones del entorno intercaladas, gestionadas por un controlador compatible externo.
- Uso de herramientas (tool use) restringido al protocolo JSON entrenado; el modelo espera un controlador y observaciones compatibles.
- Capacidad multilingüe limitada al chino según la etiqueta del repositorio.
- Capacidades heredadas de Qwen3-8B (razonamiento general, matemáticas, código) no se garantizan y el autor advierte de posible degradación en tareas no relacionadas con el protocolo.

## Casos de uso

- Evaluación de investigación sobre aprendizaje de agentes: el adaptador sirve para reproducir el estudio comparativo entre ajuste fino y recuperación de trayectorias (retrieval de cuatro ejemplos completos) en un entorno sintético controlado con tres dominios y métricas de finalización de tarea.
- Experimentos de selección de hiperparámetros: al estar entrenado con una tasa de aprendizaje concreta (0,00002) y semilla 151, permite repetir la búsqueda de tasa de aprendizaje descrita en el paper y comparar checkpoints de distintas semillas (317, 325 y 317 tareas completadas sobre 360).
- Simulación de comercio en entornos de prueba: el modelo gestiona acciones JSON sobre un libro contable simulado; el autor advierte que en la evaluación produjo 10 entradas incorrectas en el libro, por lo que solo es apto en simulaciones aisladas con validación automática.
- Simulación educativa con comprobación automática: genera tarjetas y textos verificables de forma automática, sin valoración humana; puede usarse en bancos de pruebas de evaluación automática con etiquetas de referencia conocidas.
- Benchmark interno de protocolos de herramientas en chino: al estar entrenado sobre un protocolo JSON concreto, permite probar si un controlador simplificado (contenedor de observaciones y ejecución de acciones) funciona correctamente en Apple Silicon con MLX antes de portar el flujo a otros modelos.
- Reproducción con el archivo `reproduction.zip`: el repositorio incluye generadores de tareas, datos sintéticos, registros de evaluación, estimación por intervalos y comandos de entrenamiento, útiles para auditar el flujo completo de extremo a extremo.
- Estudio de transferencia de dominio: el paper reporta un efecto suelo en la transferencia a viajes, lo que hace del modelo una referencia útil en diseños experimentales sobre generalización fuera de dominio.

## Benchmarks y rendimiento

Sobre la evaluación sintética de 360 tareas, el checkpoint publicado completó 317 (103/120 en comercio, 105/120 en educación, 109/120 en código).

| Condición | Tareas completadas (de 360) |
|---|---|
| Checkpoint publicado (semilla 151) | 317 (88,1 %) |
| Checkpoint mixto (semilla 1) | 325 (90,3 %) |
| Checkpoint mixto (semilla 2) | 317 (88,1 %) |
| Retrieval de 4 ejemplos completos | 297 (82,5 %) |

Ventaja media de los checkpoints mixtos frente a retrieval: 6,3 puntos porcentuales, con intervalo bootstrap emparejado por familia y semilla de 1,4 a 11,8 puntos (intervalos nominales). Cada tarea tiene un único despliegue greedy por condición. Desglose por dominio del checkpoint publicado: comercio 103/120, educación 105/120, código 109/120. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Requiere Apple Silicon (macOS): el adaptador es MLX-LM nativo y no hay conversión a GGUF ni safetensors en el repositorio.
- Rendimiento de referencia: Python 3.12, MLX 0.33.0 y MLX-LM 0.32.2, según la guía de reproducción del autor.
- VRAM unificada estimada: no disponible en la información; el adaptador pesa 0,2 GB en disco, pero la inferencia requiere cargar el modelo base Qwen3-8B completo (8.000 millones de parámetros), lo que exige memoria unificada de aproximadamente 16 GB o más en chips Apple Silicon (dato estimado, no publicado por el autor).
- El ejecutor de reproducción incluido requiere soporte de sandbox de macOS; el autor pide inspeccionar el código antes de su uso.
- Opciones de despliegue: solo MLX-LM con `adapter_path`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- No cabe en GPU NVIDIA de gama consumidora mediante este formato; la compatibilidad con otros motores no está documentada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Benchmark evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agent Lab v1.5 · Qwen3-8B Mixed LoRA (MLX) | Adaptador LoRA sobre Qwen3-8B | Adaptador rango 16; base 8B | No disponible | 317/360 en evaluación sintética propia | Apache-2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-8B (base) | Modelo completo | 8B | No disponible en esta ficha | No evaluado en la evaluación sintética del estudio | No especificada en esta ficha | Hugging Face, pesos completos |
| Retrieval de 4 ejemplos sobre Qwen3-8B (sin ajuste) | Método de referencia del paper | Base 8B sin cambio de pesos | No disponible | 297/360 en la misma evaluación sintética | No aplica (método) | Reproducible con los materiales del repositorio |

El autor no proporciona comparativas con otros modelos de la misma categoría fuera de su propio estudio; la tabla refleja únicamente las condiciones reportadas.

## Limitaciones y advertencias

- Diseño sintético y controlado: los datos provienen de generadores compartidos y un controlador simplificado; las familias de evaluación tienen estructura de protocolo común, lo que limita la validez ecológica.
- Entradas erróneas en simulación: el checkpoint publicado produjo 10 entradas incorrectas en el libro contable simulado y 3 afirmaciones de verificación falsas.
- Sin permisos de producción: el autor prohíbe explícitamente conceder al modelo pagos reales, ejecución de código o decisiones sobre estudiantes; nunca debe ejecutarse el Python generado fuera de un entorno aislado.
- Efecto suelo en transferencia a dominio de viajes, según el paper.
- Educación evaluada solo con comprobaciones automáticas de tarjetas y texto, sin anotación humana ni replicación externa.
- El modelo utiliza un protocolo especializado y puede degradar capacidades no relacionadas con él.
- El archivo de reproducción contiene etiquetas de evaluación y no debe reutilizarse como datos de evaluación no vistos.
- Idiomas: solo chino; no hay evidencia de comportamiento fiable en castellano u otros idiomas.
- El adaptador solo funciona con el checkpoint exacto de Qwen3-8B en la revisión `b968826d9c46dd6066d109eabc6255188de91218`; otras revisiones pueden invalidar el ajuste.
- Restricciones de licencia: el modelo y los materiales de reproducción originales están bajo Apache-2.0; las dependencias externas conservan sus propias licencias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiongwilee/AgentLab-v1.5-Qwen3-8B-Mixed-LoRA-MLX
- Repositorio en GitHub: https://github.com/xiongwilee/AgentLab
- Paper (PDF): https://github.com/xiongwilee/AgentLab/blob/main/v1.5/paper/main.pdf
- Explicación de investigación en chino: https://github.com/xiongwilee/AgentLab/blob/main/README.zh-CN.md
- Datos y evaluación: https://github.com/xiongwilee/AgentLab/blob/main/DATA.md
- Guía de reproducción: https://github.com/xiongwilee/AgentLab/blob/main/REPRODUCE.md
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
