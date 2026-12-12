# sizumita/mitsume-v1-small

## Resumen

`mitsume-v1-small` es un modelo neuronal de conversion kana-kanji (la transformacion de texto fonetico japones en caracteres kanji y kana correctos) disenado para ejecutarse en local, sobre CPU, en macOS, Linux y Windows. Lo desarrolla el autor independiente sizumita y forma parte de la familia `mitsume-v1`, compuesta por tres variantes (xsmall, small y medium) optimizadas para distintos compromisos entre precision y huella de memoria.

El modelo resuelve un problema muy concreto del procesamiento del lenguaje japones: la conversion de entrada de un IME (metodo de entrada). A diferencia de un LLM generativo, no produce texto libre, sino que selecciona la mejor segmentacion y conversion sobre un lattice de diccionario unificado (Mozc + Sudachi). Con 47,7 millones de parametros totales y un fichero de pesos de 83,5 MB en FP16, esta pensado para escritorio y CPUs de borde, no para GPU.

Su relevancia actual radica en que combina una arquitectura hibrida poco habitual (un pruner tipo Semi-Markov CRF autocondicionado mas un CharLM bidireccional compartido) con un rendimiento que, segun la model card, supera a alternativas mas grandes como zenz-v2.5-medium (309,5M) o sweet-zenz-v1.2-small (90,5M) en el benchmark AJIMEE Bench, manteniendo una latencia de 18,3 ms de mediana en CPU Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: pruner Transformer Semi-Markov CRF autocondicionado + CharLM bidireccional compartido sobre lattice de diccionario |
| Parametros totales | 47.714.069 (3,7M neurales del pruner + 8,7M embeddings de palabra hasheados + 35,4M del CharLM) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 120 caracteres de contexto izquierdo / 32 caracteres de contexto inverso (CharLM) |
| Tipos de cuantizacion | FP16 (pesos) + INT8 (embeddings de palabra hasheados); existe edicion MLX pre-cuantizada INT8 |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 (pesos y configuracion); lexico empaquetado bajo BSD-3-Clause (Mozc) y Apache 2.0 (SudachiDict) |
| Formato de pesos | safetensors (FP16 + INT8 hashed embeddings), bundle con lexicon.dict y english.dat |

## Arquitectura y entrenamiento

El modelo se articula en dos componentes. El primero es un **pruner** de 3 capas Transformer (`d_model=192`, 4 cabezas, autocondicionado en la capa 2) acoplado a un EdgeStack de 2 capas (`ffn=384`) y a embeddings de palabra hasheados en INT8 con forma `262.139 × 32`. Este pruner opera sobre un lattice de diccionario unificado construido a partir de Mozc y Sudachi, y decide que aristas del lattice merecen ser consideradas. El segundo componente es un **CharLM bidireccional compartido** de 10 capas (`d_model=512`, 8 cabezas, `ffn=2048`) que aporta contexto de caracteres en dos direcciones: hasta 120 caracteres de contexto izquierdo y 32 caracteres de contexto inverso. La fusion se realiza en tres niveles (3-Tier Bidirectional CharLM Fusion).

La innovacion principal es el uso de un **Semi-Markov CRF autocondicionado** como mecanismo de poda sobre el lattice, lo que permite modelar segmentos de longitud variable (no solo transiciones entre tokens) y reduce el coste computacional frente a evaluar todas las aristas. Los embeddings de palabra hasheados en INT8 abaratan el almacenamiento del vocabulario. La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO; esos datos no estan disponibles.

## Capacidades

- Conversion kana-kanji (entrada IME): transforma lecturas foneticas japonesas en la frase escrita correcta, con seleccion a nivel de frase completa.
- Puntuacion y segmentacion sobre lattice de diccionario Mozc + Sudachi.
- Personalizacion en 4 ejes de estilo de escritura: numerales, anchura alfanumerica, anchura de simbolos y contadores nativos.
- Historial de entrada reciente de 7 columnas para desambiguacion contextual.
- Lexico personalizado de usuario y diccionarios extra `.mdict` con acceso zero-copy.
- Lexico de ingles escrito en romaji (`english.dat`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de proposito general.
- Capacidad multilingue limitada al japones, con soporte auxiliar de terminos en ingles romanizados.

## Casos de uso

- **IME de escritorio en local**: integrar el modelo en un metodo de entrada japones para macOS, Linux o Windows mediante `mitsume-engine`, aprovechando los 18,3 ms de latencia mediana en CPU Apple M4 para una experiencia de tecleo sin lag.
- **Aplicaciones de borde sin GPU**: desplegar conversion kana-kanji en dispositivos sin acelerador grafico, ya que el bundle pesa 83,5 MB en FP16 y cabe holgadamente en memoria de un portatil o mini-PC.
- **Edicion de texto japones en herramientas ofimaticas**: incorporar el modelo como capa de conversion en procesadores de texto o editores, con personalizacion de estilo (numerales, contadores) para adaptarse al registro del usuario.
- **Personalizacion por usuario**: usar el historial de 7 columnas y el lexico personalizado para que el IME aprenda nombres propios, jerga o terminologia tecnica del escritor.
- **Traduccion asistida y subtitulado**: como etapa de normalizacion de lecturas kana a kanji antes de un pipeline de traduccion o de generacion de subtitulos en japones.
- **Investigacion en conversion kana-kanji**: reproducir el benchmark AJIMEE Bench con `mitsume-ggml-eval` y comparar variantes de la familia o arquitecturas alternativas (zenz, jinen, nagamochi) sobre las mismas 200 frases.
- **Extension de diccionario en produccion**: cargar diccionarios `.mdict` adicionales sin copia de memoria para dominios especializados (medico, legal, videojuegos).

## Benchmarks y rendimiento

Resultados en AJIMEE Bench (200 items, `JWTD_v2/v1`, exact sentence-level Top-1 match), segun la model card:

| Modelo | Familia | Parametros | AJIMEE Bench (Acc@1) |
|---|---|---:|---:|
| mitsume-v1-medium | mitsume-v1 | 252,5M | 95,5% |
| **mitsume-v1-small** | **mitsume-v1** | **47,7M** | **91,0%** |
| mitsume-v1-xsmall | mitsume-v1 | 27,6M | 90,0% |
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

Datos adicionales de la model card: CER de 1,09% y latencia p50 de 18,3 ms en CPU Apple M4 para `mitsume-v1-small`. La edicion MLX INT8 (55,4 MB) obtiene 90,5% en AJIMEE Bench. Nota metodologica de la model card: los modelos `mitsume-v1` se evaluaron con `mitsume-ggml-eval` en CPU con ajustes por defecto; zenz, sweet-zenz, nagamochi y kanakanji-edge en FP32 con decodificacion greedy; shuntelligence-M5 con su engine C++ oficial y lexico limpio; jinen-v2 con cifras exact-match de sus model cards oficiales.

## Requisitos de hardware

- **VRAM**: no aplica; el modelo esta disenado para CPU. El bundle de pesos ocupa 83,5 MB en FP16 y 55,4 MB en la edicion MLX INT8.
- **GPU recomendadas**: no se requieren. La model card solo documenta ejecucion en CPU (`--device cpu`); no hay datos de aceleracion GPU.
- **Consumer GPU**: irrelevante para el caso de uso; cabe en cualquier equipo con CPU moderna y unos pocos cientos de MB de RAM para el lattice y el lexico.
- **Opciones de despliegue**: `mitsume-engine` (Rust, binario `mitsume-ggml-eval` para evaluacion y `mitsume-ggml` para inferencia), y edicion MLX para Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un transformer generativo estandar).
- **Latencia y throughput**: p50 de 18,3 ms en CPU Apple M4 para `mitsume-v1-small`; 10,7 ms para xsmall y 33,5 ms para medium. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AJIMEE Bench (Acc@1) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| **mitsume-v1-small** | 47,7M | 120 car. izq. / 32 car. inv. | 91,0% | Apache 2.0 | Hugging Face + mitsume-engine |
| mitsume-v1-medium | 252,5M | no disponible | 95,5% | Apache 2.0 | Hugging Face + mitsume-engine |
| sweet-zenz-v1.2-small | 90,5M | no disponible | 89,0% | no disponible en la informacion | Hugging Face |
| zenz-v2.5-medium | 309,5M | no disponible | 88,5% | no disponible en la informacion | Hugging Face |
| nagamochi-v1 (stage2) | 99,6M | no disponible | 86,5% | no disponible en la informacion | Hugging Face |

`mitsume-v1-small` ofrece la mejor relacion precision/tamano de la comparativa: supera a modelos de 90,5M y 309,5M parametros con menos de la mitad de peso que el primero. Solo `mitsume-v1-medium`, de su propia familia, lo supera en precision a costa de 5,3 veces mas parametros y casi el doble de latencia.

## Limitaciones y advertencias

- **Alcance restringido**: no es un modelo de proposito general; solo realiza conversion kana-kanji y tareas asociadas al IME. No genera texto libre, no razona y no soporta tool calling.
- **Idioma unico**: entrenado exclusivamente para japones; el soporte de ingles se limita a terminos romanizados.
- **Contexto corto**: 120 caracteres de contexto izquierdo y 32 de contexto inverso; insuficiente para dependencias discursivas largas.
- **Riesgo de conversion erronea**: en frases ambiguas puede seleccionar kanji incorrectos; la model card reporta un CER del 1,09%, no cero.
- **Sesgos**: no se documentan sesgos conocidos en la informacion disponible; al depender de los diccionarios Mozc y Sudachi, hereda sus coberturas y sesgos lexicos.
- **Licencia del lexico**: los pesos son Apache 2.0, pero `lexicon.dict` combina material BSD-3-Clause (Mozc) y Apache 2.0 (SudachiDict); conviene revisar las condiciones de redistribucion del bundle completo.
- **Ecosistema limitado**: requiere `mitsume-engine` (Rust) o la edicion MLX; no hay integracion documentada con frameworks de inferencia estandar.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-small
- Variante xsmall: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Variante medium: https://huggingface.co/sizumita/mitsume-v1-medium
- Edicion MLX INT8: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Motor de inferencia: https://github.com/sizumita/mitsume-engine
- Benchmark AJIMEE Bench: https://github.com/azooKey/AJIMEE-Bench
- Diccionario Mozc: https://github.com/google/mozc
- Diccionario Sudachi: https://github.com/WorksApplications/SudachiDict
