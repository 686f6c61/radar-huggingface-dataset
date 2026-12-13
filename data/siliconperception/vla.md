# siliconperception/vla

## Resumen

VLA (ConvDelta) es un modelo de lenguaje de 49,3 M de parámetros desarrollado por siliconperception, concebido como el núcleo entrenado en texto de un diseño visión-lenguaje-acción orientado a robótica autónoma. A diferencia de los transformers habituales, no usa atención ni codificación posicional: su entrada es únicamente el token actual, copiado a las 81 posiciones de una rejilla de 9 × 9, y el cómputo se organiza en siete bloques ConvDelta residuales que combinan convoluciones 3 × 3 con una memoria asociativa por posición escrita mediante la regla delta con compuertas.

La motivación del autor es el despliegue en un único chip sin DRAM externa: un CNN es lo bastante eficiente en parámetros como para que todos los pesos quepan en SRAM on-chip, y un estado de tamaño fijo (5.388.768 valores que nunca crecen) hace que cada tick realice exactamente el mismo trabajo, con latencia baja y determinista. El modelo se entrena todavía hoy: la release v760 corresponde al paso 38.400.000 (614,4 M tokens) y los pesos, la model card y las métricas se reemplazan conjuntamente a medida que mejora.

Se trata de un modelo en fase de investigación, con licencia MIT, únicamente en inglés, que no es compatible con `transformers` y debe cargarse mediante el script `vla.py` del repositorio en GitHub. Su relevancia actual es más arquitectónica que de rendimiento: explora una alternativa recurrente y convolucional a la atención, con ventanas de olvido aprendidas por cabeza y un estado constante, lo que resulta interesante para inferencia embebida y control a alta frecuencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN recurrente con estado fijo: 7 bloques ConvDelta (conv 3 × 3 + ReLU, sin normalización) con memoria asociativa delta-rule con compuertas por posición |
| Parámetros totales | 49.274.044 (23,5 M entrenados + 25,8 M congelados: embedding de tokens y capa de salida de pythia-31m) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; estado recurrente de tamaño constante (memorias con ventana base aprendida de 0,85 a 79 ticks por cabeza, ajustable sin límite superior) |
| Tipos de cuantización | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`); no es un modelo `transformers` |

## Arquitectura y entrenamiento

La arquitectura parte de un token embedding congelado (pythia-31m), normalizado con RMSNorm y copiado a las 81 posiciones de una rejilla 9 × 9, tras una mezcla 1 × 1 de 256 canales. Siguen siete bloques ConvDelta de 256 canales: cada bloque calcula u = x + 1×1(5 × (conv 3 × 3, ReLU)), deriva q, k, v mediante convoluciones 1 × 1 (con una convolución depthwise causal 3 × 3 sobre los últimos 4 ticks), y aplica una memoria asociativa por posición y cabeza según M ← αM(I − βkkᵀ) + βvkᵀ, leída como Mq, con q y k de longitud unitaria. β y α se calculan del input en cada tick, con α = exp(−2σ(g)/w) y una ventana base w aprendida por cabeza (inicializada log-espaciada de 1 a 64 ticks en las 12 cabezas de cada bloque), de modo que la ventana efectiva de cada token es w/(2σ(g)), con mínimo w/2 y sin máximo. La lectura final promedia la salida del último bloque sobre las 81 posiciones y aplica la capa de salida congelada de pythia-31m, enmascarando el logit de `<NUL>`.

El entrenamiento se realiza desde cero en una única ejecución (v760) con una sola configuración de arquitectura y optimizador: 38.400.000 pasos hasta la fecha, un token por fila por paso, 16 filas (614,4 M tokens, 150.000 actualizaciones del optimizador). Cada fila entrena sobre ventanas de 256 ticks procesadas en paralelo mediante un escaneo paralelo por chunks exacto para las memorias; el estado se propaga entre ventanas y el gradiente se corta al inicio de cada ventana. El optimizador es SGD puro sin momentum, sin weight decay ni clipping, con tasa de aprendizaje fijada por la agudeza de los pesos iniciales: λ₀ = 5,30 (mayor autovalor del Hessiano de la pérdida medido con Lanczos sobre productos Hessiano-vector por diferencias finitas), rampa lineal de 0 a 1/λ₀ = 0,1887 durante los primeros 100.000 pasos y después constante. El dataset es HuggingFaceFW/fineweb-edu.

## Capacidades

- Generación de texto autorregresiva en inglés, con un token por tick y estado recurrente de tamaño constante.
- Generación desde vacío: el token `<NUL>` actúa como inicio de documento y permite arrancar sin prompt.
- Memoria asociativa por posición con ventanas de olvido aprendidas y modulables por el input, lo que permite retener información a distintas escalas dentro del mismo bloque.
- Cómputo uniforme por tick (unas 1,93 G multiplicaciones-acumulaciones), adecuado para latencia determinista.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- No se documentan capacidades multimodales, de visión ni de audio en estos pesos (son el núcleo entrenado solo en texto de un diseño VLA).
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación en arquitecturas recurrentes: reproducción del entrenamiento y de la regla delta con compuertas para estudiar alternativas a la atención con estado fijo, usando los pesos publicados y el código del tag v760.
- Inferencia embebida y control de baja latencia: el estado constante y el cómputo idéntico por tick permiten planificar despliegues en FPGA o ASIC con pesos en SRAM, sin DRAM externa, para tareas de generación de texto o de decisión a alta frecuencia.
- Prototipado de robótica visión-lenguaje-acción: este núcleo de texto puede integrarse como módulo de razonamiento conversacional en un pipeline VLA más amplio que añada percepción (vídeo, sonido, tacto) y políticas de acción.
- Experimentos de memoria de largo alcance: las ventanas base aprendidas por cabeza (0,85 a 79 ticks, ampliables sin límite) permiten estudiar retención de contexto en tareas sintéticas de copia, recuperación y dependencias largas.
- Evaluación comparativa de eficiencia: sirve como referencia de modelo pequeño (49,3 M de parámetros, 0,3 GB de repo) para medir consumo energético y throughput frente a transformers de tamaño similar en hardware sin DRAM.
- Generación de texto en inglés con requisitos de huella mínima: completado de frases y textos cortos en entornos con presupuesto de memoria y energía muy restringido, siempre que se acepte la calidad propia de un modelo de 23,5 M de parámetros entrenados con 614,4 M tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente referencia `metrics.json` como registro legible por máquina de los números de entrenamiento (pérdida y métricas del run), sin tablas comparativas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio completo ocupa 0,3 GB y los pesos son 49,3 M de parámetros; en fp32 suponen aproximadamente 0,2 GB, por lo que caben con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con CUDA es suficiente; el script de ejemplo usa `--device cuda`. Para el objetivo declarado (chip único sin DRAM externa) el destino es SRAM on-chip en hardware embebido, no una GPU de datacenter.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos pocos cientos de MB de memoria libre (GTX 1060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: únicamente mediante `vla.py` del repositorio de GitHub (PyTorch); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo `transformers`.
- Latencia y throughput: no se publican medidas en GPU. El coste computacional es de aproximadamente 1,93 G multiplicaciones-acumulaciones por tick, constante en cada paso, y el estado ocupa 5.388.768 valores; cada convolución se procesa fila a fila en streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VLA (ConvDelta) v760 | 49,3 M (23,5 M entrenados) | Estado fijo recurrente, ventana aprendida por cabeza | CNN recurrente con delta-rule | MIT | Hugging Face + GitHub, en entrenamiento activo |
| pythia-31m | 31 M | 2.048 tokens (posicional) | Transformer decoder | Apache 2.0 | Hugging Face, `transformers` |
| pythia-70m | 70 M | 2.048 tokens (posicional) | Transformer decoder | Apache 2.0 | Hugging Face, `transformers` |

La comparación con pythia-31m es directa porque VLA reutiliza su tokenizer BPE (50.304 tokens) y su embedding y capa de salida congelados. Frente a los modelos Pythia, la diferencia principal es arquitectónica: VLA no tiene atención ni codificación posicional, su estado no crece con la longitud de la secuencia y su cómputo por token es constante, mientras que los Pythia ofrecen una ventana de contexto fija de 2.048 tokens y una integración estándar con el ecosistema `transformers` que VLA no proporciona. No se dispone de datos de rendimiento comparativos entre ellos en la información disponible.

## Limitaciones y advertencias

- Modelo en entrenamiento activo: los pesos se reemplazan en cada release y no se conservan versiones anteriores, por lo que la reproducibilidad depende del tag del repositorio de GitHub (`v760` o posterior).
- No es compatible con `transformers`: requiere cargar los pesos mediante `vla.py` y el código del repositorio, lo que limita su integración en pipelines estándar.
- Solo inglés; no se documenta soporte multilingüe.
- Tamaño muy reducido (23,5 M de parámetros entrenados, 614,4 M tokens vistos): es esperable una calidad de generación limitada y un riesgo alto de alucinación y de incoherencia en textos largos, aunque no se publican evaluaciones que lo cuantifiquen.
- No se documentan sesgos específicos ni evaluaciones de seguridad; al entrenarse sobre fineweb-edu, hereda los sesgos y filtros de ese corpus.
- El contexto no es una ventana fija: la retención depende de memorias con ventana aprendida y de un estado de tamaño constante, lo que puede provocar pérdida de información a distancias largas sin un límite explícito documentado.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y con pesos que cambian con el tiempo; conviene fijar un tag concreto para producción.
- El objetivo declarado es servir de núcleo de un diseño VLA; no se documentan capacidades de visión, audio ni acción en estos pesos, por lo que no debe presentarse como un modelo VLA completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siliconperception/vla
- Repositorio de código: https://github.com/siliconperception/vla
- Código de la release v760: https://github.com/siliconperception/vla/tree/v760
- Especificación funcional: https://github.com/siliconperception/vla/blob/v760/docs/spec/README.md
- Métricas del entrenamiento: https://huggingface.co/siliconperception/vla/blob/main/metrics.json
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de la delta rule (Schmidhuber, 1991): https://arxiv.org/abs/2102.11174
- Paper de linear attention (Katharopoulos et al.): https://arxiv.org/abs/2006.16236
- Paper de DeltaNet (Yang et al.): https://arxiv.org/abs/2406.06484
- Paper de gated delta networks: https://arxiv.org/abs/2412.06464
- Paper de Mamba (SSM): https://arxiv.org/abs/2312.00752
- Paper de RetNet: https://arxiv.org/abs/2304.01373
- Paper de RWKV: https://arxiv.org/abs/2305.13048
- Paper de ResNet: https://arxiv.org/abs/1512.03385
- Paper de LayerNorm: https://arxiv.org/abs/1910.07467
- Paper de FlashAttention: https://arxiv.org/abs/2205.14135
- Paper de Griffin: https://arxiv.org/abs/2402.19427
- Paper de Hawk y Griffin (DeepMind): https://arxiv.org/abs/2403.07815
- Paper de Mamba-2: https://arxiv.org/abs/2405.21060
