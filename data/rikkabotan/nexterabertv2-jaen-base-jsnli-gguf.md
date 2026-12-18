# RikkaBotan/NexteraBERTv2-JaEn-base-jsnli-gguf

## Resumen

NexteraBERTv2-JaEn-base-jsnli-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-base-jsnli, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder basado en la arquitectura NexteraBERTv2, afinado para tareas de inferencia de relacion entre frases (JSNLI) en japones e ingles, y distribuido en seis niveles de cuantizacion que van desde F32 sin comprimir hasta Q4_K_M de 4 bits.

Su relevancia practica radica en que cada archivo GGUF es autocontenido (pesos, hiperparametros, tokenizador y cabeza de clasificacion) y reduce el peso del modelo hasta 112,4 MiB en Q4_K_M manteniendo un 99,00 % de acuerdo con el modelo fp32 original. Es importante senalar que estos archivos no cargan en llama.cpp ni en `llama-server`/`llama-embedding`, sino que requieren el cargador Python de NexteraBERTv2.cpp, que descomprime los pesos a PyTorch.

El modelo esta pensado para desarrolladores que necesitan un clasificador ligero japones-ingles desplegable en entornos con poca memoria, con licencia CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (tipo transformer bidireccional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | GGUF (contenedor ggml); pesos cuantizados en capas lineales 2D y matriz de embeddings |

## Arquitectura y entrenamiento

El modelo base es un encoder NexteraBERTv2 afinado para clasificacion de secuencias, especificamente para la tarea JSNLI (inferencia de lenguaje natural en japones). La arquitectura es de tipo encoder bidireccional, con pesos bidimensionales de capas lineales y matriz de embeddings cuantizables; las normas, kernels de convolucion, sesgos y tensores pequenos permanecen en float de 32 bits.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. La cuantizacion se realizo con NexteraBERTv2.cpp siguiendo la regla de llama.cpp: los tipos K requieren filas multiplo de 256 pesos y, en caso contrario, se usa el tipo uniforme mas cercano. Los tipos Q5_K_M y Q4_K_M mantienen las proyecciones de salida en 6 bits.

## Capacidades

- Clasificacion de secuencias y pares de frases (inferencia textual tipo NLI) en japones e ingles.
- Inferencia de relacion entre frases (entailment, contradiccion, neutralidad) segun el afinado JSNLI.
- Procesamiento de texto bidireccional mediante encoder, adecuado para extraccion de representaciones.
- Soporte de tokenizador integrado en cada archivo GGUF.
- No dispone de generacion de texto, tool calling, agentes, vision ni audio.
- Capacidades multilingues limitadas a japones e ingles.

## Casos de uso

- Clasificacion de pares de frases en japones e ingles: el modelo evalua si una frase implica, contradice o es neutral respecto a otra, util para sistemas de verificacion de afirmaciones o moderacion de contenido en ambos idiomas.
- Filtrado de duplicados y near-duplicates en corpus bilingues: al comparar pares de oraciones con la cabeza de clasificacion se pueden detectar relaciones de equivalencia o contradiccion en pipelines de limpieza de datos.
- Enrutamiento de consultas en asistentes conversacionales: clasificar la relacion entre la consulta del usuario y candidatos de FAQ permite seleccionar la respuesta correcta con un modelo de 112,4 MiB en Q4_K_M.
- Analisis de coherencia en sistemas de traduccion automatica: comparar la frase original y la traducida para detectar perdidas de significado o contradicciones.
- Clasificacion de comentarios y resenas en japones: el encoder puede etiquetar polaridad o relevancia con baja huella de memoria, adecuado para despliegues en CPU.
- Investigacion en NLP japones: servir como baseline reproducible y ligero para experimentos de NLI en japones con licencia abierta CC-BY-SA-4.0.
- Evaluacion de calidad de datasets sinteticos: verificar que pares generados mantienen la relacion logica esperada antes de incorporarlos a un corpus de entrenamiento.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados corresponden a la fidelidad de la cuantizacion frente al modelo fp32, evaluada sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder). Las puntuaciones distintas del coseno estan multiplicadas por 100.

| Tipo de archivo | Acuerdo con fp32 | Coseno con fp32 | Tamano |
|---|---:|---:|---:|
| F32 | 100,00 | 1,0000 | 633,5 MiB |
| F16 | 100,00 | 1,0000 | 320,8 MiB |
| Q8_0 | 99,80 | 1,0000 | 174,2 MiB |
| Q6_K | 100,00 | 0,9998 | 142,5 MiB |
| Q5_K_M | 99,40 | 0,9994 | 127,0 MiB |
| Q4_K_M | 99,00 | 0,9984 | 112,4 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, JSNLI accuracy, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 112,4 MiB (Q4_K_M) y 633,5 MiB (F32) solo para pesos; el cargador descomprime a PyTorch, por lo que el consumo real en memoria es el del modelo fp32 en RAM/VRAM mas el archivo GGUF.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: no es compatible con llama.cpp, `llama-server` ni `llama-embedding`. Se carga mediante `python/nexterabert_v2_gguf.py` de NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-base-jsnli-gguf | no disponible | no disponible | CC-BY-SA-4.0 | GGUF | Hugging Face |
| NexteraBERTv2-JaEn-base-jsnli (base) | no disponible | no disponible | CC-BY-SA-4.0 | PyTorch | Hugging Face |
| Alternativas encoder japones-ingles | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los archivos GGUF no cargan en llama.cpp ni en `llama-server`/`llama-embedding`; requieren el cargador Python de NexteraBERTv2.cpp.
- La cuantizacion Q4_K_M reduce el acuerdo con fp32 al 99,00 %, lo que puede introducir pequenas variaciones en la clasificacion.
- Solo soporta japones e ingles; no hay soporte multilingue adicional documentado.
- Licencia CC-BY-SA-4.0: obliga a atribucion y a compartir derivados bajo la misma licencia, lo que puede restringir el uso comercial propietario.
- El modelo es un encoder de clasificacion, no un modelo generativo; no debe usarse para generacion de texto ni razonamiento multi-paso.
- No se han publicado datos sobre sesgos, riesgo de alucinacion (no aplica directamente a un clasificador) ni evaluaciones de robustez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsnli-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-base-jsnli
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
