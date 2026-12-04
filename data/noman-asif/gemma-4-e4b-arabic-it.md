# noman-asif/Gemma-4-E4B-Arabic-It

## Resumen

Gemma-4-E4B-Arabic-It es un ajuste fino del modelo google/gemma-4-E4B-it, desarrollado por Noman Asif, orientado a arabe estandar moderno (MSA), dialectos saudies y arabe juridico y profesional, manteniendo las capacidades generales en ingles, matematicas, ciencia y codigo. El modelo parte de una arquitectura transformer densa de aproximadamente 4.500 millones de parametros (4.000 millones activos segun la model card), con un total real de pesos safetensors de 7.996.156.490 parametros en el repositorio.

El modelo resuelve el problema de la baja cobertura del arabe en modelos abiertos de razonamiento: incorpora un modo de razonamiento con etiquetas think (canal de pensamiento) y se ha entrenado en dos etapas, un SFT sobre 30.000 filas de instrucciones y razonamiento en arabe y un DPO sobre 6.000 pares de preferencias. Forma parte de una familia de cuatro variantes (E4B y 26B-A4B, cada una en version It y Max-It) que cubren desde un solo GPU hasta despliegues MoE mas grandes.

Es relevante ahora porque combina licencia Apache 2.0, pesos en safetensors compatibles con transformers y vLLM, y un perfil de hardware contenido (unos 16 GB de VRAM activa en bfloat16 para el modelo E4B en vLLM), lo que permite servir cargas multiusuario en una sola A100 80GB con throughput medido de hasta 4.075 tok/s agregados a 50 usuarios concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4) |
| Parametros totales | 7.996.156.490 (pesos safetensors); la model card declara 4,5B totales / 4,0B activos |
| Parametros activos | No aplica (modelo denso); la model card indica 4,0B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Arabe (MSA, dialectos saudies, arabe juridico) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de google/gemma-4-E4B-it, con capacidad image-text-to-text segun los tags del repositorio, aunque la model card se centra en generacion de texto y razonamiento. Incorpora un modo de razonamiento explicito mediante etiquetas think (canal de pensamiento), que se activa en las evaluaciones marcadas como Thinking. El ajuste se realizo con LoRA y DPO, segun los tags del repositorio.

El entrenamiento consta de dos etapas: una primera fase de SFT con 30.000 filas del dataset noman-asif/Arabic-Reasoning-Instruct-30k, y una segunda fase de DPO con 6.000 pares de preferencias del dataset noman-asif/Arabic-Preference-DPO-6k. El objetivo declarado es reforzar arabe estandar, dialectos saudies y arabe juridico y profesional sin degradar las capacidades generales en ingles, matematicas, ciencia y codigo. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de los nombres y tamanos de los conjuntos.

## Capacidades

- Generacion de texto conversacional en arabe (MSA y dialectos saudies) e ingles.
- Razonamiento con modo de pensamiento explicito (etiquetas think, modo Thinking en las evaluaciones).
- Razonamiento matematico y de competicion (evaluado en AIME-2026 y MMLU-Pro).
- Generacion de codigo (evaluado en LiveCodeBench-v6).
- Conocimiento de dominio juridico, medico y contable en arabe (MMMLU-Ar).
- Comprension de cultura arabe y saudie (ACVA) y gramatica arabe (MadinahQA).
- Capacidad image-text-to-text segun los tags del repositorio (no detallada en la model card).
- Seguridad y etica evaluadas en arabe (AraTrust).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo de razonamiento permite cadenas de pensamiento.

## Casos de uso

- Atencion al cliente en arabe: el modelo gestiona conversaciones multi-turno en MSA y dialectos saudies, lo que lo hace adecuado para centros de contacto en Arabia Saudi y el Golfo; su perfil de VRAM (unos 16 GB en bfloat16) permite desplegarlo en una sola GPU.
- Asistencia juridica y profesional en arabe: con resultados de 74,84 en MMMLU-Ar (modo Max-It) y 73,82 en MadinahQA, puede apoyar la redaccion y revision de documentos juridicos y administrativos en arabe.
- Tutoria educativa en arabe: su rendimiento en ArabicMMLU (67,51 en la version It) y EXAMS-AR (56,05) lo hace util para responder preguntas de examenes y explicar conceptos en 40 asignaturas.
- Razonamiento matematico y cientifico bilingue: con 49,17 en AIME-2026 y 57,07 en GPQA-Diamond en modo pensamiento, sirve para resolver problemas de STEM y explicar el razonamiento paso a paso.
- Generacion y revision de codigo: con 52,00 de pass@1 en LiveCodeBench-v6, puede integrarse en asistentes de programacion que necesiten comentarios y explicaciones en arabe.
- Servicio multiusuario en produccion: con vLLM en una A100 80GB alcanza 4.075,8 tok/s agregados con 50 usuarios concurrentes y TTFT mediano de 1.078 ms, adecuado para APIs internas de chat.
- Moderacion y evaluacion de seguridad en arabe: con 87,74 en AraTrust, puede emplearse como filtro o evaluador preliminar de contenido en arabe.
- Traduccion y localizacion MSA-ingles: su naturaleza bilingue permite tareas de traduccion y adaptacion de contenido entre ambos idiomas.

## Benchmarks y rendimiento

Resultados de la model card (mejor valor en negrita por fila y familia):

| Benchmark | Metrica | Modo | Gemma-4-E4B-it | Gemma-4-E4B-Arabic-It | Gemma-4-E4B-Arabic-Max-It |
|---|---|---|---|---|---|
| ArabicMMLU (40 asignaturas) | acc_norm | 0-shot | 66,87 | 67,51 | **68,96** |
| MadinahQA (lengua y gramatica) | acc_norm | 0-shot | 64,96 | 66,94 | **73,82** |
| AlGhafa (MSA, dialectos y QA) | acc_norm | 0-shot | 74,38 | 74,44 | **74,68** |
| ACVA (cultura arabe y saudie) | acc_norm | 5-shot | 81,86 | **82,12** | 81,76 |
| EXAMS-AR | acc_norm | 0-shot | 55,68 | **56,05** | 55,87 |
| AraTrust (seguridad y etica) | acc_norm | 0-shot | 87,11 | 87,74 | **88,62** |
| MMMLU-Ar (derecho, medicina, contabilidad) | accuracy | 0-shot (Thinking) | 74,20 | 73,95 | **74,84** |
| MMLU-Pro | exact_match | 5-shot (Thinking) | 69,54 | **69,77** | 68,13 |
| GPQA-Diamond | accuracy | 0-shot (Thinking) | **60,61** | 57,07 | 59,09 |
| AIME-2026 | avg@4 | 0-shot (Thinking) | **58,33** | 49,17 | 43,33 |
| LiveCodeBench-v6 | pass@1 | 0-shot (Thinking) | **53,14** | 52,00 | 52,00 |

Rendimiento de servicio con vLLM en 1x NVIDIA A100 80GB PCIe (512 tokens de prompt arabe, 256 generados, prefill sin cache):

| Usuarios concurrentes | TTFT mediano | Velocidad por usuario | Throughput total | VRAM activa / 80 GB |
|---|---|---|---|---|
| 1 | 30,5 ms | 111,6 tok/s | 111,6 tok/s | 16,1 GB (20,3%) |
| 10 | 232,8 ms | 102,0 tok/s | 1.020,5 tok/s | 16,8 GB (21,2%) |
| 30 | 655,7 ms | 92,6 tok/s | 2.778,1 tok/s | 18,4 GB (23,3%) |
| 40 | 866,0 ms | 87,4 tok/s | 3.496,1 tok/s | 19,2 GB (24,3%) |
| 50 | 1.078,1 ms | 81,5 tok/s | 4.075,8 tok/s | 20,0 GB (25,3%) |

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 16,1 GB activos con vLLM en una A100 80GB para un usuario; el repositorio ocupa 16,0 GB en disco.
- GPU recomendadas: NVIDIA A100 80GB (mediciones oficiales), H100 para mayor throughput, y GPUs de 24 GB o mas (RTX 4090, L40S) para inferencia en bfloat16 de un solo usuario.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bfloat16; en cuantizaciones de 8 o 4 bits cabria en GPUs de 12-16 GB (no se publican pesos cuantizados en el repositorio).
- Opciones de despliegue: vLLM (soportado y medido por el autor), transformers, y presumiblemente llama.cpp/Ollama mediante conversion a GGUF (no se publican ficheros GGUF).
- Latencia y throughput medidos: TTFT de 30,5 ms y 111,6 tok/s por usuario con 1 usuario; 4.075,8 tok/s agregados con 50 usuarios en una A100 80GB.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-Arabic-It (este) | Densa | 4,5B / 4,0B (declarado) | No disponible | Apache 2.0 | Ajuste arabe con SFT + DPO |
| Gemma-4-E4B-it (base) | Densa | 4,5B / 4,0B | No disponible | Apache 2.0 (segun base) | Sin ajuste arabe; mejor en AIME-2026 (58,33) y GPQA (60,61) |
| Gemma-4-E4B-Arabic-Max-It | Densa | 4,5B / 4,0B | No disponible | Apache 2.0 | Mejor en gramatica y dominio arabe (MadinahQA 73,82) |
| Gemma-4-26B-A4B-Arabic-It | MoE (128 expertos) | 25,2B / 3,8B | No disponible | Apache 2.0 | Mejor en STEM y matematicas (AIME-2026 91,67), requiere mas VRAM (49,9 GB) |

## Limitaciones y advertencias

- El ajuste se centra en arabe e ingles; el rendimiento en otros idiomas no esta documentado.
- Se observa una caida en algunos benchmarks de razonamiento general respecto al modelo base: AIME-2026 baja de 58,33 a 49,17 y GPQA-Diamond de 60,61 a 57,07 en la version It, lo que sugiere cierto olvido catastrofico en matematicas y ciencia.
- MMMLU-Ar en la version It (73,95) es ligeramente inferior al base (74,20); la mejora en dominio juridico se concentra en la version Max-It (74,84).
- Riesgo de alucinacion inherente a modelos de 4,5B, especialmente en tareas de conocimiento factual y juridico; requiere validacion humana en produccion.
- La model card no documenta sesgos conocidos, composicion del dataset ni filtros de seguridad aplicados durante el entrenamiento.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificarla antes de disenar aplicaciones con contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede tener terminos adicionales que deben revisarse.
- Los datos de rendimiento en produccion se han medido en una unica configuracion (A100 80GB, vLLM, prompt de 512 tokens); el rendimiento puede variar con otras cargas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-It
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante Max-It: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-Max-It
- Variante MoE 26B-A4B: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-It
- Variante MoE 26B-A4B Max-It: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-Max-It
- Dataset SFT: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Repositorio de codigo y pipeline: https://github.com/nnoman-asif/Gemma-4-Arabic
- Perfil del autor: https://huggingface.co/noman-asif
