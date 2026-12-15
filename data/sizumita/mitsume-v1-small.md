# sizumita/mitsume-v1-small

## Resumen

mitsume-v1-small es un modelo neuronal de conversion kana-kanji para japones, disenado para funcionar en local como motor de IME (metodo de entrada) en macOS, Linux y Windows. Lo desarrolla sizumita como parte de la familia mitsume-v1, que incluye variantes desde 9,95M hasta 252,5M de parametros. El modelo resuelve un problema muy concreto: convertir secuencias de kana (y romaji) en texto japones con los kanji correctos, una tarea donde los modelos estadisticos clasicos y los motores basados en diccionario tienen limitaciones de precision.

La relevancia de este modelo esta en su relacion precision/tamano: con 47,7M de parametros (83,5 MB en FP16) alcanza un 91,0% de exactitud Top-1 en AJIMEE Bench, superando a modelos bastante mas grandes como zenz-v2.5-medium (309,5M, 88,5%) o sweet-zenz-v1.2-small (90,5M, 89,0%). Su arquitectura combina un pruner Semi-Markov CRF auto-condicionado con un CharLM bidireccional de 3 niveles sobre una lattice de diccionario unificada de Mozc y Sudachi.

No es un modelo de proposito general: no genera texto libre ni razona, sino que puntua y selecciona candidatos de conversion sobre una lattice de diccionario. Su valor esta en la latencia (18,3 ms p50 en CPU Apple M4, 21,9 ms en CPU Intel con F16C) y en su huella de memoria, que lo hacen apto para escritorio y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner Semi-Markov CRF auto-condicionado (Transformer 3 capas + EdgeStack 2 capas) + CharLM bidireccional compartido de 10 capas |
| Parametros totales | 47,7M (47.714.069 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Contexto izquierdo maximo de 120 caracteres y contexto inverso de 32 caracteres (CharLM) |
| Tipos de cuantizacion | FP16 (pesos) + INT8 (embeddings de palabras hasheados); edicion MLX pre-cuantizada en INT8 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 (pesos, config y vocab); lexico incluido derivado de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0) |
| Formato de pesos | safetensors (model.safetensors, 83,5 MB) |

## Arquitectura y entrenamiento

mitsume-v1-small combina dos componentes sobre una lattice unificada de diccionario Mozc + Sudachi. El primero es un pruner de 3 capas Transformer (d_model=192, 4 cabezas, auto-condicionado en la capa 2) mas un EdgeStack de 2 capas (ffn=384) con embeddings de palabras hasheados en INT8 (262.139 x 32), lo que suma 3,7M de parametros neuronales y 8,7M de embeddings hasheados. El segundo es un CharLM bidireccional compartido de 10 capas (d_model=512, 8 cabezas, ffn=2048) con 35,4M de parametros, que aporta contexto izquierdo de hasta 120 caracteres y contexto inverso de 32 caracteres.

El modelo incorpora funcionalidades de personalizacion orientadas a escritura real: preferencias de estilo en 4 ejes (numerales, ancho alfanumerico, ancho de simbolos, contadores nativos), historial de las 7 ultimas entradas, lexico personalizado del usuario y diccionarios extra `.mdict` con copia cero. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. La innovacion tecnica destacable es la fusion de un pruner CRF semi-Markov con un CharLM bidireccional de 3 niveles, que permite puntuar candidatos sobre la lattice sin generar texto autoregresivamente.

## Capacidades

- Conversion kana-kanji (y romaji a japones) sobre lattice de diccionario, con seleccion Top-1 de la mejor segmentacion y transcripcion.
- Puntuacion de candidatos mediante pruner Semi-Markov CRF auto-condicionado.
- Contexto bidireccional limitado: 120 caracteres a la izquierda y 32 a la derecha.
- Personalizacion por estilo de escritura en 4 ejes (numerales, ancho alfanumerico, ancho de simbolos, contadores nativos).
- Historial reciente de 7 columnas de entrada para desambiguacion contextual.
- Lexico personalizado del usuario y diccionarios extra `.mdict` con copia cero.
- Lexico de ingles escrito en romaji (`english.dat`).
- No soporta generacion de texto libre, razonamiento, codigo, matematicas, vision, audio, tool calling ni agentes: es un modelo especializado de conversion.

## Casos de uso

- IME de escritorio en macOS, Linux y Windows: el modelo se integra como motor de conversion en un metodo de entrada local, sustituyendo o complementando motores basados en diccionario. Su huella de 83,5 MB y su latencia (18,3 ms p50 en M4, 21,9 ms en Intel con F16C) lo hacen adecuado para conversion interactiva por pulsacion.
- Dispositivos edge y equipos de bajos recursos: al no requerir GPU y caber en CPU con cuantizacion INT8 (edicion MLX de 55,4 MB), puede desplegarse en portatiles antiguos, mini-PC o entornos sin acelerador.
- Entornos con privacidad estricta: al ejecutarse completamente en local via mitsume-engine, no envia pulsaciones ni texto a servidores externos, lo que encaja en entornos corporativos o sanitarios con requisitos de confidencialidad.
- Personalizacion de estilo de escritura: usuarios que escriben con convenciones concretas (por ejemplo, numerales arabigos frente a kanji, o anchos de simbolo especificos) pueden configurar los 4 ejes de estilo y el lexico personal para reducir correcciones manuales.
- Integracion con diccionarios tecnicos: mediante diccionarios `.mdict` de copia cero se pueden anadir terminos de dominio (medicina, derecho, videojuegos) sin reentrenar el modelo.
- Evaluacion comparativa de motores de conversion: el bundle y el binario `mitsume-ggml-eval` permiten reproducir AJIMEE Bench en CPU con ajustes por defecto, util para equipos que comparan motores de IME antes de adoptar uno.
- Investigacion en conversion kana-kanji: la arquitectura (pruner CRF + CharLM bidireccional) y los pesos abiertos permiten experimentar con fusion de componentes, prunning o adaptacion a otros idiomas con lattice de diccionario.

## Benchmarks y rendimiento

Evaluacion en AJIMEE Bench (200 items, JWTD_v2/v1) con coincidencia exacta a nivel de frase (Acc@1):

| Modelo | Familia | Parametros totales | AJIMEE Bench (Acc@1) |
|---|---|---:|---:|
| mitsume-v1-medium | mitsume-v1 | 252,5M | 95,5% |
| mitsume-v1-small | mitsume-v1 | 47,7M | 91,0% (90,5% en FP16) |
| mitsume-v1-nano | mitsume-v1 | 9,95M | 90,0% |
| mitsume-v1-xsmall | mitsume-v1 | 27,6M | 90,0% (89,0% en FP16) |
| sweet-zenz-v1.2-small | sweet-zenz | 90,5M | 89,0% |
| zenz-v2.5-medium | zenz | 309,5M | 88,5% |
| zenz-v3.1-small | zenz | 90,5M | 87,0% |
| nagamochi-v1 (stage2) | nagamochi | 99,6M | 86,5% |
| zenz-v3.2-small | zenz | 90,5M | 85,0% |
| zenz-v2.5-small | zenz | 90,5M | 84,5% |
| kanakanji-edge-33m | kanakanji-edge | 33,5M | 80,5% |
| jinen-v2-small | jinen | 109,5M | 80,5% |
| shuntelligence-M5 | shuntelligence | 15,8M | 77,5% |
| jinen-v2-xsmall | jinen | 35,7M | 73,5% |
| sweet-zenz-v1.2-xsmall | sweet-zenz | 22,5M | 72,5% |
| zenz-v3.2-xsmall | zenz | 22,5M | 71,5% |
| zenz-v3.1-xsmall | zenz | 22,5M | 69,5% |

Metricas adicionales de la familia mitsume-v1:

| Modelo | CER | Latencia M4 CPU p50 | Latencia Intel CPU p50 (F16C) |
|---|---:|---:|---:|
| mitsume-v1-nano | 1,22% | 6,8 ms | 8,1 ms |
| mitsume-v1-xsmall | 1,33% | 10,7 ms | 13,7 ms |
| mitsume-v1-small | 1,09% | 18,3 ms | 21,9 ms |
| mitsume-v1-medium | 0,49% | 33,5 ms | 41,3 ms |

Notas de evaluacion: los modelos mitsume-v1 se evaluaron con `mitsume-ggml-eval` en CPU con ajustes por defecto; zenz, sweet-zenz, nagamochi y kanakanji-edge en FP32 con decodificacion greedy sobre los mismos 200 items; shuntelligence-M5 con el motor oficial `shuntelligence-open-engine-v2` y lexico limpio; jinen-v2 con cifras exact-match de sus model cards oficiales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en CPU. El bundle ocupa 0,6 GB en disco y `model.safetensors` pesa 83,5 MB en FP16.
- GPU recomendadas: no requiere GPU. La edicion MLX pre-cuantizada en INT8 (55,4 MB) esta orientada a Apple Silicon.
- Cabe en consumer GPU y en CPU: si, en cualquier CPU moderna (x86 con F16C o Apple Silicon). Latencia p50 de 18,3 ms en Apple M4 y 21,9 ms en Intel con F16C.
- Opciones de despliegue: `mitsume-engine` (Rust, binario `mitsume-ggml-eval` via `cargo build --release`), edicion MLX para Apple Silicon. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 18,3 ms p50 en M4 CPU y 21,9 ms p50 en Intel CPU (F16C) para mitsume-v1-small segun la model card; no se publica throughput.

## Comparativa con modelos similares

| Modelo | Familia | Parametros | AJIMEE Bench (Acc@1) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| mitsume-v1-small | mitsume-v1 | 47,7M | 91,0% | Apache 2.0 | Hugging Face + mitsume-engine |
| mitsume-v1-medium | mitsume-v1 | 252,5M | 95,5% | Apache 2.0 | Hugging Face + mitsume-engine |
| sweet-zenz-v1.2-small | sweet-zenz | 90,5M | 89,0% | no disponible | Hugging Face |
| zenz-v2.5-medium | zenz | 309,5M | 88,5% | no disponible | Hugging Face |
| nagamochi-v1 (stage2) | nagamochi | 99,6M | 86,5% | no disponible | Hugging Face |
| kanakanji-edge-33m | kanakanji-edge | 33,5M | 80,5% | no disponible | Hugging Face |

Frente a alternativas de tamano comparable (sweet-zenz-v1.2-small con 90,5M y 89,0%; kanakanji-edge-33m con 33,5M y 80,5%), mitsume-v1-small ofrece mayor exactitud con menos parametros que sweet-zenz y una ventaja de mas de 10 puntos sobre kanakanji-edge. Solo mitsume-v1-medium, con 5,3 veces mas parametros, lo supera en la comparativa mostrada.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: no genera texto, no razona, no programa ni procesa imagenes o audio. Solo convierte kana/romaji a japones sobre lattice de diccionario.
- Solo soporta japones; el lexico de ingles en romaji (`english.dat`) es un complemento, no un soporte multilingue general.
- Contexto limitado: 120 caracteres a la izquierda y 32 a la derecha en el CharLM; entradas mas largas pueden degradar la desambiguacion.
- Riesgo de error en nombres propios, neologismos y terminologia fuera del diccionario Mozc/Sudachi; se mitiga con lexico personalizado y diccionarios `.mdict`, pero no se elimina.
- La exactitud del 91,0% (90,5% en FP16) implica aproximadamente 1 de cada 10 frases con algun error en AJIMEE Bench; en produccion conviene ofrecer alternativas al usuario.
- Restricciones de licencia: los pesos, config y vocab son Apache 2.0, pero `lexicon.dict` incorpora material de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0); hay que respetar ambas licencias al redistribuir el bundle.
- Dependencia de `mitsume-engine` para inferencia: no se documentan integraciones con runtimes estandar (vLLM, llama.cpp, Ollama, TGI), lo que limita su adopcion fuera del ecosistema del autor.
- Datos de entrenamiento no publicados: se desconoce el volumen de tokens, la composicion del dataset y si hubo RLHF/DPO, lo que dificulta evaluar sesgos o cobertura.
- Modelo con muy poca traccion en el Hub (107 descargas, 0 likes en el momento de la consulta): ecosistema y soporte comunitario limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-small
- Motor de inferencia mitsume-engine: https://github.com/sizumita/mitsume-engine
- AJIMEE Bench: https://github.com/azooKey/AJIMEE-Bench
- Variante nano: https://huggingface.co/sizumita/mitsume-v1-nano
- Variante xsmall: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Variante medium: https://huggingface.co/sizumita/mitsume-v1-medium
- Edicion MLX pre-cuantizada: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Diccionario Mozc: https://github.com/google/mozc
- Diccionario Sudachi: https://github.com/WorksApplications/SudachiDict
