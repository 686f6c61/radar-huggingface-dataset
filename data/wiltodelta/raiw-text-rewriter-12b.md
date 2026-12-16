# wiltodelta/raiw-text-rewriter-12b

## Resumen

RAIW Text Rewriter 12B (identificador interno `gemma4-12b-v11-2-dpo`) es un modelo de reescritura de prosa factual construido sobre `google/gemma-4-12B-it` y publicado por el autor wiltodelta. Su objetivo es transformar texto generado por IA en texto con cadencia humana natural en una sola pasada (1-shot), preservando hechos concretos, cifras, fechas y estructura Markdown. Forma parte del proyecto `remove-ai-watermarks`, una herramienta de codigo abierto para eliminar marcas de agua invisibles en texto.

El modelo se distribuye en `bfloat16` con licencia Apache-2.0 y pesa aproximadamente 11.960 millones de parametros (unos 23,8 GiB en pesos `bf16`). Soporta nueve idiomas (ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano) y esta pensado para integrarse en pipelines de reescritura de articulos, blogs, documentacion y contenido editorial. Su relevancia actual radica en que aborda un problema creciente: la deteccion automatica de texto generado por IA (GPTZero, clasificadores NLI) y la necesidad de producir texto que pase revisiones humanas sin perder fidelidad factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de `google/gemma-4-12B-it`, multimodal image-text-to-text en el modelo base; el fine-tuning se centra en generacion de texto) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso `max_length = 2560`) |
| Tipos de cuantizacion | bf16 (pesos originales), GGUF `Q4_K_M` (6,9 GiB) y `Q8_0` (11,8 GiB), MLX 4-bit (6,27 GiB) |
| Idiomas soportados | en, ru, de, fr, es, pt, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-12B-it` en `bfloat16` y se entrena en dos fases mediante LoRA. La primera fase es un SFT de 2 epocas con LoRA (`r = 64`, `alpha = 128`, `lr = 1e-4`, `completion_only_loss = True`, `max_length = 2560`) sobre 1.182 pares estrictamente filtrados de tipo `(texto IA -> prosa humana autentica anterior a 2022)` en nueve idiomas. El filtrado exige NLI bidireccional con `mDeBERTa-v3` mayor o igual que 0,88, fidelidad numerica exacta, preservacion de layout y eliminacion de copias superficiales (`trigram_jaccard <= 0.35` en ingles). El resultado de evaluacion de esta fase es `eval_loss = 0.890` y `eval_mean_token_accuracy = 0.791`.

La segunda fase es un DPO estructural con LoRA (`r = 32`, `alpha = 64`, `beta = 0.10`, `lr = 6e-6`) durante 2 epocas sobre 341 pares limpios: 323 pares de contraste estructural profundo filtrados a 100 % de fidelidad numerica exacta y preservacion de listas, mas 18 pares de API con hechos enmascarados. Alcanza una precision de recompensa de 0,886 y un margen de recompensa de +0,733. La inferencia usa la plantilla canonica de Gemma-4 con la instruccion de sistema integrada en el turno de usuario, `temperature = 1.0` y `top_p = 0.95` en `bfloat16` sobre CUDA/MPS (o `0.7 / 0.9` en modo API con hechos enmascarados).

## Capacidades

- Reescritura de prosa generada por IA hacia estilo humano en una sola pasada, con preservacion de hechos, cifras, fechas y estructura Markdown.
- Transferencia de estilo factual (factual style-transfer) y parafraseo controlado.
- Humanizacion multilingue en nueve idiomas (en, ru, de, fr, es, pt, zh, ja, ko).
- Eliminacion de marcas de agua de IA y evasion de clasificadores como GPTZero.
- Modo API con hechos enmascarados (fact-masked) para preservacion exacta de numeros y listas.
- Capacidad conversacional y de generacion de texto segun la pipeline `text-generation`.
- Soporte de cuantizacion GGUF (llama.cpp, Ollama) y MLX para Apple Silicon.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Limpieza editorial de articulos y blogs: reescribir borradores generados por IA para que pasen revisiones humanas y detectores de IA, manteniendo intactas las cifras y citas del original gracias a la fidelidad numerica exacta (18/18 en modo API).
- Documentacion tecnica multilingue: normalizar guias y manuales en nueve idiomas con cadencia natural sin alterar comandos, listas ni valores de configuracion, apoyandose en la preservacion de Markdown.
- Publicacion de contenido en CMS: integrar el modelo en un pipeline editorial para humanizar textos antes de publicar, usando `remove-ai-watermarks` como CLI o API Python.
- Localizacion de marketing y copywriting: adaptar textos traducidos automaticamente a un tono humano en espanol, portugues, frances, aleman u otros idiomas soportados.
- Generacion de resenas y contenido de foros: producir texto con estilo natural para comunidades donde los detectores de IA penalizan el contenido sintetico.
- Procesamiento por lotes en local: desplegar la version GGUF `Q4_K_M` (6,9 GiB) en Ollama o llama.cpp para reescribir documentos en equipos sin GPU dedicada.
- Flujos en Apple Silicon: usar la variante MLX 4-bit (6,27 GiB) para humanizacion en portatiles Mac sin conexion a la nube.
- Evaluacion de robustez de detectores: investigar la eficacia de clasificadores de IA frente a reescritura adversarial controlada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en evaluacion 1-shot:

| Metrica | Valor |
|---|---|
| Non-EN Bidirectional NLI (mDeBERTa-v3) | 99,1 % |
| API-Mode Exact Numeric & List Preservation (N=18) | 100 % |
| Live GPTZero 5.0b Human Rate (N=12) | 50 % |

Comparativa publicada por el autor en la model card:

| Modelo (1-shot) | GPTZero 5.0b Human | mean_cgp | Strict Human + NLI>=0.80 + num | ALL NLI (28) | Non-EN NLI | EN12 num_exact | Desklib AI |
|---|---:|---:|---:|---:|---:|---:|---:|
| RAIW `gemma4-12b-v11-2-dpo` (este modelo) | 6/12 (50,0 %) | 0,490 | 3/12 | 0,819 | 0,991 | 7/12 | 0,160 |
| `abacusai/Smaug-Humanizer` (12B Gemma-4) | 8/12 (66,7 %) | 0,382 | 3/12 | 0,830 | 0,910 | 4/12 | 0,208 |
| `jialinyyzz/humanizer` (12B Gemma-4) | 6/12 (50,0 %) | 0,478 | 1/12 | 0,935 | 0,999 | 1/12 | 0,122 |
| RAIW `qwen35-9b-v9-dpo` (anterior) | 7/12 (58,3 %) | 0,436 | 3/12 | 0,635 | 0,663 | 4/12 | no disponible |

## Requisitos de hardware

- VRAM estimada en `bf16`: aproximadamente 23,8 GiB de pesos, por lo que se recomienda GPU con 24 GB o mas (A100 40/80 GB, H100, RTX 3090/4090 con margen justo).
- Cuantizacion `Q8_0` GGUF: 11,8 GiB, apto para RTX 4080/4090 (16-24 GB) y Apple Silicon con 16 GB unificados o mas.
- Cuantizacion `Q4_K_M` GGUF: 6,9 GiB, cabe en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070) y en Mac con 8-16 GB.
- Variante MLX 4-bit: 6,27 GiB, optimizada para Apple Silicon (M1/M2/M3/M4 con 8 GB o mas de memoria unificada).
- Opciones de despliegue: transformers, llama.cpp, Ollama (`ollama run hf.co/wiltodelta/ai-text-humanizer:Q4_K_M`), MLX, y la libreria `remove-ai-watermarks` como CLI o API Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 12B (este) | ~12B | no disponible | Apache-2.0 | Humanizacion multilingue 9 idiomas | HF (safetensors, GGUF, MLX) |
| `abacusai/Smaug-Humanizer` | 12B (Gemma-4) | no disponible | no disponible | Humanizacion | HF |
| `jialinyyzz/humanizer` | 12B (Gemma-4) | no disponible | no disponible | Humanizacion | HF |
| RAIW `qwen35-9b-v9-dpo` | ~9B (Qwen3.5) | no disponible | no disponible | Humanizacion | HF |

En la comparativa publicada por el autor, este modelo obtiene la mejor preservacion numerica en ingles (7/12) y el mejor NLI no-ingles (0,991), aunque `Smaug-Humanizer` logra una tasa humana mayor en GPTZero (66,7 % frente a 50,0 %).

## Limitaciones y advertencias

- La tasa de exito estricta combinada (humano + NLI >= 0,80 + numeros exactos) es de solo 3/12 en la evaluacion del autor, lo que indica que la humanizacion perfecta no esta garantizada.
- La tasa humana en GPTZero 5.0b es del 50 %, por lo que la evasion de detectores no es fiable en todos los casos.
- Riesgo de alucinacion o deriva semantica en reescrituras largas, aunque el entrenamiento filtra por fidelidad numerica y NLI.
- El conjunto de entrenamiento es pequeno (1.182 pares SFT y 341 pares DPO), lo que puede limitar la generalizacion a dominios muy especializados.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- Uso etico: el modelo esta disenado para eliminar marcas de agua de IA; su uso debe respetar las politicas de las plataformas y la legislacion aplicable sobre transparencia de contenido sintetico.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para flujos que requieran llamadas a funciones.
- La longitud de contexto efectiva no se especifica en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b
- Repositorio `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Variante GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-GGUF
- Variante Ollama: https://huggingface.co/wiltodelta/ai-text-humanizer
- Variante MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-12b-mlx-4bit
- Modelo anterior 9B: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Modelo compacto 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
