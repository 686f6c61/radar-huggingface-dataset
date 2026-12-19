# RetentionLabs/PolyPlex-16B-Base-Dense

## Resumen

PolyPlex-16B-Base-Dense es un modelo de investigacion desarrollado por RetentionLabs que combina el backbone full-duplex de Moshi (7B, Kyutai) con las capas feed-forward de Qwen3-8B, con el objetivo de dotar a un modelo de dialogo hablado en tiempo real de conocimiento multilingue sin entrenar miles de horas de habla conversacional por idioma. La arquitectura ensambla 36 capas (las 32 de Moshi mas 4 copias de sus ultimas capas) y mantiene dos streams residuales por capa: el de Moshi y un segundo stream donde se lee la salida de Qwen3-8B, alineado sobre texto en 116 idiomas.

Es importante entender que esta release es la etapa de alineamiento denso sobre texto, no un modelo conversacional: conserva los streams de audio y el decodificador de profundidad de Moshi sin cambios, pero no mantiene el turn-taking de Moshi. Su utilidad principal es servir de punto de partida para entrenamiento duplex en nuevos idiomas o para estudiar como un modelo duplex lee el conocimiento de un LLM de texto. Los pesos del backbone se publican en NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido duplex: 32 capas Moshi + 4 capas adicionales (copias de las ultimas de Moshi); doble stream residual (Moshi + Qwen3-8B); atencion de Moshi con ventana deslizante y atencion de Qwen3-8B en capas 32-35 |
| Parametros totales | No disponible de forma verificada (el nombre indica 16B; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventana deslizante de 3.000 frames en la atencion de Moshi; no se especifica contexto en tokens |
| Tipos de cuantizacion | Backbone en NVFP4; pesos publicados en 8-bit segun tags; no se detallan otras cuantizaciones |
| Idiomas soportados | 116 idiomas en la alineacion de texto (en, ko, ja, zh, ru, ar, hi, fr, pt, de, es, etc.); la model card del pipeline lista en, ko, zh, ja, ru, ar, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers >= 5.14, custom_code) |

## Arquitectura y entrenamiento

La arquitectura parte de Moshi (32 capas, hidden size 4.096, 32 cabezas de atencion, ventana deslizante de 3.000 frames) y le anade 4 capas copiadas de las ultimas de Moshi, totalizando 36. Cada capa incorpora dos bloques feed-forward: el MLP con compuerta de Moshi y el MLP con compuerta de Qwen3-8B del mismo indice de capa. Cada capa transporta dos streams residuales en coordenadas de Moshi: el stream h de Moshi y un stream q para la capa feed-forward de Qwen3. Las salidas de atencion y de ambos bloques feed-forward se escriben en los dos streams con coeficientes aprendidos por dimension, modulados por un termino dependiente del token, de modo que la contribucion de Qwen3 al stream de Moshi varia con la entrada.

La capa feed-forward de Qwen3 se pliega con una rotacion R ajustada una sola vez mediante Procrustes ortogonal entre los residuales de ambos modelos en todas las capas, por lo que no se almacena rotacion adicional. El stream q arranca solo del embedding de texto; la cabeza de texto y el decodificador de profundidad leen h. Los coeficientes que escriben la salida de Qwen3 en h se inicializaron a cero, de modo que el entrenamiento parte exactamente de Moshi. Todas las capas normalizan queries y keys por cabeza con RMSNorm; en las capas de Moshi la normalizacion se plegó en los pesos para reproducir la atencion original. Las capas feed-forward de Qwen3 se ajustaron durante el entrenamiento con una actualizacion de bajo rango (termino comun de rango 1 y actualizacion de rango 16 ortogonal) y una rotacion de rango 16 de su salida, escritas en los pesos NVFP4 finales. El vocabulario de texto tiene 223.973 tokens con una cabeza LM de 224.000 filas; los tokens nuevos se componen como fila propia mas una combinacion de 32 filas de Helium. El audio usa el codec Mimi (8 codebooks por stream, 12,5 frames por segundo) con un decodificador de profundidad de 16 pasos.

El entrenamiento de esta etapa es exclusivamente sobre texto en 116 idiomas (alineamiento denso). No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Extraccion de features y generacion de texto multilingue en 116 idiomas tras la alineacion densa.
- Backbone full-duplex heredado de Moshi con streams de audio Mimi y decodificador de profundidad de 16 pasos.
- Lectura del conocimiento multilingue de Qwen3-8B a traves del segundo stream residual.
- Punto de partida para entrenamiento duplex (turn-taking) en nuevos idiomas.
- No mantiene el turn-taking conversacional de Moshi en esta etapa.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigacion de arquitecturas duplex: el modelo permite estudiar como un backbone full-duplex lee el conocimiento de un LLM de texto a traves de un segundo stream residual, con coeficientes de conexion inicializados a cero para aislar el efecto.
- Entrenamiento duplex en nuevos idiomas: se usa como checkpoint inicial para adaptar turn-taking en idiomas distintos del ingles, partiendo de un backbone ya alineado en texto en 116 idiomas.
- Extraccion de features multilingues: el pipeline feature-extraction y el vocabulario de 223.973 tokens permiten usarlo como extractor de representaciones de texto en muchos idiomas.
- Base para modelos de dialogo hablado: al conservar el codec Mimi (8 codebooks, 12,5 fps) y el decodificador de profundidad, sirve de base para releases posteriores con capacidad conversacional.
- Estudio de fusion de vocabularios: el mecanismo de composicion de tokens nuevos (fila propia mas combinacion de 32 filas de Helium) es un caso de estudio para fusionar vocabularios de modelos distintos.
- Evaluacion de cuantizacion NVFP4: los pesos del backbone en NVFP4 permiten analizar el impacto de esta cuantizacion en un modelo duplex de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo ocupa 14,7 GB y los pesos del backbone estan en NVFP4 (8-bit segun tags), por lo que la huella de pesos es del orden de decenas de GB, pero no se confirma el tamano exacto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; la cuantizacion NVFP4 y el tamano del repo sugieren que no cabe en GPU consumer de gama media, pero no hay datos confirmados.
- Opciones de despliegue: transformers >= 5.14 con custom_code; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PolyPlex-16B-Base-Dense | ~16B (no verificado) | Ventana deslizante 3.000 frames | Duplex + texto, alineacion en 116 idiomas | Apache 2.0 | Hugging Face |
| Moshi (kyutai/moshika-pytorch-bf16) | 7B | Ventana deslizante de Moshi | Full-duplex conversacional en ingles | No disponible en la informacion | Hugging Face |
| Qwen3-8B | 8B | No disponible en la informacion | LLM de texto multilingue | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No es un modelo conversacional: no mantiene el turn-taking de Moshi; para conversacion debe usarse Moshi o la release Duplex-KE.
- Entrenado solo con texto; los streams de audio y el decodificador de profundidad no se han adaptado en esta etapa.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Sesgos conocidos no documentados.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Requiere transformers >= 5.14 y custom_code, lo que limita su uso en stacks de inferencia estandar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Moshi y Qwen3-8B tienen sus propias condiciones que deben revisarse.
- La alineacion cubre 116 idiomas en texto, pero el pipeline declara solo en, ko, zh, ja, ru, ar, hi; el rendimiento en el resto no esta verificado.

## Enlaces

- Hugging Face: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Dense
- Release Duplex-KE: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Duplex-KE
- Release CJKE: https://huggingface.co/RetentionLabs/PolyPlex-16B-CJKE
- Modelo base Moshi (moshika): https://huggingface.co/kyutai/moshika-pytorch-bf16
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en los tags: arxiv:2509.25149, arxiv:1908.04319, arxiv:2410.00037, arxiv:2505.09388
