# reaperdoesntknow/DiscoverLM-70M

## Resumen

DiscoverLM-70M es un modelo de lenguaje causal de 69,1 millones de parámetros desarrollado por el usuario reaperdoesntknow y publicado en Hugging Face. Su rasgo diferencial es la arquitectura Mixture-of-Attentions (MoA), que sustituye el producto escalar Q·Kᵀ habitual por una distancia de Mahalanobis diagonal aprendida y regularizada para satisfacer la desigualdad triangular, de modo que los pesos de atención reflejan proximidad geométrica real. Se distribuye con la librería transformers, pesos en safetensors y una licencia CC.

El modelo combina cuatro rutas de atención en paralelo (convolución local, atención métrica global de 64 cabezas, mezcla de canales con puertas y atención métrica multi-query) seleccionadas por un router top-2 por token, junto con un HyperFFN de tres ramas (SwiGLU, convolución causal y cuello de botella de bajo rango) y un LM head que también aplica una mezcla de atenciones antes de proyectar a un vocabulario de 48.000 tokens. Su contexto máximo de entrenamiento es de 1.024 tokens.

Es relevante como experimento de investigación sobre geometría en mecanismos de atención, no como modelo de producción: el entrenamiento es muy corto (512 pasos, 262.144 tokens vistos, 8 épocas) sobre tres datasets de instrucciones y razonamiento, y solo cubre inglés. Aun así, resulta interesante para quienes exploran alternativas al dot-product attention y arquitecturas híbridas con routing disperso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Attentions (MoA) y HyperFFN, 4 bloques MoA |
| Parametros totales | 69.130.608 (69,1M) |
| Parametros activos | No es MoE denso; el routing top-2 de 4 rutas de atención y del HyperFFN es disperso por token, pero no se publica el recuento de parámetros activos |
| Longitud de contexto | 1.024 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; el repo ocupa 0,6 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | cc (Creative Commons, sin versión especificada en los metadatos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se organiza en cuatro bloques MoA. Cada bloque ejecuta en paralelo cuatro caminos: una convolución local depthwise, atención métrica multi-cabeza completa (64 cabezas con espacio de cabeza de 8 dimensiones y escalado diagonal propio), mezcla de canales con puertas y atención métrica multi-query (64 queries). Un router aprendido selecciona las dos rutas principales por posición de token, y unas puertas de características escalan la salida de cada ruta antes de combinarlas con conexión residual y DropPath. La atención métrica calcula distancia de Mahalanobis negativa al cuadrado con origen de bola aprendible y radio adaptativo que enmascara pares fuera de la bola antes del softmax; la desigualdad triangular se impone mediante un regularizador sobre tripletas aleatorias (λ=0,01, 64 muestras por lote). El positional encoding es BlackHoleRoPE, con perturbaciones de fase aprendidas desde una base de Fourier compacta y compuertas de energía acotadas en [0,5, 2,0] sobre las amplitudes de V. El HyperFFN tiene tres ramas (SwiGLU, convolución causal depthwise separable y cuello de botella de bajo rango con puertas) también con selección top-2. El LM head aplica su propia mezcla de atenciones de 32 cabezas (head_dim=16), seguida de una transformación SwiGLU y proyección con pesos atados al embedding de entrada.

El reparto de parámetros es: embedding de tokens atado 24,6M (35,5 %), bloques MoA 28,9M (41,8 %), HyperFFN compartido 4,2M (6,1 %), MoA LM head 10,8M (15,6 %) y RoPE más normalizaciones 0,6M (0,9 %). El entrenamiento se realizó con AdamW, tasa de aprendizaje 3e-4 con decaimiento coseno hasta 0, batch size 4, 512 pasos, 8 épocas y precisión fp32 sobre una NVIDIA H100 (Colab). Los datos son tres datasets de Hugging Face: nohurry/Opus-4.6-Reasoning-3000x-filtered (razonamiento multi-paso), openbmb/UltraData-Math (matemáticas) y yahma/alpaca-cleaned (seguimiento de instrucciones general). No se menciona RLHF ni DPO; el tag trl/sft indica ajuste supervisado. Se vieron 262.144 tokens en total. La pérdida media bajó de 2,887 en la época 1 a 1,014 en la época 8, con precisión de token del 59,2 % al 80,8 %; el mejor paso individual fue el 393, con pérdida 0,599 y precisión de token del 88,4 %.

## Capacidades

- Generación de texto causal en inglés con vocabulario propio de 48.000 tokens.
- Razonamiento multi-paso y resolución de problemas matemáticos, al haber sido ajustado sobre Opus-4.6-Reasoning-3000x-filtered y UltraData-Math.
- Seguimiento de instrucciones generales gracias a alpaca-cleaned.
- Routing disperso por token (top-2 de 4 rutas) que permite que cada posición seleccione combinaciones distintas de atención local, global, de canal y multi-query.
- Atención con poda por bola métrica, que introduce dispersión estructural más allá de la máscara causal.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible) y con la librería transformers.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Investigación sobre mecanismos de atención geométricos: el modelo sirve como banco de pruebas para medir si la regularización de la desigualdad triangular en la atención métrica mejora la estabilidad del routing y la calidad de la representación frente a un transformer estándar de tamaño comparable.
- Experimentos académicos de bajo coste: con 69M de parámetros y pesos de 0,6 GB, se puede entrenar y evaluar en una sola GPU consumer o en una H100 de Colab, lo que facilita reproducir ablaciones sobre BlackHoleRoPE, HyperFFN o el LM head con MoA.
- Generación de texto corto en inglés para prototipos: respuestas de instrucciones sencillas en contextos de hasta 1.024 tokens, adecuadas para demos locales con transformers.
- Estudio de routing disperso: al registrar qué rutas selecciona el router top-2 por token, se puede analizar cómo se especializan la convolución local, la atención global, la mezcla de canales y la atención multi-query en distintos tipos de token.
- Comparación de positional encodings: BlackHoleRoPE con fases aprendidas y compuertas de energía acotadas permite comparar frente a RoPE estándar en tareas de modelado de lenguaje corto.
- Base para ajuste fino ligero en dominios ingleses acotados: al ser un modelo pequeño con licencia CC, se puede partir de él para SFT en tareas específicas de instrucciones o matemáticas básicas, siempre que el contexto no supere 1.024 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye métricas de entrenamiento:

| Epoca | Perdida media | Perdida minima | Desviacion tipica | Precision de token |
|---|---|---|---|---|
| 1 | 2,887 | 2,285 | 0,291 | 59,2 % |
| 2 | 2,324 | 1,651 | 0,259 | 63,4 % |
| 3 | 1,931 | 1,232 | 0,211 | 68,4 % |
| 4 | 1,616 | 1,012 | 0,201 | 74,4 % |
| 5 | 1,432 | 0,954 | 0,169 | 77,0 % |
| 6 | 1,211 | 0,677 | 0,180 | 79,0 % |
| 7 | 1,075 | 0,599 | 0,151 | 80,1 % |
| 8 | 1,014 | 0,718 | 0,142 | 80,8 % |

Mejor paso individual: paso 393, pérdida 0,599, precisión de token 88,4 %. No hay resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los 69,1M de parámetros ocupan aproximadamente 276 MB, más la caché KV y el overhead de activaciones; en fp16/bf16, unos 138 MB. Con cuantización de 8 bits o 4 bits (si se convierte a GGUF, no publicado por el autor) bajaría por debajo de 100 MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el entrenamiento se hizo en una NVIDIA H100, pero la inferencia cabe en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, holgadamente, incluso en GPUs de gama de entrada.
- Opciones de despliegue: transformers (librería declarada), endpoints de Hugging Face (tag endpoints_compatible). No se documentan soportes específicos de vLLM, llama.cpp, Ollama o TGI; al tratarse de una arquitectura MoA personalizada con atención métrica, la compatibilidad con motores de inferencia optimizados no está garantizada y requeriría implementación custom.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales frente a modelos pequeños de la misma categoría:

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiscoverLM-70M | 69,1M | 1.024 | MoA (atención métrica) + HyperFFN | cc | Hugging Face (transformers) |
| GPT-2 small | 124M | 1.024 | Transformer con RoPE/posicional aprendido | MIT | Hugging Face, ampliamente soportado |
| SmolLM2-135M | 135M | 8.192 | Transformer estándar | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer estándar | Apache 2.0 | Hugging Face, amplio soporte |

DiscoverLM-70M es el más pequeño de la lista y el único con atención métrica regularizada por desigualdad triangular, pero también el de contexto más corto y el que carece de benchmarks públicos y de soporte en motores de inferencia optimizados.

## Limitaciones y advertencias

- Entrenamiento muy limitado: 512 pasos y 262.144 tokens vistos, lo que implica un modelo de juguete con calidad de generación baja fuera de los dominios vistos.
- Sesgos conocidos: no se documentan análisis de sesgo; los datasets de origen (alpaca-cleaned, UltraData-Math, Opus-4.6-Reasoning) pueden introducir sesgos propios de sus fuentes.
- Riesgo de alucinación: alto, dado el reducido volumen de datos y el tamaño del modelo; no debe usarse para respuestas factuales sin verificación.
- Limitaciones de contexto: máximo de 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitaciones de idioma: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: la licencia se declara como "cc" sin versión ni condiciones concretas; antes de uso comercial conviene consultar los términos exactos en el repositorio.
- Caveat de producción: la arquitectura MoA con atención métrica, BlackHoleRoPE y LM head con mezcla de atenciones no es estándar, por lo que puede no ser compatible con kernels optimizados, cuantización estándar ni motores como vLLM o llama.cpp sin trabajo adicional.
- El repositorio no incluye resultados de benchmarks ni evaluación independiente; las métricas de entrenamiento no son comparables con evaluaciones de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DiscoverLM-70M
- Dataset de razonamiento: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset de matemáticas: https://huggingface.co/datasets/openbmb/UltraData-Math
- Dataset de instrucciones: https://huggingface.co/datasets/yahma/alpaca-cleaned
