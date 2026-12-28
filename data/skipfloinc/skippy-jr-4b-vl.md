# SkipFloInc/Skippy-Jr-4B-VL

## Resumen

Skippy-Jr-4B-VL es un modelo multimodal de vision-lenguaje (image-text-to-text) desarrollado por SkipFlo Inc., un equipo independiente de ingenieria de IA con sede en Estados Unidos. Se trata de un modelo unificado de 4,85 mil millones de parametros que combina un backbone de lenguaje de 4,37B con arquitectura de transformador recurrent de profundidad elastica, un codificador visual de 0,41B con 2D-RoPE y un puente visual `h_in` de aproximadamente 40M de parametros entrenable.

Su innovacion principal es la profundidad elastica: los mismos pesos permiten escalar la profundidad efectiva de razonamiento en tiempo de inferencia entre 56 capas (K=1) y 128 capas (K=4), mediante un nucleo recurrente compartido de 24 subcapas que se recorre K veces. Ademas, inyecta las representaciones visuales directamente en el ancla persistente `h_in` del bucle, de modo que cada pasada de razonamiento puede revisitar la imagen. Incluye una ventana de contexto nativa de 262.144 tokens.

Es relevante ahora porque demuestra que un modelo de aproximadamente 4B puede alcanzar resultados de nivel olimpiada (96,7% en AIME 2025 con K=4) sin aumentar parametros, y porque se publica con pesos abiertos bajo OpenMDW-1.1 y codigo PyTorch autonomo, orientado a investigadores y equipos de IA en el borde que trabajan con una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de 56 subcapas: atencion lineal (3-Householder Gated DeltaProduct), atencion completa Grouped-Query y MLP `relu²`, con nucleo recurrente compartido de 24 subcapas |
| Parametros totales | 4.850.222.384 (4,85B): 4,37B LLM recurrente + 0,41B codificador visual 2D-RoPE + ~40M puente visual `h_in` |
| Parametros activos | No es MoE; profundidad efectiva variable D_eff(K) = 32 + 24K (56L, 80L, 104L, 128L) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | BF16, INT8 solo de pesos (W8A16, `int8_per_channel_weight_only`); no usar W8A8 FP8 dinamico en MLP `relu²` |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW-1.1 (licencia `other` en el Hub) |
| Formato de pesos | Safetensors (repo de 9,7 GB) |

## Arquitectura y entrenamiento

El modelo se organiza en tres bloques sobre 56 subcapas con 23 GDP (Gated DeltaProduct), 8 de atencion completa y 25 MLP `relu²`. El bloque de entrada `I` (L0-L13, 14 subcapas) construye el ancla multimodal persistente `h_in`. El nucleo recurrente compartido `R_θ` (L14-L37, 24 subcapas) se ejecuta K veces con acondicionamiento de bucle de 384 canales (`τ_i = i/K`, `κ = K/4`). El bloque de lectura `O` (L38-L55, 18 subcapas) realiza la lectura simbolica, cientifica y de codigo antes del head de lenguaje.

En cada iteracion del bucle se aplica una suma de ancla multimodal (`s̃_i = s_{i-1} + h_in`), una entrada condicionada con FiLM pre-norm y una revision de estado adaptativa (Adaptive-Delta). El codificador visual es un tower de 27 capas con 2D-RoPE de resolucion dinamica, empalmado directamente en `h_in` con un 0,00% de deriva del backbone de lenguaje. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con profundidad escalable en inferencia (K de 1 a 4).
- Razonamiento matematico avanzado: resultados de nivel olimpiada en AIME, HMMT y MATH-500.
- Generacion de codigo (EvalPlus MBPP+).
- Vision-lenguaje: grounding de escenas generales mediante el tower visual y el puente `h_in`.
- Razonamiento simbolico y cientifico en el bloque de lectura.
- Soporte multilingue limitado al ingles.
- Routing de bucle por peticion (`K ∈ {1, 2, 3, 4}`) y routing automatico intrínseco `Auto-K*` (excursion Loop-1).
- Capacidad de ajuste fino del puente visual (`model.visual_bridge`) manteniendo el backbone de lenguaje congelado.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Razonamiento matematico avanzado: con K=4 el modelo alcanza 96,7% en AIME 2025, adecuado para tutoria o resolucion de problemas olimpiada sin GPU de gran porte.
- Generacion de codigo: con 79,4% en EvalPlus MBPP+ (K=4) y 256K de contexto, puede asistir en tareas de programacion de largo alcance que requieran revisar ficheros extensos.
- Analisis de documentos largos con imagenes: la ventana de 262.144 tokens permite procesar informes extensos con graficos o figuras incrustadas en una sola pasada.
- Investigacion en profundidad elastica: banco de pruebas para estudiar el comercio entre coste de inferencia (K bajo) y precision (K alto) con los mismos pesos.
- Grounding de escenas generales: descripcion y respuesta a preguntas sobre imagenes cotidianas con el puente visual preentrenado.
- Ajuste fino visual en dominios especificos: el diseno permite entrenar solo `model.visual_bridge` (~40M) para OCR denso, graficos, imagenes medicas o diagramas cientificos con el backbone congelado.
- Despliegue en una sola GPU: al ser de 4,85B y ofrecer INT8 W8A16, encaja en escenarios de IA en el borde y prototipado individual.

## Benchmarks y rendimiento

Los resultados publicados corresponden al backbone de lenguaje de 4,37B en BF16 con contexto nativo de 256K, sin herramientas externas, `presence_penalty=0.0` y `repetition_penalty=1.0`.

| Benchmark | K=1 (56L) | K=4 (128L) | Notas |
|---|---:|---:|---|
| AIME 2025 | 46,7% | 96,7% | 29/30, T=0,6 |
| AIME 2026 | — | 96,7% | 29/30, T=1,0 |
| GPQA Diamond | 63,1% | 75,8% | 150/198 (K=4, T=0,6); 125/198 (K=1, T=1,0) |
| MATH-500 | 85,0% | 87,8% | 439/500, T=0,6 (Auto-K*: 87,4%) |
| HMMT Feb 2025 | 33,3% | 83,3% | 25/30, T=0,7 |
| EvalPlus MBPP+ | 74,3% | 79,4% | 300/378, T=0,6 |

No se han publicado resultados de benchmarks especificos de la variante multimodal ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,7 GB en BF16 para los pesos (tamano del repo); en INT8 solo de pesos (W8A16) se reduce hacia la mitad mas los activadores en BF16.
- GPU recomendadas: el autor no publica lista de GPU; por tamano encaja en GPU de 24 GB como RTX 4090 o A10G en BF16, y en GPU de 16 GB con INT8 de pesos.
- Cabe en GPU de consumo: si, en modelos con 16-24 GB de VRAM segun cuantizacion.
- Opciones de despliegue: el autor recomienda BF16 o INT8 W8A16 y menciona que los pesos texte-only BF16 de 8,2 GB se sirven en vLLM (`SkipFloInc/Skippy-Jr-4B`); para la variante VL se proporciona codigo PyTorch autonomo. Otras opciones como llama.cpp u Ollama no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles; el coste de inferencia crece con K al ejecutar el nucleo recurrente K veces.
- Advertencia de cuantizacion: no usar W8A8 FP8 dinamico sobre los MLP `relu²`.

## Comparativa con modelos similares

No se han incluido modelos comparables en la informacion proporcionada; los datos de la model card no ofrecen alternativas de la misma categoria ni tablas comparativas frontales.

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Skippy-Jr-4B-VL | Hibrida recurrente elastica (D_eff 56-128L) + vision | 262.144 | OpenMDW-1.1 | Hugging Face (`SkipFloInc/Skippy-Jr-4B-VL`) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: el autor no documenta evaluaciones de sesgo; el modelo esta entrenado solo en ingles.
- Alucinacion: no hay datos de tasas de alucinacion; en modalidad visual el puente `h_in` es "starter" y solo alineado para grounding general de escenas, no para OCR denso, graficos, imagenes medicas ni diagramas cientificos sin ajuste fino.
- Sensibilidad de muestreo: aplicar `presence_penalty` distinto de cero (0,10-0,25) o eliminar tokens especiales antes de la extraccion de la etiqueta think degrada el razonamiento olimpiada de largo alcance en mas de 15 puntos.
- Licencia: OpenMDW-1.1 es una licencia `other`; hay que revisar `LICENSE` y `NOTICE` del repositorio para confirmar condiciones de uso comercial.
- Cabeza/multimodalidad: los benchmarks publicados son del backbone de lenguaje; el rendimiento de la variante VL no viene cuantificado.
- Profundidad elastica: K alto multiplica el coste de inferencia y la latencia, aunque no los parametros.
- Contexto de 256K: el coste de atencion completa en las subcapas de atencion total crece con la longitud; no hay mediciones de throughput publicadas.

## Enlaces

- [Hugging Face: SkipFloInc/Skippy-Jr-4B-VL](https://huggingface.co/SkipFloInc/Skippy-Jr-4B-VL)
- [Sitio web: skipflo.com](https://skipflo.com)
- Variante texte-only de referencia en la model card: `SkipFloInc/Skippy-Jr-4B` (pesos BF16 de 8,2 GB para vLLM)
- Papers, repositorios y demos: no disponibles en la informacion proporcionada.
