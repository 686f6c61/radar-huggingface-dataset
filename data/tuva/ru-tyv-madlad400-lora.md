# tuva/ru-tyv-madlad400-lora

## Resumen

El modelo `tuva/ru-tyv-madlad400-lora` es un adaptador LoRA para traduccion automatica entre ruso y tuvano (idioma turquico hablado en la Republica de Tuva, Federacion Rusa), construido sobre la base `google/madlad400-3b-mt` de Google. Lo desarrolla el autor independiente Irgit Valerii (usuario `tuva` en Hugging Face) y esta orientado especificamente a textos de noticias oficiales e informativos de la Republica de Tuva. El adaptador tiene 9 437 184 parametros entrenables (rank 16, alpha 32, dropout 0,05, modulos objetivo `q` y `v`) y requiere descargar por separado la base de aproximadamente 3 000 millones de parametros.

El modelo resuelve un problema de nicho: la traduccion de un par de idiomas de bajos recursos (ruso-tuvano) para el que los sistemas comerciales genericos ofrecen calidad limitada. El adaptador mejora drasticamente la base sin ajustar (chrF++ de 18,29 a 56,99 en RU→TYV sobre la validacion de noticias) y ofrece resultados competitivos frente a sistemas como Google Translate o Claude Sonnet 3.5 en FLORES+, aunque con margen de mejora en RU→TYV segun esa evaluacion.

Es relevante para investigadores en traduccion automatica de lenguas de bajos recursos y para administraciones o medios que publiquen contenido bilingue ruso-tuvano. La licencia del adaptador esta marcada como "license-scope-under-review", lo que impide asumir uso comercial sin aclaracion previa. El repositorio ocupa 0,3 GB y solo contiene los pesos del adaptador en formato safetensors/PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (base google/madlad400-3b-mt) con adaptador LoRA (PEFT) |
| Parametros totales | Base ≈3 000 millones; adaptador 9 437 184 parametros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la generacion se limita a 512 tokens nuevos) |
| Tipos de cuantizacion | No se documentan cuantizaciones oficiales; la evaluacion se realizo en BF16 |
| Idiomas soportados | Ruso (ru) y tuvano (tyv) |
| Licencia | Adaptador: "other" / `license-scope-under-review`; base: Apache-2.0; fuente biblica tuvana: CC BY-NC-ND 4.0 |
| Formato de pesos | PEFT / LoRA en safetensors (requiere la base aparte) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/madlad400-3b-mt`, un modelo de traduccion encoder-decoder de aproximadamente 3 000 millones de parametros. El ajuste se realiza mediante LoRA con rank 16, alpha 32, dropout 0,05 y modulos objetivo `q` y `v`, lo que da 9 437 184 parametros entrenables. La version publicada corresponde al checkpoint `bible_secular_v1/checkpoint-001000`, tras un total de 15 000 + 1 000 + 1 000 + 1 000 pasos de entrenamiento.

El corpus inicial son 8 128 pares de noticias oficiales de la Republica de Tuva alineadas automaticamente (1 005 titulos, 6 950 frases, 173 grupos de frases). Las fases posteriores incorporaron materiales paralelos adicionales, ejemplos de diccionario y fragmentos biblicos seleccionados; la ultima fase uso una muestra de 17 623 pares. El autor advierte que no se ha realizado una verificacion manual completa del corpus y que los conjuntos de validacion estan separados del entrenamiento. No se documentan detalles sobre RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Traduccion bidireccional ruso→tuvano y tuvano→ruso mediante prefijos de idioma (`<2tyv>` y `<2ru>`).
- Especializacion en textos de noticias oficiales e informativos de la Republica de Tuva.
- Manejo de textos con terminologia administrativa y oficial en el par de idiomas.
- Generacion con decodificacion greedy (`num_beams=1`, `do_sample=False`) y hasta 512 tokens nuevos.
- No dispone de soporte documentado de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento (thinking), vision ni audio.
- Capacidad multilingue limitada al par ru-tyv; no se documentan otros idiomas.

## Casos de uso

- Traduccion de comunicados oficiales: el adaptador esta entrenado sobre noticias oficiales de Tuva, por lo que encaja en la traduccion de notas de prensa, comunicados de gobierno y boletines administrativos entre ruso y tuvano, con revision humana de nombres y cifras.
- Publicacion bilingue de medios regionales: un medio que publique en ruso y tuvano puede usar el modelo para pre-traducir articulos y reducir el trabajo editorial, dado su ajuste al dominio noticioso.
- Localizacion de documentacion administrativa: traduccion de formularios, avisos y textos informativos de servicios publicos, siempre con verificacion por hablante nativo.
- Investigacion en traduccion de bajas recursos: el adaptador sirve como linea base reproducible para experimentos con LoRA sobre MADLAD400 en lenguas turquicas minoritarias.
- Generacion de datos paralelos sinteticos: el modelo puede producir traducciones candidatas para ampliar corpus ru-tyv, que luego se filtran y validan manualmente.
- Traduccion inversa tuvano→ruso para analisis de contenido: permite procesar textos en tuvano y obtener version en ruso para busqueda, indexacion o revision por personal no hablante.
- Prototipado de asistentes de traduccion en entornos con GPU modesta: al ser un adaptador pequeno sobre una base de 3B, el coste de almacenamiento del adaptador es bajo (0,3 GB) y puede desplegarse junto a la base en una sola GPU.

## Benchmarks y rendimiento

Validacion de noticias (100 pares por direccion, decodificacion greedy, maximo 512 tokens nuevos; muestra usada tambien para comparar versiones, no es un test independiente):

| Version | RU→TYV chrF++ | RU→TYV BLEU | TYV→RU chrF++ | TYV→RU BLEU |
|---|---:|---:|---:|---:|
| MADLAD400 sin adaptador | 18,29 | 1,19 | 23,55 | 4,51 |
| Entrenamiento inicial, 15 000 pasos | 56,73 | 25,67 | 58,87 | 34,54 |
| Version previa, antes de la ultima fase | 56,78 | 26,50 | 59,70 | 35,92 |
| Adaptador publicado | 56,99 | 26,81 | 59,42 | 35,66 |

FLORES+ devtest (1 012 pares por direccion, BF16, `num_beams=1`, `do_sample=False`, `max_new_tokens=512`, SacreBLEU 2.6.0):

| Modelo | RU→TYV chrF++ | RU→TYV BLEU | TYV→RU chrF++ | TYV→RU BLEU |
|---|---:|---:|---:|---:|
| MADLAD + LoRA (este repositorio) | 33,51 | 7,59 | 46,17 | 20,94 |
| tyvan.ru, 2024 | 46,11 | 13,35 | 43,09 | 16,41 |
| Google Translate v2, 2024 | 46,18 | 15,58 | 52,87 | 27,16 |
| Claude Sonnet 3.5, 2024 | 49,08 | 17,09 | 57,41 | 33,04 |

Los resultados de las otras tres filas proceden de la tabla 1 de WMT 2024 y no fueron reejecutados por el autor; las condiciones de evaluacion pueden diferir. En la evaluacion propia, 32 traducciones RU→TYV y 0 TYV→RU alcanzaron el limite de generacion.

## Requisitos de hardware

- VRAM estimada: la base de 3B en BF16 requiere aproximadamente 6-7 GB de VRAM solo para pesos, mas memoria para activaciones y cache; el adaptador anade un coste despreciable (9,4 M de parametros).
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16.
- GPU de consumo: cabe en tarjetas con 12-16 GB si se usa BF16 con cuidado de la longitud de secuencia, o en 8 GB con cuantizacion de la base (no documentada oficialmente por el autor).
- Opciones de despliegue: `transformers` + `peft` (metodo documentado); vLLM, TGI, llama.cpp u Ollama no estan documentados para este adaptador y requeririan conversion o fusion de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; la generacion usa decodificacion greedy con hasta 512 tokens nuevos, lo que condiciona la latencia en textos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuva/ru-tyv-madlad400-lora | Base 3B + adaptador 9,4M | No disponible | LoRA sobre MADLAD400 para ru-tyv | Adaptador en revision; base Apache-2.0 | Hugging Face (adaptador) |
| google/madlad400-3b-mt | ≈3B | No disponible | Traduccion multilingue generica | Apache-2.0 | Hugging Face |
| Google Translate v2 | No publico | No aplica | Servicio comercial | Propietaria | API de pago |
| Claude Sonnet 3.5 | No publico | No disponible | LLM generalista | Propietaria | API de pago |

En FLORES+, el adaptador supera a tyvan.ru en TYV→RU (46,17 frente a 43,09 chrF++) pero queda por detras en RU→TYV (33,51 frente a 46,11). Frente a Google Translate v2 y Claude Sonnet 3.5 queda por debajo en ambas direcciones en esa evaluacion, aunque en la validacion de noticias internas alcanza valores mucho mas altos, lo que sugiere un fuerte ajuste al dominio noticioso.

## Limitaciones y advertencias

- Puede omitir detalles, repetirse e invertir el sentido en textos conversacionales, argot o fuera del dominio noticioso.
- El corpus no ha sido verificado manualmente en su totalidad; los conjuntos de validacion se usaron tambien para comparar versiones y no constituyen un test independiente.
- Riesgo de alucinacion y errores semanticos en dominios no cubiertos; se recomienda revision por hablante nativo de nombres, cifras y terminos.
- En FLORES+ alcanzo el limite de generacion en 32 traducciones RU→TYV, lo que puede truncar la salida en textos largos.
- La licencia del adaptador esta "under review"; no se declara permiso de uso comercial ilimitado. La fuente biblica tuvana esta bajo CC BY-NC-ND 4.0, lo que puede afectar a usos derivados.
- Los resultados de los pesos originales no se trasladan automaticamente a versiones cuantizadas con otras configuraciones de generacion.
- Cobertura limitada al par ru-tyv; no se documentan sesgos especificos mas alla de los derivados del corpus de noticias oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuva/ru-tyv-madlad400-lora
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Terminos de licencia del adaptador: https://huggingface.co/tuva/ru-tyv-madlad400-lora/blob/main/README.md#licensing-and-source-terms
- Fuente biblica tuvana (IBT): https://ibt.org.ru/tuvinskiy/proyekty
- Tabla de referencia WMT 2024: https://aclanthology.org/2024.wmt-1.46/
