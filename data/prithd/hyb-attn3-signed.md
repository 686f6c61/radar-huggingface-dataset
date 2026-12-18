# prithd/hyb-attn3-signed

## Resumen

hyb-attn3-signed es un modelo de lenguaje de investigacion de 21,5 millones de parametros (5,16 millones fuera de los embeddings) desarrollado por el usuario prithd. Se trata de un hibrido entre capas recurrentes Gated DeltaNet con ShortConv causal y una unica capa de atencion softmax con RoPE, entrenado desde cero sobre 131 millones de tokens de FineWeb-Edu con el tokenizador de Mistral-7B-v0.1 (vocabulario de 32k).

Su aportacion concreta es una modificacion de la regla delta: la fuerza de escritura beta pasa de estar en (0, 1) a estar en (0, 2), de modo que la transicion de estado a lo largo de la clave actual, a·(1 − beta), puede ser negativa. Esto permite al modelo rastrear estado de tipo paridad a longitudes arbitrarias, algo que las transiciones solo positivas no pueden hacer de forma demostrable. El modelo es una base de investigacion, no un modelo para uso en produccion.

La relevancia radica en que ofrece una medicion controlada y pre-registrada de que las transiciones con signo se componen con un hibrido de una sola capa de atencion sin coste medible en modelado del lenguaje, con tres semillas y evaluacion sobre un split de test decontaminado de 10 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 6 capas, anchura 256, 8 cabezas, MLP SwiGLU (x3). Capas 0-2 y 4-5 Gated DeltaNet con ShortConv causal; capa 3 atencion softmax causal con RoPE y NTK en tiempo de test |
| Parametros totales | 21.539.056 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento; escalado NTK en tiempo de test mas alla de 512 (evaluado hasta 8192) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch 2.4 o superior, sin transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido de 6 capas con anchura 256 y 8 cabezas. Cinco de las seis capas (0-2 y 4-5) son Gated DeltaNet con una convolucion corta causal (ShortConv), segun Yang et al. (arXiv:2412.06464). La capa 3 es una capa unica de atencion softmax causal con RoPE y escalado NTK en tiempo de test para secuencias mas alla de 512 tokens. El MLP es SwiGLU con factor de expansion x3.

La innovacion respecto a la version anterior (hyb_attn3-ntk) es que la fuerza de escritura beta de la regla delta se situa en (0, 2) en lugar de (0, 1), permitiendo transiciones de estado negativas. Segun Grazzi et al. (arXiv:2411.12537), las transiciones solo positivas no pueden computar paridad a longitud arbitraria, mientras que las firmadas si. El autor no reclama novedad en las transiciones firmadas ni en los hibridos recurrente/atencion, sino la medicion controlada de que el cambio se compone con un hibrido de una capa de atencion sin coste en modelado del lenguaje.

El entrenamiento usa FineWeb-Edu (sample-10BT) con el tokenizador de Mistral-7B-v0.1 (32k). Contexto de 512, 8000 pasos con batch 32 (131M tokens), AdamW con lr 0.0015, betas (0.9, 0.95), weight decay 0.1, 2% de warm-up, cosine hasta 10%, clip 1.0. Se ejecuto en fp16 autocast sobre una Kaggle T4, unos 63 minutos por semilla. Se publican tres semillas (seed 0 en la raiz, mas `seed1/` y `seed2/`), no elegidas por resultados. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva en ingles con contexto de 512 tokens y extension NTK hasta 8192.
- Rastreo de estado de tipo paridad y grupos simetricos S2/S3 a longitudes superiores a las de entrenamiento (hasta 1024 posiciones en las pruebas sinteticas).
- Modelado del lenguaje de dominio general sobre texto educativo en ingles.
- Capacidad de copia de contexto: NLL de 1,386 en tokens de copia (3-grama precedente) frente a 4,038 en tokens novedosos.
- No dispone de tool calling, function calling, soporte de agentes, vision, audio ni modo de razonamiento con etiquetas think.
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre arquitecturas hibridas recurrente/atencion: el modelo sirve como referencia reproducible para comparar transiciones firmadas frente a positivas con el mismo recetario y tres semillas, gracias a que `modeling_hyb_attn3.py` reproduce los logits del entrenamiento con error 0.0e+00.
- Estudio de rastreo de estado en modelos recurrentes: permite validar en un modelo real de 21,5M la hipotesis de que la regla delta con beta en (0, 2) generaliza en tareas de paridad y S3 mas alla de la longitud de entrenamiento (0,996 en paridad 65-256 frente a 0,586 del modelo anterior).
- Experimentos de escalado NTK en tiempo de test: la capa de atencion con NTK permite evaluar el comportamiento de perplejidad en ventanas de 1024-2048 y 4096-8192 tokens sin reentrenar.
- Analisis de robustez y sesgo de copia: las metricas publicadas (NLL de copia, sobreconfianza en tokens de copia y de fallo de contexto, diversidad de 4-gramas) sirven como banco de pruebas para estudiar alucinacion en modelos pequenos.
- Prototipado docente de mecanismos de atencion lineal: el codigo autocontenido en PyTorch puro (sin transformers) facilita su uso en asignaturas o talleres sobre atencion lineal y reglas delta.
- Evaluacion de decontaminacion y splits de test: el protocolo de test (10M tokens con decontaminacion por hash, URL, texto exacto y 13-gramas) puede reutilizarse como plantilla metodologica en otros estudios.

## Benchmarks y rendimiento

Rastreo de estado sintetico (problemas de palabras de grupos simetricos, entrenados a longitud 64 y evaluados por posicion en secuencias de 1024; 3 semillas):

| Forma del modelo | Paridad 33-64 (entrenado) | Paridad 65-256 (fuera) | S3 33-64 | S3 65-256 | S5 33-64 (azar 0,008) |
|---|---|---|---|---|---|
| Gated DeltaNet + ShortConv | 0,995 ± 0,006 | 0,576 ± 0,024 | 0,332 ± 0,007 | 0,182 ± 0,011 | 0,009 ± 0,001 |
| Softmax attention | 0,950 ± 0,068 | 0,522 ± 0,019 | 0,253 ± 0,065 | 0,169 ± 0,004 | 0,008 ± 0,001 |
| hyb_attn3 (version anterior) | 1,000 ± 0,000 | 0,586 ± 0,018 | 0,342 ± 0,037 | 0,189 ± 0,018 | 0,008 ± 0,000 |
| hyb_attn3-signed (este modelo) | 1,000 ± 0,000 | 0,996 ± 0,003 | 1,000 ± 0,000 | 0,816 ± 0,074 | 0,008 ± 0,001 |

Modelado del lenguaje sobre el split de test retenido (10M tokens de FineWeb-Edu, 1900 ventanas de 512; 3 semillas, media ± SD):

| Modelo | ppl @512 | NLL copia | NLL novedoso | ppl 1024-2048 (T=2048) | ppl 4096-8192 (T=8192) |
|---|---|---|---|---|---|
| Gated DeltaNet + ShortConv | 55,69 ± 0,11 | 2,095 ± 0,048 | 4,068 ± 0,002 | 60,36 ± 0,34 | 59,28 ± 0,23 |
| Softmax attention + NTK | 57,37 ± 0,07 | 1,557 ± 0,047 | 4,115 ± 0,002 | 143,70 ± 10,63 | 286,03 ± 19,10 |
| hyb_attn3-ntk (anterior) | 52,93 ± 0,10 | 1,410 ± 0,027 | 4,038 ± 0,001 | 56,55 ± 0,34 | 60,07 ± 1,99 |
| hyb_attn3-signed (este modelo) | 52,92 ± 0,13 | 1,386 ± 0,013 | 4,038 ± 0,003 | 55,97 ± 0,37 | 58,52 ± 0,42 |

Robustez y cambio de dominio (validacion y sondas OOD, 3 semillas):

| Metrica | Este modelo | Version anterior | Unidades SD |
|---|---|---|---|
| Bucles de repeticion greedy | 16,7% ± 8,3% | 15,3% ± 2,4% | +0,2 |
| Diversidad de 4-gramas | 0,296 ± 0,032 | 0,319 ± 0,022 | -0,8 |
| Sobreconfianza en tokens de copia | -0,180 ± 0,021 | -0,167 ± 0,017 | -0,7 |
| Sobreconfianza en fallo de contexto | +0,138 ± 0,007 | +0,135 ± 0,007 | +0,5 |
| Ruido de caracteres, delta NLL p=0,05 | +2,349 ± 0,012 | +2,349 ± 0,043 | -0,0 |
| ppl en dominio (C-02, 200 ventanas) | 47,28 ± 0,18 | 47,37 ± 0,10 | -0,7 |
| HellaSwag ppl | 110,72 ± 2,25 | 112,73 ± 0,68 | -1,2 |
| LAMBADA-en ppl | 120,16 ± 1,08 | 120,34 ± 0,59 | -0,2 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,3 GB; con 21,5M de parametros en fp16 son unos 43 MB de pesos mas el estado recurrente y la cache de la capa de atencion, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizo en una Kaggle T4 con fp16 autocast (63 minutos por semilla).
- Cabe en GPU consumer: si, en practicamente cualquier RTX o GTX moderna, e incluso en CPU.
- Opciones de despliegue: PyTorch 2.4 o superior con `safetensors` y `tokenizers`; no usa `transformers`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyb-attn3-signed | 21,5M | 512 (NTK hasta 8192) | ppl @512 52,92; paridad 65-256 0,996 | Apache 2.0 | Hugging Face |
| hyb-attn3-ntk (version anterior) | 21,5M (misma forma) | 512 (NTK hasta 8192) | ppl @512 52,93; paridad 65-256 0,586 | Apache 2.0 | Hugging Face |
| Gated DeltaNet + ShortConv (ablacion) | misma forma | 512 | ppl @512 55,69; paridad 65-256 0,576 | No disponible | Solo en la model card |
| Softmax attention + NTK (ablacion) | misma forma | 512 | ppl @512 57,37; ppl 4096-8192 286,03 | No disponible | Solo en la model card |

## Limitaciones y advertencias

- Escala: modelo diminuto de 21,5M de parametros; las generaciones solo son localmente fluidas. No debe usarse para hechos ni consejos.
- Idioma: entrenado y evaluado unicamente en ingles.
- Es un modelo base de investigacion, no ajustado para instrucciones; no dispone de chat template ni de alineamiento.
- Riesgo de alucinacion alto por conocimiento factual limitado a 131M tokens de FineWeb-Edu.
- Bucles de repeticion greedy en el 16,7% ± 8,3% de los casos en validacion, con diversidad de 4-gramas de 0,296 ± 0,032.
- No resuelve tareas de rastreo de estado S5 (0,008 ± 0,001, al nivel del azar), que requieren mas de una reflexion por token.
- Las diferencias frente a la version anterior en ppl @512 y ppl 4096-8192 estan dentro de ±2 SD y no son significativas.
- Licencia Apache 2.0: permite uso comercial, pero el autor indica explicitamente que el modelo no esta destinado a uso downstream.
- Requiere cargar codigo Python propio (`modeling_hyb_attn3.py`) desde el repositorio, sin soporte de `transformers`; esto implica ejecutar codigo del autor en el entorno de produccion.
- La model card aparece truncada en la seccion de limitaciones ("Lan..."), por lo que puede haber advertencias adicionales no visibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithd/hyb-attn3-signed
- Version anterior: https://huggingface.co/prithd/hyb-attn3-ntk
- Paper Gated DeltaNet (Yang et al.): https://arxiv.org/abs/2412.06464
- Paper sobre transiciones firmadas (Grazzi et al.): https://arxiv.org/abs/2411.12537
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
