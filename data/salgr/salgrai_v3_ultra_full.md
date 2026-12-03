# salgr/SalgrAI_v3_Ultra_Full

## Resumen

SalgrAI v3 Ultra Full es un ajuste fino del modelo Qwen2.5-Coder-1.5B-Instruct desarrollado por el usuario Salgr. Se trata de un modelo decoder-only de 1.543.714.304 parámetros (1.310.340.608 en capas más 233.373.696 en la tabla de embeddings) especializado en conversación casual en ruso, tareas de programación verificadas (Python y HTML) y preguntas y respuestas generales en ruso, manteniendo el inglés para código y chat.

El modelo parte de la arquitectura Qwen2 sin modificaciones estructurales: 28 capas, dimensión oculta de 1.536, 12 cabezas de atención (2 cabezas KV con GQA), FFN de 8.960 y una ventana de contexto de 32.768 tokens. El ajuste se realizó mediante LoRA con rango 24 sobre todas las proyecciones lineales de atención y MLP, congelando la tabla de embeddings, y se fusionó de vuelta a pesos bfloat16.

Su relevancia radica en que demuestra un flujo de trabajo de ajuste fino completo y reproducible sobre una única GPU de consumo (RTX 3060 de 12 GB), con un dataset pequeño y curado de 990 diálogos, y publica pesos en bfloat16 y en tres cuantizaciones GGUF (F16, Q8_0 y Q4_K_M) listas para llama.cpp. El autor lo posiciona explícitamente como material para experimentos, demos y aprendizaje, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (28 capas, hidden 1.536, 12 cabezas de atencion, 2 cabezas KV con GQA, FFN 8.960) |
| Parametros totales | 1.543.714.304 (1.310.340.608 en capas + 233.373.696 en embeddings) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bfloat16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso (principal), ingles (codigo y chat); responde en frances si se le pide |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (bfloat16) y GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen2.5-Coder-1.5B-Instruct sin cambios: transformer decoder-only con atención de consultas agrupadas (GQA) de 12 cabezas de consulta y 2 de clave-valor, normalización RMSNorm y embeddings atados (tied embeddings) con un vocabulario de 151.936 tokens. El ajuste se aplicó con LoRA en bfloat16 sobre todas las proyecciones lineales de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con rango 24, alpha 48 y dropout 0,05, lo que supone 27.697.152 parámetros entrenables (1,76 % del total). Se usó AdamW con tasa de aprendizaje máxima 8,5e-5, decaimiento coseno, weight_decay 0,03 y tamaño de lote efectivo 16, calculando la pérdida solo sobre los tokens del asistente. El checkpoint seleccionado fue el paso 90 (aproximadamente 1,45 épocas, eval_loss 0,6208), fusionado posteriormente en pesos bfloat16.

El dataset de entrenamiento consta de 990 diálogos (más 52 reservados para validación) distribuidos en cuatro bloques: 153 filas de registros reales de usuarios reescritos y limpiados (con peso triple), 137 filas de chat casual y límites de comportamiento en ruso, 295 filas de código (aplicaciones HTML5/Canvas/JS de un solo archivo, algoritmos Python con pruebas unitarias y trazas de ejecución verificadas) y 405 filas de conocimiento y matemáticas (312 de conocimiento enciclopédico ruso y 93 de aritmética y problemas verbales verificados). El autor declara control de fuga de benchmark en los datos que no provienen de registros. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre tokens del asistente.

## Capacidades

- Generación de texto conversacional en ruso con una persona concisa y amable, con prompt de sistema SalgrAI por defecto integrado en la plantilla de chat.
- Generación y corrección de código Python, incluyendo casos límite y predicción de salida de código.
- Creación de aplicaciones interactivas de un solo archivo en HTML5, Canvas y JavaScript (escenas 3D, calculadoras, juegos).
- Conocimientos básicos de SQL, JavaScript y Bash.
- Razonamiento aritmético y resolución de problemas verbales verificados, con formato de respuesta directa primero.
- Conocimiento enciclopédico en ruso sobre geografía, historia, ciencia, literatura y tecnología.
- Conversación multi-turno con memoria de diálogo (el script de ejemplo conserva los últimos 10 mensajes).
- Capacidad multilingüe limitada: ruso e inglés preservados; responde en francés si se le solicita.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Demostración de chat conversacional en ruso: el modelo mantiene conversaciones multi-turno con una persona definida y plantilla ChatML propia, adecuado para prototipos de asistentes en ruso sobre hardware modesto.
- Generación de aplicaciones web de un solo archivo: puede producir escenas 3D, calculadoras o juegos en HTML5/Canvas/JS a partir de una descripción, útil para prototipado rápido de interfaces.
- Asistencia en código Python para casos límite: dado que se entrenó con algoritmos con pruebas unitarias y guardas defensivas, sirve para generar funciones con manejo de errores y para depurar ejemplos concretos.
- Trazado de ejecución de código: la parte `coding_trace` del dataset (158 filas verificadas) lo orienta a predecir la salida de fragmentos de Python, útil en herramientas educativas de programación.
- Resolución de problemas aritméticos y verbales: con 93 ejemplos verificados y formato de respuesta directa, encaja en demos de tutoría básica de matemáticas en ruso.
- Preguntas y respuestas enciclopédicas en ruso: para prototipos de consulta sobre geografía, historia o ciencia, siempre con verificación humana por el riesgo de alucinación fuera del dominio entrenado.
- Despliegue local en CPU o GPU de gama baja: las cuantizaciones GGUF Q8_0 (1,65 GB) y Q4_K_M (986 MB) permiten ejecutarlo con llama.cpp en equipos sin GPU dedicada para demos y pruebas.

## Benchmarks y rendimiento

El autor reporta un único resultado propio: en el benchmark SBKCB V1.0, el modelo obtiene 97 puntos frente a los 80 del modelo base (sobre 150), es decir, +17 puntos, medido en bfloat16. No se especifica qué mide exactamente SBKCB V1.0 ni su composición.

| Benchmark | SalgrAI v3 Ultra Full | Qwen2.5-Coder-1.5B-Instruct |
|---|---|---|
| SBKCB V1.0 (bf16) | 97 / 150 | 80 / 150 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,1 GB en bfloat16 o F16; unos 1,7 GB en Q8_0; unos 1 GB en Q4_K_M (más overhead de contexto KV).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; una RTX 3060 de 12 GB fue suficiente para el entrenamiento LoRA completo, por lo que la inferencia cabe holgadamente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.); en Q4_K_M puede ejecutarse incluso en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp y llama-server (GGUF), y por los tags del repo es compatible con text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada. El autor recomienda contexto de 2.048 tokens al lanzar llama-server en el ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SalgrAI v3 Ultra Full | 1,54 B | 32.768 | Apache-2.0 | Ajuste LoRA en ruso sobre Qwen2.5-Coder-1.5B; SBKCB 97/150 |
| Qwen2.5-Coder-1.5B-Instruct | 1,54 B | 32.768 | Apache-2.0 | Modelo base; SBKCB 80/150; mejor conocimiento general fuera del dominio ruso |
| Alternativas de tamano similar (p. ej. Qwen2.5-1.5B-Instruct, Llama-3.2-1B-Instruct) | 1-1,5 B | 32.768 / 128.000 | Apache-2.0 / licencia Llama | No se dispone de datos comparativos en la informacion proporcionada |

La comparación directa solo es posible con el modelo base, ya que no se han publicado métricas frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Alucinación factual fuera del dominio de entrenamiento, especialmente en capitales poco frecuentes y trivia de historia o literatura; el propio autor lo advierte.
- Sin alineamiento de seguridad dedicado más allá del modelo base y de los ejemplos de rechazo del dataset; no debe usarse en entornos de alto riesgo.
- Dataset de entrenamiento muy pequeño (990 diálogos), lo que limita la generalización y favorece el sobreajuste a la persona y dominios concretos.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero el autor desaconseja explícitamente el uso en producción.
- Idiomas limitados a ruso e inglés (con francés incidental); no se garantiza calidad en otros idiomas.
- El benchmark reportado (SBKCB V1.0) es propio del autor y no está descrito en detalle, por lo que no es comparable con métricas estándar de la industria.
- El prompt de sistema SalgrAI está integrado por defecto en la plantilla de chat, lo que puede condicionar el comportamiento si no se revisa la plantilla.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en pipelines de automatización complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salgr/SalgrAI_v3_Ultra_Full
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Versión en ruso del README: README_RU.md (en el mismo repositorio)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
