# Szarywilk/SAPIO-GOLABKI-10M

## Resumen

SAPIO-GOLABKI-10M es un modelo de lenguaje de 10.170.880 parametros desarrollado por Szarywilk (Filip Majchrzak) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de tipo Llama (`LlamaForCausalLM`) entrenado desde cero sobre 5.001.216 tokens del dataset Cosmopedia, con una ventana de contexto de 256 tokens y un vocabulario propio de 512 tokens byte-level BPE.

El modelo no pretende ser un generador de texto util: es una herramienta de investigacion disenada para probar el marcador E = S / (P × T) del SLM Efficiency Leaderboard en la clase de menos de 50 millones de parametros. Su entrenamiento completo se realizo en 24 minutos sobre una CPU de 4 nucleos, lo que lo convierte en un caso extremo de eficiencia en entrenamiento.

Su relevancia actual es metodologica: sirve como referencia para estudiar como se comportan las metricas de eficiencia cerca del nivel de azar y para establecer lineas base reproducibles en modelos de muy pequeno tamano. El propio autor advierte de que sus puntuaciones en benchmarks estan practicamente al nivel del azar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), embeddings de entrada y salida atados |
| Parametros totales | 10.170.880 (embeddings atados contados una sola vez) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Detalles arquitectonicos adicionales: 4 capas, tamano oculto de 512, 8 cabezas de atencion (4 cabezas key-value, tamano de cabeza 64), MLP de tamano 1100 con SwiGLU y vocabulario de 512 tokens byte-level BPE con digitos separados.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura decoder-only de Llama con embeddings de entrada y salida atados, cuatro capas transformer, atencion con 8 cabezas de consulta y 4 cabezas key-value, y un MLP SwiGLU de dimension 1100. El tokenizador es un byte-level BPE propio de 512 tokens, entrenado sobre los primeros 2.000 documentos de cada uno de los cuatro subconjuntos utilizados de Cosmopedia (`stories`, `openstax`, `stanford`, `web_samples_v2`).

El entrenamiento consumio 5.001.216 tokens en una unica pasada (1.221 pasos × 16 secuencias × 256 tokens), sin repetir tokens. Se empleo Muon (momento 0.95, Nesterov, actualizacion escalada para igualar el RMS de AdamW) para las matrices de pesos ocultas y AdamW (beta 0.9 y 0.95) para embeddings y pesos de normalizacion, con tasa de aprendizaje 0.0014, 100 pasos de warm-up, decaimiento coseno hasta 0.00014, weight decay 0.1 en matrices, recorte de gradiente 1.0, batch de 16 y precision float32. No se uso RLHF ni DPO. El autor declara una comprobacion de contaminacion con 0 coincidencias de 13-gramas entre los conjuntos de evaluacion y los 117.184 secuencias tokenizadas.

## Capacidades

- Generacion de texto autoregresiva en ingles, aunque con calidad muy limitada (texto repetitivo y agramatical segun el autor).
- No dispone de razonamiento avanzado, matematicas ni generacion de codigo fiable.
- Sin vision, audio ni modalidades adicionales.
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingue limitada al ingles.
- Uso previsto: estudio de modelos pequenos y analisis de metricas de eficiencia cerca del nivel de azar.

## Casos de uso

- Linea base de eficiencia en investigacion: sirve para calibrar el marcador E = S / (P × T) en la clase de menos de 50M de parametros, comparando el coste de entrenamiento (24 minutos en CPU de 4 nucleos) frente a la puntuacion obtenida.
- Estudio de metricas cerca del azar: util para analizar la incertidumbre y los intervalos bootstrap de marcadores chance-corrected, como el intervalo [0.43, 3.84] reportado para este checkpoint.
- Referencia frente a modelos bigram: el autor compara este modelo con una tabla de bigramas entrenada sobre los mismos tokens, lo que permite aislar cuanto aprende una red neuronal frente a un modelo de conteo sin comprension.
- Pruebas de infraestructura de evaluacion: por su tamano minimo y su ejecucion en float32, puede usarse para validar pipelines de `lm-evaluation-harness` o de `transformers` en entornos con recursos muy limitados.
- Educacion y demostraciones: ilustra de forma reproducible el ciclo completo de tokenizacion, entrenamiento desde cero y evaluacion zero-shot en un modelo de 4 capas.
- Experimentos de tokenizacion: al incluir un BPE propio de 512 tokens con digitos separados, permite estudiar el efecto del tamano de vocabulario en modelos de juguete.

## Benchmarks y rendimiento

Evaluacion zero-shot con `lm-evaluation-harness` 0.4.13, metrica `acc_norm` en porcentaje, en float32. HellaSwag y PIQA sobre splits de validacion; ARC-Easy y ARC-Challenge sobre splits de test.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| SAPIO-GOLABKI-10M (seed 1) | 25.39 | 27.82 | 25.00 | 52.01 | 2.14 |
| Tabla de bigramas sobre los mismos 5.001.216 tokens (add-1) | 25.06 | 27.27 | 27.13 | 50.33 | 1.23 |

S se calcula como la media corregida por azar: ((HS−25)/0.75 + ((ARC-E−25)/0.75 + (ARC-C−25)/0.75)/2 + (PIQA−50)/0.5) / 3. El error estandar de S en estos conjuntos es de aproximadamente ±0.87 y el intervalo bootstrap al 95 % es [0.43, 3.84]; en el 0.7 % de las muestras bootstrap S ≤ 0. En PIQA, 27 opciones de respuesta (en 15 preguntas) superan la ventana de 256 tokens y se puntuan fuera del rango entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32, dado que el modelo tiene 10,17 millones de parametros (unos 41 MB en pesos mas activaciones minimas para contexto de 256 tokens).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU en pocos segundos por generacion. Cualquier GPU consumer (por ejemplo GTX 1660, RTX 3060 o superiores) es sobrada.
- Cabe en cualquier GPU consumer y tambien en CPU de gama baja.
- Opciones de despliegue: `transformers`, `text-generation-inference` (el modelo esta etiquetado como `endpoints_compatible`), y conversión a GGUF/llama.cpp u Ollama si se necesita, aunque no hay conversiones publicadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SAPIO-GOLABKI-10M | 10,17 M | 256 | Apache 2.0 | Hugging Face |
| Szarywilk/Bitkiwolowe | no disponible (mismo tokenizador de 512 tokens) | no disponible | no disponible | Hugging Face |
| Tabla de bigramas (linea base del autor) | 0 (conteos sobre 5M tokens) | no aplica | no disponible | no disponible |

No se han identificado en la informacion disponible otros modelos comparables de la misma clase y proposito (menos de 50M de parametros, entrenados desde cero para estudios de eficiencia).

## Limitaciones y advertencias

- Las puntuaciones estan cerca del nivel de azar en los cuatro benchmarks evaluados (HellaSwag 25.39 %, ARC-Easy 27.82 %, ARC-Challenge 25.00 %, PIQA 52.01 %).
- El texto generado es repetitivo y agramatical; no debe usarse en produccion ni en tareas que requieran comprension del lenguaje.
- Ventana de contexto limitada a 256 tokens, lo que excluye entradas largas y provoca que algunas opciones de respuesta de PIQA queden fuera del rango entrenado.
- Solo ofrece ingles y un vocabulario muy reducido de 512 tokens, con previsible fragmentacion y perdida de calidad lexica.
- Riesgo alto de alucinacion y de salida incoherente, esperable en un modelo con menos de 5M de tokens vistos.
- No dispone de tool calling, RAG nativo ni capacidades de agente.
- La licencia Apache 2.0 permite uso comercial, pero el propio autor desaconseja usar el modelo para cualquier tarea que requiera comprension de texto.
- El modelo ha sido creado con asistencia de IA (Claude, Anthropic) bajo direccion del autor, quien asume la responsabilidad de la publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Szarywilk/SAPIO-GOLABKI-10M
- Tokenizador de referencia del autor: https://huggingface.co/Szarywilk/Bitkiwolowe
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
