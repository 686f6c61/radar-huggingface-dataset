# sanskrit-coders/qwen3-14b-sanskrit-lora

## Resumen

`sanskrit-coders/qwen3-14b-sanskrit-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-14B` por el colectivo `sanskrit-coders` (autor `vishvasv`). Su proposito es especializar un LLM generico de 14.000 millones de parametros en tareas filologicas de sanscrito: correccion de pruebas de Markdown en sanscrito (Devanagari e IAST), separacion silabica (hyphenation) respetando el sandhi y los *samasa*, formateo de clausulas sintacticas con saltos de linea, alineacion de traducciones sin reescritura de texto y redaccion de *padapatha* vedico asistida por lexico.

El adaptador se entrena con QLoRA (`r=16`, `lora_alpha=32`, `lora_dropout=0.05`) sobre las proyecciones `q/k/v/o/gate/up/down_proj` del transformer de Qwen3-14B. El repositorio ocupa 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo. La relevancia actual radica en que demuestra un caso de uso muy vertical: un ajuste ligero y de bajo coste (24 pasos en 2x Tesla T4) que mejora de forma medible tareas especializadas frente al modelo base zero-shot, con una licencia permisiva (Apache 2.0) y compatibilidad con el ecosistema `transformers`/PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen3-14B) con adaptador LoRA PEFT |
| Parametros totales | no disponible (adaptador LoRA sobre Qwen3-14B de 14B; el repo ocupa 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-14B; no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible explicitamente; el modelo base es compatible con AWQ (`Qwen/Qwen3-14B-AWQ`) y el entrenamiento se hizo con QLoRA |
| Idiomas soportados | sa (sanscrito, Devanagari e IAST), en (ingles academico/mixto) |
| Licencia | Apache 2.0 (hereda los terminos del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-14B`, un transformer causal decoder-only de la familia Qwen3. El ajuste es un LoRA de rango 16 con `lora_alpha=32` y `lora_dropout=0.05`, inyectado en las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento se realizo con QLoRA en 2x Tesla T4 durante 24 pasos (64,7 minutos), segun los identificadores de Kaggle recogidos en la model card (`vishvasvasuki/sanskrit-proofreader-sft-data`, `vishvasvasuki/qwen3-14b-sanskrit-proofreader`).

No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset (mas alla del identificador del dataset SFT). La innovacion tecnica destacable no esta en la arquitectura sino en el pipeline de guardrails que acompana al adaptador (`doc_curation.llm.proofreader.guards`): enmascaramiento de bloques protegidos `मूलम्`, veto de fusiones no separables con retroceso (*snap-back*) y envoltura de ediciones silenciosas en formato `[[OLD|NEW]]`. Estos guardrails son obligatorios segun la model card para usar las salidas en produccion.

## Capacidades

- Generacion de texto en sanscrito (Devanagari e IAST) y en ingles academico mixto.
- Correccion de pruebas (proofreading) de Markdown en sanscrito, con preservacion de bloques `मूलम्` mediante enmascaramiento previo.
- Separacion silabica (hyphenation) que preserva el sandhi: separa sandhi separable dentro de *samasa* con guion y en fronteras de *pada* con espacio, manteniendo fusiones vocalicas no separables.
- Formateo de clausulas sintacticas con saltos de linea suaves (`clause_newlines=True`).
- Alineacion de traducciones sin reescritura (`translation_matcher`): mapea bloques de sanscrito a offsets de palabras en una traduccion inglesa.
- Intercalado de comentarios (`commentary_interleaver`) con salida JSON valida.
- Redaccion de *padapatha* vedico asistida por candidatos de lexico.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento en la informacion proporcionada.
- Capacidades multilingues limitadas a sa y en.

## Casos de uso

- Edicion y correccion de textos sanscritos digitalizados: el adaptador corrige erratas y normaliza Markdown en Devanagari, aplicando los guardrails para no alterar bloques `मूलम्` protegidos. Es adecuado porque fue entrenado especificamente sobre datos de proofreading (`विश्वास-प्रस्तुतिः`) y supera al base zero-shot en similitud de caracteres (97,0% frente a +4,1%).
- Segmentacion silabica de corpus sanscritos: genera hyphenation con guiones en *samasa* y espacios en fronteras de *pada*, preservando fusiones no separables. Util para pipelines de indexacion y busqueda en corpus academicos.
- Formateo de ediciones criticas con clausulas: inserta saltos de linea suaves donde termina una clausula sintactica, lo que facilita la lectura de prosa sanscrita larga y la alineacion con traducciones.
- Alineacion de traducciones para ediciones bilingues: el modulo `translation_matcher` asigna bloques de sanscrito a offsets de palabras en la traduccion inglesa sin reescribir texto, con 94,4% de F1 de palabras y 93,2% de precision de fronteras a dos palabras.
- Intercalado de comentarios en ediciones digitales: `commentary_interleaver` produce JSON valido (100%) con precision de rol del 100%, util para publicar textos con comentarios intercalados.
- Redaccion asistida de *padapatha* vedico: con candidatos de lexico como contexto, el modelo redacta *padapatha* con 46,5% de similitud de caracteres (+27,9% sobre el base), adecuado como borrador para revisores humanos.
- Evaluacion comparativa de modelos para filologia: los benchmarks publicados (`llm-eval`) permiten comparar este adaptador con otros LLM en tareas de proofreading sanscrito.

## Benchmarks y rendimiento

Resultados de evaluacion held-out (`eval_report.json`) publicados en la model card:

| Tarea / metrica | Resultado | Comparacion con base zero-shot |
|---|---|---|
| Proofreading prosa `विश्वास-प्रस्तुतिः` (similitud de caracteres) | 97,0% | +4,1% |
| Alineacion de traduccion (`translation_matcher`): particion valida | 100% | no disponible |
| Alineacion de traduccion: F1 de palabras por span | 94,4% | no disponible |
| Alineacion de traduccion: precision de fronteras <=2 palabras | 93,2% | no disponible |
| Alineacion de traduccion: MAE de palabras | 0,77 | no disponible |
| Alineacion de traduccion: todas las fronteras exactas | 68,8% | no disponible |
| Intercalado de comentarios: JSON valido | 100% | no disponible |
| Intercalado de comentarios: precision de rol | 100% | no disponible |
| Intercalado de comentarios: corte `unmatched_from` | 93,8% | no disponible |
| Intercalado de comentarios: coincidencia de nucleo bruta | 84,9% | no disponible |
| Instruccion de saltos de linea por clausula: tasa multilinea | 62,5% | +37,5% |
| Sonda multi-clausula | 2/3 | no disponible |
| Hyphenation (`hyphenations.toml`): exacto / precision de segmento (bruto) | 69,6% / 73,9% | no disponible |
| Hyphenation: seguridad tras `guards.py` (veto de fusiones) | 100% | no disponible |
| *Padapatha* vedico (similitud de caracteres, con lexico) | 46,5% | +27,9% |
| Evaluacion Kaggle T4 en vivo: propuestas de erratas OCR (`sa`) | 0/12 | no disponible |
| Evaluacion Kaggle T4 en vivo: propuestas de erratas OCR (`kn(D)`) | 0/8 | no disponible |
| Evaluacion Kaggle T4 en vivo: propuestas de erratas OCR (`ta(D)`) | 0/5 | no disponible |

Nota: la model card indica que la evaluacion en vivo en Kaggle T4 mostro corrupcion de prosa en tamil y ausencia de propuestas de erratas OCR, por lo que recomienda Gemini 4 (`hydrogen#medium` / `neon#medium`) para reparacion de erratas OCR ruidosas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al ser un adaptador LoRA sobre Qwen3-14B, la VRAM depende de la cuantizacion del base: en FP16 el base ronda los 28 GB; en cuantizaciones de 4 bits (AWQ, GGUF Q4) puede situarse en torno a 9-10 GB, aunque estos valores son estimaciones y no estan publicados en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en 2x Tesla T4. Para inferencia, el modelo base es compatible con `Qwen/Qwen3-14B-AWQ`, lo que sugiere despliegue en GPUs con soporte AWQ (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: si, con cuantizacion del base (por ejemplo, AWQ o GGUF Q4) en GPUs como RTX 4090 de 24 GB; no se confirma en la informacion disponible para GPUs de 8-12 GB.
- Opciones de despliegue: `transformers` con PEFT (libreria declarada), y por herencia del base, vLLM, TGI, llama.cpp/Ollama mediante conversion a GGUF (no confirmado explicitamente en la model card). El adaptador se carga sobre el base, por lo que el despliegue requiere ambos.
- Latencia y throughput: no disponibles. La model card solo reporta el tiempo de entrenamiento (64,7 minutos en 24 pasos sobre 2x T4).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La model card menciona dos alternativas para tareas concretas:

| Alternativa | Tipo | Uso recomendado segun la model card | Licencia |
|---|---|---|---|
| `Qwen/Qwen3-14B` (base zero-shot) | LLM generalista 14B | Referencia de comparacion; el adaptador mejora en proofreading (+4,1%), saltos de linea (+37,5%) y padapatha (+27,9%) | Apache 2.0 (segun el base) |
| `sanskrit-hyphenator-slp1` (7,95M ONNX) | Modelo destilado de hyphenation | Hyphenation rapida de texto limpio sin GPU | no disponible |
| Gemini 4 (`hydrogen#medium` / `neon#medium`) | LLM propietario | Reparacion de erratas OCR ruidosas | propietaria |

No se han publicado en la informacion disponible comparativas con otros adaptadores LoRA de sanscrito ni con modelos filologicos especializados.

## Limitaciones y advertencias

- El adaptador no repara erratas OCR ruidosas: la evaluacion en vivo en Kaggle T4 mostro 0/12 propuestas en `sa`, 0/8 en `kn(D)` y 0/5 en `ta(D)`, ademas de corrupcion de prosa en tamil. Para OCR ruidoso se recomienda otro modelo.
- Requiere guardrails obligatorios (`doc_curation.llm.proofreader.guards`) para enmascarar bloques `मूलम्`, aplicar veto de fusiones no separables y envolver ediciones silenciosas; sin ellos, la seguridad de las salidas no esta garantizada (la tasa de acierto bruta en hyphenation es del 69,6%).
- Riesgo de alucinacion: no se reporta una tasa especifica, pero la similitud de caracteres del 46,5% en *padapatha* vedico indica que las salidas deben revisarse por un experto.
- Limitaciones de idioma: solo sa (Devanagari e IAST) y en; no se declara soporte para otras lenguas indias, y se observo corrupcion en tamil.
- Restricciones de licencia: Apache 2.0, heredando los terminos del modelo base `Qwen/Qwen3-14B`; el uso comercial esta permitido bajo esos terminos, pero conviene verificar la licencia del base.
- Dependencia del modelo base: el repositorio solo contiene el adaptador (0,1 GB); es necesario descargar Qwen3-14B para la inferencia.
- El adaptador se entreno en 24 pasos sobre 2x T4, lo que sugiere un ajuste ligero; no se dispone de informacion sobre el tamano del dataset SFT ni sobre posibles sesgos del corpus.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanskrit-coders/qwen3-14b-sanskrit-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base AWQ: https://huggingface.co/Qwen/Qwen3-14B-AWQ
- Repositorio de curacion y guardrails: https://github.com/sanskrit-coders/doc_curation
- Directorio del proofreader: https://github.com/sanskrit-coders/doc_curation/tree/master/doc_curation/llm/proofreader
- Model card canonica: https://github.com/sanskrit-coders/doc_curation/blob/master/doc_curation/data/models/qwen3-14b-sanskrit-lora/MODEL_CARD.md
- Benchmarks en vivo (proofreading): https://sanskrit-coders.github.io/llm-eval/proofreading/llm-comparison/
- Dataset SFT en Kaggle: `vishvasvasuki/sanskrit-proofreader-sft-data`
- Adaptador y notebooks en Kaggle: `vishvasvasuki/qwen3-14b-sanskrit-proofreader`, `vishvasvasuki/qwen3-14b-sanskrit-proofreader-lora`, `vishvasvasuki/qwen3-14b-sanskrit-proofreader-infer`
- Hyphenator destilado ONNX: `sanskrit-hyphenator-slp1/README.md` (referenciado en la model card)
