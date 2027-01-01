# superbolt-labs/LFM3-VL-2B-GGUF

## Resumen

LFM3-VL-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo vision-lenguaje LiquidAI/LFM3-VL-2B, publicada por superbolt-labs bajo su esquema "SuperBolt Dynamic". Se trata de un modelo multimodal de aproximadamente 1.728 millones de parametros (2B nominales) que combina codificador visual y decodificador de texto para tareas de comprension de imagen y generacion de texto conversacional. La cuantizacion se ha calibrado con una matriz de importancia disjunta sobre cinco dominios y se ha verificado midiendo la divergencia KL en FP64 contra la referencia BF16, lo que permite consultar el compromiso calidad-tamano con cifras concretas.

El paquete resulta relevante porque incluye el proyector multimodal en precision completa (mmproj BF16 de 362 MiB) y cabezas de borrador especulativo "DSpark" (en Q8_0 y BF16) que aceleran la decodificacion sin perder fidelidad, ademas de la matriz de importancia y los recibos de verificacion. La arquitectura subyacente, segun la model card, alterna capas de atencion completa GQA (6 capas) con capas convolucionales/lineales (13 capas) y de atencion deslizante con ventana w=256 (5 capas), con un limite nativo de contexto por peticion de 125K tokens. El tamaño del repositorio (18,5 GB) refleja la suma de todas las variantes de cuantizacion y archivos auxiliares, no un unico peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 6 capas de atencion completa GQA, 13 capas convolucionales/lineales y 5 capas de atencion deslizante (w=256); codificador visual + decodificador de texto |
| Parametros totales | 1.728.801.600 (metadatos del Hub; 2B nominales) |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | 125K tokens por peticion (limite nativo); capacidad total de KV compartida superior en despliegues concurrentes |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL; proyector en BF16; borradores DSpark en Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base LiquidAI/LFM3-VL-2B; revisar terminos) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B es un modelo multimodal de tipo vision-lenguaje. La informacion disponible detalla la composicion de capas relevante para el coste de KV: 6 capas de atencion completa con GQA, 13 capas convolucionales o lineales y 5 capas de atencion deslizante con ventana de 256 tokens. Esta mezcla explica el consumo de cache KV indicado en la model card: 6,38 KiB/token en Q8_0, 12,00 KiB/token en BF16 y 3,38 KiB/token en Q4_0, con un limite nativo de 125K tokens por peticion.

La contribucion de superbolt-labs no es el entrenamiento, sino la cuantizacion: "SuperBolt Dynamic GGUF", guiada por sensibilidad y calibrada con una matriz de importancia disjunta sobre cinco dominios. Cada variante se evalua con divergencia KL exacta en FP64 contra la referencia BF16 y con la tasa de coincidencia Top-1%. Ademas se incorporan cabezas de decodificacion especulativa DSpark para acelerar la generacion. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens, ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multirrondo.
- Comprension multimodal de imagenes mediante el proyector mmproj BF16 incluido.
- Decodificacion especulativa mediante las cabezas DSpark, con hojas Q8_0 (340 MiB) y BF16 (633 MiB).
- Compatibilidad con el ecosistema llama.cpp y con endpoints compatibles (etiqueta endpoints_compatible).
- Soporte de plantillas de chat mediante la opcion --jinja de llama-server.
- Capacidad de tool calling y de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de descripcion de imagenes en local: usando el mmproj BF16 junto con el GGUF cuantizado en un servidor llama.cpp, se pueden generar descripciones y respuestas sobre imagenes sin salida a la nube, con un modelo de 2B que cabe en GPU de consumo.
- Servicio en equipo con VRAM limitada: la variante Q4_K_XL (1,82 GiB) mas el proyector y las cachés deja margen en GPUs de 8 GB, permitiendo atender conversaciones con contexto largo (hasta 125K tokens por peticion) con caches KV en Q8_0.
- Atencion al cliente con contexto extenso: el limite nativo de 125K tokens y la capacidad de cache KV compartida (hasta 3,40M tokens en 24 GB con Q8_0) permiten mantener historiales largos y varias sesiones concurrentes en el mismo servidor.
- Extraccion de informacion de documentos escaneados o capturas: el codificador visual con el proyector BF16 permite alimentar imagenes y preguntar por contenido concreto en un flujo automatizado.
- Despliegue en pipelines de CI/CD o backends internos: al ser GGUF y compatible con endpoints, se puede envolver en un servicio HTTP con llama-server (-fa activada, --jinja) y consumir desde aplicaciones existentes.
- Aceleracion en produccion con decodificacion especulativa: utilizando el borrador DSpark Q8_0 se obtienen tasas como 89,7 tok/s en Q4_K_XL o 90,3 tok/s en Q3_K_XL en GB10 frente a 73,5 y 75,0 tok/s sin borrador, con lo que la latencia interactiva baja sin cambiar el modelo.
- Evaluacion de compromiso calidad-tamano: los recibos de KLD permiten elegir la cuantizacion segun tolerancia (Q8_0 con KLD 0,0022 frente a Q3_K_XL con 0,1326) para entornos con restricciones de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si existen recibos de fidelidad y velocidad de las cuantizaciones, que se reproducen a continuacion:

| GGUF | Tamano | KLD medio | Top-1% | GB10 base (tg128) | GB10 especulativo | KV disponible 8G (Q8_0) |
|---|---:|---:|---:|---:|---:|---:|
| SB-Q8_0 | 2,32 GiB | 0,0022 | 97,93% | 59,3 tok/s | 74,5 tok/s | 4,9G (783K) |
| SB-Q6_K_XL | 2,06 GiB | 0,0050 | 96,80% | 65,7 tok/s | no disponible | 5,1G (824K) |
| SB-Q5_K_XL | 1,94 GiB | 0,0123 | 95,21% | 69,8 tok/s | no disponible | 5,3G (843K) |
| SB-Q4_K_XL | 1,82 GiB | 0,0418 | 91,57% | 73,5 tok/s | 89,7 tok/s | 5,4G (863K) |
| SB-IQ4_XS | 1,74 GiB | 0,0578 | 89,85% | 77,5 tok/s | 81,6 tok/s | 5,5G (876K) |
| SB-Q3_K_XL | 1,60 GiB | 0,1326 | 84,58% | 75,0 tok/s | 90,3 tok/s | 5,6G (898K) |

La tabla original tambien incluye la columna de KV disponible para 24G (20,2G/3,32M en Q8_0, etc.). La verificacion se hizo con divergencia KL exacta en FP64 contra la referencia BF16; las variantes IQ3_XXS (0,2285 nats), Q2_K_XL (0,3493) e IQ2_M (0,4079) se descartaron por superar el umbral de 0,20 nats.

## Requisitos de hardware

- VRAM de inferencia: los pesos cuantizados ocupan entre 1,60 GiB (Q3_K_XL) y 2,32 GiB (Q8_0); sumar el proyector BF16 (362 MiB) y el borrador DSpark Q8_0 (340 MiB) si se usa decodificacion especulativa.
- Cache KV: 6,38 KiB/token en Q8_0, 12,00 KiB/token en BF16 y 3,38 KiB/token en Q4_0. Para 125K tokens por peticion en Q8_0 se requieren aproximadamente 800 MiB por peticion.
- Envidia GB10 (referencia de la model card): alrededor de 7 GB libres para pesos y 4,9 GB a 20,8 GB de KV segun cuantizacion y memoria disponible; las cifras de 8G y 24G indican que cabe con holgura en GPUs de 8 GB y 24 GB.
- Cabe en GPUs de consumo: con Q4_K_XL o IQ4_XS (1,74-1,82 GiB) mas proyector y KV reducido es viable en tarjetas de 8 GB (por ejemplo, RTX 4060/4070 o superiores con contexto moderado). Para contexto completo de 125K en Q8_0 conviene partir de 16-24 GB (RTX 4090, RTX 3090, A5000).
- Despliegue: llama.cpp (llama-server, llama-cli), Ollama (si envuelve el GGUF), otros frontales compatibles con GGUF. Se recomienda activar -fa 1 y --jinja y -ngl 99.
- Latencia y throughput medidos en GB10: 59,3 tok/s (Q8_0 base) hasta 77,5 tok/s (IQ4_XS base); con borrador DSpark se alcanzan hasta 90,3 tok/s (Q3_K_XL). No se publican cifras de prefill (pp2048 aparece sin valor) ni datos en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| LFM3-VL-2B (SuperBolt Dynamic GGUF) | 1,73B | 125K por peticion | other | GGUF en Hugging Face, llama.cpp | KLD 0,0022 (Q8_0) a 0,1326 (Q3_K_XL); 59-90 tok/s en GB10 |
| LiquidAI/LFM3-VL-2B (base) | 1,73B | no disponible | other | pesos completos en Hugging Face | referencia BF16 sin recibos de KLD en la info disponible |
| LFM2-VL-1.6B | no disponible | no disponible | other | Hugging Face | no disponible |
| Alternativas multilingues/pequenas (p. ej. Qwen2.5-VL-3B) | no disponible | no disponible | Apache 2.0 | Hugging Face | no disponible |

La informacion proporcionada no incluye resultados comparativos con otros modelos; la comparativa se limita a los datos disponibles del modelo base y de las variantes del repositorio. Para comparar con alternativas externas habria que consultar fuentes adicionales no incluidas aqui.

## Limitaciones y advertencias

- Licencia: figura como "other" y depende del modelo base LiquidAI/LFM3-VL-2B; antes de uso comercial hay que consultar los terminos exactos del autor original (no detallados en la informacion disponible).
- Calidad: las variantes Q3_K_XL e IQ4_XS presentan KLD mas alto (0,1326 y 0,0578) y menor coincidencia Top-1% (84,58% y 89,85%), por lo que para tareas sensibles conviene Q8_0, Q6_K_XL o Q5_K_XL.
- Las variantes por debajo de 0,20 nats no estan incluidas; no existen pesos Q2/IQ3/IQ2 en este repositorio.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al tratarse de un modelo de 2B, es esperable mayor tasa de errores en razonamiento complejo y contextos muy largos.
- Idioma: no se declaran idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Vision: depende del proyector mmproj BF16; si se omite en el despliegue, el modelo no puede procesar imagenes.
- Contexto: 125K es el limite nativo por peticion; las cifras de millones de tokens (3,3M, etc.) corresponden a capacidad KV agregada en concurrencia y no implican que una sola peticion admita ese contexto.
- Rendimiento medido solo en GB10 en la informacion disponible; en otras GPUs o CPUs las cifras pueden variar y no hay datos oficiales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/LFM3-VL-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/lfm3-vl-2b-6b32c7efd2dbbf86941de864
- Recetas de despliegue: https://github.com/superbolt-labs/recipes
