# tachiwin/tiyat_alpha_arch1_safetensors

## Resumen

Tiyat Alpha arch1 es un modelo de lenguaje fundacional de 184,1 millones de parametros entrenado desde cero por Tachiwin, un proyecto de investigacion centrado en la soberania tecnologica y linguistica de Mexico. Su rasgo diferencial es que el 70 % de la mezcla de entrenamiento corresponde a lenguas indigenas de Mexico, cubriendo la mayoria de las 68 lenguas nacionales y sus aproximadamente 360 variantes, frente a un 7,5 % de espanol, un 7,5 % de ingles y un 15 % de codigo. No se trata de un ajuste sobre un modelo preentrenado en ingles, sino de un transformer decoder-only con tokenizer y pesos inicializados aleatoriamente.

El modelo emplea una arquitectura transformer causal clasica de 12 bloques, dimension de embedding 768, 24 cabezas de atencion y una dimension de feed-forward de 3072, con un vocabulario de 64 000 tokens y una longitud de contexto maxima de 918 tokens. Se distribuye en formato Safetensors con codigo de modelado personalizado en JAX y Flax/NNX, lo que exige `trust_remote_code=True` para su carga mediante Transformers.

Es relevante ahora porque representa uno de los primeros intentos documentados de entrenar un LLM completo con lenguas de bajos recursos en el centro de la distribucion de datos, no como un anadido marginal. No obstante, con unos 300 millones de tokens de entrenamiento y menos de dos tokens por parametro, el modelo esta claramente limitado por datos y debe considerarse una base de investigacion, no un asistente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (JAX + Flax/NNX) |
| Parametros totales | 184 065 024 (~184,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 918 tokens |
| Tipos de cuantizacion | no disponible (solo pesos Safetensors en el repo) |
| Idiomas soportados | Multilingue; mayoria de las 68 lenguas nacionales de Mexico y sus ~360 variantes, espanol, ingles, codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (distribucion sin el artefacto NPZ original) |

Otros datos tecnicos: 12 bloques transformer, dimension de embedding 768, 24 cabezas de atencion, dimension feed-forward 3072, vocabulario de 64 000 tokens, embeddings de entrada y salida separados (untied), dropout 0,1, objetivo de prediccion causal del siguiente token. Tamano del repositorio: 0,7 GB. Emisiones declaradas: 7400 (estimacion interna, preentrenamiento, Google Colab, 1 GPU NVIDIA T4 de 16 GB).

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only causal implementado a medida con JAX, Flax/NNX y Optax, sin parentesco con GPT-2, Llama ni otras familias existentes. Incorpora embeddings de token y posicion aprendidos, atencion multi-cabeza causal con pre-normalizacion, capas feed-forward con activacion GELU, conexiones residuales, dropout, una normalizacion final y una proyeccion de salida independiente (embeddings untied). El tokenizer es propio, `tachiwin/tokenizer_64k`, con 64 000 entradas.

El entrenamiento se realizo sobre el dataset `tachiwin/tiyat-ground-pretrain-m1024`, con un volumen aproximado de 300 millones de tokens y una mezcla objetivo de 70 % lenguas indigenas de Mexico, 7,5 % espanol, 7,5 % ingles y 15 % codigo. La configuracion incluye batch size 4, learning rate 3e-4, weight decay 0,01, gradient clipping 1,0, warmup ratio 0,1 y 141 672 pasos, con una perdida final de entrenamiento de 3,4997. No se menciona RLHF, DPO ni ajuste por instrucciones: es un modelo base puro. El autor senala que la perdida final es una estadistica de entrenamiento, no una medida de calidad entre lenguas, y que el modelo esta limitado por datos (menos de dos tokens por parametro).

## Capacidades

- Generacion de texto autoregresiva: continuacion de prompts mediante prediccion del siguiente token.
- Modelado de lenguaje multilingue con enfasis en lenguas indigenas mexicanas de bajos recursos.
- Generacion de codigo, dado el 15 % de la mezcla de entrenamiento dedicado a codigo.
- Manejo de espanol e ingles como lenguas secundarias de la mezcla.
- Decodificacion greedy o por muestreo con temperatura, top-k, top-p, penalizacion por repeticion y bloqueo de n-gramas repetidos (implementacion minima propia de `generate()`).
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni comportamiento agentico.
- No dispone de vision ni audio.
- No esta ajustado por instrucciones ni optimizado para chat, traduccion o respuesta factual a preguntas.

## Casos de uso

- Investigacion en tokenizacion de lenguas de bajos recursos: el tokenizer de 64 000 entradas y la mezcla centrada en lenguas indigenas permiten estudiar como afecta la cobertura del vocabulario a la perplejidad en lenguas con pocos datos.
- Estudio de representaciones multilingues: al haberse entrenado desde cero, sirve como linea base controlada para comparar con adaptaciones de modelos de altos recursos sobre las mismas lenguas.
- Continuacion de texto breve en contextos educativos: con prompts de varias palabras se obtienen continuaciones de registro y tematica mas coherentes, utiles en materiales de demostracion revisados por hablantes.
- Experimentos reproducibles de modelado de lenguaje: el pipeline completo (dataset, tokenizer, configuracion de entrenamiento y perdida final) esta documentado, lo que facilita replicas y comparaciones academicas.
- Generacion asistida de codigo a pequena escala: el 15 % de codigo en la mezcla permite probar autocompletado de fragmentos cortos en entornos de investigacion, no en produccion.
- Analisis de mezcla de lenguas y coherencia: el modelo puede usarse para estudiar fenomenos de code-switching y deriva de idioma en generaciones largas, documentados por el propio autor.
- Docencia sobre entrenamiento de LLM desde cero: su tamano (184 M) y su consumo declarado en una sola T4 lo convierten en un caso practico accesible para cursos de arquitecturas transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida final de entrenamiento (3,4997), que el autor advierte explicitamente que no constituye una medida de calidad entre lenguas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,74 GB solo para pesos (184 M x 4 bytes), mas activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en bf16/fp16: aproximadamente 0,37 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entreno en una NVIDIA T4 de 16 GB. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema de capacidad.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el modelo requiere el runtime de JAX y Flax/NNX con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF disponibles la cuantizacion no esta soportada de fabrica.
- Latencia y throughput: no disponible. El contexto maximo de 918 tokens limita el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiyat Alpha arch1 | 184,1 M | 918 tokens | Desde cero, 70 % lenguas indigenas de Mexico | Apache 2.0 | Hugging Face, Safetensors + JAX |
| GPT-2 small | 124 M | 1024 tokens | Desde cero, predominantemente ingles | MIT | Amplia, multiples formatos |
| GPT-2 medium | 355 M | 1024 tokens | Desde cero, predominantemente ingles | MIT | Amplia, multiples formatos |
| Qwen2.5-0.5B | 494 M | 32 768 tokens | Desde cero, multilingue de altos recursos | Apache 2.0 | Amplia, GGUF y vLLM |

La comparacion con GPT-2 es la mas justa en escala y filosofia (entrenamiento desde cero, modelo base sin instrucciones), pero Tiyat se diferencia por su mezcla linguistica y su tokenizer de 64 000 entradas. Frente a Qwen2.5-0.5B, Tiyat es mas pequeno y con contexto mucho menor, aunque su proposito es distinto: cobertura de lenguas de bajos recursos frente a rendimiento generalista. No se dispone de benchmarks comparativos publicados para Tiyat.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no debe usarse como chatbot, traductor ni sistema de respuesta factual.
- Calidad desigual entre lenguas y variantes: el corpus es multilingue y desequilibrado en volumen, calidad, cobertura de dominio y grado de revision.
- Riesgo alto de mezcla de idiomas, perdida de coherencia y repeticion, especialmente en generaciones largas.
- No se ha evaluado de forma exhaustiva en todas las lenguas y variantes; el texto generado debe ser revisado por un hablante competente cuando la precision linguistica sea relevante.
- Contexto muy corto (918 tokens), insuficiente para documentos largos o conversaciones multi-turno extensas.
- Limitado por datos: menos de dos tokens de entrenamiento por parametro, con una perdida final de 3,4997 que no garantiza calidad.
- Sesgos potenciales derivados de la composicion y procedencia del corpus; el autor remite a la dataset card para condiciones de licencia especificas de los datos.
- Requiere ejecutar codigo personalizado (`trust_remote_code=True`); conviene revisar el codigo de modelado antes de habilitarlo.
- La implementacion de `generate()` es minima: no soporta beam search ni `GenerationConfig`.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los datos de entrenamiento deben verificarse por separado en la dataset card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tachiwin/tiyat_alpha_arch1_safetensors
- Version original con artefacto NPZ: https://huggingface.co/tachiwin/tiyat_alpha_arch1
- Dataset de preentrenamiento: https://huggingface.co/datasets/tachiwin/tiyat-ground-pretrain-m1024
- Tokenizer: https://huggingface.co/tachiwin/tokenizer_64k
- Ficha en espanol (README.es.md): https://huggingface.co/tachiwin/tiyat_alpha_arch1_safetensors/blob/main/README.es.md
- Sitio del proyecto Tachiwin: https://tachiwin.org
