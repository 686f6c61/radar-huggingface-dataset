# Sameer0313/kashmiri-rotary-it2-1b-en2ks

## Resumen

`Sameer0313/kashmiri-rotary-it2-1b-en2ks` es un modelo de traduccion automatica neuronal especializado en la direccion ingles → cachemiro (`eng_Latn` → `kas_Arab`), desarrollado por el usuario Sameer0313. Se obtiene mediante ajuste fino completo del modelo base `prajdabre/rotary-indictrans2-en-indic-1B` (1.115.543.552 parametros, licencia MIT), una variante de IndicTrans2 con atencion rotatoria orientada a la traduccion entre ingles e idiomas indicos.

El entrenamiento se realizo en dos etapas: una primera etapa amplia de un epoch sobre 153.910 pares limpios y deduplicados, y una segunda etapa de refinamiento de dos epochs sobre 11.065 pares nativos curados (textos escolares y cuentos populares). El modelo publicado es un "weight soup" exacto en el espacio de pesos con proporcion 0.35 de la etapa 1 y 0.65 de la etapa 2, exportado a `bfloat16` en safetensors (aproximadamente 2,1 GB).

Su relevancia radica en que el cachemiro es un idioma de bajos recursos con poca cobertura en sistemas de traduccion genericos. Este modelo ofrece una alternativa especializada y de licencia permisiva (MIT) para un par linguistico concreto, con resultados medidos en FLORES+ devtest y en el conjunto `ud-kashmiri-zaan`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (IndicTrans2) con atencion rotatoria (RotaryIndicTrans) |
| Parametros totales | 1.115.543.552 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en `bfloat16`; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) y cachemiro (`ks`, escritura arabe `kas_Arab`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`bfloat16`), con `custom_code` (requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de IndicTrans2 en su variante con atencion rotatoria: un transformer encoder-decoder de 1B de parametros disenado para traduccion entre ingles y lenguas indicas. El ajuste fino se realizo de forma completa (`full fine-tuning`) con pesos maestros en `fp32` y autocast en `bf16`, y el resultado final se exporto a `bfloat16`.

El proceso consta de dos etapas. La etapa 1 (amplia) entreno durante 1 epoch con `lr=3e-5` y tamano de lote efectivo 64 sobre 153.910 pares limpios, deduplicados y sin fugas, procedentes de BPCC, Wiki verificada de `smuqamar`, cuentos populares nativos de cachemiro, el diccionario `kashmiri_zabaan` y libros; se bloquearon 1.013 colisiones con `FLORES+ devtest`. La etapa 2 (refinamiento) entreno durante 2 epochs con `lr=1.5e-5` y lote efectivo 32 sobre 11.065 pares curados de textos nativos, escolares y cuentos populares (0,774 marcas combinantes por palabra; mejor epoch, la 1). El modelo publicado es una mezcla exacta en el espacio de pesos: `0,35 × Etapa 1 + 0,65 × Etapa 2`.

La decodificacion recomendada por el autor es `num_beams=4`, `no_repeat_ngram_size=3`, `repetition_penalty=1.1` y `use_cache=False` en `transformers>=4.49`.

## Capacidades

- Traduccion automatica neuronal unidireccional de ingles a cachemiro en escritura arabe (`eng_Latn` → `kas_Arab`).
- Generacion de texto traducido con decodificacion por haz (`num_beams=4`) y control de repeticiones.
- Manejo de diacriticos del cachemiro cotidiano (aproximadamente 0,34 marcas por palabra), no de vocalizacion completa de manual escolar (aproximadamente 1,31 marcas por palabra).
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al par ingles-cachemiro; no se documenta traduccion inversa (cachemiro → ingles) ni otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica al cachemiro: el modelo traduce parrafos de manuales o guias del ingles al cachemiro con decodificacion por haz, adecuado para contenido de dominio general gracias al entrenamiento sobre BPCC y libros.
- Localizacion de interfaces y cadenas de software: traduccion de mensajes cortos y etiquetas de interfaz del ingles al cachemiro, con control de repeticiones mediante `no_repeat_ngram_size=3`.
- Traduccion de noticias y articulos divulgativos: el modelo se entreno sobre Wiki verificada y BPCC, por lo que es util para contenido enciclopedico y periodistico de registro estandar.
- Preservacion y difusion de cuentos populares: la etapa 2 incluyo cuentos populares nativos y textos escolares, lo que favorece la traduccion de material cultural y educativo hacia el cachemiro.
- Generacion de subtitulos y transcripciones traducidas: traduccion de guiones o subtitulos en ingles a cachemiro para contenido audiovisual dirigido a hablantes de cachemiro.
- Sistemas de traduccion asistida por ordenador (CAT): integracion como motor de traduccion automatica en herramientas de traduccion profesional para revisores humanos, aprovechando la licencia MIT para uso comercial.
- Investigacion en traduccion de bajos recursos: punto de partida reproducible (modelo base MIT, receta documentada) para experimentar con pares linguisticos de bajos recursos similares.

## Benchmarks y rendimiento

Resultados publicados por el autor con `num_beams=4` y 0 bucles de repeticion:

| Modelo | FLORES+ devtest EN→KS (1.012) | ud-kashmiri-zaan EN→KS (NO-MARK chrF6) | ud-kashmiri-zaan EN→KS (raw chrF++) |
|---|---:|---:|---:|
| `Sameer0313/kashmiri-nllb-200-master-lora` (600M) | 29,77 / 4,77 (55 bucles) | — | 19,08 / 1,30 |
| `Sameer0313/kashmiri-nllb-3.3b-ct2-int8` (3.3B Soup) | 33,41 / 6,13 | 54,38 (S2) | 28,53 / 4,59 (diac. 0,81) |
| Base `prajdabre/rotary-indictrans2-en-indic-1B` | 35,57 / 7,05 | — | 20,58 / 1,56 |
| Stage 1 (`fp32`) | 36,23 / 7,61 | 54,87 | 21,17 / 1,57 |
| **Este modelo (Soup 35/65, `fp32` → `bf16`)** | 35,38 / 7,01 | 55,74 | 21,88 / 2,31 (diac. 0,34) |

Nota del autor: el modelo escribe diacriticos cotidianos del cachemiro (aproximadamente 0,34 marcas por palabra) en lugar de vocalizacion completa de manual (aproximadamente 1,31 marcas por palabra).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2-2,5 GB en `bfloat16` (pesos de 2,1 GB mas activaciones y cache de decodificacion); en `fp32` rondaria los 4,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en `bfloat16` (por ejemplo, RTX 3060, RTX 4060, RTX 4090); en entornos de servidor, A100, H100 o L4 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code` (requerido por `custom_code`); no se documentan exportaciones a GGUF, vLLM, TGI ni Ollama. El autor recomienda `use_cache=False` en `transformers>=4.49`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES+ devtest EN→KS | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (`Sameer0313/kashmiri-rotary-it2-1b-en2ks`) | 1,12B | No disponible | 35,38 / 7,01 | MIT | Hugging Face |
| Base `prajdabre/rotary-indictrans2-en-indic-1B` | 1B | No disponible | 35,57 / 7,05 | MIT | Hugging Face |
| `Sameer0313/kashmiri-nllb-200-master-lora` | 600M | No disponible | 29,77 / 4,77 | No disponible | Hugging Face |
| `Sameer0313/kashmiri-nllb-3.3b-ct2-int8` | 3,3B | No disponible | 33,41 / 6,13 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Traduccion unidireccional: solo ingles → cachemiro; no se documenta el sentido inverso.
- Diacriticos: el modelo produce diacriticos cotidianos (aproximadamente 0,34 marcas por palabra) y no la vocalizacion completa de manual escolar, lo que puede ser insuficiente en contextos educativos formales.
- Riesgo de alucinacion y repeticiones: el autor documenta bucles de repeticion en modelos comparables y recomienda `no_repeat_ngram_size=3` y `repetition_penalty=1.1`; sin estas salvaguardas el riesgo de repeticiones aumenta.
- Requiere `trust_remote_code` por el `custom_code` del repositorio, lo que implica ejecutar codigo del autor; conviene revisarlo antes de desplegar en produccion.
- `use_cache=False` recomendado en `transformers>=4.49`, lo que reduce el rendimiento en decodificacion respecto a la cache activada.
- Sesgos: no se documentan analisis de sesgos; el entrenamiento se basa en fuentes concretas (BPCC, Wiki, cuentos populares, diccionario) que pueden sesgar el registro hacia esos dominios.
- Licencia MIT permisiva para uso comercial, pero sin garantias; el modelo base tambien es MIT.
- Contexto maximo no documentado: no se especifica la longitud maxima de secuencia soportada, lo que limita la planificacion de traducciones de documentos largos.
- Uso muy reducido en la comunidad (25 descargas, 0 likes) y sin evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sameer0313/kashmiri-rotary-it2-1b-en2ks
- Modelo base: https://huggingface.co/prajdabre/rotary-indictrans2-en-indic-1B
- Modelo comparable (LoRA NLLB): https://huggingface.co/Sameer0313/kashmiri-nllb-200-master-lora
- Modelo comparable (NLLB 3.3B): https://huggingface.co/Sameer0313/kashmiri-nllb-3.3b-ct2-int8
