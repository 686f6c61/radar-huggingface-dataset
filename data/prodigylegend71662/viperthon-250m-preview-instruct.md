# prodigylegend71662/viperthon-250m-preview-instruct

## Resumen

Viperthon 0.2 Preview Instruct es un modelo de lenguaje de 250 millones de parámetros (249.696.256 pesos según los metadatos del Hub) desarrollado por Sinople, un proyecto de investigación independiente fundado y dirigido por Pratham Sharma. Se trata de un transformer decoder-only entrenado íntegramente desde cero, sin backbone preentrenado ni destilación de pesos de otro modelo, y posteriormente ajustado por instrucciones. Su publicación es una preview: el autor la presenta explícitamente como un registro reproducible del pipeline de entrenamiento, del trabajo de corpus y de las métricas de evaluación antes de una ejecución completa de mayor escala.

El diseño prioriza la baja verbosidad: respuestas cortas y directas en lugar de párrafos largos con matices. La arquitectura emplea RMSNorm, SwiGLU, grouped-query attention (16 cabezas de atención, 8 de KV), embeddings rotatorios con base RoPE de 1.000.000 y una cabeza VTP, con 16 capas, dimensión de modelo 1024 y anchura de FFN de 3008. El vocabulario BPE es de 50.275 tokens y el contexto operativo del modelo ajustado es de 2.048 tokens.

La relevancia de esta ficha no reside en su rendimiento absoluto, sino en su valor como baseline reproducible de entrenamiento from-scratch en hardware de gama baja (TPU v5e-8 en pretraining y 2× Tesla T4 en el ajuste supervisado). El propio autor advierte que sus cifras de benchmarks deben leerse como un suelo, no como un techo, y que la restricción dominante es la cantidad de datos vistos, no la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con RMSNorm, SwiGLU, grouped-query attention, rotary embeddings (RoPE base 1.000.000) y cabeza VTP |
| Parametros totales | 249.696.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (instruct); 256 tokens (base) |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers, requiere trust_remote_code) |
| Capas | 16 |
| Dimension del modelo (d_model) | 1024 |
| Cabezas de atencion | 16 (8 cabezas KV) |
| Anchura de FFN | 3008 |
| Vocabulario | 50.275 (BPE) |
| Precision | float32, embeddings de entrada y salida atados |
| Tamano del repositorio | 2,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 16 capas con normalizacion RMSNorm, activacion SwiGLU en la FFN y atencion con query agrupadas (GQA) de 16 cabezas de atencion y 8 de clave-valor, lo que reduce el coste de memoria del cache KV. Incorpora embeddings rotatorios con base 1.000.000 y una cabeza VTP (no detallada en la model card). Los embeddings de entrada y salida estan atados y los pesos se publican en float32.

El entrenamiento se dividio en dos etapas. La primera consistio en un preentrenamiento from-scratch sobre 12.400 millones de tokens de texto web en ingles, ejecutado en una TPU v5e-8 de Kaggle a aproximadamente 360.000 tokens por segundo. La segunda etapa fue un ajuste supervisado de unos 136 millones de tokens (el 1% del presupuesto de preentrenamiento) sobre 2× Tesla T4, usando `HuggingFaceTB/smoltalk` como fuente general de instrucciones, un pequeno conjunto de identidad (nombre, creador y limites del modelo) y un conjunto breve de preguntas y respuestas factuales para recuerdo directo. El ajuste empleo una escalera de contexto de 512 a 1.024 y 2.048 tokens con 32.768 tokens por paso constante, batching agrupado por longitud y politica de descartar en lugar de truncar. No se menciona RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto y continuacion de texto en ingles.
- Respuestas breves a preguntas factuales simples, con tendencia entrenada a admitir incertidumbre en lugar de inventar.
- Conversacion corta de uno o pocos turnos dentro de una ventana de 2.048 tokens.
- Identificacion de si mismo como Viperthon (conjunto de identidad en el ajuste).
- Aritmetica simple; el autor excluye explicitamente las matematicas mas alla de lo basico.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision ni audio.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- Multilingue: no; solo ingles.

## Casos de uso

- Baseline reproducible de investigacion: util para replicar un pipeline completo de preentrenamiento y ajuste por instrucciones en hardware gratuito o de gama baja, comparando curvas de perdida y metricas con variaciones del corpus.
- Clasificacion y etiquetado ligero de texto corto: con prompts de una o dos frases y respuestas de pocos tokens, encaja en tareas de extraccion simple donde la latencia y el coste importan mas que la precision absoluta.
- Generacion de respuestas breves en asistentes de dominio cerrado: para FAQ de alcance muy limitado, con validacion posterior obligatoria, aprovechando su sesgo hacia respuestas cortas.
- Pruebas de integracion de `transformers` con `trust_remote_code`: sirve como modelo de juguete para validar pipelines de despliegue, tokenizacion y generacion antes de pasar a modelos mayores.
- Educacion y docencia: ejemplo didactico de un modelo from-scratch con arquitectura moderna (GQA, SwiGLU, RoPE) y presupuesto de datos documentado, adecuado para explicar el efecto de los tokens por parametro.
- Experimentos de cuantizacion y eficiencia: al ser un modelo de 250M en float32, permite probar tecnicas de compresion y medir su impacto en tareas de baja complejidad.
- Generacion de texto creativo muy corto (titulos, eslóganes, continuaciones de una frase): dentro de su ventana y con revision humana, es un uso realista para el que el modelo esta entrenado.

## Benchmarks y rendimiento

Resultados zero-shot (acc_norm donde se indica) segun el protocolo de EleutherAI `lm-evaluation-harness`, tal como los publica el autor:

| Benchmark | Viperthon 0.2 Preview Instruct |
|---|---|
| PIQA | 58,7% |
| WinoGrande | 49,6% |
| BoolQ | 43,7% |
| ARC-Easy | 39,9% |
| HellaSwag | 29,1% |
| MMLU (acc_norm) | 27,3% |
| OpenBookQA (acc_norm) | 26,4% |
| ARC-Challenge (acc_norm) | 24,8% |
| Media | 37,4% |

El autor senala que WinoGrande (49,6%) esta en el nivel de azar y BoolQ (43,7%) por debajo, por lo que no reflejan capacidad real en esas tareas. Las puntuaciones significativamente por encima del azar son PIQA, ARC-Easy y MMLU. La media de 37,4% no es comparable con modelos publicados sin ajustar por tokens por parametro: este checkpoint vio aproximadamente 54 tokens por parametro, frente a los 730-10.000 de modelos de tamano similar. En HellaSwag iguala a GPT-2 124M (28,9%) habiendo visto unas 15 veces menos datos por parametro.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 1 GB para los pesos (249,7M parametros × 4 bytes), mas overhead de activaciones y cache KV; holgado en cualquier GPU consumer con 4 GB o mas.
- En cuantizacion a 8 bits o 4 bits cabria en GPUs integradas y en CPU, aunque el autor no publica artefactos GGUF ni cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; el modelo se entreno en 2× Tesla T4 para el ajuste, lo que indica que una T4 basta para inferencia.
- Despliegue: `transformers` con `trust_remote_code=True` es la via documentada. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible, y la ausencia de pesos GGUF oficiales limita el uso en llama.cpp/Ollama sin conversion propia.
- Latencia y throughput: no disponibles. Como referencia, el preentrenamiento se ejecuto a unos 360.000 tokens por segundo en una TPU v5e-8, dato no trasladable a inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperthon 0.2 Preview Instruct | 250M | 2.048 | Media 37,4% en el conjunto del autor; HellaSwag 29,1% | Apache 2.0 | Hugging Face, preview |
| GPT-2 124M | 124M | 1.024 | HellaSwag 28,9% | MIT (pesos OpenAI) | Ampliamente disponible |
| SmolLM-135M | 135M | 2.048 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32.768 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

La comparacion con GPT-2 124M es la unica con datos en la informacion proporcionada: Viperthon iguala su HellaSwag con aproximadamente 15 veces menos tokens por parametro. Frente a SmolLM-135M y Qwen2.5-0.5B, el contexto de 2.048 tokens y el rendimiento en conocimiento general quedan claramente por debajo, aunque la licencia Apache 2.0 y el caracter from-scratch son puntos a favor para investigacion.

## Limitaciones y advertencias

- Tamano muy reducido: 250M parametros es aproximadamente 1/40 del modelo mas pequeno fiable en preguntas de conocimiento abierto, segun el propio autor.
- Restriccion por datos, no por arquitectura: solo 54 tokens por parametro en preentamiento, uno o dos ordenes de magnitud por debajo de modelos comparables.
- Alucinacion: produce afirmaciones fluidas y seguras pero incorrectas; la tendencia a admitir incertidumbre no es fiable.
- Contexto efectivo de 2.048 tokens, con degradacion de calidad a lo largo de conversaciones largas; el modelo base solo soporta 256 tokens.
- Solo ingles; no hay soporte multilingue.
- Sin soporte documentado de tool calling, agentes, codigo, matematicas avanzadas ni vision.
- Estado de preview: las cifras pueden moverse en cualquier direccion entre esta version y la release completa, y el checkpoint base tiene problemas conocidos.
- No debe usarse para consejo medico, legal o financiero ni en contextos donde una respuesta erronea con confianza cause dano; con una media de 37,4% en tareas de conocimiento, falla mas de lo que acierta.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace desaconsejable su uso en produccion sin validacion humana.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prodigylegend71662/viperthon-250m-preview-instruct
- Modelo base: https://huggingface.co/prodigylegend71662/viperthon-250m
- Sitio del proyecto Sinople: https://sinople.pages.dev
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Protocolo de evaluacion: https://github.com/EleutherAI/lm-evaluation-harness
