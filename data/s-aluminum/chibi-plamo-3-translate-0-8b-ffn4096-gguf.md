# s-aluminum/chibi-PLaMo-3-Translate-0.8B-ffn4096-GGUF

## Resumen

chibi-PLaMo-3-Translate-0.8B-ffn4096-GGUF es una version comprimida y destilada del modelo de traduccion japones-ingles `pfnet/plamo-3-translate-0.8b` de Preferred Networks. El autor, s-aluminum, aplica poda estructural de neuronas FFN (de 6144 a 4096, un 33% menos) mediante Wanda-SwiGLU, reduce el vocabulario de 107.520 a 65.536 tokens eliminando 51 idiomas no relevantes y destila desde el modelo profesor `plamo-3-translate-2b`. El resultado es un modelo de traduccion JA→EN de 610 millones de parametros en formato GGUF cuantizado a Q4_K_M, con un archivo de 365,5 MB (un 36,2% menos que el Q4_K_M oficial de 573,1 MB).

La relevancia de esta ficha radica en su orientacion a inferencia en navegador: el modelo esta disenado para funcionar en `@wllama/wllama@4.1.0` (WebAssembly) y `llama.cpp`, con cabeceras GGUF compatibles con wllama. Incluye un SFT de reparacion de errores ASR con pares sinteticos de perturbacion de japones, lo que lo hace adecuado para pipelines de traduccion en vivo sobre transcripciones de voz. La licencia es la PLaMo Community License, gratuita para uso personal y academico, pero con registro previo obligatorio para uso comercial y limite de facturacion anual de 1.000 millones de yenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con FFN SwiGLU podado (Wanda-SwiGLU), 16 capas |
| Parametros totales | 610.375.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona evaluacion en "longCtx" pero no especifica la ventana) |
| Tipos de cuantizacion | Q4_K_M (embeddings y output en Q4_K, imatrix JA→EN) |
| Idiomas soportados | ja, en |
| Licencia | plamo-community-license (uso personal/academico gratuito; comercial con registro previo y facturacion anual <= 1.000 millones JPY) |
| Formato de pesos | GGUF (compatible con llama.cpp y @wllama/wllama@4.1.0) |

## Arquitectura y entrenamiento

El modelo parte de `pfnet/plamo-3-translate-0.8b`, un transformer decoder-only de 16 capas. Sobre esa base se aplican tres transformaciones: poda Wanda-SwiGLU del FFN de 6144 a 4096 neuronas por capa (33% de reduccion) segun la importancia de activaciones en la direccion JA→EN; reduccion del vocabulario de 107.520 a 65.536 tokens, preservando los IDs 0..511, todas las kana y kanji nucleares, y subpalabras de prosa y tecnologia en ingles, mientras se eliminan 51 idiomas y entradas CJK no usadas; y destilacion desde el profesor `plamo-3-translate-2b` sobre 16.703 ejemplos PFML3 sin fuga de datos, incluyendo historial multi-turno, glosarios activos con etiquetas `plamo:tag` y pares sinteticos de perturbacion ASR en japones. La cuantizacion final usa una imatrix especifica JA→EN con `--output-tensor-type q4_K --token-embedding-type q4_K` y cabeceras GGUF 1D/2D compatibles con wllama 4.1.0.

Los datos de entrenamiento provienen de fuentes con licencias permisivas y excluyen estrictamente el split `test` de FLEURS: `google/fleurs` (ja_jp/en_us, splits train y dev), `ryo0634/bsd_ja_en`, `sentence-transformers/parallel-sentences-tatoeba`, `hpprc/jawiki-paragraphs` y traducciones del profesor `plamo-3-translate-2b` bajo la PLaMo Community License (articulo 5(3)).

## Capacidades

- Traduccion japones-ingles (JA→EN) de texto, con soporte de formato PFML3.
- Reparacion de errores de transcripcion ASR en japones mediante el SFT de perturbacion sintetica.
- Manejo de historial multi-turno en conversaciones de traduccion.
- Soporte de glosarios activos mediante etiquetas `plamo:tag`, util para terminologia tecnica y nombres propios.
- Inferencia en navegador via WebAssembly (`@wllama/wllama@4.1.0`) y en `llama.cpp`.
- Compatible con endpoints de la Hub (`endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Traduccion en vivo en navegador: el modelo corre integrado en una web via wllama/WebAssembly sin backend, traduciendo transcripciones JA→EN en tiempo real con 142,6 tok/s en WebGPU de Chrome (184 ms por bucket), adecuado para subtitulado o chat de voz en cliente.
- Post-procesado de transcripciones ASR: el SFT de reparacion de errores ASR permite limpiar y traducir salidas de motores como `Haas-ja-v1.5 Q6_K` antes de mostrarlas al usuario, reduciendo fugas de japones sin traducir.
- Traduccion de documentacion tecnica con glosario: las etiquetas `plamo:tag` permiten fijar terminologia de dominio (nombres de API, productos, siglas) en pipelines de localizacion JA→EN.
- Integracion en extensiones de navegador o Electron: al ser un GGUF de 365,5 MB compatible con llama.cpp, se puede empaquetar en aplicaciones de escritorio o extensiones sin dependencia de servidores externos.
- Traduccion por lotes en entornos con CPU: con 116,5 tok/s en CPU de 4 hilos (bucketC) y 134,7 tok/s en contexto largo, es viable procesar volumenes moderados de texto en maquinas sin GPU.
- Prototipado academico de traduccion de bajo coste: la licencia gratuita para uso academico y el tamano reducido permiten experimentar con ajustes finos o evaluaciones comparativas en laboratorios con recursos limitados.
- Traduccion de articulos de Wikipedia japonesa: el modelo se entreno con `hpprc/jawiki-paragraphs`, por lo que el registro enciclopedico JA→EN esta bien cubierto.

## Benchmarks y rendimiento

Evaluados en Chrome headless con `@wllama/wllama@4.1.0` detras de ASR `Haas-ja-v1.5 Q6_K` (0 errores de consola, 0 fugas de japones sin traducir, 0 fugas de etiquetas PFML):

| Modelo | Tamano | CPU 4t bucketC chrF++ | CPU tok/s (bucketC / longCtx) | Proper-Noun Recall (B1 / B2 / Comb) | Long-Context KV Hit | WebGPU bucketC chrF++ / tok/s |
|---|---:|---:|---:|---:|---:|---:|
| PFN oficial Q4_K_M | 573,1 MB | 48,18 | 99,7 / 103,5 | 85,0% / 76,9% / 82,6% | 84,5% | 48,24 / 120,7 |
| chibi-PLaMo (FFN-4096 65k) | 365,5 MB (-36,2%) | 47,05 | 116,5 / 134,7 | 80,0% / 65,4% / 75,6% | 84,7% | 47,03 / 142,6 (184 ms) |

El modelo comprimido pierde 1,13 puntos de chrF++ en CPU y 1,21 en WebGPU respecto al oficial, pero gana entre un 17% y un 30% de throughput en CPU y un 18% en WebGPU, con un 36,2% menos de tamano. La recuperacion de nombres propios cae entre 5 y 11,5 puntos porcentuales, lo que es el principal compromiso de la poda.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para el archivo Q4_K_M (365,5 MB) mas overhead de contexto; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con >= 1 GB de VRAM; en WebGPU de Chrome funciona en iGPU y GPU integradas.
- Cabe en consumer GPU: si, en practicamente todas (RTX 20/30/40, GTX 16xx, iGPU modernas con WebGPU).
- Opciones de despliegue: `llama.cpp`, `@wllama/wllama@4.1.0` (WebAssembly y WebGPU), Ollama (via importacion de GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: 116,5 tok/s en CPU de 4 hilos (bucketC) y 142,6 tok/s en WebGPU de Chrome con 184 ms por bucket; el modelo oficial rinde 99,7 tok/s en CPU y 120,7 tok/s en WebGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ (CPU bucketC) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| chibi-PLaMo-3-Translate-0.8B (FFN-4096 65k) | 610 M | no disponible | 47,05 | PLaMo Community | GGUF en HF |
| pfnet/plamo-3-translate-0.8b (Q4_K_M oficial) | ~0,8 B | no disponible | 48,18 | PLaMo Community | GGUF en HF |
| pfnet/plamo-3-translate-2b | ~2 B | no disponible | no disponible | PLaMo Community | HF |

No se dispone de datos de benchmarks de modelos de traduccion JA→EN de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a la familia PLaMo.

## Limitaciones y advertencias

- La poda del FFN y la reduccion de vocabulario degradan la recuperacion de nombres propios (75,6% combinado frente a 82,6% del oficial) y la puntuacion chrF++ en ~1,1-1,2 puntos.
- Solo soporta JA→EN; no traduce EN→JA ni otros pares de idiomas, y se eliminaron 51 idiomas del vocabulario.
- La licencia PLaMo Community exige registro previo para uso comercial y limita este a empresas con facturacion anual <= 1.000 millones JPY; el uso comercial sin registro no esta permitido.
- La longitud de contexto no esta documentada en la model card; los benchmarks mencionan "longCtx" pero sin cifra concreta, por lo que no se debe asumir una ventana especifica en produccion.
- El modelo esta orientado a traduccion y reparacion ASR; no se documentan capacidades de razonamiento general, codigo o tool calling, y no deberia usarse fuera de ese dominio.
- Riesgo de alucinacion en nombres propios y terminologia tecnica fuera del glosario, dado el compromiso de la poda y la reduccion de vocabulario.
- El entrenamiento excluye el split `test` de FLEURS, por lo que las metricas reportadas no son directamente comparables con evaluaciones que usen ese split.

## Enlaces

- Hugging Face: https://huggingface.co/s-aluminum/chibi-PLaMo-3-Translate-0.8B-ffn4096-GGUF
- Modelo base 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Modelo profesor 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset bsd_ja_en: https://huggingface.co/datasets/ryo0634/bsd_ja_en
- Dataset Tatoeba parallel sentences: https://huggingface.co/datasets/sentence-transformers/parallel-sentences-tatoeba
- Dataset jawiki-paragraphs: https://huggingface.co/datasets/hpprc/jawiki-paragraphs
