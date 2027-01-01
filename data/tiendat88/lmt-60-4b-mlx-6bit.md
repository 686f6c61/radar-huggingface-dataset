# Tiendat88/LMT-60-4B-mlx-6bit

## Resumen

LMT-60-4B-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo de traducción NiuTrans/LMT-60-4B, preparada por el usuario Tiendat88 para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base está orientado a traducción automática multilingüe y cubre 60 idiomas, integrando el inglés, el chino, el español y una amplia lista de lenguas de Asia, Europa del Este, Oriente Medio y África.

El repositorio ocupa 3,3 GB (3,27 GB según la model card) y se distribuye como safetensors cuantizados en 6 bits, lo que permite ejecutar un modelo etiquetado como "4B" en equipos Mac con memoria unificada moderada. La conversión es comunitaria y no está afiliada a NiuTrans, el autor original del modelo base.

Su relevancia radica en que ofrece una alternativa de despliegue local para traducción multilingüe de amplia cobertura idiomática en hardware Apple, con una pérdida de calidad medida y documentada frente al original en términos de perplejidad y acuerdo top-1 sobre texto en vietnamita.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (según el tag `qwen3` del repositorio); detalles del modelo base no disponibles |
| Parametros totales | No disponible (el nombre indica 4B, pero el recuento no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); existe también una variante comunitaria en 8 bits |
| Idiomas soportados | 60 idiomas: en, zh, ar, es, de, fr, it, ja, nl, pl, pt, ru, tr, bg, bn, cs, da, el, fa, fi, hi, hu, id, ko, nb, ro, sk, sv, th, uk, vi, am, az, bo, he, hr, hy, is, jv, ka, kk, km, ky, lo, mvf, mr, ms, my, ne, ps, si, sw, ta, te, tg, tl, ug, ur, uz, yue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors cuantizados (formato MLX) |

## Arquitectura y entrenamiento

El modelo base NiuTrans/LMT-60-4B presenta un tag `qwen3`, lo que sugiere una arquitectura transformer de la familia Qwen3 adaptada o entrenada para traducción multilingüe. No se dispone de información detallada sobre número de capas, dimensiones internas, datos de entrenamiento, número de tokens vistos, composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card del repositorio cuantizado remite explícitamente a la del modelo base para esos detalles.

La conversión a MLX 6-bit se ha validado sobre 13.797 tokens de texto en vietnamita procedentes de frases de test de FLEURS. Frente a la versión original (8,82 GB), la versión de 6 bits (3,27 GB) presenta una perplejidad de 15,42 frente a 15,15 del original, una divergencia KL de 0,0151 y un acuerdo top-1 del 93,8 %; la variante de 8 bits (4,27 GB) obtiene perplejidad 15,16, KL 0,0028 y acuerdo top-1 del 96,8 %. Estas métricas miden la deriva respecto al original, no la calidad final de las traducciones, y no se han medido para idiomas distintos del vietnamita.

## Capacidades

- Traducción automática multilingüe entre 60 idiomas, incluyendo pares con inglés, chino, español, alemán, francés, japonés, coreano, árabe, hindi, ruso y vietnamita, entre otros.
- Uso mediante prompts de traducción con instrucciones en lenguaje natural (por ejemplo, "Translate the following text from English into Vietnamese: ...").
- Soporte de plantilla de chat (`apply_chat_template`) a través del tokenizer de mlx-lm.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido; la model card no las menciona.
- Capacidades multilingües amplias por diseño, aunque la evaluación publicada de la cuantización solo cubre vietnamita.

## Casos de uso

- Traducción local en Mac para desarrolladores: integración de mlx_lm en scripts de Python para traducir documentación técnica o textos de producto sin salida a la nube, aprovechando los 3,27 GB del modelo cuantizado.
- Localización de contenidos en pipelines editoriales: traducción por lotes de artículos, fichas de producto o correos entre los 60 idiomas cubiertos, con inferencia en hardware Apple.
- Procesamiento de texto multilingüe en aplicaciones de escritorio: incrustar el modelo en apps macOS que necesiten traducción sin conexión, con la ventaja de que MLX se integra de forma nativa en el ecosistema Apple.
- Prototipado de sistemas de traducción con modelos Qwen3: servir de base para experimentos que requieran un modelo de traducción multilingüe de tamaño moderado y licencia permisiva, con la opción de comparar frente a la variante de 8 bits.
- Traducción de soporte y atención al cliente: generar borradores de respuestas en el idioma del usuario a partir de plantillas en inglés o español, usando prompts con plantilla de chat.
- Investigación sobre cuantización: emplear este repositorio junto con las métricas publicadas (perplejidad, KL y acuerdo top-1) como referencia para estudiar el impacto de la cuantización 6-bit en modelos de traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU/COMET) en la información disponible. La única evaluación publicada es la comparación de deriva de cuantización sobre 13.797 tokens en vietnamita (FLEURS):

| Versión | Tamaño | Perplejidad ↓ | KL ↓ | Acuerdo top-1 ↑ |
|---|---|---|---|---|
| Original | 8,82 GB | 15,15 | – | – |
| MLX 8-bit | 4,27 GB | 15,16 | 0,0028 | 96,8 % |
| MLX 6-bit (este repo) | 3,27 GB | 15,42 | 0,0151 | 93,8 % |

## Requisitos de hardware

- Repositorio de 3,3 GB; la memoria unificada necesaria para inferencia será algo superior al tamaño de los pesos más el overhead del runtime, aunque el dato exacto de VRAM no está disponible.
- Diseñado para Apple Silicon (chips M1, M2, M3 y superiores con memoria unificada suficiente); requiere la librería mlx-lm.
- No está pensado para GPU NVIDIA; para esos entornos sería necesario emplear el modelo base o conversiones a otros formatos (no disponibles en este repositorio).
- Despliegue mediante mlx-lm (CLI `mlx_lm.generate` o API de Python `mlx_lm.load`).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiendat88/LMT-60-4B-mlx-6bit | 3,27 GB (repo) | 60 | apache-2.0 | Hugging Face, formato MLX |
| Tiendat88/LMT-60-4B-mlx-8bit | 4,27 GB (repo) | 60 | apache-2.0 | Hugging Face, formato MLX |
| NiuTrans/LMT-60-4B (original) | 8,82 GB (pesos) | 60 | apache-2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (traducción multilingüe cuantizada para MLX) en los datos proporcionados.

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial: el repositorio no está afiliado a NiuTrans y la licencia apache-2.0 se hereda del modelo base.
- Pérdida de calidad documentada frente al original: la perplejidad pasa de 15,15 a 15,42 y el acuerdo top-1 baja al 93,8 % sobre vietnamita; en otros idiomas el efecto de la cuantización no está medido.
- Solo se ha evaluado la deriva sobre texto en vietnamita; no hay evaluación publicada de calidad de traducción para los 60 idiomas.
- No se dispone de datos sobre longitud de contexto, lo que limita el diseño de casos que requieran documentos largos sin validación previa.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera del ámbito de la traducción.
- Exclusivo de Apple Silicon y mlx-lm: no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI salvo mediante el modelo base o conversiones adicionales.
- Recuento de descargas y likes a cero en el momento de la ficha: no existe evidencia de uso o mantenimiento comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/LMT-60-4B-mlx-6bit
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-4B
- Variante MLX 8-bit: https://huggingface.co/Tiendat88/LMT-60-4B-mlx-8bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
