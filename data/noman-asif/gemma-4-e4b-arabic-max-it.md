# noman-asif/Gemma-4-E4B-Arabic-Max-It

## Resumen

Gemma-4-E4B-Arabic-Max-It es un ajuste fino (fine-tuning) del modelo multimodal google/gemma-4-E4B-it, desarrollado por Noman Asif, orientado a maximizar el rendimiento en lengua arabe: gramatica y linguistica (MadinahQA), conocimiento multidisciplinar (ArabicMMLU), seguridad (AraTrust) y razonamiento juridico y medico (MMMLU-Ar). Se trata de una variante "Max" dentro de la familia Gemma-4-Arabic, que incluye tambien una version "It" mas equilibrada y dos variantes MoE de mayor tamano.

El modelo parte de una arquitectura transformer densa con 4.500 millones de parametros totales y 4.000 millones activos, segun la model card del autor. Cabe senalar una discrepancia: los pesos safetensors del repositorio suman 7.996.156.490 parametros (aproximadamente 8.000 millones), frente a los 4.500 millones declarados en la documentacion. Esta ficha recoge ambos datos y advierte de la inconsistencia.

Su relevancia actual radica en que cubre un nicho poco atendido: el razonamiento avanzado en arabe (incluido dialecto saudita) sobre hardware compacto, con licencia Apache 2.0 y soporte declarado para vLLM, lo que facilita su despliegue en produccion con requisitos de VRAM moderados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (Gemma 4), multimodal image-text-to-text |
| Parametros totales | 4.500 millones (model card) / 7.996.156.490 (pesos safetensors; discrepancia no resuelta) |
| Parametros activos | 4.000 millones (dense, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | arabe (ar), ingles (en); mencion explicita de dialecto saudita |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-E4B-it, un transformer denso de la familia Gemma 4 con capacidad multimodal image-text-to-text. El autor lo describe como denso con 4.500 millones de parametros totales y 4.000 millones activos, entrenado en bfloat16. La model card no detalla la composicion del corpus original de Gemma 4 ni el numero de tokens de preentrenamiento.

El ajuste se realizo en dos etapas: una primera fase de SFT (supervised fine-tuning) sobre el dataset noman-asif/Arabic-Reasoning-Instruct-30k, con 30.000 filas, y una segunda fase de DPO (Direct Preference Optimization) sobre noman-asif/Arabic-Preference-DPO-6k, con 6.000 pares de preferencia. Los tags del repositorio indican uso de LoRA y enfasis en chain-of-thought y razonamiento. El modelo conserva el modo "thinking" del modelo base, empleado en la evaluacion de los benchmarks marcados como Thinking.

## Capacidades

- Generacion de texto conversacional en arabe e ingles, con soporte de etiquetas think para razonamiento explicito.
- Razonamiento de cadena de pensamiento (chain-of-thought) en modo thinking.
- Conocimiento especializado en gramatica y linguistica arabe (MadinahQA).
- Conocimiento multidisciplinar en arabe en 40 materias (ArabicMMLU).
- Razonamiento juridico, medico y contable en arabe (MMMLU-Ar).
- Comprension de cultura arabe y saudita (ACVA) y dialectos (AlGhafa).
- Capacidad multimodal image-text-to-text heredada del modelo base (segun el pipeline tag).
- Capacidad general de matematicas y codigo heredada del base, aunque degradada respecto a este en algunas pruebas (ver benchmarks).
- Soporte declarado de despliegue con vLLM.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en arabe y dialecto saudita: el ajuste sobre AlGhafa y ACVA permite gestionar conversaciones multi-turno con registro dialectal, adecuado para mercados del Golfo.
- Asistencia juridica y medica en arabe: el modelo mejora en MMMLU-Ar (74,84 frente a 74,20 del base), por lo que sirve como apoyo a la redaccion y clasificacion de consultas legales o medicas, siempre con supervision humana.
- Correccion y ensenanza de gramatica arabe: el salto en MadinahQA (73,82 frente a 64,96 del base) lo hace util para herramientas de aprendizaje de lengua y revision estilistica.
- Moderacion de contenido y filtros de seguridad en arabe: su puntuacion en AraTrust (88,62) lo habilita como clasificador de seguridad en plataformas araboparlantes.
- Evaluacion academica automatizada: con resultados en EXAMS-AR y ArabicMMLU, puede emplearse para generar preguntas y explicaciones de examenes en materias arabes.
- Despliegue en produccion con multiples usuarios concurrentes: segun las mediciones del autor en vLLM sobre una A100 80GB, sostiene 50 usuarios concurrentes con unos 4.075 tok/s agregados y 20 GB de VRAM, lo que permite servir una API interna de bajo coste.
- Razonamiento bilingue arabe-ingles: util para traduccion asistida con explicacion de terminos tecnicos y para resumir documentacion en ambos idiomas.

## Benchmarks y rendimiento

Resultados publicados por el autor (seleccion de la variante E4B; se compara con el base y con la variante Arabic-It):

| Benchmark | Metrica | Modo | Gemma-4-E4B-it | Arabic-It | Arabic-Max-It |
|---|---|---|---|---|---|
| ArabicMMLU | acc_norm | 0-shot | 66,87 | 67,51 | 68,96 |
| MadinahQA | acc_norm | 0-shot | 64,96 | 66,94 | 73,82 |
| AlGhafa | acc_norm | 0-shot | 74,38 | 74,44 | 74,68 |
| ACVA | acc_norm | 5-shot | 81,86 | 82,12 | 81,76 |
| EXAMS-AR | acc_norm | 0-shot | 55,68 | 56,05 | 55,87 |
| AraTrust | acc_norm | 0-shot | 87,11 | 87,74 | 88,62 |
| MMMLU-Ar | accuracy | 0-shot (thinking) | 74,20 | 73,95 | 74,84 |
| MMLU-Pro | exact_match | 5-shot (thinking) | 69,54 | 69,77 | 68,13 |
| GPQA-Diamond | accuracy | 0-shot (thinking) | 60,61 | 57,07 | 59,09 |
| AIME-2026 | avg@4 | 0-shot (thinking) | 58,33 | 49,17 | 43,33 |
| LiveCodeBench-v6 | pass@1 | 0-shot (thinking) | 53,14 | 52,00 | 52,00 |

Rendimiento de servicio medido por el autor con vLLM en 1x NVIDIA A100 80GB PCIe (512 tokens de prompt arabe, 256 generados, prefill sin cache):

| Usuarios concurrentes | TTFT mediana | Velocidad por usuario | Throughput total | VRAM activa |
|---|---|---|---|---|
| 1 | 30,5 ms | 111,6 tok/s | 111,6 tok/s | 16,1 GB |
| 10 | 232,8 ms | 102,0 tok/s | 1.020,5 tok/s | 16,8 GB |
| 30 | 655,7 ms | 92,6 tok/s | 2.778,1 tok/s | 18,4 GB |
| 50 | 1.078,1 ms | 81,5 tok/s | 4.075,8 tok/s | 20,0 GB |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 16 GB en bfloat16 segun las mediciones del autor (16,1 GB con un usuario en A100 80GB). Con cuantizacion a 8 bits o 4 bits (no publicada en el repo) cabria esperar reducciones proporcionales, pero no hay datos oficiales.
- GPU recomendadas: NVIDIA A100 80GB es la referencia medida. Por consumo de memoria, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) deberian poder alojar el modelo en bfloat16, aunque no hay mediciones publicadas para estas tarjetas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 16-24 GB de VRAM; no confirmado por el autor.
- Opciones de despliegue: vLLM (soportado y medido), transformers (libreria declarada). llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: 30,5 ms de TTFT y 111,6 tok/s por usuario en A100 80GB con un solo usuario; 4.075,8 tok/s agregados con 50 usuarios concurrentes.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-E4B-Arabic-Max-It | Densa | 4,5B (7,99B en safetensors) | no disponible | Apache 2.0 | Especializado en arabe |
| Gemma-4-E4B-Arabic-It | Densa | 4,5B | no disponible | Apache 2.0 | Version equilibrada bilingue |
| Gemma-4-E4B-it (base) | Densa | 4,5B | no disponible | Apache 2.0 | Modelo original de Google |
| Gemma-4-26B-A4B-Arabic-Max-It | MoE (128 expertos) | 25,2B / 3,8B activos | no disponible | Apache 2.0 | Mayor precision en arabe y STEM, requiere mas VRAM |

## Limitaciones y advertencias

- Discrepancia de parametros: la model card declara 4,5B totales, pero los safetensors suman 7.996.156.490 parametros. Verificar el checkpoint antes de dimensionar infraestructura.
- Degradacion en capacidades generales: frente al base, baja en MMLU-Pro (68,13 vs 69,54), GPQA-Diamond (59,09 vs 60,61), AIME-2026 (43,33 vs 58,33) y EXAMS-AR (55,87 vs 55,68 en base, pero inferior a la variante It). El ajuste en arabe penaliza matematicas y ciencia.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; como todo modelo de 4-8B, es propenso a errores factuales, especialmente fuera de dominio arabe.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento con datos de dialecto saudita puede introducir sesgo regional.
- Cobertura idiomatica limitada a arabe e ingles; el rendimiento en otros idiomas no esta evaluado.
- Longitud de contexto no documentada: limita el diseno de aplicaciones con documentos largos.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar los terminos del modelo base de Google (Gemma) por si imponen condiciones adicionales.
- Repositorio con 0 likes y 614 descargas: ecosistema de validacion limitado; conviene hacer pruebas propias antes de produccion.
- El autor no publica la configuracion de cuantizacion ni pesos GGUF, lo que restringe el despliegue en entornos de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-Max-It
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante equilibrada: https://huggingface.co/noman-asif/Gemma-4-E4B-Arabic-It
- Variante MoE: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-It
- Variante MoE Max: https://huggingface.co/noman-asif/Gemma-4-26B-A4B-Arabic-Max-It
- Dataset SFT: https://huggingface.co/datasets/noman-asif/Arabic-Reasoning-Instruct-30k
- Dataset DPO: https://huggingface.co/datasets/noman-asif/Arabic-Preference-DPO-6k
- Repositorio de codigo y pipeline: https://github.com/nnoman-asif/Gemma-4-Arabic
- Perfil del autor: https://huggingface.co/noman-asif
