# SutanshuRaj/Fulki-1.2B-32K-FullAttn-RoPE

## Resumen

Fulki-1.2B-32K-FullAttn-RoPE es un checkpoint de investigación de 1.185.355.232 parámetros (aproximadamente 1,2B) desarrollado por SutanshuRaj. Se trata de un modelo de lenguaje decoder-only de tipo transformer con atención de consultas agrupadas (GQA) y RoPE en todas las capas, entrenado como línea base de caché completa (full-cache) dentro de un estudio sobre híbridos de caché KV y capas globales sin posición.

El modelo se preentrenó con FineWeb-Edu (24B tokens a 8K de contexto, learning rate pico 2e-3) y posteriormente se extendió a 32K tokens con 1,5B tokens de una mezcla derivada de ProLong (30% código, 30% libros, 3% libros de texto, 37% documentos cortos de FineWeb-Edu), elevando la base RoPE a 500K en las capas de atención completa. Es el socio emparejado de `Fulki-1.2B-32K-HighLR` (misma semilla, receta y datos).

Su relevancia es metodológica: sirve como referencia reproducible para evaluar afirmaciones sobre contexto largo y para comparar estrategias de posición (RoPE completo frente a híbridos NoPE/RoPE). No es un modelo para producción ni está ajustado para chat o instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA (16 cabezas de consulta, 4 grupos clave-valor), 24 capas, anchura 2.048, RoPE en todas las capas |
| Parametros totales | 1.185.355.232 (aproximadamente 1,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens (entrenado y probado hasta 32K) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (pesos y código); los datos de entrenamiento conservan sus propios términos |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json`, código del modelo y `load.py`; no es un modelo de `transformers` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 24 capas con anchura 2.048 y atención de consultas agrupadas (16 cabezas de consulta y 4 grupos clave-valor). Incorpora entrenamiento con máscara de documento (la atención no cruza el token de fin de texto, 50256) y una convolución causal de 4 taps sobre consultas, claves y valores en las capas 0 a 7. El tokenizador es GPT-2, con vocabulario de 50.304 entradas.

El preentrenamiento usó FineWeb-Edu con 24B tokens a 8K de contexto, learning rate pico de 2e-3 y 45.777 pasos de 524.288 tokens. La extensión a 32K consumió 1,5B tokens de una mezcla derivada de ProLong (30% código, 30% libros, 3% libros de texto, 37% documentos cortos de FineWeb-Edu) con learning rate de 3e-4 y 2.862 pasos, elevando la base RoPE a 500K en las capas de atención completa. La semilla 3 afecta únicamente a la inicialización; el orden de los datos es fijo. El checkpoint es un resultado lateral del estudio, no la comparación confirmatoria de 1,2B (que usa las repeticiones con learning rate 1e-3).

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (sin ajuste de instrucciones).
- Modelado de contexto largo hasta 32K tokens con caché completa y RoPE en todas las capas.
- Tareas de copia y recuperación de información a larga distancia (evaluadas mediante ranking, no mediante generación puntuada).
- Razonamiento y matemáticas: no documentado de forma específica en la información disponible.
- Generación de código: no documentado como capacidad; el código aparece solo como componente del dataset de extensión (30%).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no dispone de modo thinking, visión ni audio; el uso previsto es como línea base de investigación.

## Casos de uso

- Investigación sobre contexto largo: el modelo actúa como línea base full-cache RoPE para comparar frente a híbridos NoPE/RoPE en experimentos de longitud de contexto y posición.
- Reproducción de experimentos de escalado de posición: permite aplicar escalado de posición en tiempo de inferencia (test-time position scaling) y medir su efecto en tareas de copia a 30K tokens.
- Evaluación de recuperación por ranking: adecuado para probar métodos de ranking de pasajes en documentos largos, dado que los benchmarks generativos de contexto largo están por debajo del umbral a este tamaño.
- Estudio de arquitecturas GQA y convoluciones causales: sirve para analizar el efecto de la convolución de 4 taps en las capas 0-7 sobre el modelado local.
- Docencia y formación: ejemplo compacto (1,2B) y reproducible de entrenamiento con máscara de documento y extensión de contexto con mezcla tipo ProLong.
- Referencia para ablaciones de semilla y learning rate: al ser un resultado lateral emparejado con `Fulki-1.2B-32K-HighLR`, permite aislar el efecto del learning rate con datos y receta idénticos.
- Punto de partida para fine-tuning: al ser un modelo base en inglés con licencia Apache 2.0, puede servir como inicialización para tareas downstream, aunque no está optimizado para instrucciones.

## Benchmarks y rendimiento

| Metrica | Fulki-1.2B-32K-FullAttn-RoPE | 3:1-NoPE (referencia del estudio) |
|---|---|---|
| Pérdida de validación final a 32K | 1,5008 | 1,4995 |
| Pérdida en libros held-out | 2,663 | 2,657 |
| Pérdida FineWeb-Edu a 8K tras extensión | 2,4938 | 2,4894 |
| Precisión en cinco tareas (normalizada por longitud) | 47,88 | 49,06 |
| Pérdida de copia a 30K (sin escalado en test-time) | 0,550 | 0,374 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que los benchmarks generativos de contexto largo están por debajo del umbral a este tamaño y que la recuperación se puntúa por ranking.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 4,7 GB solo para pesos (1.185.355.232 parámetros × 4 bytes), más activaciones y caché KV; el repo ocupa 4,7 GB.
- En float16/bfloat16: aproximadamente 2,4 GB de pesos, más caché KV para 32K tokens.
- Caché KV: con GQA de 4 grupos clave-valor, 24 capas y dimensión de cabeza derivada de anchura 2.048 y 16 cabezas (128 por cabeza), la caché crece de forma lineal con la longitud; a 32K tokens es el factor dominante de memoria.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, cabe en GPU de consumo con 8 GB o más en float16, y en GPU de datacenter (A100, H100) para experimentos con lotes grandes y contexto completo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en precisión reducida; no se documentan mediciones.
- Opciones de despliegue: carga nativa con `torch` y `safetensors` mediante `load.py` (no es un modelo de `transformers`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulki-1.2B-32K-FullAttn-RoPE | 1,2B | 32K | Pérdida val. 32K: 1,5008; cinco tareas: 47,88 | Apache 2.0 | Hugging Face (0 descargas) |
| Fulki-1.2B-32K-HighLR | 1,2B (misma receta) | 32K | No disponible en la información | Apache 2.0 (según el estudio) | Hugging Face (socio emparejado) |
| 3:1-NoPE (referencia del estudio) | 1,2B (comparación) | 32K | Pérdida val. 32K: 1,4995; cinco tareas: 49,06 | No disponible | No disponible |

No se dispone de comparación con modelos de terceros de tamaño similar (por ejemplo, familias de 1B-2B) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación: modelo base, sin ajuste para chat ni instrucciones.
- Entrenado y probado hasta 32K tokens; no se garantiza comportamiento más allá de esa longitud.
- Solo inglés; no se declara soporte multilingüe.
- Parte del texto held-out y de relleno aparece también en el flujo de entrenamiento; el autor indica que repetir las pruebas de copia con relleno limpio no cambió ninguna lectura registrada a 350M.
- La semilla 3 varía solo la inicialización; el orden de datos es fijo, lo que limita la variabilidad entre semillas.
- Los benchmarks generativos de contexto largo están por debajo del umbral a este tamaño; la recuperación se evalúa por ranking.
- Nivel de evidencia: resultado lateral reportado; la comparación confirmatoria de 1,2B del estudio usa las repeticiones con learning rate 1e-3, no este par.
- La configuración almacenada en el checkpoint no registra la semilla; la atribución a la semilla 3 se basa en la carpeta de ejecución y sus marcas de tiempo.
- Licencia Apache 2.0 para pesos y código, pero los datos de entrenamiento (FineWeb-Edu y mezcla derivada de ProLong con libros, código y libros de texto) conservan sus propios términos, lo que puede afectar a usos comerciales.
- No es un modelo de `transformers`: requiere cargar el código incluido y una dependencia adicional para el tokenizador GPT-2 (`tiktoken`).
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo base sin alineación, es esperable en generación libre.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Fulki-1.2B-32K-FullAttn-RoPE
- Cita del estudio (preprint en preparación): Raj, Sutanshu Saksena (2026), "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids"
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
