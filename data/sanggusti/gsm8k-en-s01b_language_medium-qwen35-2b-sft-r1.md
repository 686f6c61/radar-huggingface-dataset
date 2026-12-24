# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1

## Resumen

`gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1` es un checkpoint de ajuste fino mediante LoRA publicado por el usuario sanggusti sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de investigación sobre ajuste por preferencias nativo (denominado "native-preference-tuning"), en concreto de la configuración de serie `s01b_language_medium`, con idioma de entrenamiento inglés (`en`), método RFT-SFT (LoRA) y semilla 11.

El modelo está orientado a la resolución de problemas aritméticos de tipo GSM8K y a su transferencia a idiomas de bajos recursos (indonesio, javanés, minangkabau y sundanés), según los conjuntos de evaluación reportados en la model card. El ajuste se realizó sobre 914 filas del dataset `sanggusti/gsm8k-en-rft` durante 3 épocas, con rango LoRA 16 y alpha 32 sobre todos los módulos lineales.

Su relevancia es fundamentalmente de investigación: se trata de un artefacto experimental con licencia MIT que documenta el efecto del ajuste fino sobre el rendimiento nativo en inglés y el anclaje multilingüe en idiomas de bajos recursos, con mejoras modestas pero medibles frente al modelo base en todas las evaluaciones reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene pesos safetensors; no se publican cuantizaciones) |
| Idiomas soportados | Ingles (idioma de entrenamiento); evaluado tambien en indonesio, javanes, minangkabau y sundanés |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, todos los modulos lineales) |
| Dataset de entrenamiento | `sanggusti/gsm8k-en-rft` (914 filas, revision `5c8d0bac`) |
| Tamano del repositorio | 3.9 GB |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA del modelo base `Qwen/Qwen3.5-2B`, de la familia Qwen3.5 y etiquetado como `qwen3_5_text` en los tags de Hugging Face. No se proporcionan detalles sobre la arquitectura interna del base (número de capas, dimensión de atención, mecanismo de atención lineal o híbrido, etc.), por lo que se indica como no disponible.

El entrenamiento consistió en un ajuste RFT-SFT (supervised fine-tuning sobre trayectorias generadas por rechazo/muestreo, según la nomenclatura del autor) con LoRA sobre todos los módulos lineales (`k_proj`, `q_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_q`, `in_proj_z`), r=16, alpha=32, dropout=0.05, learning rate 2e-4 con scheduler coseno, warmup ratio 0.03, weight decay 0.0, batch size 4, 3 épocas y `train_on_inputs=True` sobre 914 filas. Se reporta cobertura de datos 0.914. No se documenta el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO directo; la metodología de preferencias queda descrita de forma genérica como "native-preference-tuning".

La innovación técnica destacable del estudio es el esquema de evaluación con anclaje multilingüe: además de la evaluación nativa en inglés, se evalúa el checkpoint (entrenado solo en inglés) en indonesio, javanés, minangkabau y sundanés, tanto en formato "anchor" como en "round-trip" (traducción de ida y vuelta), midiendo la transferencia cross-lingual del ajuste aritmético.

## Capacidades

- Generacion de texto y razonamiento aritmetico de problemas GSM8K (resolucion de problemas verbales de matematicas de primaria).
- Razonamiento paso a paso con hasta 2048 tokens maximos de decodificacion en la evaluacion reportada.
- Capacidad de conversacion (tag `conversational`), aunque el uso principal documentado es la resolucion de problemas.
- Transferencia cross-lingual: el modelo entrenado en ingles mejora su rendimiento en indonesio, javanes, minangkabau y sundanés frente al base en las condiciones "anchor" evaluadas.
- Soporte de tool calling / function calling: no disponible (no documentado en la model card).
- Soporte de agentes y multi-step reasoning: no disponible (no documentado).
- Vision, audio, thinking mode: no disponible (no documentado para este checkpoint).

## Casos de uso

- Investigacion sobre ajuste por preferencias en modelos pequenos: el checkpoint sirve como punto de referencia reproducible (semilla 11, hiperparametros documentados) para comparar tecnicas de RFT-SFT sobre Qwen3.5-2B.
- Evaluacion de transferencia cross-lingual en idiomas de bajos recursos: permite cuantificar el "anclaje" en ingles medido en indonesio, javanes, minangkabau y sundanés con los splits publicados por el autor.
- Resolucion de problemas matematicos escolares en ingles: con un 80,52 % de exactitud en el split nativo GSM8K-en, es adecuado para prototipos de tutoria aritmetica sin coste de GPU de gran tamano.
- Benchmarking de tecnicas LoRA sobre modelos de 2B: al publicar hiperparametros y semilla, es util como línea base en estudios de ablacion de rango, alpha y modulos objetivo.
- Prototipado de generacion de texto en entornos con recursos limitados: al derivar de un modelo de 2B, puede ejecutarse en GPU de consumo con cuantizacion de terceros (no publicada por el autor).
- Reproduccion de experimentos: la documentacion incluye pins de revision de datasets y configuraciones de serie que permiten replicar el entrenamiento y las evaluaciones.

## Benchmarks y rendimiento

Evaluaciones reportadas en la model card con el scorer `numeric_match_locale` (primary), temperatura de decodificacion 0.0, max tokens 2048 e intervalos Wilson al 95 %. Todos los splits tienen n=1319.

| Eval | Condicion | Exactitud | Base | Delta |
|---|---|---|---|---|
| en | nativo (entreno y eval en ingles) | 0.8052 [0.783, 0.826] | 0.7908 | +1.44 |
| en (pro1) | nativo en re-instantizacion pro1 | 0.7498 [0.726, 0.772] | 0.7460 | +0.38 |
| id | anclaje en ingles | 0.6960 [0.671, 0.720] | 0.6619 | +3.41 |
| id (rt) | split round-trip | 0.7263 [0.702, 0.750] | no disponible | no disponible |
| jv | anclaje en ingles | 0.2964 [0.272, 0.322] | 0.2350 | +6.14 |
| jv (rt) | split round-trip | 0.6732 [0.647, 0.698] | no disponible | no disponible |
| min | anclaje en ingles | 0.3025 [0.278, 0.328] | 0.2775 | +2.50 |
| min (rt) | split round-trip | 0.6444 [0.618, 0.670] | no disponible | no disponible |
| su | anclaje en ingles | 0.2729 [0.250, 0.298] | 0.2441 | +2.88 |
| su (rt) | split round-trip | 0.6899 [0.664, 0.714] | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 3.9 GB en safetensors, pero el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir del mismo.
- GPU recomendadas: no disponibles (el autor no publica requisitos de despliegue).
- Cabe en GPU de consumo: presumiblemente si, al derivar de un modelo base de 2B, aunque no hay confirmacion oficial del autor.
- Opciones de despliegue: transformers (libreria declarada), endpoint compatible (`endpoints_compatible` en tags). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: al ser un checkpoint LoRA fusionado o con adaptadores sobre Qwen3.5-2B, el despliegue depende de la compatibilidad de la arquitectura `qwen3_5_text` con el runtime elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K-en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1 (este) | no disponible (base 2B) | no disponible | 0.8052 (nativo, n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre; no verificado) | no disponible | 0.7908 (nativo, misma eval) | no disponible | Hugging Face |
| Otros checkpoints de la serie (s01b_language_medium) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos alternativos comparables de otros autores en los datos proporcionados.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta validado para uso en produccion.
- Las mejoras sobre el base son modestas: +1,44 puntos en ingles nativo y +0,38 en la re-instantizacion pro1, dentro o cerca del margen de los intervalos de confianza.
- Rendimiento muy bajo en idiomas de bajos recursos en condicion de anclaje: 0,2964 en javanes, 0,3025 en minangkabau y 0,2729 en sundanés, lo que hace inviable el uso directo en estos idiomas.
- No hay datos sobre sesgos, tasas de alucinacion ni comportamiento fuera de distribucion.
- No se documenta la longitud de contexto soportada, lo que limita su uso en tareas que requieran ventanas largas.
- Etiquetas de investigacion mezcladas (por ejemplo, `indonesian-languages` en tags) que no se corresponden con el idioma de entrenamiento (ingles), lo que puede generar confusion sobre el alcance real.
- Licencia MIT, por lo que el uso comercial esta permitido siempre que se respeten las condiciones de la licencia; sin embargo, el estado de investigacion desaconseja su uso en produccion sin validacion adicional.
- El recuento de parametros no esta verificado en Hugging Face; no debe asumirse el tamano exacto.
- No se publican cuantizaciones ni requisitos de hardware verificados, por lo que el despliegue en entornos de produccion requiere pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluacion citados: `sanggusti/gsm8k-en@675872dd`, `sanggusti/gsm8k-en-pro1@aea87643`, `sanggusti/gsm8k-id@4123fdb5`, `sanggusti/gsm8k-id-rt@8f456925`, `sanggusti/gsm8k-jv@2b92d78b`, `sanggusti/gsm8k-jv-rt@7412f485`, `sanggusti/gsm8k-min@d468efb6`, `sanggusti/gsm8k-min-rt@32a21140`, `sanggusti/gsm8k-su@f1708e79`, `sanggusti/gsm8k-su-rt@83cd9ad4`
- Articulos, papers, repositorios o demos adicionales: no disponibles en la informacion proporcionada.
