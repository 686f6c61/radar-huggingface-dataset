# sizumita/mitsume-v1-medium

## Resumen

mitsume-v1-medium es un modelo neuronal especializado en conversión kana-kanji (la transformación de lectura fonética japonesa en texto con caracteres kanji) para motores de entrada (IME) en japonés. Lo desarrolla sizumita y forma parte de la familia mitsume-v1, que incluye variantes xsmall (27,6 M de parámetros) y small (47,7 M). El modelo está pensado para ejecutarse localmente en macOS, Linux y Windows mediante el motor mitsume-engine, sin depender de servicios en la nube.

Con 252,5 M de parámetros totales y 422,5 MB en pesos FP16, el modelo combina un pruner basado en un CRF semi-Markov auto-condicionado con tres niveles de fusión de CharLM bidireccional sobre un lattice unificado de diccionarios Mozc y Sudachi. Su objetivo es maximizar la precisión de conversión en CPU de escritorio y hosts con Apple Silicon o GPU, manteniendo latencias interactivas (33,5 ms de mediana en CPU Apple M4).

La relevancia actual del modelo radica en que alcanza un 95,5 % de Acc@1 en AJIMEE Bench con un tamaño menor que alternativas como zenz-v2.5-medium (309,5 M, 88,5 %), lo que lo sitúa como una opción eficiente para IME neuronales en dispositivos, un nicho donde tradicionalmente dominaban modelos más grandes o servicios remotos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner CRF semi-Markov auto-condicionado (Transformer de 3 capas + EdgeStack de 2 capas) con fusión de CharLM bidireccional en 3 niveles |
| Parametros totales | 252.462.013 (5,9 M neuronales del pruner + 65,0 M embeddings hasheados + 181,6 M CharLM) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo máximo de 120 caracteres; contexto inverso de 32 caracteres |
| Tipos de cuantizacion | FP16 (pesos principales) + INT8 (embeddings hasheados); edición MLX pre-cuantizada a INT4 disponible por separado |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 (pesos, config y vocab); léxico empaquetado bajo BSD-3-Clause (Mozc) y Apache-2.0 (SudachiDict) |
| Formato de pesos | safetensors (model.safetensors), más config.json, vocab.json, lexicon.dict y english.dat |

## Arquitectura y entrenamiento

mitsume-v1-medium no es un transformer generativo al uso, sino un sistema de conversión kana-kanji estructurado en dos componentes. El primero es un pruner que combina un Transformer de 3 capas (d_model=256, 4 cabezas, auto-condicionado en la capa 2) con un EdgeStack de 2 capas (ffn=512) y embeddings de palabras hasheados en INT8 de dimensión 1.000.003 × 64. Este pruner opera sobre un lattice unificado construido a partir de los diccionarios Mozc y Sudachi. El segundo componente son dos CharLM separados (directo e inverso), cada uno de 12 capas con d_model=768, 12 cabezas y ffn=3072, que aportan contexto lingüístico al pruner mediante una fusión en tres niveles.

El modelo incorpora funciones de personalización orientadas a producción: preferencias de estilo de escritura en cuatro ejes (numerales, anchura alfanumérica, anchura de símbolos y contadores nativos), historial de las últimas 7 entradas del usuario, léxico personalizado y diccionarios extra `.mdict` con acceso zero-copy. La model card no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles.

## Capacidades

- Conversión kana-kanji de alta precisión: transforma lectura fonética japonesa en texto con kanji, con un 95,5 % de acierto exacto a nivel de frase en AJIMEE Bench.
- Conversión sobre lattice de diccionario: integra Mozc y SudachiDict para resolver ambigüedades léxicas.
- Personalización de estilo de escritura: cuatro ejes configurables (numerales, anchura alfanumérica, anchura de símbolos, contadores nativos).
- Historial de entrada reciente: utiliza las últimas 7 entradas del usuario como contexto para mejorar la coherencia.
- Léxico personalizado y diccionarios extra: soporta vocabulario de usuario y diccionarios `.mdict` adicionales.
- Léxico de inglés romanizado: incluye `english.dat` para entradas en romaji de términos ingleses.
- Ejecución en dispositivo: pensado para CPU y Apple Silicon/GPU mediante mitsume-engine.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido; es un modelo especializado en una única tarea.

## Casos de uso

- IME de escritorio en local: integrar el modelo en un motor de entrada japonés que se ejecute íntegramente en el equipo del usuario, sin enviar pulsaciones a la nube, usando mitsume-engine en macOS, Linux o Windows.
- Sustitución de IME basados en reglas: reemplazar la conversión de diccionario tradicional por una conversión neuronal que mejora la precisión en frases ambiguas, con 33,5 ms de mediana en CPU Apple M4.
- Aplicaciones de escritura para Apple Silicon: desplegar la variante MLX INT4 (189,6 MB, 95,0 % Acc@1) en portátiles y equipos de sobremesa con chip M-series, donde el consumo de memoria es crítico.
- Entornos con requisitos de privacidad: procesar texto japonés sensible (documentación médica, legal o interna) en local, sin salida de datos a servicios externos.
- Herramientas de accesibilidad: ofrecer entrada de texto japonés asistida en dispositivos de gama baja o sin conexión, gracias al tamaño reducido del modelo y su ejecución en CPU.
- Personalización por usuario en productos ofimáticos: adaptar el estilo de conversión (numerales, anchura de símbolos, contadores) y el léxico a cada usuario dentro de un editor o suite de productividad.
- Investigación en IME neuronales: usar el modelo como referencia reproducible con mitsume-ggml-eval para comparar técnicas de conversión kana-kanji sobre AJIMEE Bench.

## Benchmarks y rendimiento

Evaluación sobre las 200 frases de AJIMEE Bench (JWTD_v2/v1) con coincidencia exacta a nivel de frase (Acc@1):

| Modelo | Familia | Parámetros totales | AJIMEE Bench (Acc@1) |
|---|---|---:|---:|
| mitsume-v1-medium | mitsume-v1 | 252,5 M | 95,5 % |
| mitsume-v1-small | mitsume-v1 | 47,7 M | 91,0 % |
| mitsume-v1-xsmall | mitsume-v1 | 27,6 M | 90,0 % |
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

Métricas adicionales de la familia mitsume-v1: tasa de error de caracteres (CER) del 0,49 % para medium, 1,09 % para small y 1,33 % para xsmall. Latencia p50 en CPU Apple M4: 33,5 ms (medium), 18,3 ms (small) y 10,7 ms (xsmall). La edición MLX INT4 de medium alcanza un 95,0 % de Acc@1 con 189,6 MB.

## Requisitos de hardware

- VRAM estimada: el modelo completo en FP16 ocupa 422,5 MB; con embeddings hasheados en INT8, el peso total en memoria ronda los 0,5 GB. La edición MLX INT4 reduce el peso a 189,6 MB.
- GPU recomendadas: no se especifican GPU dedicadas; el modelo está optimizado para CPU y Apple Silicon. La edición MLX está pensada para chips M-series.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU.
- Despliegue: mitsume-engine (Rust, binario mitsume-ggml-eval) para CPU; edición MLX para Apple Silicon. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 33,5 ms de mediana por conversión en CPU Apple M4 con el modelo medium; 18,3 ms para small y 10,7 ms para xsmall.

## Comparativa con modelos similares

| Modelo | Parámetros | AJIMEE Bench (Acc@1) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| mitsume-v1-medium | 252,5 M | 95,5 % | Apache 2.0 | Hugging Face + mitsume-engine |
| zenz-v2.5-medium | 309,5 M | 88,5 % | No disponible en la información | Hugging Face |
| sweet-zenz-v1.2-small | 90,5 M | 89,0 % | No disponible en la información | Hugging Face |
| nagamochi-v1 (stage2) | 99,6 M | 86,5 % | No disponible en la información | Hugging Face |

mitsume-v1-medium ofrece la mayor precisión de la comparativa con un tamaño intermedio entre zenz-v2.5-medium y sweet-zenz-v1.2-small, y una licencia Apache 2.0 explícita para los pesos. Las condiciones de licencia de los modelos zenz, sweet-zenz y nagamochi no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: solo realiza conversión kana-kanji en japonés; no es un modelo generativo de propósito general ni admite otras tareas.
- Idioma único: no soporta otros idiomas; el léxico inglés se limita a entradas romanizadas.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero el modelo hereda las distribuciones de los diccionarios Mozc y SudachiDict y de sus datos de entrenamiento (no detallados).
- Alucinación: al operar sobre un lattice de diccionario, el riesgo se manifiesta como conversiones incorrectas o poco naturales, no como texto inventado; la tasa de error de caracteres es del 0,49 % en la evaluación publicada.
- Contexto limitado: 120 caracteres de contexto izquierdo y 32 de contexto inverso; frases muy largas o dependencias lejanas pueden degradar la precisión.
- Licencia: los pesos son Apache 2.0, pero el léxico empaquetado combina BSD-3-Clause (Mozc) y Apache-2.0 (SudachiDict); conviene revisar las obligaciones de atribución al redistribuir el bundle.
- Dependencia de herramienta: la inferencia requiere mitsume-engine; no hay soporte documentado para stacks estándar como transformers, vLLM o llama.cpp.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sizumita/mitsume-v1-medium
- Variante xsmall: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Variante small: https://huggingface.co/sizumita/mitsume-v1-small
- Edición MLX INT4: https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Motor de inferencia mitsume-engine: https://github.com/sizumita/mitsume-engine
- AJIMEE Bench: https://github.com/azooKey/AJIMEE-Bench
- Diccionario Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
