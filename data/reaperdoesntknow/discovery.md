# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Discovery`. Su principal singularidad es la arquitectura Mixture-of-Attentions (MoA), que sustituye el producto escalar Q·Kᵀ del transformer estándar por una distancia de Mahalanobis negativa al cuadrado, imponiendo la desigualdad triangular mediante un regularizador sobre tripletas aleatorias durante el entrenamiento. El autor presenta esta elección como una garantía geométrica estructural, no como una aproximación.

El modelo se distribuye con la librería transformers y pesos en safetensors (0,3 GB de repositorio), emplea un tokenizador propio de 48.000 entradas y está entrenado únicamente en inglés sobre tres conjuntos de datos: razonamiento multi-paso, matemáticas e instrucciones generales. La licencia declarada es "cc", sin que la model card concrete la variante exacta.

Por su tamaño, se posiciona en la franja de modelos pequeños orientados a experimentación arquitectónica más que a producción generalista. Su interés actual reside en la propuesta de atención métrica, el esquema de enrutado por token entre cuatro rutas de atención y el bloque HyperFFN de tres ramas, elementos poco habituales en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA), 4 bloques MoA, HyperFFN y cabeza LM con mezcla propia |
| Parametros totales | 70.569.408 (según safetensors); el desglose de la model card suma 69,1M |
| Parametros activos | No es MoE denso; el enrutado top-2 selecciona rutas de atención y de FFN por token, pero el presupuesto de parámetros no se publica por ruta |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc (variante no especificada en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque combina cuatro rutas paralelas: convolución local depthwise, atención métrica global multi-cabeza (64 cabezas, espacio de cabeza de 8 dimensiones), mezcla de canales con compuertas y atención métrica multi-query (64 consultas). Un router aprendido selecciona las dos rutas principales por posición de token y unas compuertas de características escalan la salida de cada ruta antes de mezclarlas, con conexión residual y DropPath. La atención métrica calcula la afinidad mediante distancia de Mahalanobis diagonal aprendida, con origen de bola aprendible y radio adaptativo que enmascara pares fuera de la bola antes del softmax; la desigualdad triangular se refuerza con un regularizador sobre tripletas aleatorias.

El bloque HyperFFN tiene tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella de bajo rango con compuertas), también con selección top-2 por token. La codificación posicional BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta, mantiene rotaciones Q/K unitarias y aplica una compuerta de energía acotada a las amplitudes de V en el rango [0,5, 2,0]. La cabeza LM ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar mediante SwiGLU a un vocabulario de 48.000 entradas, con pesos atados al embedding de entrada.

El entrenamiento se realizó con TRL en modo SFT sobre tres datasets: `nohurry/Opus-4.6-Reasoning-3000x-filtered` (razonamiento multi-paso), `openbmb/UltraData-Math` (matemáticas) y `yahma/alpaca-cleaned` (seguimiento de instrucciones). No se especifican el número de tokens, la composición exacta ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto causal en inglés con tokenizador propio de 48.000 entradas.
- Razonamiento multi-paso, entrenado explícitamente sobre un corpus de razonamiento filtrado.
- Resolución de problemas matemáticos por el dataset UltraData-Math.
- Seguimiento de instrucciones generales por alpaca-cleaned.
- Formato de chat con tokens especiales de sistema, usuario y asistente.
- Marcadores de razonamiento interno mediante etiquetas think y token de cadena de razonamiento.
- Enrutado por token entre rutas de atención y FFN, con dispersión por poda de bola y top-k.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Investigación sobre atención métrica: el modelo sirve como banco de pruebas para estudiar si la desigualdad triangular regularizada mejora la estabilidad del entrenamiento en comparación con la atención por producto escalar.
- Experimentos de enrutado disperso: su router top-2 por token y la poda por bola permiten analizar patrones de activación de rutas en modelos pequeños con presupuesto de cómputo reducido.
- Prototipado de asistentes conversacionales en inglés: el tokenizador incluye tokens de sistema, usuario y asistente, lo que facilita montar un chat básico con plantilla propia.
- Generación de cadenas de razonamiento acotadas: los marcadores de razonamiento permiten separar el borrador interno de la respuesta final en tareas de lógica sencilla.
- Prácticas de matemáticas elementales: entrenado sobre UltraData-Math, puede emplearse para generar explicaciones paso a paso de problemas aritméticos y algebraicos básicos.
- Evaluación comparativa de codificaciones posicionales: BlackHoleRoPE con perturbaciones de fase aprendidas permite contrastar con RoPE estándar en tareas de modelado de lenguaje corto.
- Docencia y divulgación: al caber en 0,3 GB, es viable ejecutarlo en portátiles y GPUs de gama baja para demostrar conceptos de atención y enrutado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,28 GB solo de pesos, más activaciones y caché KV; en la práctica, menos de 1 GB para secuencias cortas.
- VRAM estimada en FP16/BF16: alrededor de 0,14 GB de pesos, holgado en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en A100 o H100 el modelo queda infrautilizado.
- Cabe en GPU consumer y también en CPU para inferencia interactiva con secuencias cortas.
- Opciones de despliegue: transformers con la implementación `MoA` del autor; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp.
- Latencia y throughput estimados: no disponibles; el enrutado top-2 y la poda por bola añaden sobrecarga frente a un transformer denso del mismo tamaño, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,6M | No disponible | MoA con atención métrica | cc | Hugging Face, transformers |
| GPT-2 small | 124M | 1024 | Transformer denso | MIT | Hugging Face, amplio ecosistema |
| Pythia-70M | 70M | 2048 | Transformer denso | Apache 2.0 | Hugging Face, transformers |
| TinyLlama-1.1B | 1,1B | 2048 | Transformer denso | Apache 2.0 | Hugging Face, GGUF, vLLM |

Frente a Pythia-70M, de tamaño casi idéntico, DiscoverLM no publica resultados de benchmarks ni contexto declarado, mientras que Pythia ofrece documentación extensa de entrenamiento y evaluación. GPT-2 small triplica los parámetros pero cuenta con ecosistema maduro y cuantizaciones. TinyLlama, un orden de magnitud mayor, ofrece despliegue en llama.cpp y vLLM que DiscoverLM no documenta.

## Limitaciones y advertencias

- Modelo de 70M parámetros: la calidad de generación y el razonamiento serán limitados en comparación con modelos de miles de millones de parámetros.
- Solo inglés; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- Riesgo elevado de alucinación por tamaño reducido y por el corpus de entrenamiento, parcialmente sintético y filtrado.
- No se han publicado evaluaciones de sesgo, toxicidad ni seguridad.
- Licencia "cc" sin variante especificada: conviene verificar las condiciones exactas antes de uso comercial.
- La implementación requiere el módulo `MoA` del autor (`MoAMetricLM`, `MoAMetricConfig`); no es compatible con `AutoModelForCausalLM` estándar, lo que complica su integración en pipelines existentes.
- Sin pesos GGUF ni cuantizaciones publicadas, el despliegue en llama.cpp u Ollama requiere conversión manual.
- El desglose de parámetros de la model card (69,1M) no coincide con el recuento de safetensors (70,6M); posible discrepancia de versión.
- Los tags incluyen términos no estándar (blackhole-rope, discrepancy-calculus) sin documentación técnica detallada que los respalde.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
