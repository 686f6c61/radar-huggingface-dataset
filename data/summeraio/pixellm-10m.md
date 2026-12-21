# summerAIO/pixelLM-10M

## Resumen

pixelLM-10M es un modelo de lenguaje multilingüe experimental de 10,30 millones de parámetros desarrollado por summerAIO. Su rasgo diferencial es que prescinde por completo de un tokenizador de subpalabras: opera directamente sobre bytes UTF-8, empaquetados en parches de 6 bytes (dos "píxeles" RGB) que se procesan con una arquitectura Transformer causal jerárquica de pesos compartidos, inspirada en los DiT de generación de vídeo y en la representación de bytes RGB de PixelOmni.

El modelo combina un backbone global de 448 dimensiones (2 bloques aplicados en 12 bucles) con un decodificador local de 256 dimensiones (2 bloques en 3 bucles), lo que da 4 bloques distintos y 30 aplicaciones efectivas de bloque. La predicción se factoriza por canales R, G y B de forma condicional, y una máquina de estados finitos UTF-8 (RFC 3629) enmascara transiciones de byte inválidas durante la generación.

Es relevante como caso de estudio de investigación sobre modelos compactos sin tokenizador, representaciones multilingües a nivel de byte y profundidad recurrente mediante compartición de pesos. Con 393 descargas y 13 likes, es un checkpoint de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal jerárquico con pesos compartidos (global 448d + decodificador local 256d), inspirado en DiT de vídeo |
| Parametros totales | 10.300.547 (10,30M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 parches = 768 bytes UTF-8, incluyendo el prompt |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16 SafeTensors, ~20,6 MB) |
| Idiomas soportados | Inglés, japonés, chino, francés |
| Licencia | MIT |
| Formato de pesos | SafeTensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura procesa texto como bytes UTF-8 sin tokenizador. Seis embeddings de byte de 32 dimensiones se concatenan y proyectan a un vector de parche de 448 dimensiones. El backbone global procesa los parches desplazados con bloques Transformer compartidos: 2 bloques distintos aplicados en 12 bucles. La salida global se proyecta a 256 dimensiones y alimenta un decodificador local causal que usa el píxel precedente (incluido el último píxel del parche anterior), con 2 bloques distintos aplicados en 3 bucles. La predicción del siguiente píxel se factoriza como p(R,G,B|h) = p(R|h) × p(G|h,R) × p(B|h,R,G), donde R, G y B son posiciones consecutivas de byte, no colores. Ambos backbones usan self-attention causal, RoPE 1D, RMSNorm, normalización QK, SwiGLU y condicionamiento AdaLN-Zero por paso de bucle. Durante la generación, una máquina de estados finitos UTF-8 de ocho estados enmascara transiciones inválidas y solo permite EOS en frontera de carácter completo.

El entrenamiento reportado se realizó en una NVIDIA L4 en cuatro etapas, con 12.120 pasos de optimización totales: preentrenamiento (7.000 pasos) con FineWeb-Edu en inglés y Wikipedia en JA/ZH/FR, con pérdida EMA de 5,5917 a 1,7120; SFT supervisado (3.000 pasos) con Alpaca-Cleaned, Dolly-15k-JA, CoT aritmético y traducción EN/JA, pérdida EMA de 1,8391 a 1,3123; SFT en japonés (2.000 pasos) con Japanese Magpie SFT 100K, pérdida EMA de 2,0818 a 1,6052; y optimización de preferencias (120 pasos) con DPO a nivel de byte, margen de recompensa de 0,0000 a +0,0568.

## Capacidades

- Generación de texto causal a nivel de byte en inglés, japonés, chino y francés.
- Interfaz específica `generate_text(prompt, max_new_bytes, temperature, top_p)` en lugar del flujo estándar `generate()` basado en tokens.
- Decodificación greedy con temperature=0 y muestreo por núcleo (top_p=0,85 por defecto) con temperature positiva.
- Enmascaramiento UTF-8 por máquina de estados finitos que garantiza secuencias de byte válidas y EOS solo en frontera de carácter.
- No dispone de tool calling, function calling, soporte de agentes, modo de razonamiento explícito ni capacidades multimodales (visión, audio).
- El autor indica que los ejemplos de prompt multilingüe de la model card ilustran la interfaz y que sus salidas no han sido verificadas.

## Casos de uso

- Investigación sobre modelos sin tokenizador: permite comparar representaciones de byte frente a subpalabras en modelos de ~10M de parámetros, útil para estudiar cómo afecta la ausencia de vocabulario aprendido a la eficiencia y al multilingüismo.
- Estudio de profundidad recurrente con pesos compartidos: los 4 bloques distintos aplicados 30 veces permiten analizar el efecto de los bucles en la capacidad efectiva del modelo sin aumentar parámetros.
- Experimentos de tokenización multilingüe a nivel de byte: sirve como base para probar cómo un mismo modelo cubre inglés, japonés, chino y francés sin vocabulario específico por idioma.
- Prototipado educativo de pipelines de generación con restricciones de formato: la máquina de estados UTF-8 y el enmascaramiento de bytes son un ejemplo didáctico de decodificación restringida.
- Evaluación de DPO a nivel de byte: el checkpoint documenta una etapa de preferencias sobre bytes, útil como referencia metodológica para experimentos de alineamiento en modelos pequeños.
- Pruebas de integración en entornos con restricciones de memoria extrema: con ~20,6 MB en BF16, puede cargarse en CPU o en GPU de gama baja para validar flujos de inferencia personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas EMA de entrenamiento (por ejemplo, preentrenamiento de 5,5917 a 1,7120 y SFT de 1,8391 a 1,3123) y un margen de recompensa DPO de 0,0000 a +0,0568, que no son métricas comparables con benchmarks estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en BF16 ocupa ~20,6 MB; con activaciones y caché de contexto de 768 bytes, la huella es mínima (por debajo de 1 GB en la mayoría de configuraciones).
- GPU recomendadas: cualquier GPU con soporte BF16 (el autor usó una NVIDIA L4 para entrenar); también funciona en CPU en float32.
- Cabe en cualquier GPU de consumo, incluidas RTX 4090, RTX 3060 o incluso iGPU, y en CPU.
- Opciones de despliegue: el modelo requiere `trust_remote_code=True` y código de modelado personalizado (`modeling_smarter10m.py`); no usa `AutoTokenizer` ni `generate()` estándar, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin adaptación. La configuración registra Transformers 5.24.1 y la compatibilidad con otras versiones no está establecida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, se compara con alternativas de tamaño y enfoque análogos, sin datos de rendimiento:

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| pixelLM-10M | 10,30M | 768 bytes UTF-8 | Sin tokenizador, byte-level, Transformer con bucles | MIT |
| Modelos de ~10M con tokenizador (p. ej. TinyStories) | ~10M | Variable | Subpalabras con tokenizador aprendido | Variable |
| PixelOmni | No disponible | No disponible | Representación de bytes RGB (referencia citada por el autor) | No disponible |

La comparación de rendimiento con alternativas no está disponible.

## Limitaciones y advertencias

- Modelo experimental de investigación: el propio autor lo describe como tal, no como un modelo listo para producción.
- Contexto muy limitado: 768 bytes UTF-8 en total, incluyendo el prompt, lo que restringe drásticamente conversaciones multi-turno y documentos largos.
- Riesgo elevado de alucinación y de texto incoherente por el tamaño de 10,30M de parámetros y el entrenamiento acotado (12.120 pasos en una L4).
- Los ejemplos de la model card no tienen salidas verificadas; no hay evidencia publicada de calidad en los cuatro idiomas.
- Requiere `trust_remote_code=True` y revisión del código personalizado antes de ejecutarlo; la compatibilidad con versiones de Transformers distintas de 5.24.1 no está establecida.
- No soporta tool calling, agentes, visión ni audio.
- Licencia MIT: permite uso comercial, pero no hay garantías ni soporte asociados.
- Sesgos conocidos: no documentados; los datos de entrenamiento (FineWeb-Edu, Wikipedia, Alpaca, Dolly, Magpie) pueden introducir sesgos propios de esas fuentes.
- No es un modelo de generación de imagen o vídeo ni un checkpoint de difusión, pese a la inspiración en DiT de vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/summerAIO/pixelLM-10M
- Repositorio PixelOmni: https://github.com/Summer110622/PixelOmni
- Dataset Japanese Magpie SFT 100K: https://huggingface.co/datasets/alfredplpl/japanese-magpie-sft-100k
- Código de modelado personalizado: https://huggingface.co/summerAIO/pixelLM-10M/blob/main/modeling_smarter10m.py
- Diagrama de arquitectura: https://huggingface.co/summerAIO/pixelLM-10M/blob/main/architecture.png
