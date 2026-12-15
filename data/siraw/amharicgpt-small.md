# siraw/AmharicGPT-Small

## Resumen

AmharicGPT-Small es un modelo de lenguaje a nivel de carácter para amhárico, entrenado desde cero por el autor siraw. Se trata de un transformer decoder-only de estilo GPT con una arquitectura personalizada (no compatible con `AutoModelForCausalLM`), diseñado como línea base educativa y artefacto de reproducibilidad más que como modelo de producción. Con apenas 2,87 millones de parámetros según la model card (los metadatos del Hub reportan 5.227.008 pesos totales, lo que sugiere pesos compartidos o embeddings no atados), es un modelo extremadamente pequeño orientado a experimentación académica.

El modelo emplea tokenización a nivel de carácter con un vocabulario de 397 tokens y una ventana de contexto de 256 caracteres. Fue entrenado sobre aproximadamente 99,4 millones de caracteres procedentes de noticias en amhárico y de Wikipedia en amhárico. Su relevancia radica en servir como referencia reproducible para investigaciones sobre modelos pequeños en lenguas de bajos recursos, no en competir con modelos de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (arquitectura personalizada) |
| Parametros totales | 2.867.712 (~2,87 M) segun model card; 5.227.008 segun metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Amharico (am) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (arquitectura personalizada, no cargable con AutoModelForCausalLM) |

Otros detalles de arquitectura: 6 capas, 6 cabezas de atencion, dimension de modelo (`d_model`) de 192 y vocabulario de 397 tokens a nivel de caracter (`<UNK>`=0, `<EOS>`=1).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT con una implementacion propia en PyTorch. Consta de 6 capas, 6 cabezas de atencion y una dimension de modelo de 192, con un vocabulario de 397 tokens a nivel de caracter. No utiliza tokenizacion subword, lo que simplifica el pipeline pero limita la eficiencia y la calidad de las representaciones.

Se entreno desde cero sobre aproximadamente 99,4 millones de caracteres procedentes de dos conjuntos de datos: `rasyosef/amharic-news-category-classification` (noticias en amharico) y `addisai/wikipedia-amharic` (Wikipedia en amharico). El checkpoint publicado corresponde al paso 14.000, con una perdida de validacion de 1,7759, un BPC (bits per character) de 2,562 y una perplejidad por caracter de 5,91. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion; es un entrenamiento de modelado de lenguaje puro.

## Capacidades

- Generacion de texto a nivel de caracter en amharico.
- Modelado de lenguaje autoregresivo con ventana de 256 caracteres.
- Capacidad de continuacion de texto breve (no es un chatbot ni responde instrucciones).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking) ni capacidades de vision o audio.
- Capacidad multilingue limitada exclusivamente al amharico.
- Metrica de memorizacion: 0/10 en una prueba de 10 prompts; repeticion de 4-gramas media de 0,068; coherencia de 6/12 con temperatura 0,7 y 5/12 con temperatura 1,0.

## Casos de uso

- Linea base educativa para modelado de lenguaje a nivel de caracter en amharico: sirve para que estudiantes e investigadores comparen tecnicas de tokenizacion, arquitectura o entrenamiento sobre una referencia reproducible con metricas publicadas (BPC, perplejidad).
- Reproducibilidad de pipelines de entrenamiento: el checkpoint y las metricas permiten validar que un pipeline de entrenamiento desde cero produce resultados comparables en un corpus de ~99,4 M de caracteres.
- Experimentos de investigacion sobre lenguas de bajos recursos: permite probar tecnicas de aumento de datos, regularizacion o cambios de arquitectura en un modelo de 2,87 M de parametros que se entrena rapidamente en hardware modesto.
- Estudio de tokenizacion a nivel de caracter frente a subword en amharico: al usar 397 tokens de caracter, es un punto de partida para medir el impacto de la tokenizacion en perplejidad y coherencia.
- Generacion de continuaciones de texto breve en amharico para demostraciones academicas: con contextos de hasta 256 caracteres y temperaturas de 0,7-1,0, puede ilustrar el comportamiento de un modelo pequeño en clase o en articulos tecnicos.
- Analisis de memorizacion y repeticion en modelos pequenos: las metricas publicadas (0/10 de memorizacion, 0,068 de repeticion de 4-gramas) permiten usar el modelo como caso de estudio de estos fenomenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta unicamente metricas internas de entrenamiento y evaluacion cualitativa:

| Metrica | Valor |
|---|---|
| Perdida de validacion (paso 14.000) | 1,7759 |
| Bits per character (BPC) | 2,562 |
| Perplejidad por caracter | 5,91 |
| Memorizacion (prueba de 10 prompts) | 0/10 |
| Repeticion de 4-gramas (media) | 0,068 |
| Coherencia (T=0,7) | 6/12 |
| Coherencia (T=1,0) | 5/12 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (2,87 M de parametros en float32 ocupan ~11 MB de pesos; incluso con overhead de activaciones y contexto de 256 caracteres, el modelo cabe holgadamente en cualquier GPU consumer).
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1060, RTX 3060, RTX 4090; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en Raspberry Pi o entornos embebidos.
- Opciones de despliegue: al ser una arquitectura PyTorch personalizada no cargable con `AutoModelForCausalLM`, no es compatible directamente con vLLM, TGI ni Ollama. El despliegue se realiza cargando los ficheros localmente con el codigo de inferencia del repositorio (`from inference import load_model, generate_text`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, se trata de un modelo de ~2,87 M de parametros, contexto de 256 caracteres, solo amharico y licencia MIT, sin equivalencias directas conocidas en el ecosistema open source para modelado de lenguaje a nivel de caracter en amharico.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmharicGPT-Small | ~2,87 M | 256 caracteres | Amharico | MIT | Hugging Face (siraw/AmharicGPT-Small) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor indica explicitamente que no es un chatbot ni un modelo de produccion; no debe usarse para preguntas factuales, atencion al cliente, traduccion ni aplicaciones criticas de seguridad.
- Ventana de contexto muy reducida (256 caracteres), lo que impide mantener coherencia en textos largos.
- Tokenizacion a nivel de caracter: genera texto caracter a caracter, con menor fluidez y mayor riesgo de incoherencia que modelos subword.
- Coherencia limitada: 6/12 con T=0,7 y 5/12 con T=1,0 en la evaluacion cualitativa del autor.
- Riesgo de alucinacion y de generar contenido sin fundamento factual, dado que es un modelo de modelado de lenguaje puro sin alineacion.
- Sesgos potenciales derivados del corpus de noticias y Wikipedia en amharico, no evaluados en la model card.
- Unico idioma soportado: amharico.
- No es cargable con `AutoModelForCausalLM`; requiere el codigo de inferencia personalizado del repositorio, lo que complica su integracion en pipelines estandar.
- Discrepancia entre el numero de parametros de la model card (2.867.712) y los metadatos del Hub (5.227.008), sin explicacion en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte documentado.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explicitamente su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/siraw/AmharicGPT-Small
- Dataset de noticias: https://huggingface.co/datasets/rasyosef/amharic-news-category-classification
- Dataset de Wikipedia en amharico: https://huggingface.co/datasets/addisai/wikipedia-amharic
