# o-arya/jobpost-qwen3-lora

## Resumen

`o-arya/jobpost-qwen3-lora` es un adaptador LoRA de bajo rango entrenado sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario o-arya como parte de un ejercicio tecnico (Digital Darwin home assignment). Su proposito es convertir descripciones de empleo del mercado indio, incluyendo texto en Hinglish y salarios expresados en LPA (lakhs per annum), en JSON estructurado con seis campos definidos.

El adaptador no es un modelo autonomo: requiere cargar Qwen3-1.7B y aplicar el LoRA con PEFT. El repositorio ocupa 0,2 GB, lo que corresponde al peso del adaptador y no al modelo completo. El modelo base Qwen3-1.7B es un transformer denso de 1.700 millones de parametros con soporte de razonamiento y contexto largo (las especificaciones exactas de contexto y cuantizacion no se detallan en la informacion disponible).

Su relevancia es acotada: se trata de un adaptador de nicho para una tarea concreta de extraccion estructurada, no de un modelo generalista. Resulta interesante como ejemplo de fine-tuning eficiente en hardware consumer (T4 en Google Colab, FP16) con un dataset pequeno (1.500 ejemplos de entrenamiento y 200 de validacion).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer denso Qwen3-1.7B |
| Parametros totales | 1.700 millones (modelo base); rango LoRA no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (entrenado en FP16) |
| Idiomas soportados | no disponible (tarea orientada a ingles, Hinglish e hindi romanizado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. El ajuste se realiza mediante LoRA (Low-Rank Adaptation), una tecnica que congela los pesos del modelo base e inyecta matrices de bajo rango en las capas de atencion y proyeccion, reduciendo drasticamente el numero de parametros entrenables y el coste de memoria.

El entrenamiento se llevo a cabo con Hugging Face Transformers y PEFT sobre una GPU NVIDIA T4 en Google Colab, en precision FP16. El dataset consta de 1.500 ejemplos de entrenamiento y 200 de validacion, orientados a la normalizacion de ofertas de empleo del mercado indio. No se especifica si hubo RLHF, DPO, SFT adicional ni composicion detallada del dataset. La innovacion practica es la eficiencia: un adaptador de 0,2 GB entrenable en una T4 para una tarea de extraccion estructurada.

## Capacidades

- Extraccion de informacion estructurada: convierte descripciones de empleo en JSON con seis campos: `role_category`, `work_mode`, `company`, `location`, `min_experience_years` y `salary_lpa_max`.
- Normalizacion de salarios en LPA (lakhs per annum) a un campo numerico.
- Manejo de texto en Hinglish (mezcla de hindi romanizado e ingles) y descripciones de empleo del mercado indio.
- Generacion de JSON valido (100% de validez reportada en el conjunto de test).
- Hereda del modelo base Qwen3-1.7B capacidades generales de generacion de texto y razonamiento, aunque el adaptador esta especializado en la tarea de normalizacion.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Normalizacion de ofertas de empleo en agregadores: el adaptador convierte descripciones de portales de empleo indios en JSON consistente, lo que permite indexar y filtrar por `role_category`, `work_mode` o `salary_lpa_max` sin postprocesado manual.
- Enriquecimiento de bases de datos de reclutamiento: se aplica el adaptador en un pipeline batch para transformar descripciones no estructuradas en registros con campos numericos y categoricos comparables entre ofertas.
- Extraccion de rangos salariales para analitica de mercado: el campo `salary_lpa_max` permite construir series de salarios por categoria y ubicacion a partir de texto en LPA y Hinglish.
- Preprocesado para motores de busqueda de empleo: el JSON generado alimenta indices de busqueda con filtros facetados (modo de trabajo, experiencia minima, empresa).
- Deduplicacion y clasificacion de ofertas: al normalizar `company`, `location` y `role_category`, se facilita la deteccion de ofertas duplicadas o mal categorizadas.
- Integracion en pipelines de scraping: el adaptador se carga con PEFT sobre Qwen3-1.7B y se invoca tras cada scraping para convertir el texto crudo en registros listos para almacenar.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un test set estandar de 200 ejemplos y un test dificil adicional de 30 ejemplos:

| Metrica | Base (Qwen3-1.7B) | Fine-tuned (LoRA) |
|---|---:|---:|
| JSON valido | 100% | 100% |
| Field F1 | 74,41 | 100 |
| Exact Match | 7,5% | 100% |
| Exact Match (test dificil, 30 ejemplos) | no disponible | 93,33% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3,4 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 4 bits (GGUF Q4) puede bajar a ~1,2-1,5 GB. El adaptador LoRA anade un coste minimo (~0,2 GB en disco).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; NVIDIA T4, RTX 3060/4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: si, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y GPUs con 6-8 GB en cuantizacion.
- Opciones de despliegue: Hugging Face Transformers + PEFT (metodo indicado por el autor); vLLM y TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requieren convertir el adaptador a GGUF, lo que no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| o-arya/jobpost-qwen3-lora | 1.700 M (base) + LoRA | no disponible | Extraccion JSON de ofertas de empleo (India, Hinglish) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible en la informacion | Modelo generalista de texto y razonamiento | no disponible en la informacion | Hugging Face |
| Alternativas de extraccion estructurada (p. ej. modelos 1-3B ajustados a JSON) | 1.000-3.000 M | variable | Extraccion de campos | variable | variable |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica tarea (normalizacion de ofertas de empleo indias); su uso fuera de ese dominio degrada la calidad y no debe asumirse como modelo generalista.
- El dataset de entrenamiento es pequeno (1.500 ejemplos); el rendimiento en dominios, formatos o paises distintos al indio no esta validado.
- El 93,33% de exact match en el test dificil (30 ejemplos) indica que persisten errores en casos atipicos, lo que exige validacion y posible postprocesado en produccion.
- La licencia no esta declarada en la informacion disponible, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-1.7B y del adaptador antes de desplegarlo.
- Riesgo de alucinacion en campos extraidos: al ser un modelo generativo, puede inventar valores de `company` o `location` si el texto de entrada es ambiguo; se recomienda validar el JSON contra el texto fuente.
- No se especifican sesgos conocidos ni limitaciones de idioma mas alla del enfoque en Hinglish e ingles.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/o-arya/jobpost-qwen3-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Paper de LoRA (referencia tecnica): https://arxiv.org/abs/2106.09685
- PEFT (libreria de adaptadores): https://github.com/huggingface/peft
