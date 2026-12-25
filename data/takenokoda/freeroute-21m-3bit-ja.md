# takenokoda/FreeRoute-21M-3bit-Ja

## Resumen

FreeRoute-21M-3bit-Ja (también denominado INTLLM_Radeon v4.1) es un modelo de generación de texto y diálogo en japonés de 21,02 millones de parámetros, desarrollado por el usuario takenokoda y publicado bajo licencia MIT. Su rasgo diferencial es que se ha diseñado, entrenado, cuantizado e implementado para inferencia íntegramente en C++ con ROCm/HIP desde cero, sin PyTorch, sin rocBLAS ni ningún framework de aprendizaje automático externo, todo ello sobre una única GPU de consumo AMD Radeon RX 6600 XT de 8 GB.

Frente al transformer clásico, emplea una arquitectura híbrida no-transformer denominada Free-Route v4.1: cuatro bloques compartidos que combinan MinGRU con enrutado por estado (memoria de muy corto y corto plazo) y Gated DeltaNet como memoria asociativa matricial (medio y largo plazo, 24 cabezas × 32), más un módulo PonderNet que ajusta dinámicamente la "profundidad de pensamiento" por token con hasta 6 pasos y estado de inferencia O(1), sin caché KV.

La relevancia práctica está en la compresión: usa una cuantización de precisión mixta por neurona AdaptBit de 1, 2 y 4 bits (media 2,984 bits), de modo que los pesos lineales empaquetados ocupan solo 6,29 MB y la inferencia completa alrededor de 24,8 MB de VRAM, con velocidades de entre 228 y 462 tokens por segundo en una Radeon RX 6600 XT. Su uso está limitado al japonés y a un formato propietario incompatible con `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida no-transformer Free-Route v4.1: B0/B1 SD-MinGRU (enrutado por estado, multi-escala temporal) + B2/B3 Gated DeltaNet (24 cabezas × 32, memoria asociativa) + Conv1D + FFN ReLU² + PonderNet (S_MAX=6) |
| Parámetros totales | 21,02 M (D=768, H=1536, V=4096, weight tying activado) |
| Parámetros activos | no disponible (no es MoE; cuatro bloques compartidos) |
| Longitud de contexto | no disponible de forma explícita; el autor reporta efecto de memoria de contexto más allá de 256 tokens en validación en flujo continuo de 2048 tokens |
| Tipos de cuantización | Per-Neuron AdaptBit {1, 2 (nz3), 4} bits, media medida 2,984 bit (1 bit: 7,5 %, 2 bits: 41,7 %, 4 bits: 50,8 %) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | FRPK v3 (formato propio de pesos empaquetados en bits reales, incompatible con Hugging Face `transformers`); vocabulario en `vocab_charfb4k.bin` y tokenizador de referencia en `tokenizer_charfb4k.json` |

## Arquitectura y entrenamiento

El modelo sustituye la atención con caché KV por un mecanismo de memoria híbrido con enrutado. B0 y B1 son MinGRU sensibles al estado que actúan como memoria de muy corto y corto plazo; B2 y B3 son matrices de memoria asociativa Gated DeltaNet (24 cabezas × 32) que cubren el medio y el largo plazo. Un congelado de estado con enrutado (α_eff = 1 − p_k(1 − α), β_eff = p_k β) suprime simultáneamente el olvido en tokens no seleccionados y las escrituras de interferencia irrelevantes. PonderNet determina en cada token cuántos de los hasta 6 pasos de pensamiento ejecutar, lo que permite estado de inferencia constante y elimina la caché KV.

La cuantización se integra en el entrenamiento: cada neurona de salida aprende de forma diferenciable si su peso se codifica en 1, 2 o 4 bits, usando un libro de códigos simétrico no nulo de 2 bits nz3 ({−3, −1, +1, +3} con umbral c = 1,2). El escalado INT8 `sdot4` emplea el múltiplo exacto 126 = 3×42 = 7×18 para que el redondeo entre el forward de entrenamiento y el empaquetado real en bits (FRPK v3) sea exactamente cero. El entrenamiento consta de un preentrenamiento de 146,76 M tokens (tokenizador charfb4k, 1 época, 35.828 pasos, 10 h 16 min en una RX 6600 XT) y un ajuste supervisado de 16,14 M tokens (sft_charfb4k, máscara de pérdida solo sobre el asistente, 2 épocas, 7.878 pasos, 2 h 14 min). El optimizador es Width-Scaled NorMuon para pesos de bloque 2D junto con AdamW para el resto.

## Capacidades

- Generación de texto conversacional y diálogo multi-turno en japonés con parada en fin de turno (EOT) en una sola respuesta.
- Memoria de contexto más allá de 256 tokens mediante las matrices DeltaNet de largo plazo; el autor reporta una mejora de pérdida de −0,0396 en segmentos posteriores a los primeros 256 tokens de un flujo de 2048.
- Enrutado jerárquico emergente por profundidad de pensamiento: los pasos superficiales se apoyan en MinGRU y los profundos en DeltaNet largo (B3 pasa del 7,0 % al 25,2 % entre el paso 0 y el 5).
- Ajuste dinámico del número de pasos de cómputo por token según su dificultad (media de pasos creciente con la dificultad léxica).
- Tokenización BPE específica de japonés con coincidencia exacta 100 % con el BPE de Hugging Face, con 2.039 fusiones embebidas y respaldo por bytes sin romper UTF-8.
- No dispone de soporte de tool calling, function calling, razonamiento matemático avanzado, visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Chat de diálogo japonés en local sobre GPU de consumo: el modelo se ejecuta en una RX 6600 XT con ~24,8 MB de VRAM, por lo que puede embeberse en una aplicación de escritorio o un asistente personal japonés sin depender de la nube.
- Prototipado y docencia sobre entrenamiento desde cero: al incluir el código fuente HIP/C++, el tokenizador y los scripts de cuantización, sirve para reproducir un pipeline completo de preentrenamiento, SFT y cuantización adaptativa en hardware modesto.
- Investigación en arquitecturas recurrentes híbridas: permite experimentar con la combinación MinGRU/DeltaNet, el enrutado por estado y PonderNet sin necesidad de capacitación en frameworks como PyTorch.
- Evaluación de cuantización de precisión mixta de bajo bit: el modelo documenta el reparto de bits precisos por bloque (B0/B1 a 3,22/3,39 bits y B2/B3 a 2,52/2,89 bits), útil como caso de estudio de AdaptBit y del libro de códigos nz3.
- Generación en tiempo casi real para interfaces conversacionales: con 228–462 tok/s, ofrece latencia de pocos milisegundos por turno corto en RX 6600 XT, adecuado para prototipos de voz o chatbots con respuesta rápida.
- Demostración de inferencia en entornos AMD RDNA2/RDNA3 con ROCm: ejemplifica un motor HIP nativo optimizado para GEMV empaquetado en Wave32, útil para equipos que evitan CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de evaluación publicados por el autor son:

| Métrica | Valor |
|---|---|
| Pérdida de validación de preentrenamiento (mejor, paso 35.600) | 2,4136 (BPB 0,7839) |
| Validación en flujo continuo de 2048 tokens | 2,1291 (sBPB 0,6915) |
| Mejora por contexto largo (chunk 0 a chunks 1–7) | −0,0396 |
| Pérdida de entrenamiento tras SFT (2 épocas) | 2,0179 (asst_mask=ON) |
| Velocidad en RX 6600 XT (benchmark 200 tokens) | 228,1 tok/s |
| Velocidad en diálogo corto | 402–462 tok/s |

## Requisitos de hardware

- VRAM de inferencia: aproximadamente 24,8 MB en total; pesos lineales empaquetados 6,29 MB; fichero `model.frpk` de 18,85 MB.
- GPU recomendada: AMD Radeon RX 6600 XT (RDNA2, `gfx1032`), 8 GB; el binario se compila con ROCm 6.2/6.4 y MSVC 2022; para otras arquitecturas debe cambiarse `--offload-arch`.
- Cabe en cualquier GPU de consumo, incluidas GPUs integradas de juegos con soporte ROCm, gracias a su tamaño reducido; no hay versión preparada para CUDA ni CPU en la información disponible.
- Opciones de despliegue: motor HIP C++ propio incluido en `src/` (`infer_freeroute.hip`). No hay soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato FRPK v3 y la arquitectura no estándar.
- Rendimiento: 228,1 tok/s en flujo continuo de 200 tokens; 402–462 tok/s en diálogo breve (16–35 tokens generados). No se dispone de datos de latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FreeRoute-21M-3bit-Ja | 21,02 M; 2,984 bit medios | >256 tokens efectivos; sin cifra oficial | 228–462 tok/s en RX 6600 XT; val_loss 2,4136 | MIT | Hugging Face, formato FRPK v3 propio |
| Alternativa equivalente en japonés, <30 M parámetros, transformer | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas de 3 bits o menos con base Free-Route | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos fiables con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Capacidad limitada por tamaño: con 21 M de parámetros y 6,29 MB de pesos lineales, el conocimiento factual y el razonamiento complejo son muy restringidos; esperar errores en preguntas de dominio y coherente simplificación en temas extensos.
- Riesgo de alucinación alto en contenidos factuales y culturales por el tamaño y por el entrenamiento en japonés de conversación.
- Solo japonés; el modelo no está entrenado para castellano ni otros idiomas, y puede degradarse con mezcla de idiomas o código.
- Formato FRPK v3 no compatible con Hugging Face `transformers`; para usarlo es necesario compilar el motor HIP incluido en `src/`, lo que limita su portabilidad y su integración en pipelines habituales.
- Dependencia de ROCm y de la arquitectura AMD RDNA2 (verificada en `gfx1032`); puede requerir ajustes en otras GPU o sistemas operativos.
- No se reportan filtros de seguridad ni censura; bajo licencia MIT, el usuario asume la responsabilidad del contenido generado.
- Entrenamiento con máscara de pérdida solo sobre el asistente; no se documentan datos de RLHF, DPO ni preferencias, por lo que la alineación es limitada.
- Los benchmarks publicados son de pérdida y velocidad propia, no de tareas estandarizadas; no hay comparación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/takenokoda/FreeRoute-21M-3bit-Ja
- Ficheros del repositorio: `model.frpk`, `model_pretrain.frpk`, `vocab_charfb4k.bin`, `tokenizer_charfb4k.json`, `config.json`, `src/infer_freeroute.hip`
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
