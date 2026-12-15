# poy-o/Liaison-2.0-28.4M

## Resumen

Liaison 2.0 (28.4M) es un sistema de traducción bidireccional entre inglés y glosa de lengua de signos americana (ASL) desarrollado por el autor poy-o, diseñado para ejecutarse íntegramente en el dispositivo mediante ONNX Runtime y WebAssembly. El paquete combina dos modelos: un Syntax Transposer de 19.9M parámetros que traduce entre inglés y glosa ASL (incluyendo marcadores no manuales, prosodia y afecto) y un Sign & Tone Recognizer de 8.5M parámetros para reconocimiento de ASL en streaming a 15 fps desde webcam (420 signos más deletreo A-Z).

La propuesta es relevante porque traslada la traducción de lengua de signos a un modelo de 28.4M parámetros (~44.6 MiB en INT8) que corre en navegador, sin GPU ni servidor, con latencia p50 de 15.4 ms en CPU para el transposador. Es una revisión arquitectónica sobre Liaison 1.0 (24.8M) que introduce mecánicas de Copy-Pointer, composición semántica de spans y un entrenamiento más limpio manteniendo un tamaño similar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con mecánicas Copy-Pointer (Syntax Transposer, 19.9M) + reconocedor streaming (Sign & Tone Recognizer, 8.5M) |
| Parametros totales | 28.4M (19.9M sintaxis + 8.5M reconocimiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias truncadas a 128 tokens en entrada; hasta 72 pasos de decodificación en inferencia |
| Tipos de cuantizacion | INT8 (tamaños reportados: 30.9 MiB y 13.7 MiB) |
| Idiomas soportados | Inglés (en) y glosa ASL (ase) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder y decoder separados) |

## Arquitectura y entrenamiento

El Syntax Transposer es un modelo encoder-decoder que recibe `src_ids`, `src_mask` y una condición de prosodia `prosody_cond` de forma `[B, Ls, 15]` (6 dimensiones de prosodia, 5 one-hot de boca, 3 de afecto y 1 puerta de condicionamiento). El encoder devuelve estados y un vector de afecto `[B, 3]`; el decoder produce `log_probs`, logits de prosodia `[B, Lt, 6]` y de boca `[B, Lt, 5]`. La tokenización usa un vocabulario con piezas tipo wordpiece (`##`) y tokens especiales `<en2asl>`, `<asl2en>` y `<eos>`.

El entrenamiento se apoya en los datasets ASLG-PC12, How2Sign, ASL Citizen y WLASL. Las métricas declaradas son BLEU y ROUGE. La model card advierte explícitamente de que ASLG-PC12 es un corpus generado por reglas, por lo que los resultados reflejan sintaxis inglés ↔ glosa y no ASL natural. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Traducción bidireccional inglés ↔ glosa ASL con mecánicas Copy-Pointer.
- Generación de marcadores no manuales (NMM), prosodia, modificadores de boca y afecto.
- Reconocimiento de ASL en streaming desde webcam a 15 fps, con 420 signos y deletreo A-Z.
- Salida de pose de signos / avatar 3D (la model card lo marca como soportado).
- Ejecución en navegador vía WebAssembly y ONNX Runtime, sin dependencia de GPU.
- Soporte de condicionamiento por prosodia y afecto en la entrada del encoder.
- Tokenización wordpiece con manejo de palabras fuera de vocabulario mediante `<unk>`.

## Casos de uso

- Accesibilidad web en tiempo real: integrar el Syntax Transposer y el reconocedor en una página con WebAssembly para traducir una conversación hablada o escrita a glosa ASL y viceversa, con latencia p50 de 15.4 ms en CPU.
- Subtitulado de vídeos en lengua de signos: procesar fotogramas a 15 fps con el Sign & Tone Recognizer y pasar la secuencia de signos al transposador para obtener inglés escrito.
- Herramientas educativas de aprendizaje de ASL: mostrar la glosa generada junto con marcadores de prosodia y boca para que el estudiante compare su producción con la salida del modelo.
- Generación de avatares 3D signantes: usar la salida de pose y las etiquetas de boca y afecto para animar un avatar que reproduzca la frase traducida.
- Comunicación asistida en entornos sin conectividad: al ejecutarse en el dispositivo con ~44.6 MiB en INT8, el sistema puede desplegarse en portátiles o móviles sin servidor ni GPU.
- Investigación en traducción de lenguas de signos: servir como línea base reproducible y ligera (28.4M parámetros, pesos públicos) frente a modelos T5-base de 220M.

## Benchmarks y rendimiento

Evaluado en splits retenidos de ASLG-PC12 (n = 500 en dominio abierto, n = 250 en léxico).

| Benchmark / metrica | Liaison 2.0 | SignBridge T5-base | SignBridge T5-small | Liaison 1.0 | Peng et al. (BT) | Transformer Ensemble (Yin & Read) | GRU + Attn (Stoll et al.) | Rule Baseline |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Parametros (sintaxis) | 19.9M | 220M | 60M | 16.3M | N/A | N/A | N/A | N/A |
| ASLG-PC12 EN → ASL (BLEU-4) | 97.93 | 95.13* | 87.86 | 0.74 | 96.75 | 83.10 | 83.98 | 26.76 |
| ASLG-PC12 EN → ASL (BLEU-1) | 98.88 | N/A | N/A | 3.76 | N/A | N/A | N/A | N/A |
| ASLG-PC12 EN → ASL (ROUGE-L) | 0.9875 | N/A* | 0.9666 | 0.2124 | N/A | N/A | N/A | 0.7715 |
| ASLG-PC12 EN → ASL (Token Acc.) | 96.74% | N/A* | 56.1% | 5.1% | N/A | N/A | N/A | 20.2% |
| ASLG-PC12 EN → ASL (Exact Match) | 93.0% | 80.5%* | 7.2% | 0.0% | N/A | N/A | N/A | 3.4% |
| ASLG-PC12 ASL → EN (BLEU-4, Open) | 77.97 | N/A | N/A | 3.10 | N/A | 82.87 | 66.59 | N/A |
| ASLG-PC12 ASL → EN (BLEU-4, In-Lexicon) | 78.64 | N/A | N/A | 41.65 | N/A | N/A | N/A | N/A |
| Bidireccional (EN ↔ ASL) | Si | No | No | Si | No | Si | Si | No |
| Pesos publicos | Si | Si | Si | Si | No | No | No | Si |
| Salida de pose / avatar 3D | Si | No | No | Si | No | Si | Si | No |

Notas: los baselines se evalúan en sus propios splits de ASLG-PC12; el asterisco indica que los números de SignBridge T5-base corresponden a su split no visto (95.47 BLEU-4 y 82.5% Exact Match en el test completo).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para CPU. En INT8 ocupa 30.9 MiB (Syntax Transposer) y 13.7 MiB (Sign & Tone Recognizer), ~44.6 MiB en total.
- GPU recomendadas: no aplica; el despliegue de referencia usa `CPUExecutionProvider` de ONNX Runtime.
- Cabe en cualquier GPU de consumo y en CPUs modestas; también en navegador mediante WebAssembly.
- Opciones de despliegue: ONNX Runtime (Python, C++, Web), WebAssembly en navegador. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: p50 de 15.4 ms en CPU para el Syntax Transposer; el reconocedor procesa a 15 fps en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Bidireccional | Salida pose/avatar | Pesos publicos | Licencia |
|---|---:|---|---|---|---|
| Liaison 2.0 | 28.4M (19.9M sintaxis) | Si | Si | Si | Apache 2.0 |
| SignBridge T5-base | 220M | No | No | Si | No disponible |
| SignBridge T5-small | 60M | No | No | Si | No disponible |
| Liaison 1.0 | 24.8M (16.3M sintaxis) | Si | Si | Si | No disponible |
| Transformer Ensemble (Yin & Read) | No disponible | Si | Si | No | No disponible |

Liaison 2.0 aventaja a SignBridge T5-base en BLEU-4 EN → ASL (97.93 frente a 95.13) con 11 veces menos parámetros, y supera a Liaison 1.0 de forma amplia en todas las métricas de EN → ASL. En ASL → EN en dominio abierto, el Transformer Ensemble de Yin & Read obtiene 82.87 BLEU-4 frente a 77.97 de Liaison 2.0.

## Limitaciones y advertencias

- Los benchmarks se miden sobre ASLG-PC12, un corpus generado por reglas: los números reflejan sintaxis inglés ↔ glosa, no ASL natural ni producción real de signantes.
- En ASL → EN en dominio abierto, Liaison 2.0 queda por debajo del Transformer Ensemble de Yin & Read (77.97 frente a 82.87 BLEU-4).
- Secuencias de entrada truncadas a 128 tokens y decodificación limitada a 72 pasos: frases largas pueden perder información.
- El reconocedor cubre 420 signos más deletreo A-Z; signos fuera de ese léxico no se reconocen.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluación con usuarios sordos en la información disponible.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las licencias de los datasets de entrenamiento (How2Sign, ASL Citizen, WLASL, ASLG-PC12) antes de desplegar en producción.
- El repositorio figura con 0.0 GB y 0 descargas en el momento de la consulta; verificar la disponibilidad real de los ficheros ONNX antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/poy-o/Liaison-2.0-28.4M
- Demo en vivo: https://liaison.poy.codes
- Paper referenciado (arXiv:2512.24880): https://arxiv.org/abs/2512.24880
- Paper referenciado (arXiv:2304.10844): https://arxiv.org/abs/2304.10844
- Dataset ASLG-PC12: https://huggingface.co/datasets/achrafothman/aslg_pc12
- Dataset How2Sign: https://how2sign.github.io
- Dataset ASL Citizen: https://www.microsoft.com/en-us/research/project/asl-citizen/
- Dataset WLASL: https://dxli94.github.io/WLASL/
