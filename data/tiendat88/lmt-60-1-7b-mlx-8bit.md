# Tiendat88/LMT-60-1.7B-mlx-8bit

## Resumen

LMT-60-1.7B-mlx-8bit es una cuantización de 8 bits en formato MLX de NiuTrans/LMT-60-1.7B, un modelo especializado en traducción automática con 1,7 mil millones de parámetros y soporte para 60 idiomas. La conversión la ha realizado el usuario de la comunidad Tiendat88 y está pensada para ejecutarse en Apple Silicon mediante la librería mlx-lm. El repositorio ocupa 1,83 GB, frente a los 4,06 GB de los pesos originales.

El modelo base pertenece a la familia Qwen3 (según los tags del repositorio), lo que implica una arquitectura transformer con atención estándar y capacidades multilingües amplias. El pipeline declarado es translation y cubre idiomas como inglés, chino, español, árabe, japonés, vietnamita, hindi, coreano y una larga lista de lenguas adicionales, incluyendo algunas de bajos recursos como el tibetano (bo) o el mongol (mvf).

Su relevancia actual radica en que permite ejecutar localmente en portátiles y equipos Mac con Apple Silicon un modelo de traducción de 60 idiomas con una pérdida mínima de calidad respecto al original (perplejidad idéntica en la medición publicada y 95,8 % de coincidencia top-1 en vietnamita). Es una opción práctica para traducción offline, prototipado y despliegue en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tags) |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX); existe también una variante de 6-bit del mismo autor |
| Idiomas soportados | 60 idiomas, entre ellos en, zh, ar, es, de, fr, it, ja, nl, pl, pt, ru, tr, bg, bn, cs, da, el, fa, fi, hi, hu, id, ko, nb, ro, sk, sv, th, uk, vi, am, az, bo, he, hr, hy, is, jv, ka, kk, km, ky, lo, mvf, mr, ms, my, ne, ps, si, sw, ta, te, tg, tl, ug, ur, uz, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo base NiuTrans/LMT-60-1.7B sigue una arquitectura transformer de 1,7 mil millones de parámetros, etiquetada con la familia Qwen3 en los metadatos de la conversión. Esta cuantización mantiene esa arquitectura sin cambios estructurales: se aplica cuantización de peso a 8 bits en el formato nativo MLX para Apple Silicon.

La model card de esta conversión no documenta los datos de entrenamiento, el número de tokens utilizados, la composición del corpus ni si hubo fases de RLHF o DPO. El autor remite explícitamente a la model card original de NiuTrans/LMT-60-1.7B para consultar los detalles de entrenamiento, limitaciones y citación. Tampoco se detalla ninguna innovación técnica como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Traducción automática entre 60 idiomas, including destinos de bajos recursos como tibetano, mongol, jemer, lao y uzbeko.
- Generación de texto condicionada a una instrucción de traducción en formato chat.
- Soporte multilingüe amplio, cubriendo lenguas indoeuropeas (es, fr, de, it, pt, pl, ru, hi), semíticas (ar, he), asiáticas orientales (zh, ja, ko, yue) y africanas (am, sw).
- Ejecución en Apple Silicon mediante mlx-lm, tanto por CLI como por API de Python.
- No hay evidencia en la información disponible de soporte de tool calling, razonamiento multi-paso, visión ni modo thinking.

## Casos de uso

- Traducción offline en equipos Mac: ejecutar el modelo con mlx-lm en un portátil Apple Silicon para traducir documentos sin conexión a internet, aprovechando el tamaño reducido de 1,83 GB.
- Traducción de contenidos web de bajo volumen: integrar el modelo en un script de Python que reciba cadenas en inglés y las traduzca a uno de los 60 idiomas soportados antes de publicarlas.
- Prototipado de aplicaciones multilingües: usar la API de mlx-lm para generar traducciones de prueba durante el desarrollo de interfaces o chatbots sin depender de servicios en la nube.
- Traducción de documentación técnica: procesar archivos Markdown o de texto plano en lotes, aprovechando la ventana de contexto (no publicada, por lo que conviene fragmentar el texto de entrada).
- Evaluación comparativa de cuantizaciones: el propio autor publica métricas frente al original y la variante de 6 bits, por lo que este modelo sirve para validar cómo afecta la cuantización a la calidad de traducción antes de llevarlo a producción.
- Traducción asistida en aplicaciones de escritorio macOS: incrustar el modelo en una app nativa escrita en Swift o Python que use el framework MLX para ofrecer traducción local sin costes de API.
- Generación de subtítulos o textos multilingües en entornos de investigación: traducir corpus de evaluación (por ejemplo, FLEURS, como usa el autor) a distintos idiomas para experimentos lingüísticos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmark estándar (MMLU, HumanEval, GSM8K, BLEU, etc.), pero sí compara la cuantización con el modelo original mediante métricas de deriva sobre 13.797 tokens de vietnamita del conjunto de test FLEURS:

| Modelo | Tamano | Perplejidad ↓ | KL ↓ | Coincidencia top-1 ↑ |
|---|---|---|---|---|
| Original (NiuTrans/LMT-60-1.7B) | 4,06 GB | 16,98 | – | – |
| 8-bit (este modelo) | 1,83 GB | 16,98 | 0,0048 | 95,8 % |
| 6-bit (Tiendat88/LMT-60-1.7B-mlx-6bit) | 1,40 GB | 17,32 | 0,0202 | 90,9 % |

El propio autor advierte de que estas cifras miden la deriva respecto al original y no la calidad de la respuesta, y que solo se ha evaluado en vietnamita. No se han publicado resultados de benchmarks en la información disponible para el resto de idiomas.

## Requisitos de hardware

- VRAM (o memoria unificada en Apple Silicon): el repo ocupa 1,83 GB; a ello hay que sumar la memoria del tokenizador, buffers y espacio para KV cache. Con contexto corto, debería funcionar holgadamente con 4 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra), ya que MLX solo se ejecuta en Mac con chip Apple.
- Cabe en GPU de consumidor: sí, en cualquier Mac con chip Apple (incluso con 8 GB de RAM unificada), siempre que se use mlx-lm.
- Opciones de despliegue: mlx-lm (CLI y Python) es la vía oficial. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI, dado que el formato de pesos es MLX y no GGUF ni safetensors estándar de Hugging Face Transformers.
- Latencia y throughput estimados: no disponibles; la model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Tiendat88/LMT-60-1.7B-mlx-8bit | 1,7B | No disponible | apache-2.0 | Repo comunitario, 1,83 GB | MLX safetensors 8-bit |
| NiuTrans/LMT-60-1.7B | 1,7B | No disponible | apache-2.0 | Repo oficial, 4,06 GB | Safetensors originales |
| Tiendat88/LMT-60-1.7B-mlx-6bit | 1,7B | No disponible | apache-2.0 | Repo comunitario, 1,40 GB | MLX safetensors 6-bit |

Frente a los otros dos modelos de la misma familia, este modelo ocupa un punto intermedio: más pequeño que el original y con menor deriva respecto a él, pero más grande que la variante de 6 bits y con mejor fidelidad (perplejidad 16,98 persistent frente a 17,32). Las métricas de deriva solo están medidas en vietnamita.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: la model card aclara que el autor, Tiendat88, no tiene afiliación con los autores originales (NiuTrans). Para uso en producción conviene validar el resultado frente al modelo original en los idiomas objetivo.
- Evaluación parcial: las métricas de deriva publicadas solo cubren vietnamita (13.797 tokens de FLEURS). El comportamiento en español, árabe, hindi, tibetano o el resto de idiomas soportados no está medido en la información disponible.
- Riesgo de alucinación: no hay datos específicos sobre tasas de alucinación; en tareas de traducción, el principal riesgo es la deriva terminológica o la omisión de contenido en segmentos largos.
- Limitación de contexto: la longitud de contexto no está documentada, lo que impide garantizar el comportamiento en documentos extensos sin fragmentación previa.
- Restricciones de plataforma: MLX solo funciona en macOS con Apple Silicon. No es desplegable en GPU NVIDIA o AMD ni en servidores Linux sin ese hardware.
- Licencia: apache-2.0, permisiva y apta para uso comercial, siempre que se respete la atribución indicada en la licencia original del modelo base.
- Sesgos: no se documentan sesgos conocidos, pero el autor remite a la model card de NiuTrans/LMT-60-1.7B para ver los detalles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/LMT-60-1.7B-mlx-8bit
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-1.7B
- Variante 6-bit: https://huggingface.co/Tiendat88/LMT-60-1.7B-mlx-6bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
