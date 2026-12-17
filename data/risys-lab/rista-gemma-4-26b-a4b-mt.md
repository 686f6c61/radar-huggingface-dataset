# RISys-Lab/RISTA-Gemma-4-26B-A4B-MT

## Resumen

RISTA-Gemma-4-26B-A4B-MT es un checkpoint intermedio de la pipeline de ajuste fino RISTA, desarrollado por RISys-Lab (Khalifa University, EAU) sobre el modelo base google/gemma-4-26B-A4B-it. Corresponde a la etapa de mid-training (MT) de un proceso de cuatro fases (MT, SFT1, SFT2 y RL con GRPO) orientado a ciberseguridad y cyber threat intelligence (CTI). El modelo tiene 25.805.936.206 parámetros totales segun los metadatos del Hub, con arquitectura MoE (la nomenclatura A4B indica 4B parámetros activos) y una ventana de contexto no disponible en la informacion proporcionada.

El checkpoint se publica exclusivamente para investigacion sobre las etapas de entrenamiento; el autor recomienda usar la version final RISTA-Gemma-4-26B-A4B para aplicaciones. En esta fase MT el modelo ha visto texto del dominio CTI junto con datos generales de replay (591.333 filas de chat, 1 epoca), todo con thinking desactivado, pero sin entrenamiento especifico de respuestas ni de trazas de razonamiento. Los pesos estan en bfloat16 y el repo ocupa 51,6 GB.

Su relevancia es doble: por un lado, documenta de forma transparente el efecto de cada etapa de post-entrenamiento en un modelo de razonamiento; por otro, pone a disposicion publica los datasets de todas las fases (RISys-Lab/RISTA-Datasets) y un benchmark propio (RISys-Lab/RISTA-Benchmark).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Gemma 4 (nomenclatura A4B: 4B parametros activos); detalles internos no disponibles |
| Parametros totales | 25.805.936.206 (segun metadatos del Hub) |
| Parametros activos | 4B (segun la nomenclatura A4B del nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, con la pagina de licencia de Gemma 4 como referencia |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it y se ajusta con fine-tuning completo sobre texto en cuatro etapas secuenciales: MT (mid-training sobre texto CTI mas replay general, 591.333 filas de chat, 1 epoca), SFT1 (301.203 filas de respuestas CTI cortas y directas con thinking desactivado, 1 epoca), SFT2 (92.500 filas con trazas de razonamiento, 2 epocas) y RL con GRPO y recompensas verificables (200 pasos). Este checkpoint corresponde unicamente a la primera etapa, MT, por lo que no ha recibido entrenamiento especifico de respuestas ni de razonamiento.

El entrenamiento se realizo con la herramienta Halo 1.3.0 en el marco de la competicion White Circle Halo (track ft-gemma). La plantilla de chat y el tokenizador son los de la release RISTA y activan thinking por defecto; los ajustes de muestreo recomendados son temperature 1.0, top_p 0.95 y top_k 64. No se dispone de informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la documentacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla de chat de Gemma 4.
- Exposicion a texto del dominio de ciberseguridad y cyber threat intelligence (CTI) tras la fase de mid-training, aunque sin entrenamiento de tareas concretas.
- Capacidad multimodal heredada del modelo base: el pipeline declarado es image-text-to-text, con entrada de imagen y texto.
- Modo thinking activado por defecto en la plantilla de chat, aunque en esta etapa el modelo no ha sido entrenado para producir respuestas finales tras el razonamiento.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion sobre etapas de post-entrenamiento: el checkpoint permite aislar el efecto de la fase de mid-training frente a las fases SFT y RL, comparando el mismo modelo en cada etapa con el mismo harness de evaluacion.
- Analisis de dominio CTI en modo exploratorio: el modelo ha visto texto de ciberseguridad y puede servir para estudiar como se distribuye esa informacion en los pesos antes de aplicar SFT, util para disenar datasets de la siguiente fase.
- Reproduccion de la pipeline RISTA: al estar publicos los datasets de todas las etapas (RISys-Lab/RISTA-Datasets) y el codigo en GitHub, el checkpoint sirve como punto de partida verificable para replicar o modificar el mid-training.
- Evaluacion de extraccion de respuestas con thinking: dado que el modelo tiende a dejar la respuesta final dentro del texto de razonamiento, es un caso de estudio practico para desarrollar parsers y harness de evaluacion robustos.
- Base para experimentos de replay general: permite medir cuanto del conocimiento general del modelo base sobrevive tras el mid-training en dominio (media general reportada de 76,0 frente a 91,9 del base de Gemma con thinking activado).
- Referencia para la competicion Halo: el checkpoint se entreno con Halo 1.3.0 para el track ft-gemma, por lo que es util para participantes que quieran comparar configuraciones de entrenamiento dentro de ese marco.
- No se recomienda para aplicaciones en produccion: el autor indica explicitamente que para uso aplicado se utilice el modelo final RISys-Lab/RISTA-Gemma-4-26B-A4B.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card corresponden a evaluaciones propias del autor con su harness y tres semillas:

| Evaluacion | RISTA-Gemma-4-26B-A4B-MT | Gemma 4 26B-A4B-it (base) | RISTA (final) |
|---|---|---|---|
| Media general (thinking on) | 76,0 | 91,9 | No disponible en esta ficha |
| CTI-15 (thinking on, peso igual) | 60,3 | 63,1 | 70,5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que la media general de 76,0 esta parcialmente infravalorada porque, con thinking activado, el checkpoint suele dejar la respuesta final dentro del texto de razonamiento y devolver una respuesta vacia o parcial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion. Como referencia orientativa a partir de los 25,8B parametros totales en bfloat16 (unos 51,6 GB de pesos), la inferencia completa requiere del orden de 60 GB o mas de VRAM; con cuantizacion a 8 bits rondaria los 26-30 GB y a 4 bits los 14-18 GB, aunque el modelo no publica cuantizaciones oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPUs de datacenter como A100 80 GB o H100, o en configuraciones multi-GPU.
- Cabe en GPU de consumo: no disponible de forma confirmada; con cuantizacion agresiva a 4 bits podria ser viable en GPUs de 24 GB, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CTI-15 | Licencia | Estado |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B-MT | 25,8B totales / 4B activos | No disponible | 60,3 | Apache 2.0 (Gemma 4) | Checkpoint intermedio |
| google/gemma-4-26B-A4B-it | 25,8B totales / 4B activos | No disponible | 63,1 | Apache 2.0 (Gemma 4) | Modelo base |
| RISys-Lab/RISTA-Gemma-4-26B-A4B | 25,8B totales / 4B activos | No disponible | 70,5 | Apache 2.0 (Gemma 4) | Modelo final recomendado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Con thinking activado, el checkpoint deja a menudo la respuesta final dentro del texto de razonamiento y devuelve una respuesta vacia o parcial; extraer la respuesta solo del campo de respuesta subestima su rendimiento real.
- Las habilidades generales estan muy por debajo del modelo base en esta etapa (media general 76,0 frente a 91,9 con thinking activado en el harness del autor), en parte por el punto anterior; las etapas posteriores las recuperan.
- En benchmarks publicos de CTI con thinking activado (CTI-15, peso igual) obtiene 60,3, por debajo del base (63,1) y del modelo final RISTA (70,5).
- Es un checkpoint intermedio de investigacion: el autor recomienda usar RISys-Lab/RISTA-Gemma-4-26B-A4B para aplicaciones.
- Idioma limitado al ingles segun los metadatos; no se documentan capacidades multilingues.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 con la pagina de licencia de Gemma 4 como referencia; conviene revisar los terminos de esa pagina antes de uso comercial.
- No se han publicado cuantizaciones oficiales ni guias de despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-MT
- Modelo final RISTA (recomendado): https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper o writeup: https://rista-cyber-threat-intelligence.lovable.app
- Codigo: https://github.com/RISys-Lab/RISTA
- Rama de la competicion Halo: https://github.com/naufalso/halo/tree/ft-gemma
- Coleccion RISTA: https://huggingface.co/collections/RISys-Lab/rista-robust-intelligence-security-threat-analysis
- Datasets: https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Benchmark: https://huggingface.co/datasets/RISys-Lab/RISTA-Benchmark
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
