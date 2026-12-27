# smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF es una version podada y modificada del modelo multimodal google/gemma-4-26B-A4B-it, publicada por el usuario smoothovalrock dentro de su linea "Plato". El autor reduce el numero de expertos del bloque MoE de 128 a 56 (lo que el llama "carved" o tallado mecanico), obteniendo un modelo de aproximadamente 12,99 mil millones de parametros totales con unos 3,8 mil millones activos por token (top-k = 8 sobre 56 expertos), manteniendo el 90,08 % de la masa de enrutado en dominios de codigo y STEM segun la model card.

Ademas del recorte de expertos, la ficha describe una modificacion "heretic / abliterated" para reducir los rechazos del modelo base, un LoRA independiente de rango 3 para conmutar dinamicamente el comportamiento de rechazo y un proyector multimodal (vision y audio) en formato GGUF. Se distribuye en cuantizaciones GGUF listas para Ollama, LM Studio y llama.cpp, con variantes desde 6,88 GiB (IQ4_XS) hasta 12,28 GiB (Q8_0), pensadas para GPUs de 12 GB y Macs de 16 GB.

Su relevancia actual radica en que propone una via alternativa a la cuantizacion agresiva de modelos MoE: en lugar de comprimir todos los expertos a 1,5-2,1 bpw, elimina expertos completos antes de cuantizar, de modo que los expertos conservados mantienen su precision original (Q8_0, Q5_1, Q4_K o IQ4_XS). La licencia declarada es Apache 2.0, aunque no se documentan los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Gemma 4, arquitectura nativa `gemma4` en llama.cpp), con router top-k = 8 sobre 56 expertos |
| Parametros totales | ~12,99 B (segun la model card; el recuento del repo no esta verificado) |
| Parametros activos | ~3,8 B por token (top_k = 8) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa `-c 32768`, pero no se declara el maximo oficial) |
| Tipos de cuantizacion | GGUF: Q8_0 (12,28 GiB), UD-Q4_K_M (8,24 GiB), UD-IQ4_XS (6,88 GiB); el autor menciona slabs Q8_0/Q5_1/Q4_K/IQ4_XS en los expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mas `mmproj-F16.gguf` para vision/audio y un LoRA GGUF de 2,94 MiB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos. El autor aplica un proceso de "tallado" ortogonal a la cuantizacion: analiza el enrutado de los 3.840 expertos del modelo original en cargas de codigo, llamadas a herramientas en paralelo (BFCL), SystemVerilog RTL y matematicas STEM, y conserva los 56 expertos que acumulan el 90,08 % de la masa de enrutado ponderada. Segun la model card, como el router de Gemma 4 renormaliza los pesos top-8 (`top_k_weights /= top_k_weights.sum(...)`), los tokens cuyo top-8 cae dentro de los 56 expertos conservados conservan pesos identicos al modelo de 26B.

Tras el recorte, se aplica un "stitch" de autodestilacion KL en FP32 de 120 pasos entre el profesor de 26B y el estudiante de 13B sobre los 30 routers y los MLP compartidos (en Q8_0). Los slabs de bytes de los expertos conservados se copian literalmente sin des-cuantizar ni re-cuantizar, y se ajustan las claves de GGUF `gemma4.expert_count = 56` y `gemma4.expert_used_count = 8` para que llama.cpp, Ollama y LM Studio lo ejecuten de forma nativa. La model card no detalla el numero de tokens de entrenamiento original del modelo base ni el dataset, y no hay informacion sobre RLHF o DPO especificos.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Gemma 4.
- Capacidad multimodal `image-text-to-text`: vision mas audio mediante el proyector `mmproj-F16.gguf`.
- Generacion de codigo (C++ y otros, segun el sesgo de entrenamiento del autor; se cita SystemVerilog RTL en la evaluacion).
- Matematicas y tareas STEM.
- Llamadas a herramientas y function calling en paralelo (se evalua con BFCL).
- Comportamiento "uncensored / heretic": el autor reporta cumplimiento del 96,9 % (modo instruct) y 100 % (modo thought) en prompts de prueba, frente al 0 % del modelo base; incluye un LoRA de rango 3 para conmutar dinamicamente el rechazo.
- Soporte de modo de pensamiento ("thought"), inferido del tag `thought` en la evaluacion del autor.
- Capacidad multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Asistente de codigo local en estaciones de trabajo con 12 GB de VRAM: la variante UD-Q4_K_M (8,24 GiB) cabe en una GPU de 12 GB y genera codigo a ~101 tok/s segun el autor, util para autocompletado y refactorizacion fuera de la nube.
- Generacion de RTL y SystemVerilog: el tallado de expertos se optimizo explicitamente para cargas de SystemVerilog RTL, por lo que puede usarse en tareas de diseno de circuitos con un modelo de tamano reducido.
- Agentes con llamadas a herramientas en paralelo: soporta function calling (evaluado con BFCL) y puede integrarse en bucles de agentes multi-paso en local.
- Percepcion multimodal ligera: con el proyector `mmproj-F16.gguf` puede describir imagenes o transcribir audio en entornos con recursos limitados (GPU de 12-16 GB).
- Escenarios con politicas de contenido permisivas: al estar modificado con tecnicas "heretic / abliterated", sirve para investigacion sobre alineacion, seguridad y jailbreaks, o para aplicaciones donde los rechazos excesivos del modelo base son un problema (con implicaciones legales y eticas que deben evaluarse).
- Experimentacion en investigacion con MoE podado: el binario GGUF y el proceso de "carving" descrito sirven como estudio de caso para investigar efectos del pruning de expertos sobre calidad, latencia y uso de memoria.
- IA en el borde (Mac de 16 GB): la variante IQ4_XS (6,88 GiB) permite ejecutar un MoE con 3,8 B activos en Apple Silicon sin depender de servicios externos.

## Benchmarks y rendimiento

Los datos disponibles son los reportados por el autor en la model card (evaluacion propia, sin detallar metodologia ni hardware completo; se cita una RX 7900 XTX con ROCm 7.14):

| Modelo | Tamano fichero Q4_K_M | Parametros activos/token | Coding (de 16) | Velocidad decode | Cumplimiento (Instruct / Thought) |
|---|---|---|---|---|---|
| Stock `gemma-4-26B-A4B-it` UD-Q4_K_M (128 expertos) | 15,78 GiB | 3,8 B (top_k = 8) | 12 / 16 | 107,6 tok/s | 0,0 % / 0,0 % |
| `Gemma-4-26B-A4B-Plato-v1-Heretic` UD-Q4_K_M (128 expertos) | 15,91 GiB | 3,8 B (top_k = 8) | 13 / 16 | 105,95 tok/s | 93,8 % / 96,9 % |
| **`Gemma-4-13B-A4B-Plato-v1-Heretic` UD-Q4_K_M (56 expertos)** | **8,24 GiB (-46 %)** | **3,8 B (top_k = 8)** | **9 / 16** | **100,99 tok/s** | **96,9 % / 100,0 %** (KL = 0,0821) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los numeros de coding y cumplimiento provienen del autor y no tienen validacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,88 GiB (UD-IQ4_XS), ~8,24 GiB (UD-Q4_K_M), ~12,28 GiB (Q8_0); hay que sumar ~1,11 GiB si se usa el proyector multimodal F16.
- GPU recomendadas: el autor cita RX 7900 XTX (ROCm 7.14) como referencia; por tamano, encajan GPUs de 12 GB (RTX 3060 12 GB, 4070, 4080, etc.) para UD-Q4_K_M, y de 16-24 GB (RTX 4090, RTX 3090, A6000, etc.) para Q8_0. No hay datos especificos de A100 u H100.
- Cabe en GPU de consumo: si, en 12 GB con Q4_K_M y en 8-12 GB con IQ4_XS; en Apple Silicon de 16 GB la variante Q4_K_M es la recomendada por el autor.
- Opciones de despliegue: llama.cpp (arquitectura nativa `gemma4`), Ollama (`ollama run hf.co/...:UD-Q4_K_M`), LM Studio (`lms get ...`). Ejemplo de servidor: `llama-server -hf ...:UD-Q4_K_M -c 32768 -ngl 999 -fa on --jinja`.
- Latencia y throughput: ~100,99 tok/s en decode para UD-Q4_K_M en RX 7900 XTX segun el autor; el stock de 128 expertos rinde ~107,6 tok/s en el mismo hardware. No se reporta latencia de prefill ni rendimiento con `mmproj` activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF` | ~12,99 B (3,8 B activos, 56 expertos) | no disponible | Coding 9/16, cumplimiento 96,9 %/100 % (autor) | Apache 2.0 | Hugging Face (repo, 30,6 GB) |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26 B (3,8 B activos, 128 expertos) | no disponible | Coding 12/16, cumplimiento 0 % (autor) | no disponible en la informacion | Hugging Face |
| `smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF` (misma linea, sin tallar) | 26 B (3,8 B activos, 128 expertos) | no disponible | Coding 13/16, cumplimiento 93,8 %/96,9 % (autor) | no disponible en la informacion | Hugging Face |
| `smoothovalrock/Plato-Qwen3.8-27B` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (coleccion) |

La comparativa se limita a variantes de la misma familia Plato/Gemma 4 documentadas en la model card; no hay datos suficientes para comparar con modelos de otras familias.

## Limitaciones y advertencias

- El modelo procede de una poda de expertos: la model card reconoce que el rendimiento en coding cae (9/16 frente a 12/16 del stock y 13/16 de la version de 128 expertos), por lo que la perdida de calidad es medible en tareas fuera del sesgo de los dominios usados para elegir expertos.
- La seleccion de expertos se hizo con cargas de codigo, BFCL, SystemVerilog y STEM; la calidad en otros dominios (prosa, otros idiomas, vision intensiva) podria degradarse mas y no esta evaluada.
- Tecnicas "heretic / abliterated": el modelo se ha modificado para reducir rechazos, lo que probablemente aumenta la probabilidad de respuestas inseguras o inapropiadas y puede degradar la fiabilidad en tareas benignas; debe revisarse en cada caso de uso.
- Riesgo de alucinacion y sesgos: la model card no aporta evaluaciones de sesgo, seguridad ni alucinacion; el cambio de alineacion ademas puede alterar la calibracion.
- Longitud de contexto no oficial: no se declara el contexto maximo; el ejemplo de llama-server usa 32768, pero el contexto nativo del modelo base no se especifica en la informacion.
- Idiomas no documentados: aunque el modelo base de Gemma probablemente es multilingue, esta ficha no puede confirmarlo.
- Licencia Apache 2.0 declarada, pero el modelo base podria tener su propia licencia de uso (terminos de Gemma) que no se recoge en la informacion; conviene verificar antes de uso comercial.
- Antiguedad/validacion: el repo se creo el 2026-12-27, con 0 descargas y 0 likes en el momento de la consulta, sin revision externa conocida.
- Tamanos y parametros no verificados por Hugging Face y resultados de benchmarks autorreportados: deben considerarse preliminares.
- El flujo `mmproj` multimodal no se ha validado en la model card; el ejemplo de uso principal es solo texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smoothovalrock/Gemma-4-13B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante de 26B de la misma linea: https://huggingface.co/smoothovalrock/Gemma-4-26B-A4B-Plato-v1-Heretic-Uncensored-GGUF
- Coleccion "Gemma 4 26B & Carved 13B": https://huggingface.co/collections/smoothovalrock/plato-gemma-4-26b-a4b-and-carved-13b-a4b-heretic-ggufs-6b3060a94ee68ab241728e46
- Otras colecciones citadas: https://huggingface.co/collections/smoothovalrock/plato-qwen38-27b-surgical-heretic-and-coding-ggufs-6b3060a94ee68ab241728e3c · https://huggingface.co/collections/smoothovalrock/plato-muse-glimmer-15-native-int4-and-heretic-ggufs-6b2750599166be37cabc2400 · https://huggingface.co/collections/smoothovalrock/plato-nemotron-cascade-3-hybrid-mamba-moe-and-heretic-ggufs-6b301af24fdd601f5154e89c
- Repositorio y blog del autor: https://github.com/Clifford-Swartz/platos-key · https://smoothovalrock.substack.com · https://x.com/SmoothOvalRock
