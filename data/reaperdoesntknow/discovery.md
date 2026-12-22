# reaperdoesntknow/Discovery

## Resumen

DiscoverLM-70M-Base es un modelo de lenguaje causal de 70 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su rasgo diferencial es la arquitectura Mixture-of-Attentions (MoA), que sustituye el producto escalar clásico Q·Kᵀ por una distancia de Mahalanobis negativa al cuadrado bajo una métrica diagonal aprendida, con un regularizador que impone la desigualdad triangular sobre tripletas aleatorias muestreadas durante el entrenamiento. El resultado es un mecanismo de atención con propiedades geométricas garantizadas por construcción, no por aproximación.

El modelo se entrenó mediante SFT sobre tres conjuntos de datos: Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), UltraData-Math (problemas matemáticos) y alpaca-cleaned (seguimiento de instrucciones general). Incorpora innovaciones adicionales como BlackHoleRoPE (codificación posicional rotatoria con perturbaciones de fase aprendidas y gating de energía acotado en V), HyperFFN de tres ramas con enrutamiento top-2 y una cabeza de lenguaje que ejecuta su propia mezcla de atenciones antes de proyectar a logits.

Es relevante ahora porque explora una línea de investigación poco común: dotar a la atención de estructura métrica explícita en lugar de depender únicamente de la bilinealidad del producto escalar. Con 70M de parámetros y licencia CC, es un modelo pequeño y accesible para experimentación académica, aunque su escala limita su uso en producción real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Attentions (MoA) con 4 bloques, atención métrica de Mahalanobis, BlackHoleRoPE, HyperFFN de 3 ramas y MoA LM head |
| Parametros totales | 70.569.408 (metadatos del Hub); 69,1M segun el desglose de la model card |
| Parametros activos | No es MoE; enrutamiento top-2 por token dentro de cada bloque, sin cifra de parametros activos publicada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC (Creative Commons, sin especificar variante en la informacion disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque combina cuatro caminos paralelos: convolucion local depthwise, atención métrica multi-cabeza completa (64 cabezas), mezcla de canales con gating y atención métrica multi-query (64 queries). Un router aprendido selecciona los dos caminos principales por posición de token y unas puertas de características escalan la salida de cada camino antes de mezclarlas. La atención métrica opera con 64 cabezas, cada una en un espacio de 8 dimensiones con su propia escala diagonal, un origen de bola aprendible y un radio adaptativo para poda dispersa: los pares fuera de la bola se enmascaran antes del softmax. La desigualdad triangular se refuerza mediante un regularizador sobre tripletas aleatorias durante el entrenamiento.

BlackHoleRoPE añade perturbaciones de fase aprendidas desde una base de Fourier compacta manteniendo rotaciones unitarias en Q y K, con gating de energía acotado en [0,5, 2,0] sobre las amplitudes de V. HyperFFN es un feedforward de tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella low-rank con gating) enrutado por token con selección top-2. La cabeza de lenguaje ejecuta su propia mezcla de atenciones (32 cabezas, head_dim=16) antes de proyectar a los 48.000 logits, con pesos atados al embedding de entrada. El desglose de parámetros es: embedding (24,6M, 35,5%), bloques MoA (28,9M, 41,8%), HyperFFN compartido (4,2M, 6,1%), MoA LM head (10,8M, 15,6%) y RoPE más normalizaciones (0,6M, 0,9%).

El entrenamiento se realizó por SFT con TRL sobre Opus-4.6-Reasoning-3000x-filtered, UltraData-Math y alpaca-cleaned. No se documentan el número total de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés con vocabulario de 48.000 tokens y tokenizador propio.
- Razonamiento multi-paso y resolución de problemas matemáticos, según los datasets de entrenamiento.
- Seguimiento de instrucciones generales (alpaca-cleaned).
- Formato de chat estructurado mediante tokens especiales: system, user, assistant, think, reasoning, bos, eos y pad.
- Modo de razonamiento interno delimitado por etiquetas think, con marcador de cadena de razonamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni multi-step reasoning autónomo más allá del formato de chat.
- Sin capacidades de visión, audio ni multimodalidad.
- Multilingüe: no; solo inglés.

## Casos de uso

- Experimentación académica en mecanismos de atención alternativos: el modelo sirve como banco de pruebas para estudiar si la atención métrica con desigualdad triangular mejora la interpretabilidad geométrica frente al producto escalar, gracias a su tamaño reducido y a la documentación detallada de cada componente.
- Investigación en codificación posicional: BlackHoleRoPE con perturbaciones de fase aprendidas y gating de energía en V permite comparar su comportamiento frente a RoPE estándar en tareas de modelado de lenguaje con contexto corto.
- Generación de texto en inglés para prototipos de bajo coste: con 70M de parámetros y 0,3 GB de repositorio, puede ejecutarse en CPU o en GPU de gama baja para validar pipelines de transformers antes de escalar a modelos mayores.
- Fine-tuning sobre dominios matemáticos: al haber sido entrenado con UltraData-Math, es un punto de partida razonable para ajuste supervisado en tareas aritméticas o de resolución de problemas sencillos en inglés.
- Evaluación de enrutamiento top-2 y mezcla de atenciones: el router por token y las puertas de características permiten analizar qué caminos (convolución local, atención global, mezcla de canales, MQA) se activan según el tipo de token, útil en estudios de sparsity y eficiencia.
- Docencia y formación en arquitecturas transformer: la model card desglosa el presupuesto de parámetros y compara explícitamente MoA frente a transformer estándar, lo que facilita su uso como ejemplo didáctico en cursos de deep learning.
- Generación con formato de chat estructurado: los tokens especiales de system, user, assistant y think permiten construir conversaciones multi-turno sencillas en inglés, aunque la escala del modelo limita la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,28 GB para los 70,5M de parámetros, más overhead de activaciones y KV cache.
- VRAM estimada en FP16/BF16: aproximadamente 0,14 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, y también en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers (librería declarada en el Hub); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la arquitectura MoA personalizada requeriría implementación propia fuera de transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M-Base | 70,5M | No disponible | MoA (atención métrica) | CC | Hugging Face |
| GPT-2 small | 124M | 1.024 tokens | Transformer decoder | MIT | Hugging Face |
| Pythia-70M | 70M | 2.048 tokens | Transformer decoder | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2.048 tokens | Transformer decoder | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de escala similar porque no se dispone de benchmarks publicados de DiscoverLM-70M-Base que permitan contrastar rendimiento. Frente a Pythia-70M, del mismo orden de parámetros, DiscoverLM introduce atención métrica, BlackHoleRoPE y HyperFFN, pero carece de datos públicos de evaluación y de soporte documentado en motores de inferencia estándar como llama.cpp. GPT-2 small y SmolLM-135M tienen más parámetros y contextos documentados, además de licencias permisivas (MIT y Apache 2.0) frente a la licencia CC sin variante especificada de DiscoverLM.

## Limitaciones y advertencias

- Escala muy reducida (70M de parámetros): la calidad de generación, el razonamiento y el seguimiento de instrucciones serán limitados en comparación con modelos de miles de millones de parámetros.
- Solo inglés: no hay soporte multilingüe documentado.
- Longitud de contexto no disponible: se desconoce la ventana máxima efectiva, lo que dificulta planificar usos con documentos largos.
- Riesgo de alucinación elevado por el tamaño del modelo y por el entrenamiento con datasets de razonamiento filtrados, cuyo origen y calidad no se detallan.
- Licencia CC sin variante especificada: no queda claro si se permite uso comercial; conviene verificar los términos antes de cualquier despliegue en producción.
- Arquitectura personalizada (MoA) que requiere el módulo `MoA` del autor para cargar el modelo; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue.
- No se documentan sesgos conocidos, pero el entrenamiento exclusivamente en inglés y sobre datasets específicos puede introducir sesgos de dominio.
- No hay benchmarks publicados que permitan validar las afirmaciones de la model card sobre ventajas geométricas de la atención métrica.
- El desglose de parámetros de la model card (69,1M) no coincide exactamente con los metadatos del Hub (70.569.408), lo que sugiere posibles discrepancias entre la documentación y los pesos publicados.
- El tamaño del repositorio (0,3 GB) es superior al esperado para 70M de parámetros en FP16, lo que podría indicar pesos en FP32 o artefactos adicionales no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Discovery
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset UltraData-Math: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
