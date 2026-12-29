# yamura4/tijdmachine-195m

## Resumen

Tijdmachine 195M es un modelo de lenguaje decoder auto-regresivo de 195 millones de parametros, entrenado desde cero por el autor yamura4 sobre texto en neerlandes que abarca desde 1300 hasta 2026. Su rasgo diferencial es la condicionalidad por epoca: un token de control en primera posicion selecciona uno de siete periodos historicos (desde el neerlandes medio hasta el neerlandes moderno) y el modelo genera texto con la ortografia, el lexico y el registro propios de ese periodo.

El modelo resuelve un problema poco cubierto por los LLM generalistas: la generacion de neerlandes historico coherente por franjas temporales, algo relevante para humanidades digitales, investigacion linguistica y simulacion de fuentes historicas. Tiene 195.075.840 parametros, una arquitectura estilo Llama con d_model 768, 24 capas, 12 cabezas y ventana de contexto de 1024 tokens.

Es relevante ahora porque el autor ha publicado los pesos de la version 3.1 (diciembre de 2026), resultado de varias rondas de post-entrenamiento (SFT, DITTO, DPO anclado y WiSE-FT) sobre un modelo base preentrenado con datos historicos y modernos. La model card documenta metricas internas de fidelidad de epoca, tasas de EOS natural y diversidad, e incluye ademas una demo de navegador con un ONNX int8 de 219,9 MB. Es un proyecto de investigacion pequeno (278 descargas, 0 likes en el Hub) orientado a experimentacion mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: d_model 768, 24 capas, 12 cabezas, SwiGLU, QK-norm, RoPE, tied embeddings |
| Parametros totales | 195.075.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | ONNX int8 con embeddings compartidos por bloques de 32 (219,9 MB); pesos fp32 en safetensors |
| Idiomas soportados | Neerlandes (nl), incluido neerlandes historico por epoca |
| Licencia | other (licencias del corpus: DBNL dominio publico, FineWeb-2-NL, INT solo investigacion no comercial; INT no se redistribuye) |
| Formato de pesos | safetensors y ONNX, con codigo custom (`modeling_tijdmachine.py`, `inference.py`) |

Detalles adicionales: tokenizador BPE de 32k; tokens especiales pad=0, eos=1 y tokens de epoca 2–8. Tamano del repositorio: 2,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer estilo Llama de 195M de parametros, con normalizacion QK, RoPE, activacion SwiGLU y embeddings atados, tokenizado con BPE de 32k. La ventana de contexto es de 1024 tokens. La condicionalidad temporal se implementa insertando un token de epoca al principio de la secuencia, entre siete posibles: `1300_1500` (Middelnederlands), `1500_1700` (Vroegnieuwnederlands), `1700_1850`, `1850_1900`, `1900_1950`, `1950_1990` y `1990_2026` (neerlandes moderno).

El entrenamiento se hizo desde cero sobre un corpus de neerlandes de 1300 a 2026. La version 1 combinaba preentrenamiento con SFT y DITTO. La version 2 partio del modelo base y aplico preentrenamiento continuado con 311 millones de tokens (42 % de replay moderno y 58 % de patrimonio historico, incluido Gutenberg y DBNL/INT), seguido de SFT con ponderacion de EOS y longitud variable (23.390 registros, w=3), replay de calibracion de 67 millones de tokens, DPO on-policy anclado con 854 pares y WiSE-FT con pesos 0,6/0,4. La version 3 fue una pasada de correccion de epocas (1.500 pasos, 13,8 millones de tokens activos, LR de 3e-6 a 1e-6) sobre las franjas debiles: DBNL 1500–1700, 1900–1950 y 1950–1990, Gutenberg 1900–1950 y 1.374 documentos OCR del Staten-Generaal Digitaal. La version 3.1, actual, combina 0,50 x v3 + 0,35 x v3_DPO + 0,15 x v2, donde v3_DPO es un DPO anclado con 2.640 rollouts (beta=0,1, ancla de CE sobre la elegida 0,1, lr 5e-6, 2 epocas) que penaliza bucles, salidas sin EOS y proseguir con plantillas parlamentarias repetidas en 1950–1990.

## Capacidades

- Generacion de texto en neerlandes condicionada por epoca historica (siete franjas de 1300 a 2026), reproduciendo ortografia, lexico y registro de cada periodo.
- Spanglish no: la ortografia pre-1934 (marcadores como *zoo*, *mensch*, *den*, *Nederlandsch*) aparece en la mayoria de muestras generadas para epocas antiguas y se reduce en las modernas, segun la model card.
- Generacion auto-regresiva de longitud corta o media (la card advierte que la coherencia cae mas alla de unos cientos de tokens).
- No documenta soporte de tool calling, function calling, capacidades de agente, multi-step reasoning, vision, audio ni modo de razonamiento con etiquetas think.
- Multilingue: unicamente neerlandes (codigo de idioma nl).
- Decodificacion recomendada por el autor: temperatura 0,75, top-p 0,90 y penalizacion de repeticion 1,08.

## Casos de uso

- Investigacion linguistica y humanidades digitales: generacion de muestras de neerlandes historico por periodo para estudiar la evolucion ortografica y lexica, gracias a los siete tokens de control de epoca.
- Aumento de datos para modelos de PLN diacronico: sintetizar texto con estilo de epoca concreto (por ejemplo, 1700–1850) para preentrenar clasificadores o modelos de normalizacion ortografica.
- Pedagogia y divulgacion: crear ejemplos ilustrativos de como escribia el neerlandes en distintas epocas dentro de portales educativos o museos digitales, controlando la franja desde el prompt.
- Pruebas de postfiltros yheuristicas de deteccion diacronica: por ejemplo, validar si un clasificador de epoca discrimina el texto generado; la propia card documenta su evaluacion con clasificadores de granularidad por franjas.
- Demos interactivas en el navegador: la version ONNX int8 de 219,9 MB permite ejecutar el modelo en cliente (99,0 % de acuerdo top-1 por paso con fp32 y delta de CE de +0,0006 en 56 ventanas reales), adecuada para demostraciones educativas sin GPU.
- Simulacion de fuentes historicas en prototipos creativos (juegos, ficcion interactiva) donde se necesite dialogo o narracion que suene a un periodo concreto y no al neerlandes moderno.
- Experimentacion academica sobre control de estilo en modelos pequenos: sirve como banco de pruebas reproducible de SFT, DPT/DPO, WiSE-FT y tecnicas de anclaje dado su tamano reducido y la disponibilidad de checkpoints intermedios (`v1-final`, `v2-wise04`, `v3-erafix`).

## Benchmarks y rendimiento

La model card presenta evaluaciones internas, no benchmarks publicos estandar (no hay MMLU, HumanEval ni GSM8K). La tabla siguiente reproduce los datos internos publicados por el autor (evaluacion congelada: 100 prompts fijos de epoca x 256 tokens, temperatura 0,75, top-p 0,90, penalizacion de repeticion 1,08; holdout real de 64 ventanas por epoca y 236 ventanas curadas):

| Metrica | v1 Final | v2 | v3 | v3.1 |
|---|---:|---:|---:|---:|
| CE macro holdout real | 3,1775 | 3,2081 | 3,2056 | 3,2083 |
| CE holdout curado | 3,3146 | 3,1721 | 3,1949 | 3,1946 |
| Tasa de EOS natural | 6 % | 84 % | 56 % | 77 % |
| Repeticion media de palabra (rep4) | 0,0292 | 0,0090 | 0,0262 | 0,0100 |
| Distinct-2 | 0,896 | 0,927 | 0,877 | 0,919 |
| Fidelidad de epoca (clasificador sin marcadores) | 0,708 | 0,701 | 0,721 | 0,683 |
| — 1500–1700 | 0,88 | 0,74 | 0,81 | 0,91 |
| — 1700–1850 | 0,70 | 0,68 | 0,69 | 0,71 |
| — 1850–1900 | 0,53 | 0,64 | 0,85 | 0,60 |
| — 1900–1950 | 0,43 | 0,62 | 0,53 | 0,43 |
| — 1950–1990 | 0,50 | 0,09 | 0,15 | 0,24 |
| — 1990–2026 | 0,92 | 0,89 | 0,92 | 0,82 |

Ortografia en v3.1: marcadores pre-1934 en 12/14 muestras (1300–1500), 10/14 (1500–1700), 11/13 (1700–1850), 9/12 (1850–1900) y 9/14 (1900–1950), y practicamente ausentes en 1950–1990 (3/11) y 1990–2026 (1/11). La card insiste en que son diagnosticos internos y que v3.1 sacrifica algo de fidelidad de epoca para recuperar la tasa de EOS, baja repeticion y diversidad de v2 con CE practicamente igual.

## Requisitos de hardware

- Inferencia en fp32: 195M de parametros equivalen aproximadamente a 0,8 GB de pesos; con overhead de activaciones y runtime se ajusta en 1–2 GB de VRAM o incluso en CPU.
- Inferencia en ONNX int8: 219,9 MB en disco; cabe en memoria de cualquier portatil y en el navegador (demo web publicada).
- GPU: no requiere GPU dedicada; funciona en cualquier consumer GPU (RTX 3090, RTX 4090, series 20/30/40) y en GPUs de datacenter (A100, H100) aunque sobran recursos. Tambien cabe en Apple Silicon y en CPU con ONNX Runtime.
- Despliegue: el repositorio exige codigo custom (`modeling_tijdmachine.py` e `inference.py`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La via probada es PyTorch (torch, tokenizers, safetensors) y ONNX int8 para el navegador.
- Latencia y throughput: no se publican cifras de latencia ni throughput. Como referencia estructural, un modelo de 195M con contexto de 1024 es ligero, pero no hay mediciones en la informacion proporcionada.
- El ONNX int8 muestra 99,0 % de acuerdo top-1 por paso con fp32 y delta de CE de +0,0006 sobre 56 ventanas reales, lo que implica calidad casi identica a coste muy reducido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Tijdmachine 195M | 195.075.840 | 1024 | Neerlandes condicionado por epoca (1300–2026) | other (restricciones de corpus, INT no comercial) | Hugging Face, ONNX demo |
| Modelos neerlandeses generalistas (p. ej. GPT-2 / pequeña familia NL) | ~100–200M | 512–1024 | Neerlandes moderno | segun modelo | Hugging Face |
| LLM generalistas multilingues grandes | >7B | 4k–128k | Multilingue general | varía | varía |

No se dispone de cifras publicadas en la informacion proporcionada para hacer una comparativa cuantitativa con alternativas concretas; el autor no incluye comparaciones contra modelos de terceros ni resultados en benchmarks estandar. La ventaja defendible del modelo es la condicionalidad de epoca y la trazabilidad de sus checkpoints intermedios, no el rendimiento absoluto.

## Limitaciones y advertencias

- Coherencia limitada: la propia card advierte que la coherencia se degrada mas alla de unos cientos de tokens; el contexto maximo es de 1024.
- Mayor debilidad en 1950–1990: la fidelidad de epoca es de 0,24 en v3.1 (0,09 en v2), muy por debajo del resto de franjas. Es el regimen con menos datos.
- La ortografia pre-1934 no es garantizada en el 100 % de las muestras (por ejemplo, 3/11 en 1950–1990 y 1/11 en 1990–2026 presentan marcadores).
- Riesgo de repeticion y de salidas sin EOS: la card reporta metricas internas explicitas de repeticion y EOS natural, y el DPO penaliza bucles y plantillas parlamentarias repetidas; aun asi, en uso libre pueden aparecer degeneraciones, especialmente con muestras largas.
- Sesgos de datos: el corpus historico procede de fuentes como DBNL, Gutenberg y OCR del Staten-Generaal, lo que arrastra sesgos de genero, clase, ortografia de OCR y cobertura desigual entre periodos.
- Licencia restrictiva: la licencia `other` remite a las licencias de las fuentes; los terminos del corpus INT son no comerciales y el corpus INT no se redistribuye. Conviene revisar las condiciones antes de cualquier uso comercial.
- Codigo custom: los pesos requieren `modeling_tijdmachine.py` e `inference.py` del repositorio, con riesgo de incompatibilidad con librerias estandar y falta de soporte de servidores de inferencia habituales.
- Proyecto de investigacion: 278 descargas y 0 likes en el Hub a la fecha; escaso soporte comunitario.
- Sin capacidad de herramientas, agentes ni razonamiento explicito documentado, y sin datos de evaluacion en benchmarks publicos: no apto para producción sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yamura4/tijdmachine-195m
- Checkpoint v1: https://huggingface.co/yamura4/tijdmachine-195m/tree/v1-final
- Checkpoint v2 (WiSE-FT): https://huggingface.co/yamura4/tijdmachine-195m/tree/v2-wise04
- Checkpoint v3 (era-fix): https://huggingface.co/yamura4/tijdmachine-195m/tree/v3-erafix
- Demo en navegador (v3.1, ONNX int8): https://yxmura.github.io/tijdmachine/
- Corpus de preentrenamiento: https://huggingface.co/datasets/yamura4/tijdmachine-pretrain-corpus
- Dataset de SFT: https://huggingface.co/datasets/yamura4/tijdmachine-sft-1507
