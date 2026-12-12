# sizumita/mitsume-v1-nano

## Resumen

mitsume-v1-nano es un modelo neuronal ultracompacto de conversión kana-kanji (la transformación de lectura en hiragana a texto japonés con kanji y mezcla de escritura) para motores de entrada (IME) japoneses. Lo desarrolla sizumita y forma parte de la familia mitsume-v1, que cubre desde 9,95 M hasta 252,5 M de parámetros. Con solo 9.951.299 parámetros y 18,8 MB en FP16, está pensado para inferencia local en CPU de dispositivos de borde, móviles y portátiles, sin depender de servicios en la nube.

El modelo combina un pruner basado en un CRF semi-Markov adaptativo auto-condicionado de dos bandas con un CharLM (modelo de lenguaje a nivel de carácter) con atención y FFN desacoplados de solo avance, operando sobre un lattice unificado de diccionarios Mozc y Sudachi. La relevancia actual reside en que iguala o supera en precisión a modelos de conversión kana-kanji entre 3 y 30 veces más grandes: alcanza un 90,0 % de Acc@1 en AJIMEE Bench con una latencia mediana de 6,8 ms en CPU de Apple M4.

Frente a alternativas como zenz-v2.5-medium (309,5 M de parámetros, 88,5 %) o sweet-zenz-v1.2-small (90,5 M, 89,0 %), el modelo ofrece una huella de menos de 20 MB y licencia Apache 2.0, lo que facilita su integración en aplicaciones de escritorio y móviles con requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner CRF semi-Markov adaptativo auto-condicionado de 2 bandas + CharLM con atención y FFN desacoplados de solo avance |
| Parametros totales | 9.951.299 (9,95 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 120 caracteres de contexto izquierdo máximo |
| Tipos de cuantizacion | FP16 (18,8 MB); edición INT8 pre-cuantizada para MLX (12,5 MB); evaluación en INT8 hashed para tablas internas |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16) |
| Tamano del repo | 0,2 GB |
| Desglose de parametros | Pruner: 947.587; CharLM: 9.003.712 |
| Latencia mediana (CPU) | 6,8 ms en Apple M4; 8,1 ms en Intel Core Ultra 7 265F (F16C) |

## Arquitectura y entrenamiento

El modelo se estructura en dos componentes. El **pruner** (947.587 parámetros) es un transformer de 2 capas con `d_model=96` y 4 cabezas, auto-condicionado en la capa 1, más un EdgeStack de 2 capas (`ffn=192`), una tabla de superficies hasheada en INT8 (`16.381 × 12`) y embeddings de caracteres factorizados en dos bandas (`1.024 × 96` en cabeza y `6.435 × 16 → 96` en cola de bajo rango). Se destiló mediante KD iterativa proyectada de rango 16 en Stage-2 desde un CharLM bidireccional de 91 M y un pruner de 12,4 M.

El **CharLM** (9.003.712 parámetros) es un modelo de solo avance con 6 capas, `d_model=512`, dos bloques de atención GQA compartidos alternados (`attn_map=[0,1,0,1,0,1]`, 8 cabezas de consulta y 2 de clave/valor) y seis bloques SwiGLU FFN completamente independientes (`ffn_map=[0,1,2,3,4,5]`, `unique_ffn_dims=[640,640,576,640,640,640]`). Usa RMSNorm, embeddings atados adaptativos de dos bandas (`emb_cutoff=3072`, `tail_dim=64`) y se destiló con Full-KL, Homophone Confusable Distillation (HCD), Skew-KL y Span KD. La fusión final combina exploración DAG desacoplada (`crf_weight=0.45`) con reranking exacto mediante Prefix-Trie (`F_exact + 0.45 * P_CRF`).

## Capacidades

- Conversión kana-kanji: transforma lecturas en hiragana a texto japonés con kanji, katakana, numerales y símbolos.
- Desambiguación de homófonos: la destilación HCD (Homophone Confusable Distillation) está específicamente orientada a resolver lecturas ambiguas.
- Personalización de estilo de escritura en 4 ejes: preferencias de numerales, anchura alfanumérica, anchura de símbolos y contadores nativos.
- Historial de entrada reciente de 7 columnas para desambiguación contextual.
- Léxico personalizado de usuario y diccionarios adicionales `.mdict` de copia cero.
- Exploración de lattice sobre diccionarios Mozc y Sudachi unificados.
- Sin soporte de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo especializado de conversión de entrada, no un LLM generativo de propósito general.
- Multilingüe: no; únicamente japonés.

## Casos de uso

- **IME de escritorio en macOS, Linux y Windows**: el modelo se integra mediante `mitsume-engine` para convertir lecturas en hiragana a texto japonés en tiempo real, con latencia mediana inferior a 10 ms en CPU, lo que permite respuesta instantánea sin GPU.
- **Teclado de móvil y dispositivos de borde**: con 18,8 MB en FP16 (12,5 MB en INT8 para MLX) y menos de 10 M de parámetros, cabe en aplicaciones móviles y sistemas embebidos con memoria limitada, manteniendo la conversión completamente en el dispositivo.
- **Procesamiento con privacidad estricta**: al ejecutarse localmente sin llamadas a red, es adecuado para entornos donde el texto introducido no puede salir del dispositivo (sanidad, legal, administración pública).
- **Corrección y normalización de texto japonés en pipelines**: puede usarse para convertir lecturas fonéticas almacenadas en bases de datos o formularios a su representación con kanji, aprovechando el historial de 7 columnas y el léxico personalizado.
- **Personalización por usuario en aplicaciones de escritura**: los 4 ejes de preferencia de estilo (numerales, anchura alfanumérica, anchura de símbolos, contadores nativos) permiten adaptar la salida al estilo de cada redactor sin reentrenamiento.
- **Sustitución de motores kana-kanji propietarios en productos open source**: al estar bajo Apache 2.0 y ofrecer un 90,0 % de Acc@1, puede reemplazar a zenz o nagamochi en proyectos que requieran licencias permisivas y menor huella de memoria.
- **Evaluación y benchmarking de conversión kana-kanji**: el bundle incluye soporte para reproducir AJIMEE Bench con `mitsume-ggml-eval`, útil para investigadores que comparen motores de conversión en CPU.

## Benchmarks y rendimiento

Evaluación sobre AJIMEE Bench (200 elementos, `JWTD_v2/v1`, coincidencia exacta Top-1 a nivel de frase sin normalización NFKC):

| Modelo | Familia | Parametros totales | AJIMEE Bench (Acc@1) |
|---|---|---:|---:|
| mitsume-v1-medium | mitsume-v1 | 252,5 M | 95,5 % |
| mitsume-v1-small | mitsume-v1 | 47,7 M | 91,0 % |
| **mitsume-v1-nano** | **mitsume-v1** | **9,95 M** | **90,0 %** |
| mitsume-v1-xsmall | mitsume-v1 | 27,6 M | 90,0 % (89,0 % en FP16) |
| sweet-zenz-v1.2-small | sweet-zenz | 90,5 M | 89,0 % |
| zenz-v2.5-medium | zenz | 309,5 M | 88,5 % |
| zenz-v3.1-small | zenz | 90,5 M | 87,0 % |
| nagamochi-v1 (stage2) | nagamochi | 99,6 M | 86,5 % |
| zenz-v3.2-small | zenz | 90,5 M | 85,0 % |
| zenz-v2.5-small | zenz | 90,5 M | 84,5 % |
| kanakanji-edge-33m | kanakanji-edge | 33,5 M | 80,5 % |
| jinen-v2-small | jinen | 109,5 M | 80,5 % |
| shuntelligence-M5 | shuntelligence | 15,8 M | 77,5 % |
| jinen-v2-xsmall | jinen | 35,7 M | 73,5 % |
| sweet-zenz-v1.2-xsmall | sweet-zenz | 22,5 M | 72,5 % |
| zenz-v3.2-xsmall | zenz | 22,5 M | 71,5 % |
| zenz-v3.1-xsmall | zenz | 22,5 M | 69,5 % |

Métricas adicionales del modelo: CER de 1,22 % en AJIMEE Bench; 76,43 % de Acc@1 y CER de 2,68 % en el conjunto AJIMEE v2 de 628 elementos. Los resultados son idénticos (90,0 % / CER 1,22 %) en Apple M4 CPU SME2, Apple Metal FP16 e Intel Core Ultra 7 265F CPU F16C.

## Requisitos de hardware

- **VRAM/RAM estimada**: 18,8 MB en FP16 y 12,5 MB en INT8 (edición MLX); el modelo completo cabe holgadamente en cualquier dispositivo con más de 64 MB de memoria libre.
- **GPU recomendadas**: no requiere GPU; está diseñado para inferencia en CPU. La edición MLX aprovecha Apple Silicon (Metal) y la variante INT8 está pensada para MLX.
- **CPU de referencia**: Apple M4 (6,8 ms p50), Intel Core Ultra 7 265F con F16C (8,1 ms p50).
- **Cabe en GPU de consumo**: sí, en cualquier GPU de consumo, aunque no es su objetivo; también en Raspberry Pi y dispositivos móviles.
- **Opciones de despliegue**: `mitsume-engine` (Rust, binario `mitsume-ggml-eval`), `mitsume-ggml` para evaluación en CPU, y la edición `mitsume-v1-nano-mlx` para Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: mediana de 6,8 ms en Apple M4 y 8,1 ms en Intel Core Ultra 7 265F; el throughput no se publica, pero la latencia por conversión indica capacidad de interacción en tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | AJIMEE Bench (Acc@1) | Licencia | Enfoque |
|---|---:|---:|---|---|
| **mitsume-v1-nano** | **9,95 M** | **90,0 %** | Apache 2.0 | CPU de borde, <20 MB |
| sweet-zenz-v1.2-small | 90,5 M | 89,0 % | no disponible en la informacion | Conversión kana-kanji |
| zenz-v2.5-medium | 309,5 M | 88,5 % | no disponible en la informacion | Conversión kana-kanji |
| kanakanji-edge-33m | 33,5 M | 80,5 % | no disponible en la informacion | Conversión kana-kanji de borde |
| shuntelligence-M5 | 15,8 M | 77,5 % | no disponible en la informacion | Conversión kana-kanji compacta |

mitsume-v1-nano supera en precisión a modelos entre 3 y 30 veces más grandes, con la única excepción de mitsume-v1-small y mitsume-v1-medium de su propia familia, que sacrifican tamaño por exactitud. Frente a shuntelligence-M5, el competidor más cercano en tamaño, la ventaja es de 12,5 puntos porcentuales de Acc@1 con menos parámetros.

## Limitaciones y advertencias

- **Especialización estrecha**: no es un LLM generativo; solo realiza conversión kana-kanji y tareas asociadas. No admite instrucciones en lenguaje natural, tool calling ni razonamiento.
- **Solo japonés**: no procesa otros idiomas ni mezclas de escritura fuera de las convenciones japonesas (kanji, hiragana, katakana, latino y símbolos).
- **Contexto limitado**: 120 caracteres de contexto izquierdo; las frases muy largas o con dependencias lejanas pueden degradar la desambiguación.
- **Riesgo de error en homófonos y nombres propios**: a pesar de la destilación HCD, la cobertura de nombres propios, terminología técnica y neologismos depende del léxico personalizado y los diccionarios `.mdict` que aporte el usuario.
- **Dependencia del ecosistema**: la inferencia requiere `mitsume-engine` o `mitsume-ggml`; no hay soporte documentado para runtimes estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- **Licencia Apache 2.0**: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales, pero conviene revisar las licencias de los diccionarios Mozc y Sudachi subyacentes.
- **Sesgos**: no se documentan sesgos específicos; al derivar de diccionarios, puede heredar sesgos léxicos de estos.
- **Madurez**: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/sizumita/mitsume-v1-nano)
- [Edición MLX INT8](https://huggingface.co/sizumita/mitsume-v1-nano-mlx)
- [Colección Mitsume v1](https://huggingface.co/collections/sizumita/mitsume-v1-6b1ca3bedfee51678d8102e6)
- [Repositorio mitsume-engine](https://github.com/sizumita/mitsume-engine)
- [AJIMEE Bench](https://github.com/azooKey/AJIMEE-Bench)
- [mitsume-v1-xsmall](https://huggingface.co/sizumita/mitsume-v1-xsmall)
- [mitsume-v1-small](https://huggingface.co/sizumita/mitsume-v1-small)
- [mitsume-v1-medium](https://huggingface.co/sizumita/mitsume-v1-medium)
