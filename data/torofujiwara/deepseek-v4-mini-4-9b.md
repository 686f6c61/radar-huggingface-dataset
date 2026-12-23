# Torofujiwara/Deepseek-V4-Mini-4.9B

## Resumen
Deepseek-V4-Mini-4.9B es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 4,92 mil millones de parámetros totales, publicado por el usuario Torofujiwara en Hugging Face. No es un entrenamiento desde cero, sino una réplica por transferencia de pesos (weight transfer) de la arquitectura DeepSeek-V4 extraída de `deepseek-ai/DeepSeek-V4-Flash` (284B totales / 13B activos), recortando tensores a una anchura de 1B y conservando 64 de los 256 expertos enrutados por capa.

El modelo conserva las 43 capas originales más el bloque MTP (44 bloques decodificadores), el patrón de tipos de capa SW/CSA/HCA, el tokenizador de V4-Flash con vocabulario de 129.280 tokens y la plantilla de chat oficial. Su propósito declarado es servir como warm-start para fine-tuning a escala ~5B, no como modelo listo para producción: los recortes son con pérdida y no se ha realizado ningún ajuste de instrucciones nuevo.

Es relevante ahora porque permite experimentar con la arquitectura DeepSeek-V4 (MoE con routing por hash, compresores CSA/HCA, mHC) en hardware de consumo, algo inviable con el modelo fuente de 284B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas SW/CSA/HCA, routing por hash en capas 0-2, mHC y bloque MTP |
| Parametros totales | 4.919.831.762 (4,92 B) |
| Parametros activos | ~0,63 B por token (top-2 expertos enrutados, excluyendo MTP) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos almacenados en bfloat16; el modelo fuente usaba FP8 (E4M3) y FP4 (E2M1 empaquetado), dequantizados en el recorte. No se declaran cuantizaciones GGUF publicadas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (7 shards, <= 1,50 GB cada uno; checkpoint de 9,84 GB) |

Datos adicionales: 9.676 tensores, vocabulario de 129.280 tokens (tokenizador de V4-Flash), 43 capas más 1 unidad MTP, 64 expertos enrutados por capa (top-2 activos) más 1 experto compartido. Los expertos enrutados concentran 4,43 B de parámetros (90,0 %). Almacenamiento en bfloat16 con `gate.bias` en float32 y `tid2eid` en int64. Tamaño del repositorio: 9,8 GB.

## Arquitectura y entrenamiento
La arquitectura replica la de DeepSeek-V4-Flash: un transformer MoE con 43 capas que conservan su tipo original según el patrón `compress_ratios` (`0,0,4,128,4,128,...`), es decir, capas SW (sliding window), CSA y HCA. Las tres primeras capas (0, 1 y 2) emplean routing por hash mediante la tabla `tid2eid`. Cada capa mantiene 64 expertos enrutados (top-2 activos) más un experto compartido, y se incluye el bloque MTP (multi-token prediction) del modelo fuente. La atención usa prefijo oculto 1024/4096, proyección Q de bajo rango 384/1024, proyección O agrupada con 4 de 8 grupos (rango 384/1024) y dimensión de cabeza 64/512, con selección de cabezas que preserva grupos. Los compresores CSA, HCA e indexer están recortados del fuente sin inicialización aleatoria. El módulo mHC conserva los primeros 1024 de 4096 dimensiones en cada uno de los 4 flujos residuales.

No hay entrenamiento nuevo. Todo tensor es de tipo COPY (180 tensores, 1,9 %, con solo conversión float32→bfloat16) o SLICE (9.496 tensores, 98,1 %, truncamiento determinista); no existen tensores INIT aleatorios. Los expertos se seleccionaron por norma L2 de las filas de `gate.weight` (4096-d) tomando los top-64 de 256 por capa, y las tablas de routing por hash se reindexaron a los nuevos ids con fallback determinista `(prev + 1) mod 64`. Los pesos FP8/FP4 del fuente se dequantizaron a BF16 con la convención de bloques del `inference/convert.py` oficial (escala E8M0 en bloques 128x128 para FP8 y de 32 valores para FP4); las escalas no se almacenan en este checkpoint.

## Capacidades
- Generación de texto en formato conversacional: incluye la plantilla de chat oficial de DeepSeek-V4 (`chat_template.jinja` y metadatos GGUF), por lo que el prompting tipo instruct funciona.
- Razonamiento y código: hereda la estructura del modelo fuente, pero la calidad está degradada por los recortes con pérdida y la ausencia de instruction tuning nuevo.
- Soporte MoE con routing por hash en las capas iniciales y routing aprendido en el resto.
- Predicción multi-token mediante el bloque MTP incluido.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Warm-start para fine-tuning a escala ~5B: el uso principal declarado por el autor. Se parte de pesos ya entrenados (aunque recortados) y se ajusta con datos propios para recuperar la pérdida del recorte, congelando los tensores COPY y entrenando los SLICE.
- Investigación de arquitecturas MoE de DeepSeek: permite estudiar el routing por hash, los compresores CSA/HCA y el bloque MTP en un modelo de 4,92 B que cabe en una GPU de consumo, algo imposible con el fuente de 284B.
- Experimentos de destilación o adaptación con LoRA: con ~0,63 B de parámetros activos por token, el coste de inferencia y de ajuste es bajo, adecuado para prototipos académicos.
- Evaluación comparativa de técnicas de recorte de MoE: al documentar el pipeline de slicing (COPY/SLICE, selección de expertos por norma L2, preservación de grupos de cabezas), sirve como referencia reproducible para estudiar el impacto del recorte.
- Generación de texto conversacional en pruebas internas: la plantilla de chat embebida permite probar prompts instruct, aunque con calidad degradada respecto al fuente.
- Base para modelos especializados de nicho: tras fine-tuning, podría adaptarse a tareas concretas (clasificación, resumen, generación de código) con presupuesto de cómputo reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: ~9,84 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o más para trabajar con comodidad.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors (por ejemplo, con llama.cpp) para reducir la huella a 4-6 GB en Q4/Q5.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para bfloat16; A100/H100 para fine-tuning a mayor escala.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB en bfloat16 (con margen ajustado) y en tarjetas de 12-16 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados en la información disponible, aunque el formato safetensors y la arquitectura MoE son compatibles con vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Deepseek-V4-Mini-4.9B | 4,92 B / ~0,63 B | no disponible | MIT | Hugging Face (51 descargas) |
| deepseek-ai/DeepSeek-V4-Flash (fuente) | 284 B / 13 B | no disponible | no disponible | Hugging Face |
| kshitijthakkar/deepseek-v4-mini-1B-from-flash | ~1,02 B | no disponible | no disponible | Hugging Face |

Frente al fuente de 284B, este modelo reduce parámetros en un factor de ~58 y parámetros activos en ~20, a costa de calidad por el recorte con pérdida. Frente al slice parcial de 1B anterior, incorpora las 43 capas completas (frente a 24 de 43), 64 expertos por capa (frente a 16 de 256), tensores de compresores e indexer recortados del fuente (frente a inicialización aleatoria) y tablas de routing por hash reindexadas de forma determinista.

## Limitaciones y advertencias
- Calidad degradada: los recortes son con pérdida y no hubo instruction tuning nuevo; el propio autor advierte de un rendimiento inferior en chat y código respecto al fuente de 284B hasta que se fine-tune.
- Sin escalas de cuantización: los tensores FP8/FP4 del fuente se dequantizaron a BF16 y las escalas no se almacenan, lo que impide reproducir exactamente la cuantización original.
- Idiomas no declarados: no hay información sobre cobertura multilingüe.
- Contexto desconocido: la longitud de contexto no está especificada en la información disponible.
- Riesgo de alucinación: al ser un modelo sin ajuste de instrucciones, es esperable un comportamiento conversacional inestable y propenso a errores.
- Licencia MIT: permite uso comercial, pero al derivar de DeepSeek-V4-Flash conviene verificar las condiciones del modelo fuente.
- Adopción mínima: 51 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni benchmarks publicados.
- Uso previsto: warm-start para fine-tuning, no despliegue directo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Torofujiwara/Deepseek-V4-Mini-4.9B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Slice parcial anterior: https://huggingface.co/kshitijthakkar/deepseek-v4-mini-1B-from-flash
