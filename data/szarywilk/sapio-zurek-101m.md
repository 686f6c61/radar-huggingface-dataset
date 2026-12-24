# Szarywilk/SAPIO-ZUREK-101M

## Resumen

SAPIO-ZUREK-101M es un modelo de lenguaje de 101.204.992 parametros con arquitectura estilo Llama (`LlamaForCausalLM`), entrenado desde cero por Filip Majchrzak (usuario Szarywilk) sobre 2.500.608 tokens del dataset Cosmopedia. El entrenamiento completo se ejecuto en 109 minutos sobre una CPU de 4 nucleos, lo que lo convierte en un experimento de bajo coste orientado a estudiar la eficiencia de modelos pequenos.

El modelo se diseno especificamente para probar la metrica del SLM Efficiency Leaderboard, definida como E = S / (P x T), en la clase de tamano inferior a 250M parametros. Su proposito es academico: el propio autor lo describe como un "juguete de investigacion" y no como un generador de texto util.

Su relevancia actual es metodologica: sirve como caso extremo de un modelo entrenado con una cantidad minima de tokens, proporcionando datos empiricos sobre como se comportan las puntuaciones de eficiencia cerca del azar y permitiendo comparar contra una linea base de bigramas construida con exactamente los mismos datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` con embeddings de entrada y salida atados (tied) |
| Parametros totales | 101.204.992 (embeddings atados contados una vez) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (distribucion en float32; no se documentan cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de arquitectura: 8 capas, hidden size de 1024, 16 cabezas de atencion (8 key-value heads, head size 64, es decir GQA), MLP de tamano 3072 con SwiGLU, vocabulario de 512 tokens byte-level BPE propios con digitos separados.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar de tipo Llama, con grouped-query attention (16 cabezas de consulta y 8 de clave-valor), activacion SwiGLU en el MLP y embeddings atados entre entrada y salida. El vocabulario es un byte-level BPE propio de solo 512 tokens, entrenado sobre los primeros 2.000 documentos de los mismos cuatro archivos de Cosmopedia usados en el entrenamiento (identico al de Szarywilk/Bitkiwolowe).

Los datos proceden del primer archivo parquet de cuatro subconjuntos de Cosmopedia: `stories`, `openstax`, `stanford` y `web_samples_v2`. Los documentos se unen con `<|endoftext|>` y se cortan en secuencias de 256 tokens, con 2 secuencias de cada subconjunto en cada paso. El total visto es de 2.500.608 tokens = 1.221 pasos x 8 secuencias x 256 tokens, en una sola pasada sin repetir tokens. La receta combina el optimizador Muon (momentum 0.95, Nesterov, actualizacion escalada para igualar el RMS de AdamW) para las matrices de pesos ocultas y AdamW (beta 0.9, 0.95) para embeddings y pesos de normalizacion; learning rate 0.001 con 100 pasos de warm-up y decaimiento coseno hasta 0.0001, weight decay 0.1 en matrices, gradient clipping 1.0, batch 8, float32 y semilla 1. No se uso RLHF ni DPO. La configuracion se fijo en un plan escrito antes del entrenamiento y no se ajusto sobre ningun benchmark. Se realizo una comprobacion de contaminacion por 13-gramas entre los cuatro conjuntos de evaluacion y las 117.184 secuencias tokenizadas, con 0 coincidencias.

## Capacidades

- Generacion de texto autoregresiva basica: es la unica capacidad operativa del modelo, aunque segun el autor produce texto repetitivo y agramatical.
- Razonamiento: no disponible de forma practica; las puntuaciones en ARC y HellaSwag estan cerca del azar.
- Codigo y matematicas: no disponible; el modelo no ha sido evaluado ni entrenado especificamente para estas tareas.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingue: no, solo ingles (`en`).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Ventana de contexto: 256 tokens, muy limitada; en evaluacion de PIQA, 27 opciones de respuesta (en 15 preguntas) exceden esta longitud y se puntuan fuera del rango entrenado.

## Casos de uso

Dados sus resultados cercanos al azar, los casos de uso realistas son de investigacion y no de produccion:

- Estudio de metricas de eficiencia en modelos pequenos: sirve para analizar empiricamente como se comporta la puntuacion E = S / (P x T) del SLM Efficiency Leaderboard en la frontera inferior de la clase <250M parametros, con un modelo entrenado con 2,5M tokens.
- Linea base metodologica para experimentos: su comparacion sistematica contra una tabla de bigramas del mismo corpus (con la misma cantidad de tokens) proporciona una referencia valida para medir cuanto de una puntuacion de benchmark puede atribuirse a la comprension de la pregunta frente a la estadistica superficial.
- Reproducibilidad y auditoria de pipelines de entrenamiento: el modelo documenta configuracion, receta, semilla, plan previo y comprobacion de contaminacion por 13-gramas, por lo que puede usarse como plantilla para auditar la reproducibilidad de experimentos de tokenizacion y entrenamiento a pequena escala.
- Experimentos de tokenizadores extremos: su vocabulario byte-level BPE de 512 tokens con digitos separados es un caso de estudio para investigar el efecto de vocabularios ultra-reducidos en modelos de lenguaje.
- Educacion en mecanica de transformers: por su tamano reducido (8 capas, hidden 1024) y su formato safetensors compatible con transformers, resulta util en laboratorios docentes para inspeccionar pesos, embeddings atados y comportamiento de atencion sin infraestructura GPU.
- Evaluacion conlm-evaluation-harness: el modelo incluye los comandos exactos de evaluacion usados, lo que permite reproducir y validar resultados zero-shot en HellaSwag, ARC-Easy, ARC-Challenge y PIQA dentro de un flujo de CI de investigacion.

## Benchmarks y rendimiento

Evaluacion zero-shot con `lm-evaluation-harness` 0.4.13, metrica `acc_norm` en porcentaje. HellaSwag y PIQA sobre splits de validacion; ARC-Easy y ARC-Challenge sobre splits de test.

| Modelo | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | S |
|---|---|---|---|---|---|
| SAPIO-ZUREK-101M (checkpoint, semilla 1) | 25.49 | 27.44 | 25.34 | 51.47 | 1.82 |
| Tabla de bigramas con los mismos 2.500.608 tokens, sin red (suavizado add-1) | 25.11 | 27.23 | 27.82 | 50.54 | 1.53 |

Detalles de la puntuacion S: media corregida por azar del leaderboard, S = ((HS-25)/0.75 + ((ARC-E-25)/0.75 + (ARC-C-25)/0.75)/2 + (PIQA-50)/0.5) / 3. La incertidumbre tipica de S en estos conjuntos es de aproximadamente +/-0.87 (un error estandar); el intervalo de bootstrap al 95 % para este checkpoint es [0.12, 3.55], y en el 1.8 % de muestras de bootstrap S <= 0.

Comando reportado por el autor: `lm_eval --model hf --model_args pretrained=Szarywilk/SAPIO-ZUREK-101M,dtype=float32 --tasks hellaswag,arc_easy,arc_challenge --num_fewshot 0`, y lo mismo para `piqa` con `max_length=1024` anadido a `--model_args`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 101.204.992 parametros en float32 el peso ocupa aproximadamente 0,4 GB (coincide con el tamano del repo, 0.4 GB), por lo que es desplegable en CPU sin GPU.
- GPU recomendadas: no se especifican; al ser un modelo de ~0.4 GB en float32 cabe en cualquier GPU consumer (por ejemplo, RTX 4090) y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer por la baja huella de memoria; el entrenamiento se realizo por completo en una CPU de 4 nucleos en 109 minutos.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), `text-generation-inference` (tag en el Hub) y endpoints compatibles (tag `endpoints_compatible`). No se documentan otros formatos como GGUF, ni integraciones con vLLM, llama.cpp, Ollama o TGI distinto de la etiqueta de pipeline.
- Latencia y throughput estimados: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAPIO-ZUREK-101M | 101.204.992 | 256 tokens | Muy cercano al azar (S=1.82; HellaSwag 25.49, ARC-Easy 27.44, ARC-Challenge 25.34, PIQA 51.47) | Apache 2.0 | Hugging Face (Szarywilk/SAPIO-ZUREK-101M) |
| Linea base de bigramas (mismo corpus) | no aplica | no aplica | HellaSwag 25.11, ARC-Easy 27.23, ARC-Challenge 27.82, PIQA 50.54, S=1.53 | no disponible | no disponible (referencia del mismo estudio) |
| Szarywilk/Bitkiwolowe | no disponible | no disponible | no disponible | no disponible | Hugging Face (comparte tokenizador) |
| Otros modelos SLM <250M comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han incluido en la informacion proporcionada resultados de otros modelos del mismo rango de tamano para una comparativa cruzada; la unica comparacion reportada por el autor es frente a la linea base de bigramas.

## Limitaciones y advertencias

- El propio autor lo califica de "juguete de investigacion, no un generador de texto util": las puntuaciones estan cerca del azar en las cuatro pruebas y el texto generado es repetitivo y agramatical.
- Riesgo de alucinacion muy alto y comportamiento degenerativo; no debe usarse en ningun caso de produccion que requiera comprension de texto.
- Contexto de solo 256 tokens, muy por debajo de los modelos habituales; ademas, 27 opciones de respuesta en 15 preguntas de PIQA exceden ese limite y se evaluan fuera del rango entrenado.
- Solo soporta ingles; no hay datos sobre otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo no es funcional para tareas reales.
- No se documentan sesgos especificos, aunque el corpus (Cosmopedia) y el entrenamiento minimal pueden inducir sesgos no evaluados.
- No se han publicado mediciones de latencia, throughput ni cuantizaciones; cualquier despliegue en produccion requiere evaluacion propia.
- La autoria y la documentacion se prepararon con asistencia de IA (Claude, Anthropic) bajo direccion del autor, Filip Majchrzak (ORCID 0009-0007-3475-8900).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Szarywilk/SAPIO-ZUREK-101M
- Dataset utilizado: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Modelo con tokenizador relacionado: https://huggingface.co/Szarywilk/Bitkiwolowe
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
