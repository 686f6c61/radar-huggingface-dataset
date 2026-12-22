# Sameer0313/kashmiri-rotary-it2-1b-ks2en

## Resumen

`Sameer0313/kashmiri-rotary-it2-1b-ks2en` es un modelo especializado de traduccion automatica neural para el par kashmiri → ingles (`kas_Arab` → `eng_Latn`), desarrollado por el usuario Sameer0313. Se obtiene mediante ajuste fino completo (full fine-tuning) del modelo base `prajdabre/rotary-indictrans2-indic-en-1B`, una variante de IndicTrans2 con atencion rotatoria (RoPE) de aproximadamente 1.023 millones de parametros.

El modelo resuelve un problema concreto: la traduccion de kashmiri, un idioma de bajos recursos con escritura arabe, hacia ingles, donde los modelos multilingues genericos rinden de forma irregular. El autor aplica una estrategia en dos etapas (entrenamiento amplio con 153.910 pares limpios y pulido posterior con 11.065 pares curados) y combina ambos checkpoints mediante un weight-space soup 50/50, exportado en `bfloat16` safetensors (~2,1 GB).

Es relevante para desarrolladores que necesiten un traductor dedicado kashmiri → ingles con licencia MIT y resultados medidos sobre FLORES+ devtest y un corpus nativo (`ud-kashmiri-zaan`), superando al modelo base en ambos conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con atencion rotatoria (RotaryIndicTrans, IndicTrans2) |
| Parametros totales | 1.023.006.720 (~1,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos exportados en `bfloat16`; no se documentan otras cuantizaciones |
| Idiomas soportados | kashmiri (`kas_Arab`), ingles (`eng_Latn`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`bfloat16`), requiere `trust_remote_code` (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de `prajdabre/rotary-indictrans2-indic-en-1B`, una arquitectura transformer encoder-decoder de IndicTrans2 a la que se ha incorporado atencion rotatoria (RoPE). El ajuste fino se realizo con pesos maestros en `fp32` y autocast en `bf16`, exportando finalmente a `bfloat16`.

El entrenamiento consta de dos etapas. La etapa 1 (amplia) ejecuta 1 epoch de full fine-tuning con `lr=3e-5` y batch efectivo de 64 sobre 153.910 pares limpios, deduplicados y sin fugas (BPCC, Wiki verificada de `smuqamar`, cuentos populares nativos de kashmiri, diccionario `kashmiri_zabaan` y libros), bloqueando 1.013 colisiones con `FLORES+ devtest`. La etapa 2 (pulido) ejecuta 2 epochs con `lr=1.5e-5` y batch efectivo de 32 sobre 11.065 pares curados de texto nativo, libros de texto y cuentos populares (0,774 marcas combinatorias por palabra). El checkpoint publicado es un weight-space soup exacto `0.50 × Etapa 1 + 0.50 × Etapa 2`.

La decodificacion recomendada por el autor es `num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.1` y `use_cache=False` en `transformers>=4.49`.

## Capacidades

- Traduccion automatica neural kashmiri → ingles (`kas_Arab` → `eng_Latn`).
- Generacion de texto en el dominio de traduccion; no se documentan capacidades generales de chat, razonamiento o codigo.
- Soporte limitado a dos idiomas: kashmiri e ingles.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking), vision ni audio.
- Manejo de texto kashmiri con marcas diacriticas (el autor reporta 0,774 marcas combinatorias por palabra en el conjunto curado).

## Casos de uso

- Traduccion de documentos y noticias en kashmiri a ingles: el modelo puede procesar texto en escritura arabe kashmiri y devolver ingles con calidad medida en FLORES+ devtest (60,59 chrF++ / 37,24 BLEU), adecuado para pipelines de localizacion editorial.
- Digitalizacion de patrimonio cultural: traduccion de cuentos populares y libros nativos de kashmiri al ingles, aprovechando que la etapa 2 se entreno especificamente con cuentos populares y textos de libros de texto.
- Subtitulado y traduccion de contenido audiovisual: integracion en flujos que convierten transcripciones kashmiri en subtitulos en ingles, con decodificacion por haz (`num_beams=4`) para controlar la repetitividad.
- Soporte a servicios publicos y ONG: traduccion de formularios, avisos y comunicaciones administrativas del kashmiri al ingles para facilitar la atencion a hablantes de kashmiri.
- Investigacion en NLP de bajos recursos: uso como linea base o punto de partida para experimentos de traduccion kashmiri → ingles, con licencia MIT y pesos abiertos.
- Traduccion asistida en entornos educativos: apoyo a la ensenanza bilingue y a la creacion de materiales didacticos, dado el entrenamiento con pares de libros de texto.
- Procesamiento por lotes en servidores: al ser un modelo de ~1 B de parametros en `bfloat16` (~2,1 GB), cabe en una GPU consumer y permite traducir grandes volumenes de pares con latencia moderada.

## Benchmarks y rendimiento

Resultados reportados por el autor con `num_beams=4` y 0 bucles:

| Modelo | FLORES+ devtest KS→EN (1.012) chrF++ / BLEU | ud-kashmiri-zaan KS→EN (180) chrF++ / BLEU |
|---|---:|---:|
| `Sameer0313/kashmiri-nllb-200-master-lora` (600M) | 53,14 / 28,17 | 42,94 / 19,68 |
| `Sameer0313/kashmiri-nllb-3.3b-ct2-int8` (3,3B Soup) | 59,96 / 36,11 | 57,57 / 34,97 |
| Base `prajdabre/rotary-indictrans2-indic-en-1B` | 59,46 / 35,55 | 50,04 / 26,96 |
| Etapa 1 (`fp32`) | 60,64 / 37,28 | 54,33 / 31,14 |
| **Este modelo (Soup 50/50, `fp32 → bf16`)** | 60,59 / 37,24 | 54,81 / 31,63 |

En la etapa 2, el autor indica que el mejor epoch alcanzo 65,00 chrF++ / 43,71 BLEU en el conjunto completo de 997 filas de `FLORES+ dev` (no devtest).

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,1 GB en `bfloat16` para los pesos; con overhead de activaciones y cache, aproximadamente 3-4 GB en inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas en `bfloat16` (o en `fp16`/`fp32` si se convierte).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES+ devtest KS→EN (chrF++ / BLEU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`kashmiri-rotary-it2-1b-ks2en`) | ~1,02 B | no disponible | 60,59 / 37,24 | MIT | Hugging Face |
| `prajdabre/rotary-indictrans2-indic-en-1B` (base) | ~1 B | no disponible | 59,46 / 35,55 | MIT | Hugging Face |
| `Sameer0313/kashmiri-nllb-3.3b-ct2-int8` | 3,3 B | no disponible | 59,96 / 36,11 | no disponible | Hugging Face |
| `Sameer0313/kashmiri-nllb-200-master-lora` | 600M | no disponible | 53,14 / 28,17 | no disponible | Hugging Face |

El modelo supera al base en FLORES+ devtest (+1,13 chrF++ / +1,69 BLEU) y de forma mas marcada en `ud-kashmiri-zaan` (+4,77 chrF++ / +4,67 BLEU), con un tamano tres veces menor que la alternativa NLLB de 3,3 B.

## Limitaciones y advertencias

- Riesgo de alucinacion y repeticiones en decodificacion: el autor recomienda `no_repeat_ngram_size=3` y `repetition_penalty=1.1`; sin estas opciones la calidad puede degradarse.
- Rendimiento inferior al modelo NLLB de 3,3 B en `ud-kashmiri-zaan` (54,81 frente a 57,57 chrF++), por lo que en pasajes nativos muy diacritizados conviene verificar con ese modelo o con revision humana.
- Solo traduce en una direccion (kashmiri → ingles); no se documenta kashmiri → kashmiri ni ingles → kashmiri.
- Cobertura limitada a dos idiomas y a la tarea de traduccion; no es un modelo conversacional ni de proposito general.
- Requiere `trust_remote_code` por el codigo personalizado (`RotaryIndicTrans`), lo que implica ejecutar codigo del repositorio.
- Longitud de contexto no documentada; textos muy largos pueden requerir fragmentacion.
- Licencia MIT permitida para uso comercial, pero el autor no ofrece garantias sobre sesgos ni sobre exactitud en dominios no cubiertos por el entrenamiento.
- El modelo tiene un uso muy bajo en el Hub (20 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-ks2en
- Modelo base: https://huggingface.co/prajdabre/rotary-indictrans2-indic-en-1B
- Alternativa NLLB 3.3B del mismo autor: https://huggingface.co/Sameer0313/kashmiri-nllb-3.3b-ct2-int8
- Alternativa NLLB 600M del mismo autor: https://huggingface.co/Sameer0313/kashmiri-nllb-200-master-lora
