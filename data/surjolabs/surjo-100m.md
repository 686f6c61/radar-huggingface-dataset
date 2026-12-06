# SurjoLabs/Surjo-100m

## Resumen

Surjo-100m es un modelo de lenguaje de 97,7 millones de parametros desarrollado por SurjoLabs, presentado como un modelo hibrido recurrente construido sobre la arquitectura propietaria Gen-3 Surjo. Combina atencion lineal Gated DeltaNet-2 (GDN-2) con capas de atencion completa denominadas XSA (Subtractive Attention), intercaladas en un nucleo recurrente con pesos compartidos que se ejecuta en dos pasadas. El resultado es una profundidad computacional efectiva de 34 capas manteniendo la huella de memoria y la latencia de un modelo fisico de 18 capas.

El modelo se posiciona como un SLM (small language model) orientado a generacion de texto y conversacion, entrenado desde cero sobre 20.000 millones de tokens con una mezcla de datos predominantemente sinteticos y de dominio publico (FinePhrase, DCLM, FineMath y Cornstack Python). Su interes tecnico reside en la combinacion de atencion lineal con atencion completa en un modelo de menos de 100M de parametros, un regimen donde la mayoria de alternativas son transformers densos convencionales.

La ventana de contexto es reducida: 1024 tokens en preentrenamiento y un maximo declarado de 2048. El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors y requiere codigo personalizado (`trust_remote_code`) y la libreria Flash Linear Attention para funcionar. Con 92 descargas y 9 likes en el momento de la consulta, es un modelo de nicho orientado a investigacion y experimentacion mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: GDN-2 (atencion lineal) + XSA (atencion completa sustractiva), nucleo recurrente con pesos compartidos |
| Parametros totales | 97.735.596 (97,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens en preentrenamiento; maximo 2048 |
| Tipos de cuantizacion | No disponible (la model card no documenta cuantizaciones; pesos en bfloat16/float32) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

Datos adicionales de arquitectura: hidden size 576, intermediate size 1536, GQA con 9 cabezas de consulta y 3 cabezas KV (dimension de cabeza 64), atencion lineal GDN-2 con K=64, V=64 y 9 cabezas V, vocabulario de 32.768 tokens con BPE propio y embeddings atados. 18 capas fisicas (1 preludio + 16 en el tronco recurrente + 1 coda) y 34 capas efectivas en dos pasadas. Tamano del repositorio: 31,7 GB.

## Arquitectura y entrenamiento

Surjo Gen-3 organiza el modelo en tres bloques. El preludio (capa 0) es una capa de atencion completa estandar con proyeccion de valor sustractiva (XSA) que fija el contexto inicial. El tronco recurrente (capas 1 a 16) se compone de cuatro grupos intercalados, cada uno con tres capas de atencion lineal GDN-2 seguidas de una capa de atencion completa XSA. Este tronco comparte pesos y se ejecuta dos veces, de ahi la profundidad efectiva de 34 capas con solo 18 capas fisicas. La coda (capa 17) es una capa final de atencion completa XSA, y la cabeza de salida comparte pesos con la matriz de embeddings de 32.768 tokens. Las capas GDN-2 usan kernels recurrentes fusionados por chunks mediante Flash Linear Attention (FLA).

El preentrenamiento uso 20.000 millones de tokens con una composicion de 60% FinePhrase, 20% DCLM, 10% FineMath y 10% Cornstack Python. El schedule fue de 20.000 pasos de aproximadamente 1 millon de tokens cada uno con longitud de secuencia de 1024 tokens. El optimizador fue un esquema hibrido de Muon (learning rate pico 0,02) y AdamW (learning rate pico 0,0036). La model card no documenta fases de RLHF, DPO ni ajuste fino supervisado posteriores al preentrenamiento, ni innovaciones como decodificacion especulativa.

## Capacidades

- Generacion de texto autoregresiva en ingles, con pipeline declarado `text-generation` y uso conversacional.
- Razonamiento aritmetico basico y resolucion de problemas elementales, con rendimiento medido en ArithMark-3 (38,90%).
- Generacion de codigo en Python, favorecida por el 10% de Cornstack Python en el corpus de entrenamiento.
- Razonamiento de sentido comun y fisico basico, medido en PIQA, HellaSwag y ARC.
- Extraccion de caracteristicas (`feature-extraction` figura entre los tags del repositorio).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el contexto de 1024-2048 tokens limita severamente estos flujos.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion de arquitecturas hibridas: el modelo sirve como banco de pruebas reproducible para comparar atencion lineal GDN-2 con atencion completa en el regimen de menos de 100M de parametros, gracias a su implementacion sobre FLA y a su licencia permisiva.
- Generacion de texto corto y completado de prompts: adecuado para tareas de continuacion de frases, eslóganes o descripciones breves donde la ventana de 1024 tokens es suficiente.
- Prototipado rapido de pipelines de transformers: su tamano permite iterar en una sola GPU de consumo y validar integraciones con la API de Hugging Face antes de escalar a modelos mayores.
- Educacion y docencia: util para explicar en clase el funcionamiento de la atencion lineal, los pesos atados y la recurrencia con pesos compartidos, ejecutandose en hardware asequible.
- Generacion de codigo Python de fragmentos cortos: funcionaria como autocompletado simple o generador de snippets en entornos con recursos limitados, aunque sin garantias de correccion.
- Experimentos de ajuste fino con LoRA: el modelo cabe holgadamente en GPUs de consumo, lo que permite estudiar el efecto del ajuste fino sobre una arquitectura recurrente hibrida con presupuesto reducido.
- Evaluacion de tecnicas de cuantizacion: al ser pequeno, es un candidato comodo para medir el impacto de cuantizaciones en arquitecturas con atencion lineal, siempre que se generen los pesos cuantizados.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Surjo-100m |
|---|---|
| PIQA | 63,87% |
| ARC-Easy | 47,64% |
| ArithMark-3 | 38,90% |
| HellaSwag | 35,05% |
| ARC-Challenge | 25,85% |
| Int Index | 18,86 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con modelos de la misma categoria ni cifras de MMLU, HumanEval o GSM8K. No se dispone de datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: en bfloat16, los 97,7M de parametros ocupan aproximadamente 0,2 GB; con overhead de activaciones y cache, el modelo cabe en menos de 1 GB. En float32, alrededor de 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha disenado para ejecutarse en GPUs de consumo como RTX 3060, RTX 4060 o superiores. Para entrenamiento o ajuste fino, una RTX 4090 o A100 ofrece margen sobrado.
- Cabe en GPU de consumo: si, con amplio margen, incluidas GPUs de portatil con 4-6 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` y Flash Linear Attention instalado desde el repositorio de GitHub de fla-org. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; la dependencia de kernels FLA y de codigo personalizado complica estos despliegues.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Notas |
|---|---|---|---|---|---|
| Surjo-100m | 97,7M | 1024 (max. 2048) | Hibrida GDN-2 + XSA recurrente | Apache 2.0 | Requiere codigo personalizado y FLA |
| GPT-2 small | 124M | 1024 | Transformer denso | MIT | Referencia clasica, ampliamente soportado |
| SmolLM-135M | 135M | 2048 | Transformer denso | Apache 2.0 | Entrenado con muchos mas tokens; ecosistema estandar |
| Qwen2.5-0.5B | 494M | 32.768 | Transformer denso | Apache 2.0 | Mayor escala y contexto, no directamente comparable por tamano |

La comparacion con GPT-2 small y SmolLM-135M es la mas pertinente por rango de parametros. No se dispone de evaluaciones cruzadas en la informacion proporcionada, por lo que no es posible afirmar superioridad en benchmarks. La principal diferencia de Surjo-100m es arquitectonica (recurrencia con pesos compartidos y atencion lineal), no de escala.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1024 tokens en preentrenamiento, 2048 maximo), insuficiente para documentos largos, conversaciones extensas o agentes multi-paso.
- Entrenado exclusivamente en ingles; no hay evidencia de competencia multilingue.
- Corpus de preentrenamiento de 20.000 millones de tokens, muy por debajo de los estandares actuales para modelos de este tamano, lo que limita la calidad y la cobertura del conocimiento.
- Riesgo elevado de alucinacion y de errores factuales, coherente con sus resultados en ARC-Challenge (25,85%) y HellaSwag (35,05%).
- Sesgos: no se documenta ninguna evaluacion de sesgos, toxicidad o seguridad; el corpus incluye datos sinteticos (FinePhrase) cuyas caracteristicas no se detallan.
- Dependencia de codigo personalizado (`trust_remote_code`) y de la libreria Flash Linear Attention, lo que implica riesgos de seguridad al ejecutar codigo de terceros y friccion en el despliegue.
- No se documentan fases de alineacion (RLHF/DPO); el modelo no esta disenado para uso conversacional en produccion sin salvaguardas adicionales.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y las limitaciones de calidad hacen desaconsejable su uso en produccion sin validacion exhaustiva.
- El repositorio ocupa 31,7 GB, desproporcionado para el tamano del modelo, lo que sugiere artefactos de entrenamiento u otros ficheros no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SurjoLabs/Surjo-100m
- Repositorio de Flash Linear Attention: https://github.com/fla-org/flash-linear-attention
- Licencia Apache 2.0: https://huggingface.co/SurjoLabs/Surjo-100m/blob/main/LICENSE
- No se han encontrado en la informacion disponible papers, blogs, demos ni repositorios adicionales del autor.
