# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ4e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ4e es una cuantizacion mixta de precision del modelo LFM2.5-1.2B-Instruct, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base pertenece a la familia LFM2.5 de Liquid AI, una arquitectura compacta orientada a instrucciones con aproximadamente 1.170 millones de parametros. Esta version concreta no es un modelo entrenado desde cero, sino una conversion de los pesos originales a formato MLX con cuantizacion de precision mixta generada mediante la herramienta oQ (oMLX v0.8.6rc1), pensada para ejecucion eficiente en hardware Apple Silicon.

El problema que resuelve es el despliegue de un modelo de instrucciones de ~1.2B parametros en equipos Mac con memoria unificada limitada. El checkpoint completo ocupa 0.654 GiB gracias a una media efectiva de 4.801 bits por peso, con la mayor parte de las capas (74.9%) almacenadas a 4 bits y un pequeno porcentaje de tensores sensibles preservados a 5, 6 y 8 bits. Es relevante para desarrolladores que quieran probar un modelo de instrucciones de la familia LFM2.5 en local con MLX sin renunciar a demasiada calidad respecto al original en BF16.

La ficha se basa unicamente en la informacion disponible en el repositorio de Hugging Face. Al tratarse de una cuantizacion de un modelo de terceros, muchos datos del modelo base (licencia, idiomas, contexto, benchmarks) no aparecen en la model card y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM2.5 de Liquid AI; la model card no detalla la arquitectura) |
| Parametros totales | 1.170.340.608 (1.170B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX con cuantizacion mixta oQ: affine 4-bit grupo 64 (74.9%), affine 5-bit grupo 64 (20.6%), affine 6-bit grupo 64 (4.3%), affine 8-bit grupo 64 (0.18%), BF16 (0.01%); media efectiva 4.801 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM2.5-1.2B-Instruct ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card del repositorio se limita a documentar el proceso de cuantizacion. El modelo base pertenece a la familia LFM2.5 de Liquid AI, de la que no se aportan detalles tecnicos en esta ficha.

La innovacion tecnica documentada es el esquema de cuantizacion de precision mixta aplicado con oQ (oMLX v0.8.6rc1). En lugar de cuantizar todos los tensores al mismo numero de bits, el proceso asigna 4 bits a la mayoria de los pesos (0.877B parametros logicos) y eleva a 5, 6 u 8 bits un subconjunto mas pequeno (0.293B en total) que presumiblemente corresponde a capas mas sensibles a la cuantizacion. El resultado es un checkpoint de 0.654 GiB con una media de 4.801 bits/peso, un compromiso entre tamano y fidelidad respecto al original. No se documentan tecnicas de decodificacion especulativa, atencion lineal ni otras innovaciones de inferencia.

## Capacidades

- Generacion de texto e instrucciones: al ser una variante Instruct del modelo base, se espera que siga instrucciones en lenguaje natural, aunque la model card no detalla capacidades especificas.
- Razonamiento y codigo: no disponible; la model card no documenta capacidades de razonamiento, matematicas ni generacion de codigo.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion en Apple Silicon: capacidad efectiva de esta version, al estar empaquetada en formato MLX para inferencia en hardware Apple.

## Casos de uso

- Prototipado local en Mac: cargar el checkpoint con MLX en un Mac con memoria unificada para probar un modelo de instrucciones de ~1.2B sin depender de servicios en la nube, gracias a su tamano de 0.654 GiB.
- Desarrollo de aplicaciones de escritorio con IA embebida: integrar el modelo en una app macOS nativa mediante la libreria mlx, aprovechando el bajo consumo de memoria para mantener la app ligera.
- Evaluacion de calidad de cuantizacion: comparar las respuestas de esta version oQ4e con el modelo base en BF16 para medir la degradacion introducida por la cuantizacion mixta en tareas concretas.
- Generacion de texto offline en entornos con restricciones de red: desplegar el modelo en un portatil sin conexion para tareas de redaccion o resumen de documentos cortos.
- Filtrado y clasificacion de texto a pequena escala: usar el modelo para etiquetar o categorizar lotes de textos en un pipeline local donde el coste por inferencia en la nube no es viable.
- Base para fine-tuning ligero: partir de este checkpoint cuantizado o del original para adaptar el modelo a un dominio concreto en hardware de consumo, dado el reducido numero de parametros.
- Experimentacion docente: utilizar el modelo como ejemplo practico de cuantizacion mixta y despliegue MLX en cursos o talleres sobre IA open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la distribucion de bits y el tamano del checkpoint, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con el modelo base en BF16.

## Requisitos de hardware

- VRAM / memoria unificada estimada: aproximadamente 0.65 GiB para los pesos en esta cuantizacion, mas la memoria adicional para el contexto y las activaciones (no cuantificada en la informacion disponible).
- GPU recomendadas: hardware Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada, ya que el formato MLX esta disenado para Metal. No se documenta soporte para GPU NVIDIA o AMD en esta version.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; el checkpoint de 0.654 GiB es muy inferior a la memoria unificada tipica de estos equipos.
- Opciones de despliegue: libreria mlx y el ecosistema oMLX (oQ) para carga del checkpoint cuantizado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que trabajan con otros formatos (GGUF, safetensors estandar).
- Latencia y throughput: no disponibles; no se aportan mediciones.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables ni metricas que permitan una comparacion rigurosa. Como referencia estructural, esta version cuantizada se corresponde con el modelo base LFM2.5-1.2B-Instruct de Liquid AI, pero no se dispone de sus especificaciones (contexto, licencia, rendimiento) en esta ficha.

## Limitaciones y advertencias

- La model card no especifica la licencia del modelo base ni de esta cuantizacion; antes de un uso comercial es imprescindible verificar la licencia del modelo original LFM2.5-1.2B-Instruct en su repositorio de origen.
- Al ser una cuantizacion mixta a una media de 4.801 bits/peso, es esperable cierta degradacion de calidad respecto al modelo en BF16, especialmente en tareas de razonamiento o generacion de codigo; no se han publicado mediciones de esa perdida.
- No se documentan sesgos conocidos, pero todo modelo de lenguaje presenta riesgo de alucinacion; no hay evaluaciones publicadas para esta version.
- El checkpoint esta empaquetado exclusivamente para MLX, por lo que no es directamente utilizable en entornos CUDA, ROCm ni en servidores Linux sin GPU Apple.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, no el desarrollador original; conviene tratar la cuantizacion como no auditada por terceros.
- La model card indica que el modelo se re-cuantizo el 2026-12-09 con oMLX v0.8.6rc1 y recomienda volver a descargar copias anteriores; versiones previas pueden diferir en calidad.
- No se dispone de informacion sobre longitud de contexto ni idiomas soportados, lo que limita la planificacion de casos de uso que dependan de ventanas largas o de cobertura multilingue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ4e
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Modelo base LFM2.5-1.2B-Instruct: no disponible en la informacion proporcionada.
