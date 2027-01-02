# Nel1230Ar/heat-looped-moe

## Resumen

HeatLoopedMoE (v5 → v6.2) es un prototipo de investigación publicado por Nel1230Ar en Hugging Face que explora si el bucleado elástico por token dentro de una arquitectura Mixture-of-Experts (MoE) puede superar a un MoE denso iso-parámetros y a un transformer denso de referencia. La propuesta se inspira en el bucleado uniforme de bloques medios de NVIDIA Dory 2.0, pero sustituye la repetición fija por un router con estado (GRU de trayectoria de 128 dimensiones) que decide cuántos pases recibe cada token según una escala de cuatro marchas térmicas.

El linaje cubre tres experimentos: routing con estado (v5), bucleado elástico con cuatro marchas Top-C y sesgo experto sin pérdida al estilo DeepSeek-V3 (v6.2), y dos demostraciones de eficiencia de entrenamiento: "Mitosis" (crecimiento del modelo a mitad de entrenamiento sin reinicio) y "Matryoshka" (recorte de un único checkpoint en tres tamaños de despliegue sin reentrenar). Los tamaños reportados oscilan entre 188,1 M y 326,1 M parámetros en un vocabulario GPT-2 BPE de 50.257 tokens con `d_model` = 768 y 12 cabezas, ejecutados en NVIDIA L4 en BF16.

Es relevante ahora no por su rendimiento absoluto —está muy por debajo de modelos de miles de millones de parámetros— sino por el método: demuestra empíricamente que el routing con estado y el bucleado elástico por token pueden cambiar el signo de la comparación frente a un MoE estándar, y que el crecimiento y el recorte de tamaño a mitad de entrenamiento son viables con impacto mínimo en la pérdida.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con prelude denso (2 capas), núcleo MoE bucleado elástico (3 mini-capas × hasta 4 pases) y coda MoE (2 capas); MoE con 1 experto compartido SwiGLU + 7 expertos enrutados Top-1 |
| Parametros totales | 188,1 M (Mini) / 257,1 M (Mid) / 326,1 M (Full, 3×3×3) |
| Parametros activos | No disponible (MoE Top-1: 1 experto compartido + 1 experto enrutado por token; el número exacto de parámetros activos no se reporta) |
| Longitud de contexto | No disponible (los benchmarks `lm_eval` usan padding estático de `[8, 256]`, es decir, 256 tokens) |
| Tipos de cuantizacion | No disponible (entrenamiento e inferencia en BF16 y FP32 sobre NVIDIA L4) |
| Idiomas soportados | No disponible (dataset de entrenamiento tipo chat-educativo mixto, sin lista de idiomas publicada) |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefactos de PyTorch; el repo ocupa 7,3 GB y no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue un encoder-decoder simétrico en tres tramos: un prelude de 2 capas densas, un núcleo MoE bucleado y una coda de 2 capas MoE con auto-destilación de profundidad (el último pase destila hacia los anteriores). La entrada usa tokenizador GPT-2 BPE (V = 50.257), `d_model` = 768, 12 cabezas de atención y RoPE. Cada mini-capa del núcleo combina un experto compartido SwiGLU siempre activo con 7 expertos enrutados Top-1 implementados con einsum tridimensional por lotes, además de condicionamiento AdaLN-Zero sobre la posición del bucle `(k, K)`.

El `StatefulLoopRouter` mantiene un estado GRU de 128 dimensiones por token, normaliza con RMS desacoplado la señal de cambio `Δh`, aplica una penalización aprendible a revisitar expertos, incorpora el sesgo dinámico sin pérdida de DeepSeek-V3 (actualizado fuera de la retropropagación) y anela la temperatura del router de 1,25 a 1,0. El bucleado es elástico: en el pase 0 participan el 100 % de los tokens; en el pase 1, el 65 % (se congelan un 35 % "fríos"); en el pase 2, el 35 % (se congelan un 30 % "templados"); y en el pase 3, solo el 15 % "blanco incandescente". Durante el entrenamiento se aplica un *dropout* de slice estocástico con probabilidad 0,30 para permitir el recorte Matryoshka posterior.

En cuanto a datos, se reporta entrenamiento sobre `mixed-chat-edu` a 1.000 pasos (16,38 M tokens) para los ablations y 20.000 pasos (327,7 M tokens) para v5, con un ajuste de ley de escala `L(D) = 2,60 + 11,041 · D_M^-0,510` (RMSE = 0,0089). En la demostración de Mitosis el cómputo total alcanzó 74,54 PFLOPs. No se detalla en la información disponible la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en la línea de modelos de lenguaje pequeños (rango 188–326 M de parámetros).
- Razonamiento y conocimiento factual limitados a escala de modelos sub-400 M; no se documentan capacidades específicas de código, matemáticas o visión más allá de las métricas reportadas (PPL de código y matemáticas en el conjunto de evaluación).
- Enrutado Top-1 de expertos con estado de trayectoria por token (GRU de 128 dimensiones) y penalización de revisita.
- Bucleado elástico por token con cuatro marchas térmicas y congelación progresiva de tokens en pases sucesivos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas (se reporta un dataset de tipo mixto chat-educativo sin desglose de idiomas).
- Capacidades especiales: slicing Matryoshka a tres tamaños desde un único checkpoint y crecimiento Mitosis a mitad de entrenamiento sin reinicio.

## Casos de uso

- Investigación académica sobre arquitecturas MoE bucleadas: el modelo sirve como prototipo reproducible (188–326 M de parámetros, BF16 en L4) para validar si el routing con estado supera a MoE densos iso-parámetros; el código y los checkpoints permiten reproducir los ablations reportados.
- Estudio de eficiencia de entrenamiento: la demostración de Mitosis (crecimiento 3×3×1 → 3×3×2 → 3×3×3 con impacto de +0,0042 y +0,0048 en CE) permite investigar técnicas de entrenamiento incremental en GPUs de gama media (L4 de 24 GB).
- Evaluación de extracción de tamaño en inferencia (Matryoshka): un único checkpoint puede servir tres configuraciones —Mini 188,1 M a 42,1 k tok/s, Mid 257,1 M a 26,1 k tok/s y Full 326,1 M a 19,0 k tok/s—, lo que permite estudiar el compromiso precisión/velocidad sin reentrenar.
- Benchmarking de routing dinámico por token: el router de cuatro marchas es una referencia para comparar con esquemas de *early exit*, *adaptive computation* o mixturas de expertos con expertos desactivados, midiendo el porcentaje de pases omitidos (21,8 %–57,3 % según la configuración).
- Prototipado de inferencia en hardware de gama de servidor ligero: con un repositorio de 7,3 GB y ejecución en BF16 en L4, se puede poner en producción un endpoint de generación para pruebas internas sin GPU de 80 GB.
- Docencia de arquitecturas de transformadores: el árbol de bloques y los experimentos controlados (dense 123,6 M vs. standard MoE 173,1 M vs. v5 189,3 M) resultan un caso de estudio didáctico sobre cómo cambia la compensación entre parámetros, pases de cómputo y calidad de lenguaje.

## Benchmarks y rendimiento

Los resultados publicados en la model card (entrenamiento en NVIDIA L4, BF16) son los siguientes:

### Ablation de arquitectura (1.000 pasos / 16,38 M tokens, `mixed-chat-edu`)

| Modelo | Parametros | Val PPL | Avg Skip % | Veredicto |
|---|---:|---:|---:|---|
| `dense` (12L baseline) | 123,6 M | 196,16 | 0,0 % | Línea base |
| `looped_moe` v4 (router sin estado) | 168,4 M | 198,98 | 0,0 % | Pierde frente a `standard_moe` |
| `heat_looped_moe` v4 (router sin estado) | 168,4 M | 195,26 | 34,9 % | Pierde frente a `standard_moe` |
| `standard_moe` (6L no bucleado) | 173,1 M | 193,30 | 0,0 % | Control MoE iso-parámetros |
| `v5 diffusion_heat_moe` (con estado) | 189,3 M | 190,54 | 57,3 % | Supera a `standard_moe` |
| `v5 heat_looped_moe` (con estado, 3L) | 189,3 M | 189,49 | 36,1 % | Supera a `standard_moe` |
| `v5 heat_looped_moe` (5L, test-time) | 189,3 M | 189,37 | 50,3 % | Mejor resultado global |

### `lm_eval` (200 muestras por tarea, padding estático `[8, 256]`)

| Modelo | Parametros | Tokens entrenados | HellaSwag | PIQA | ARC-Easy | WinoGrande | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| `v5 heat_looped_moe (20k)` | 189,3 M | 0,33 B | 38,5 % | 62,5 % | 34,0 % | 57,0 % | 48,0 % |
| `gpt2` (HF baseline) | 124 M | ~40 B | 45,0 % | 59,0 % | 40,0 % | 59,0 % | 50,8 % |
| `Qwen/Qwen2.5-3B-Instruct` | 3,4 B | 18.000 B | 65,5 % | 79,0 % | 73,5 % | 71,0 % | 72,3 % |

### Otros datos reportados

- v5 a 20.000 pasos: Val PPL = 24,28 (CE = 3,1897), skip = 21,8 %, VRAM pico = 15,04 GB.
- Ley de escala ajustada con 20 checkpoints: `L(D) = 2,60 + 11,041 · D_M^-0,510` (RMSE = 0,0089).
- Mitosis (3×3×1 → 3×3×2 → 3×3×3), 74,54 PFLOPs constantes: Main PPL 42,18 frente a 50,18 (−15,9 %) y Code PPL 11,69 frente a 18,10 (−35,4 %) respecto a entrenar `3×3×3` desde cero.
- Shock de pérdida al crecer: +0,0042 y +0,0048 CE en los pasos de división 1.500 y 3.000.
- Matryoshka desde un único checkpoint `3×3×3`: Mini 43,09 PPL a 42,1k tok/s; Mid 42,46 PPL a 26,1k tok/s; Full 42,18 PPL a 19,0k tok/s.
- v6.2 frente a v5 a 5.000 pasos (81,92 M tokens): mejor PPL en prosa, código y matemáticas, con la mayor ganancia en código (11,53 frente a 12,38, −6,9 %).

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento reportado alcanzó un pico de 15,04 GB en NVIDIA L4 (24 GB) a 189,3 M de parámetros y BF16. Para inferencia, el rango de 188–326 M de parámetros en BF16 ocupa aproximadamente 0,4–0,7 GB de pesos; con caché de activaciones y ventana de 256 tokens el pico es sustancialmente menor que en entrenamiento, pero la cifra exacta no se publica (no disponible).
- GPU recomendadas: NVIDIA L4 (entorno de referencia de todos los experimentos). No se reportan pruebas en A100, H100 ni RTX 4090, aunque por tamaño el modelo cabe sin problemas en cualquier GPU consumer con 8 GB o más.
- GPU consumer: sí cabe; el tamaño de pesos en BF16 (376–652 MB) es compatible con GPU de 6–8 GB y con cuantización (no reportada, pero viable en GGUF). No se ofrecen cifras medidas de latencia o memoria en GPU consumer.
- Opciones de despliegue: la información disponible describe un prototipo PyTorch con checkpoints de Hugging Face. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ni la existencia de pesos en GGUF o safetensors.
- Latencia y throughput medidos: 42,1k tok/s (Mini), 26,1k tok/s (Mid) y 19,0 tok/s (Full) en L4; estos valores se reportan para el escenario de evaluación de Matryoshka.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `HeatLoopedMoE v5 (20k)` | 189,3 M | 256 tokens (evaluación) | PPL 24,28 tras 0,33 B tokens; media `lm_eval` 48,0 % | no disponible | Hugging Face `Nel1230Ar/heat-looped-moe` |
| `gpt2` (HF baseline) | 124 M | 1.024 tokens | Media `lm_eval` 50,8 % | Licencia abierta de OpenAI (no especificada en la ficha) | Hugging Face `openai-community/gpt2` |
| `Qwen2.5-3B-Instruct` | 3,4 B | 32.768 tokens | Media `lm_eval` 72,3 % (18.000 B tokens entrenados) | Licencia Qwen (no verificada en esta ficha) | Hugging Face `Qwen/Qwen2.5-3B-Instruct` |
| `standard_moe` (control del autor) | 173,1 M | no disponible | Val PPL 193,30 (16,38 M tokens) | no disponible | no disponible |

La comparación útil es la del ablation: el mismo corredor de 173 M parámetros sin bucleado obtiene 193,30 PPL frente a 189,37–190,54 PPL del HeatLoopedMoE con estado, con un 36–57 % de pases omitidos. Frente a GPT-2 (124 M, ~40 B tokens) y a Qwen2.5-3B-Instruct (3,4 B, 18 T tokens), HeatLoopedMoE está muy por detrás en calidad media de `lm_eval` (48,0 % frente a 50,8 % y 72,3 %) porque ha visto tres órdenes de magnitud menos tokens, lo que conviene interpretar como una componente de datos y no solo de arquitectura.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes en Hugging Face; el propio README lo describe como prototipo reproducible en PyTorch para revisión técnica, no como modelo listo para producción.
- Licencia no declarada: no se especifica la licencia del repositorio, por lo que el uso comercial es incierto hasta que el autor la publique.
- Idiomas no declarados: aunque el entrenamiento usa un dataset mixto, no hay desglose de idiomas ni evaluación multilingüe.
- Ventana de contexto corta en la evaluación (256 tokens, padding estático de `[8, 256]`), lo que impide usarlo en tareas de conversación larga o documentos extensos sin trabajo adicional.
- Rendimiento absoluto limitado: 48,0 % de media en HellaSwag/PIQA/ARC-Easy/WinoGrande, por debajo de GPT-2 124 M de referencia; sirve para estudiar el método, no para competición de calidad.
- Riesgo de alucinación inherente a un modelo de lenguaje de 189 M de parámetros entrenado con 0,33 B tokens; no se han realizado evaluaciones de seguridad, toxicidad ni sesgos.
- El routing depende de un GRU de trayectoria por token con penalización de revisita y sesgo experto dinámico; pequeños cambios en la temperatura del router o en la política de congelación de tokens pueden alterar sustancialmente la distribución de cómputo.
- Las cifras de PPL reportadas provienen del propio autor y de un único entorno de hardware (NVIDIA L4); no se ha publicado una réplica independiente de los resultados.
- El reporte técnico se dirige explícitamente a una revisión académica de la ASRLab de NCKU; no añade garantías de robustez más allá de los experimentos descritos.
- No se documentan formatos de pesos estándar (safetensors, GGUF) ni integración con servidores de inferencia conocidos, lo que dificulta el despliegue directo sin portar el código.

## Enlaces

- Hugging Face: https://huggingface.co/Nel1230Ar/heat-looped-moe
- Repositorio y artefactos públicos (referencia de la model card): https://huggingface.co/Nel1230Ar/heat-looped-moe
- No se han encontrado otros enlaces a papers, blogs, repositorios de código o demos en la información disponible.
