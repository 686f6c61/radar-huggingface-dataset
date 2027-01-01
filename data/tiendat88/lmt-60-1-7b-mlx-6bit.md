# Tiendat88/LMT-60-1.7B-mlx-6bit

## Resumen

LMT-60-1.7B (MLX 6-bit) es una conversión cuantizada a 6 bits en formato MLX del modelo de traducción NiuTrans/LMT-60-1.7B, una familia de modelos basados en Qwen3 orientados a traducción automática y cubriendo 60 idiomas (entre ellos el español). La ha publicado el usuario Tiendat88 como conversión comunitaria no afiliada a los autores originales, pensada para ejecutar el modelo en Mac con chip Apple mediante la librería mlx-lm. El repositorio ocupa 1,4 GB, frente a los 4,06 GB del modelo original, y no requiere GPU dedicada.

El modelo resuelve traducción multilingüe mediante indicaciones del tipo "Translate the following text from English into Vietnamese:" seguido del texto, con orientación particular a pares que incluyen el vietnamita. Su relevancia actual radica en que permite ejecutar localmente un traductor de 60 idiomas en Apple silicon con una huella de memoria reducida, manteniendo una perplejidad en vietnamita de 17,32 frente a 16,98 del original (KL de 0,0202 y 90,9 % de coincidencia en top-1 sobre 13.797 tokens de FLEURS). El autor advierte de que esas métricas miden la deriva respecto al original y no la calidad final de las traducciones, y que no se midió el impacto en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia Qwen3 (transformer denso), según la etiqueta qwen3; detalles de diseño no disponibles |
| Parametros totales | 1,7 B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (existen versiones 6-bit y 8-bit MLX y el original a precisión completa) |
| Idiomas soportados | 60: en, zh, ar, es, de, fr, it, ja, nl, pl, pt, ru, tr, bg, bn, cs, da, el, fa, fi, hi, hu, id, ko, nb, ro, sk, sv, th, uk, vi, am, az, bo, he, hr, hy, is, jv, ka, kk, km, ky, lo, mvf, mr, ms, my, ne, ps, si, sw, ta, te, tg, tl, ug, ur, uz, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Biblioteca | mlx / mlx-lm |
| Tamano del repositorio | 1,4 GB |
| Modelo base | NiuTrans/LMT-60-1.7B (relación: cuantizado) |

## Arquitectura y entrenamiento

El modelo es una cuantización a 6 bits en formato MLX del base NiuTrans/LMT-60-1.7B, que la etiqueta del repositorio identifica como de la familia Qwen3 y de tipo denso (sin expertos mezclados). Al ser una conversión comunitaria, el entrenamiento del original no se detalla en la información disponible: no hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF/DPO) ni innovaciones técnicas del modelo base. Se recomienda consultar la model card original para obtener esos detalles.

En la conversión, el autor mide la deriva sobre 13.797 tokens de texto vietnamita del conjunto de test FLEURS: el original obtiene una perplejidad de 16,98; la versión 8-bit, 16,98 (KL de 0,0048 y 95,8 % de coincidencia en top-1) y la 6-bit, 17,32 (KL de 0,0202 y 90,9 % de coincidencia en top-1). El autor recalca que estas cifras indican cuánto se desvía la compresión respecto al original y no la calidad de las traducciones, y que solo se midió en vietnamita. No se documentan técnicas de decodificación especulativa u otras optimizaciones aparte del propio formato MLX.

## Capacidades

- Traducción multilingüe entre 60 idiomas, incluidos el español, el inglés, el chino, el vietnamita y el árabe, mediante indicaciones en formato cadena de texto con el par origen-destino y el texto a traducir.
- Edición fina de traducciones y traducción automática a nivel de oración o párrafo (pipeline declarado: translation).
- Multilingüe amplio: 60 idiomas identificados, con etiquetas BCP-47 adicionales como mvf, yue o nb.
- Cobertura de lenguas de baja representación (am, km, lao, my, ne, ps, si, sw, ug, uz, etc.), aunque sin métricas publicadas por idioma.
- No se documentan capacidades de generación general, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; la model card se limita a la tarea de traducción.

## Casos de uso

- Traducción local en Mac para desarrolladores: con 1,4 GB y mlx-lm, un propietario de un Apple silicon puede traducir texto sin conexión ni GPU dedicada; basta un prompt "Translate the following text from English into Spanish:".
- Traducción de documentación técnica y README: cubre 60 idiomas y permite procesar lotes de texto en local, reduciendo la dependencia de APIs de pago.
- Localización de aplicaciones y webs en español y otros idiomas europeos: el modelo soporta es, fr, de, it, pt, nl, pl y lenguas nórdicas, por lo que puede usarse en pipelines de localización antes de la revisión humana.
- Atención al cliente multilingüe: integrar el modelo en backend para traducir mensajes de usuario en idiomas como ar, hi o ru al español, aunque la latencia y la calidad en esos pares no se han medido.
- Traducción en entornos aislados (air-gapped) o con requisitos de privacidad: al ejecutarse localmente con mlx-lm y licencia Apache 2.0, puede desplegarse en entornos sin salida a internet para documentos sensibles.
- Investigación en traducción automática: como punto de partida cuantizado y ligero para experimentar con pocos recursos, comparando deriva respecto al original con los datos publicados (perplejidad 17,32 frente a 16,98).
- Procesamiento de textos de comunidades lingüísticas minoritarias (am, km, sw, yue): el modelo cubre 60 idiomas, incluidos varios de baja representación, útil para prototipos de traducción en contextos con pocos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de la tarea de traducción (BLEU, COMET, etc.) en la información disponible. La model card solo aporta métricas de deriva de la cuantización respecto al modelo original, medidas sobre 13.797 tokens de vietnamita del test de FLEURS:

| Variante | Tamano | Perplejidad ↓ | KL ↓ | Coincidencia top-1 ↑ |
|---|---|---|---|---|
| Original (NiuTrans/LMT-60-1.7B) | 4,06 GB | 16,98 | – | – |
| 8-bit MLX (Tiendat88) | 1,83 GB | 16,98 | 0,0048 | 95,8 % |
| 6-bit MLX (este modelo) | 1,40 GB | 17,32 | 0,0202 | 90,9 % |

El autor aclara que estos números muestran la deriva de la compresión, no la calidad de las respuestas, y que no se midieron otros idiomas distintos del vietnamita.

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB; el peso de los ficheros MLX 6-bit ronda esa cifra, por lo que la inferencia necesita memoria unificada suficiente para cargar los pesos más la caché de contexto y el tokenizador (VRAM exacta no disponible).
- Plataforma obligatoria: Apple silicon (Mac con chip Apple) para ejecutar con mlx-lm; no se indica compatibilidad con CUDA ni con llama.cpp, GGUF u otras librerías.
- GPU recomendadas: no disponible; el formato MLX está orientado a la memoria unificada de los SoC Apple, no a GPU NVIDIA.
- Cabe en Apple silicon de gama consumer: con 1,4 GB de pesos es viable en Mac con poco menos de 8 GB de memoria unificada, aunque no se han publicado requisitos mínimos oficiales.
- Despliegue: `pip install mlx-lm` y ejecución con `mlx_lm.generate` o la API Python (`load`, `generate`), según los ejemplos de la model card.
- Latencia y rendimiento: no disponibles; no se han publicado mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| Tiendat88/LMT-60-1.7B-mlx-6bit (este) | 1,7 B | 1,40 GB | no disponible | Apache 2.0 | MLX safetensors 6-bit | Conversión comunitaria; perplejidad vietnamita 17,32, KL 0,0202, top-1 90,9 % |
| Tiendat88/LMT-60-1.7B-mlx-8bit | 1,7 B | 1,83 GB | no disponible | Apache 2.0 | MLX safetensors 8-bit | Misma conversión a 8 bits; KL 0,0048, top-1 95,8 % |
| NiuTrans/LMT-60-1.7B (original) | 1,7 B | 4,06 GB | no disponible | Apache 2.0 | no disponible | Modelo base de traducción en 60 idiomas; perplejidad vietnamita 16,98 |

No se dispone de datos de modelos comparables de otros proveedores (mismo tamaño o misma tarea) en la información proporcionada. La comparación se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- Es una conversión de la comunidad (Tiendat88), no oficial de NiuTrans; el autor del repositorio lo indica explícitamente.
- Las métricas publicadas miden la deriva frente al original y solo en vietnamita; el impacto de la cuantización a 6 bits en el resto de los 60 idiomas (incluido el español) no se ha medido.
- Con 6 bits hay una pérdida mensurable de precisión: KL de 0,0202 y 90,9 % de coincidencia top-1 frente a los 0,0048 y 95,8 % de la variante 8-bit; si la calidad es crítica, considerar la 8-bit.
- No hay información sobre sesgos, riesgo de alucinación ni calidad específica por par de idiomas; el modelo no está documentado para generación abierta, razonamiento ni código.
- Solo se ha verificado el formato MLX y la librería mlx-lm para Apple silicon; no hay indicios de soporte para GPU NVIDIA, llama.cpp, vLLM ni TGI.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; se permite uso comercial, pero conviene revisar la model card del original para detalles de atribución y limitaciones.
- El alcance del recuento de parámetros no está verificado; no se deben inferir tamaños de pesos o VRAM a partir del nombre.
- No se han publicado requisitos mínimos de memoria ni mediciones de latencia/throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/LMT-60-1.7B-mlx-6bit
- Modelo base original: https://huggingface.co/NiuTrans/LMT-60-1.7B
- Variante 8-bit de la misma conversión: https://huggingface.co/Tiendat88/LMT-60-1.7B-mlx-8bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
