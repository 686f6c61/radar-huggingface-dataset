# Nexus-Labs/Nexus-v1-3M

## Resumen

Nexus-v1-3M es un modelo de lenguaje base de 2.994.304 parametros (incluyendo embeddings) desarrollado por Nexus-Labs, construido desde cero sobre la arquitectura Qwen2 (`Qwen2ForCausalLM`) con embeddings de entrada y salida atados. Se trata de un modelo preentrenado, no ajustado por instrucciones, entrenado en un solo paso sobre 1.120 millones de tokens en aproximadamente 40 minutos sobre una unica GPU de portatil (NVIDIA RTX 5090 Laptop). Sustituye a un checkpoint anterior de 3.018.880 parametros (revision `v1-3.02M`) del que solo difiere en el ancho de la MLP (512 a 504) para quedar por debajo de los 3 millones de parametros.

El modelo es relevante como ejercicio de referencia para estudiar el comportamiento de modelos extremadamente pequenos entrenados desde cero y para validar pipelines de entrenamiento y evaluacion en hardware de consumo. Su utilidad practica es muy limitada: se trata de un modelo de investigacion que produce texto con apariencia fluida pero frecuentemente incorrecto. El contexto de entrenamiento es de solo 512 tokens, el vocabulario es de 8.192 tokens y el modelo es exclusivamente en ingles.

La ficha tecnica debe interpretarse en ese marco: no es un modelo para produccion ni para tareas de razonamiento reales, sino una pieza de referencia reproducible con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (`Qwen2ForCausalLM`), transformer decoder-only con embeddings de entrada/salida atados |
| Parametros totales | 2.994.304 (1.048.576 corresponden a la tabla de embeddings) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento sujetos a licencias de sus fuentes |
| Formato de pesos | safetensors |

Detalles adicionales de arquitectura: anchura 128, 8 capas, atencion con 4 cabezas de 32 dimensiones y 2 cabezas clave-valor (grouped-query attention), RoPE con base 1.000.000, MLP SwiGLU de 504 y vocabulario de 8.192 tokens.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2 en configuracion decoder-only con embeddings atados, lo que concentra aproximadamente un tercio de los parametros en la tabla de embeddings (1.048.576 de 2.994.304) y deja el resto en las 8 capas del transformer. El tokenizador es un BPE a nivel de byte de 8.192 tokens entrenado especificamente para este modelo sobre 160 MB de su mezcla de entrenamiento, con normalizacion NFC, el mismo pre-tokenizador que Qwen2.5 (cada digito es un token separado) y `<|endoftext|>` (id 0) para fin de documento y padding. Sobre el mismo texto produce aproximadamente 1,19 veces mas tokens que el tokenizador de Qwen2.5.

El entrenamiento consistio en una sola pasada sobre 1.120 millones de tokens (1,41 millones de documentos en ingles) seleccionados para cubrir cuatro categorias al 25% cada una: explicaciones y preguntas de ciencia de primaria (ARC), descripciones de actividades cotidianas (HellaSwag), texto de instrucciones fisicas (PIQA) y problemas aritmeticos de primaria con soluciones (ArithMark). La mezcla de fuentes fue FineWeb-Edu sample-10BT (28,4%), Cosmopedia v2 (28,2%), NVIDIA Nemotron-Pretraining-Specialized (18,5%), FineMath-4+ (11,4%), NuminaMath-CoT (8,1%) y DCLM-baseline y Ultra-FineWeb (5,4%). La seleccion de documentos se hizo con dos clasificadores fastText de relevancia entrenados sobre los splits de entrenamiento de ARC-Easy/Challenge, HellaSwag y PIQA, usando GSM8K y Orca-Math de NuminaMath-CoT como sustituto de ArithMark (que no tiene split de entrenamiento). Se eliminaron documentos con coincidencia de secuencias de 10 palabras con los conjuntos de validacion o test de ARC, HellaSwag, PIQA y ArithMark-3.

El entrenamiento uso inicializacion aleatoria (semilla 42), 34.272 pasos (una epoca, 64 secuencias de 512 tokens por paso), optimizador AdamW (beta 0.9/0.95, weight decay 0.1, eps 1e-8), recorte de gradiente 1.0, learning rate pico de 1,5e-3 con 500 pasos de calentamiento y decaimiento coseno hasta 1,5e-4, precision float32 con autocast bfloat16 y una unica NVIDIA RTX 5090 Laptop GPU. La perdida de validacion final fue de 2,828 sobre 1.000 secuencias reservadas de la misma mezcla. No se documenta RLHF, DPO ni ajuste por instrucciones, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva basica en ingles, con salida fluida a nivel de superficie pero frecuentemente incorrecta en contenido.
- Razonamiento aritmetico elemental limitado: los resultados en ArithMark-2 y ArithMark-3 (29,20 y 36,00 de precision por verosimilitud) indican un rendimiento bajo, por debajo de lo util para calculo fiable.
- Respuesta a preguntas de opcion multiple de ciencia elemental, con rendimiento por debajo del azar en ARC-Challenge (21,84 frente al 25% esperado en cuatro opciones).
- Continuacion de texto y modelado de lenguaje: es su capacidad mas solida, dado el objetivo de preentrenamiento.
- Sin soporte de tool calling ni function calling.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento explicito.
- Monolingue: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- No es un modelo instruido: no sigue instrucciones de forma fiable ni mantiene formatos de conversacion.

## Casos de uso

- Investigacion sobre escalado y comportamiento de modelos minimos: sirve como punto de referencia reproducible para estudiar que capacidades emergen (o no) con 3 millones de parametros y 1.120 millones de tokens, con semilla, hiperparametros y mezcla de datos documentados.
- Validacion de pipelines de entrenamiento en hardware de consumo: permite reproducir un entrenamiento completo en unos 40 minutos sobre una RTX 5090 Laptop, util para probar codigo de preprocesado, tokenizacion, checkpoints y evaluacion antes de escalar a modelos mayores.
- Pruebas de integracion con `transformers` y text-generation-inference: al ser compatible con la libreria y con endpoints, sirve para validar flujos de despliegue y APIs sin coste de computo relevante.
- Experimentos de tokenizacion: su tokenizador BPE de 8.192 tokens con pre-tokenizador tipo Qwen2.5 permite comparar tasas de compresion (1,19x mas tokens que Qwen2.5 sobre el mismo texto) y estudiar el efecto del tamano de vocabulario en modelos pequenos.
- Docencia y divulgacion: ejemplo didactico de arquitectura Qwen2 completa (GQA, RoPE, SwiGLU, embeddings atados) en un modelo que cabe y se entrena en un portatil.
- Generacion de texto de relleno o sintetico para pruebas de UI y carga: dado su bajo coste de inferencia, puede usarse para poblar interfaces o pruebas de estres de sistemas de servido, nunca para contenido destinado a usuarios reales.
- Estudio de contaminacion de datos: la model card documenta el filtrado por coincidencia de 10 palabras con conjuntos de validacion y test, lo que lo convierte en un caso practico para analizar metodologias de deduplicacion.

## Benchmarks y rendimiento

Resultados zero-shot publicados por el autor (evaluados en float32, batch size 16, lm-eval harness 0.4.13):

| Benchmark | Puntuacion | Metrica |
|---|---|---|
| ARC-Easy | 37,08 | acc_norm |
| ARC-Challenge | 21,84 | acc_norm |
| HellaSwag | 27,04 | acc_norm |
| PIQA | 58,38 | acc_norm |
| ArithMark-3 | 36,00 | precision por verosimilitud normalizada por longitud |
| ArithMark-2 | 29,20 | precision por verosimilitud bruta |

Estimacion propia del autor (no oficial) para ArithMark-4, a partir de una prueba de 1.210 preguntas de matematicas de primaria con cuatro opciones y conversion mediante ajuste lineal sobre 10 modelos publicos (error tipico de ±4,7 puntos):

| Metrica | Valor aproximado | Rango estimado |
|---|---|---|
| ArithMark-4 | ~26 | 21-31 |
| Intelligence Index (Open SLM Leaderboard) incluyendolo | ~7,0 | 5,8-8,3 |

Sin ArithMark-4, el Intelligence Index del Open SLM Leaderboard resulta 8,47. No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 para los pesos (unos 12 MB), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se entreno en una NVIDIA RTX 5090 Laptop, pero la inferencia funciona en GTX 1050, RTX 3060, RTX 4090 o superiores sin restriccion practica.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU y CPU.
- Opciones de despliegue: `transformers` (soporte nativo, `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repo). No se documentan variantes GGUF, por lo que llama.cpp y Ollama requeririan conversion previa; vLLM no esta documentado para este modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, la generacion en GPU es del orden de miles de tokens por segundo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Los modelos de la familia Qwen2 comparten arquitectura pero tienen ordenes de magnitud mas parametros (Qwen2-0.5B, Qwen2-1.5B, Qwen2-7B), por lo que no son alternativas equivalentes en la categoria de modelos de ~3M parametros. La comparacion directa mas cercana es con su propio checkpoint anterior, `v1-3.02M` (3.018.880 parametros, MLP de 512), del que solo difiere en el ancho de la MLP y que queda por encima del umbral de 3M.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nexus-v1-3M | 2.994.304 | 512 | Apache-2.0 | Hugging Face (Nexus-Labs) |
| Nexus-v1-3.02M (revision anterior) | 3.018.880 | 512 | Apache-2.0 | Hugging Face (revision `v1-3.02M`) |
| Alternativas de ~3M parametros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones de forma fiable y no mantiene formatos de conversacion; requiere prompts de continuacion.
- Calidad factual muy baja: el propio autor advierte que escribe texto con apariencia fluida pero a menudo incorrecto; el riesgo de alucinacion es estructural, no un defecto corregible con prompting.
- Rendimiento por debajo del azar en ARC-Challenge (21,84 frente a 25% esperado en cuatro opciones) y apenas por encima del azar en HellaSwag (27,04), lo que invalida su uso en tareas de conocimiento o sentido comun.
- Contexto muy limitado: 512 tokens de entrenamiento, insuficiente para documentos largos, conversaciones multi-turno o contexto de codigo.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas; su uso en espanol producira resultados degenerados.
- Sesgos conocidos: no documentados explicitamente, pero la mezcla de datos (textos educativos, wikiHow, problemas de primaria) puede introducir sesgos de dominio y de estilo; al ser un modelo de 3M de parametros, la mitigacion es practicamente inexistente.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento estan sujetos a las licencias de sus fuentes (ODC-By para FineWeb-Edu, FineMath y Cosmopedia v2; Apache-2.0 para NuminaMath-CoT y Ultra-FineWeb; CC-BY-4.0 para DCLM-baseline y la mayoria de subconjuntos de Nemotron; CC-BY-SA-4.0 y GFDL para Nemotron Wiki-Rewrite; y terminos de DeepSeek o Phi-4 para algunos subconjuntos sinteticos de Nemotron). El uso comercial de los pesos no exime de revisar estas condiciones sobre los datos.
- No apto para produccion: no debe desplegarse en atencion al cliente, generacion de codigo, analisis de datos ni ningun flujo con usuarios reales.
- La estimacion de ArithMark-4 es aproximada y no oficial; no debe citarse como puntuacion oficial del Open SLM Leaderboard.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nexus-Labs/Nexus-v1-3M
- Revision anterior `v1-3.02M`: https://huggingface.co/Nexus-Labs/Nexus-v1-3M/tree/v1-3.02M
- Resultados de evaluacion (`eval_results.json`): incluido en el repositorio de Hugging Face del modelo
- Open SLM Leaderboard: no disponible en la informacion proporcionada
- Paper, blog o repositorio adicional: no disponible en la informacion proporcionada
- Resultados de la busqueda web: no relevantes (los enlaces encontrados corresponden a Nexus Mods, la revista Nexus y otros sitios homonimos sin relacion con el modelo)
