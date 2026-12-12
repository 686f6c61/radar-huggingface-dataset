# sizumita/mitsume-v1-xsmall-mlx

## Resumen

mitsume-v1-xsmall-mlx es la edición pre-cuantizada para Apple Silicon del modelo sizumita/mitsume-v1-xsmall, un sistema neuronal especializado en conversión kana-kanji para motores de entrada japoneses (IME). Lo desarrolla sizumita y se distribuye bajo licencia Apache 2.0. No es un modelo de lenguaje generativo generalista: es un componente de inferencia para IME que combina un pruner (podador de candidatos) y un CharLM bidireccional compartido, empaquetados junto con un léxico basado en Mozc y SudachiDict.

La relevancia de esta variante concreta es su formato: aplica cuantización afín INT8 de MLX (bits=8, group_size=64) sobre las capas lineales del CharLM, reduciendo el bundle de 50,9 MB en FP16 a 34,0 MB y conservando el 89,0% de Acc@1 en AJIMEE Bench (frente al 90,0% del modelo base). Esto lo hace apto para ejecución local en Macs con Apple Silicon a través del motor mitsume-engine.

El modelo base declara 27,6M de parámetros totales, mientras que el recuento real de tensores en safetensors de esta edición es de 14.008.905 parámetros (la diferencia se explica por los pesos compartidos y el empaquetado cuantizado). El contexto no es una ventana de tokens al uso: el sistema opera sobre lattice de conversión y candidatos léxicos, no sobre prompts de longitud variable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pruner Transformer (2 capas, d_model=160, 4 cabezas) + EdgeStack (2 capas, ffn=320) + CharLM bidireccional compartido (6 capas, d_model=512, 8 cabezas, ffn=2048) |
| Parametros totales | 27,6M (modelo base); 14.008.905 en safetensors de esta edición |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sistema de conversión kana-kanji sobre lattice, no modelo de prompt) |
| Tipos de cuantizacion | MLX Affine INT8 (bits=8, group_size=64) en capas lineales del CharLM; Pruner en FP16 sin pérdida; embeddings de palabra hasheados en INT8 |
| Idiomas soportados | ja (japonés) |
| Licencia | Apache 2.0 (pesos); léxico empaquetado derivado de Mozc BSD-3-Clause y SudachiDict Apache-2.0 |
| Formato de pesos | safetensors (MLX affine-quantized), config.json, vocab.json, lexicon.dict, english.dat |

## Arquitectura y entrenamiento

El sistema se compone de dos módulos acoplados. El Pruner es un Transformer de 2 capas con d_model=160 y 4 cabezas, auto-condicionado en la capa 1, que se encarga de podar el espacio de candidatos de conversión; se complementa con un EdgeStack de 2 capas (ffn=320) y embeddings de palabra hasheados de dimensión 131.071 × 16 en INT8. El CharLM es un modelo de caracteres bidireccional compartido de 6 capas, d_model=512, 8 cabezas y ffn=2048, que puntúa las secuencias candidatas.

La cuantización se aplica de forma selectiva: solo las capas lineales del CharLM se convierten a MLX Affine INT8 con group_size=64, mientras que el Pruner se mantiene en FP16 para preservar precisión en la fase de poda. El bundle incluye un lexicon.dict construido a partir de Mozc y SudachiDict como lattice binario mapeado en memoria, y un english.dat para entrada romaji de términos ingleses. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Conversión kana-kanji para IME japonés: transforma lecturas en hiragana/katakana a la representación correcta en kanji y kana mixto.
- Puntuación y poda de candidatos de conversión mediante el Pruner y el CharLM compartido.
- Desambiguación contextual de homófonos japoneses apoyada en el lattice léxico de Mozc y SudachiDict.
- Entrada romaji de términos en inglés mediante english.dat.
- Coincidencia exacta de frase completa (exact sentence match) en la evaluación AJIMEE Bench.
- Ejecución local en Apple Silicon mediante MLX y el motor mitsume-engine (mitsume-ggml).
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Motor de entrada japonés de escritorio en macOS: el modelo se integra en mitsume-engine para ofrecer conversión kana-kanji local con 34 MB de pesos, sin dependencia de servicios en la nube y con latencia de CPU.
- IME en aplicaciones de edición de texto y ofimática: el CharLM bidireccional puntúa candidatos en contexto de frase completa, lo que mejora la selección de kanji en oraciones largas frente a diccionarios puramente léxicos.
- Teclados móviles o embebidos con recursos limitados: el tamaño de 34 MB en INT8 y la ejecución en CPU permiten desplegarlo en dispositivos con poca memoria.
- Sustitución de motores IME propietarios en entornos corporativos: la licencia Apache 2.0 de los pesos y la procedencia BSD/Apache del léxico facilitan la auditoría y la redistribución.
- Evaluación y reproducción de benchmarks de conversión japonesa: el bundle incluye todo lo necesario para ejecutar AJIMEE Bench con mitsume-ggml-eval y comparar variantes xsmall, small y medium.
- Investigación en conversión kana-kanji: sirve como línea base ligera (89,0% Acc@1, 1,48% CER) para experimentos de cuantización o de arquitectura de pruner.
- Entrada mixta japonés-inglés en entornos técnicos: english.dat permite escribir términos en romaji sin cambiar de método de entrada.

## Benchmarks y rendimiento

| Modelo | Parametros | Cuantizacion | Tamano | AJIMEE Bench Acc@1 | CER |
|---|---|---:|---:|---:|---:|
| mitsume-v1-xsmall-mlx | 27,6M | INT8 | 34,0 MB | 89,0% | 1,48% |
| mitsume-v1-small-mlx | 47,7M | INT8 | 55,4 MB | 90,5% | 1,16% |
| mitsume-v1-medium-mlx | 252,5M | INT4 | 189,6 MB | 95,0% | 0,52% |
| mitsume-v1-xsmall (base FP16) | 27,6M | FP16 | 50,9 MB | 90,0% | no disponible |

AJIMEE Bench se evalúa sobre 200 ítems con coincidencia exacta de frase. La cuantización INT8 de esta edición supone una pérdida de 1,0 punto de Acc@1 respecto al base FP16.

## Requisitos de hardware

- VRAM/ memoria unificada: el bundle ocupa 34,0 MB en disco; la inferencia en MLX requiere del orden de decenas de MB de memoria unificada, muy por debajo de cualquier GPU de consumo.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y posteriores) mediante MLX; también ejecutable en CPU con mitsume-ggml-eval (--device cpu).
- Cabe en cualquier GPU de consumo; no requiere A100 ni H100.
- Opciones de despliegue: mitsume-engine (mitsume-ggml), que carga de forma nativa pesos safetensors con cuantización afín MLX. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Tamano | AJIMEE Acc@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| mitsume-v1-xsmall-mlx | 27,6M | INT8 | 34,0 MB | 89,0% | Apache 2.0 | Hugging Face (MLX) |
| mitsume-v1-small-mlx | 47,7M | INT8 | 55,4 MB | 90,5% | Apache 2.0 | Hugging Face (MLX) |
| mitsume-v1-medium-mlx | 252,5M | INT4 | 189,6 MB | 95,0% | Apache 2.0 | Hugging Face (MLX) |
| mitsume-v1-xsmall (base) | 27,6M | FP16 | 50,9 MB | 90,0% | Apache 2.0 | Hugging Face |

No se dispone de comparación con motores IME neuronales de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en japonés (ja); no es un modelo de propósito general ni admite otros idiomas.
- No es un modelo conversacional: no soporta prompts, tool calling ni generación libre de texto.
- La cuantización INT8 reduce la precisión en 1,0 punto de Acc@1 y eleva el CER a 1,48% frente al base FP16.
- Dependencia del ecosistema mitsume-engine y de MLX; no hay soporte documentado para otros runtimes de inferencia.
- El léxico empaquetado hereda las condiciones de Mozc (BSD-3-Clause) y SudachiDict (Apache-2.0); conviene revisarlas en caso de redistribución.
- Riesgo de conversiones erróneas en nombres propios, neologismos y términos técnicos fuera del léxico.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales declaradas.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/sizumita/mitsume-v1-xsmall-mlx
- Modelo base: https://huggingface.co/sizumita/mitsume-v1-xsmall
- Variante small: https://huggingface.co/sizumita/mitsume-v1-small-mlx
- Variante medium: https://huggingface.co/sizumita/mitsume-v1-medium-mlx
- Repositorio del motor: https://github.com/sizumita/mitsume-engine
- Mozc: https://github.com/google/mozc
- SudachiDict: https://github.com/WorksApplications/SudachiDict
