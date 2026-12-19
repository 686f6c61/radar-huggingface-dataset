# SutanshuRaj/Fulki-1.2B-32K-HighLR

## Resumen

Fulki-1.2B-32K-HighLR es un checkpoint de investigación de un modelo de lenguaje decoder-only de 1.185.355.136 parámetros (aproximadamente 1,2B) desarrollado por SutanshuRaj. Se trata de la variante con semilla 3 de un diseño híbrido denominado 3:1-NoPE, entrenado con una ventana de contexto de 32K tokens y una tasa de aprendizaje máxima de 2e-3. Forma pareja emparejada con Fulki-1.2B-32K-FullAttn-RoPE: misma semilla, misma receta y mismos datos, pero con atención híbrida y sin codificación posicional en las capas globales, reduciendo la caché KV al 25,6 % respecto a la variante de atención completa con RoPE.

El modelo emplea 24 capas, anchura 2.048, atención de consultas agrupadas (16 cabezas de consulta y 4 grupos de clave-valor), tokenizador GPT-2 (vocabulario de 50.304) y una convolución causal de 4 taps sobre consultas, claves y valores en las capas 0 a 7. Su relevancia radica en que sirve como pieza experimental para estudiar si las capas globales sin codificación posicional permiten mantener el rendimiento en contexto largo con una fracción reducida de la caché KV, un problema de coste de memoria crítico en despliegues de contexto extendido.

No es un modelo ajustado para chat ni instrucciones: es una base de investigación publicada bajo licencia Apache 2.0, con pesos en safetensors y código propio que no depende de la librería `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, híbrido 3:1 con capas globales sin codificación posicional (NoPE); GQA con 16 cabezas de consulta y 4 grupos KV; convolución causal de 4 taps en Q, K y V en capas 0-7 |
| Parámetros totales | 1.185.355.136 (1,2B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.000 tokens (entrenado y evaluado hasta 32K) |
| Tipos de cuantización | No disponible (el repo distribuye pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (pesos y código); los datos de entrenamiento conservan sus propios términos |
| Formato de pesos | `model.safetensors` (4,7 GB de tamaño de repo) |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 24 capas con anchura 2.048 y atención de consultas agrupadas (16 cabezas de consulta, 4 grupos de clave-valor). La innovación central es el diseño híbrido 3:1-NoPE: una proporción de 3 capas con atención local frente a 1 capa global, y estas capas globales operan sin codificación posicional (NoPE). Adicionalmente, las capas 0 a 7 incorporan una convolución causal de 4 taps sobre consultas, claves y valores. El entrenamiento aplica enmascaramiento por documento, de modo que la atención no cruza el token de fin de texto (50256).

El preentrenamiento se realizó sobre FineWeb-Edu con 24.000 millones de tokens a contexto de 8K, tasa de aprendizaje máxima de 2e-3 y 45.777 pasos de 524.288 tokens cada uno. La extensión a 32K consumió 1.500 millones de tokens de una mezcla derivada de ProLong: 30 % código, 30 % libros, 3 % libros de texto y 37 % documentos cortos de FineWeb-Edu, con tasa de aprendizaje de 3e-4 durante 2.862 pasos. La configuración define una base RoPE de 500K para las capas de atención completa, aunque no tiene efecto en este checkpoint porque esas capas no usan codificación posicional. La semilla 3 afecta únicamente a la inicialización; el orden de los datos es fijo.

## Capacidades

- Generación de texto autoregresiva en inglés, con contexto de hasta 32K tokens.
- Modelado de lenguaje base: no está ajustado para instrucciones ni para conversación.
- Razonamiento de contexto largo y recuperación de información evaluada mediante ranking (las pruebas de generación de contexto largo quedan por debajo del umbral a este tamaño).
- Tarea de copia (copy) a 30K tokens con pérdida de 0,374, frente a 0,550 de la variante GQA sin escalado en tiempo de prueba.
- Capacidad de procesamiento por documento gracias al enmascaramiento de atención y al token de fin de texto como separador.
- No dispone de soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre eficiencia de caché KV: el modelo permite comparar directamente el coste de memoria de un híbrido 3:1-NoPE (25,6 % de la caché KV) frente a una atención completa con RoPE, con la misma semilla, receta y datos, para validar hipótesis sobre codificación posicional en contexto largo.
- Experimentos de contexto extendido en laboratorio: con 32K tokens de ventana y entrenamiento específico de extensión, sirve para estudiar degradación de perplejidad y pérdida de copia a longitudes de 8K a 32K.
- Evaluación de baselines justos: al estar emparejado con Fulki-1.2B-32K-FullAttn-RoPE, se usa como control en estudios que comparan arquitecturas híbridas frente a atención completa.
- Prototipado de modelos pequeños en inglés: 1,2B parámetros permiten iterar en una sola GPU consumer con pesos en float32 o cuantizados, útil para pruebas de preentrenamiento y ablaciones de receta.
- Generación de texto de dominio general en inglés sobre documentos largos, siempre que se anteponga el token 50256 al inicio de cada documento para respetar el enmascaramiento de atención.
- Estudio de la convolución causal de 4 taps en capas tempranas: el checkpoint permite analizar el efecto de este componente sobre tareas de copia y modelado local.

## Benchmarks y rendimiento

| Métrica | Fulki-1.2B-32K-HighLR | GQA (referencia emparejada) |
|---|---|---|
| Pérdida de validación final a 32K | 1,4995 | 1,5008 |
| Pérdida en libros held-out | 2,657 | 2,663 |
| Pérdida FineWeb-Edu a 8K tras extensión | 2,4894 | 2,4938 |
| Precisión en cinco tareas (normalizada por longitud) | 49,06 | 47,88 |
| Pérdida de copia a 30K (sin escalado en test) | 0,374 | 0,550 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,2B parámetros, aproximadamente 4,7 GB en float32 (tamaño del repo), unos 2,4 GB en float16/bfloat16 y alrededor de 0,7-1,2 GB en cuantizaciones de 4-8 bits, más la caché KV correspondiente al contexto utilizado.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para float16 a contexto moderado; para contexto completo de 32K conviene disponer de 16 GB o más. Modelos como RTX 4090, A100 o H100 son suficientes con holgura; también cabe en GPUs consumer de gama media (RTX 3060 12 GB, RTX 4070) en cuantización.
- Cabe en GPU consumer: sí, en float16 o cuantizado, con margen para contexto largo en tarjetas de 12-16 GB.
- Opciones de despliegue: el modelo no es un modelo de `transformers`; se carga con el script `load.py` del repositorio usando solo `torch` y `safetensors`, más `huggingface_hub` para la descarga y `tiktoken` para el tokenizador GPT-2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fulki-1.2B-32K-HighLR | 1,2B | 32K | Pérdida val. 1,4995 a 32K; 49,06 en cinco tareas | Apache 2.0 | Hugging Face (repo propio, sin `transformers`) |
| Fulki-1.2B-32K-FullAttn-RoPE | 1,2B | 32K | Pérdida val. 1,5008 a 32K; 47,88 en cinco tareas (referencia GQA) | Apache 2.0 | Hugging Face |
| Alternativas de 1-2B en inglés | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es la pareja emparejada del mismo estudio; no se han proporcionado datos de modelos externos comparables.

## Limitaciones y advertencias

- Checkpoint de investigación: es un modelo base, no ajustado para chat ni instrucciones; no debe usarse directamente en aplicaciones conversacionales sin ajuste posterior.
- Entrenado y probado hasta 32K tokens; no hay garantía de comportamiento más allá de esa longitud.
- Parte del texto held-out y de relleno también aparece en el flujo de entrenamiento; los autores indican que repetir las pruebas de copia con relleno limpio no cambió ninguna lectura registrada a 350M.
- La semilla solo varía la inicialización; el orden de los datos es fijo, lo que limita la variabilidad entre ejecuciones.
- Los benchmarks de contexto largo puntuados por generación quedan por debajo del umbral a este tamaño; la recuperación se evalúa mediante ranking.
- Nivel de evidencia: resultado secundario reportado. Con tasa de aprendizaje 2e-3 este diseño divergió en 2 de 4 ejecuciones a 1,2B, por lo que la comparación confirmatoria del artículo usa las repeticiones con 1e-3. Este par es una ilustración de una sola semilla, no esa comparación.
- La configuración almacenada en el checkpoint no registra la semilla; la semilla 3 se deduce de la carpeta de ejecución y sus marcas de tiempo.
- Licencia Apache 2.0 para pesos y código, pero los datos de entrenamiento (FineWeb-Edu y la mezcla derivada de ProLong con libros, código y libros de texto) conservan sus propios términos, que deben revisarse para uso comercial.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo base pequeño, la generación libre puede ser incoherente sin ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/SutanshuRaj/Fulki-1.2B-32K-HighLR
- Cita del estudio (preprint en preparación): Raj, Sutanshu Saksena (2026), "What Fair Baselines Do to Long-Context Claims: Position-Free Global Layers in KV-Cache Hybrids".
- Repositorio de datos de entrenamiento citado: FineWeb-Edu (no se proporciona URL en la información disponible).
- Mezcla de extensión citada: ProLong (no se proporciona URL en la información disponible).
