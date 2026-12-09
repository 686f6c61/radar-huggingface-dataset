# PsychoLogic/bison-1-IQ3_M-GGUF

## Resumen

bison-1-IQ3_M-GGUF es una cuantización GGUF de tipo IQ3_M del modelo baselabs/bison-1, un finetune de decisión construido sobre google/gemma-4-31B-it. Lo publica el usuario PsychoLogic en Hugging Face y su propósito es hacer servible un modelo de 32.106 millones de parámetros en tarjetas gráficas de 16 GB de VRAM, manteniendo residente el modelo completo con caché KV en q8_0 y una ventana de contexto de 4096 tokens. El archivo ocupa 15,0 GB y se ha generado con el script de conversión de llama.cpp más `llama-quantize` en modo IQ3_M sin imatrix.

El modelo base no es un LLM conversacional al uso, sino un "decision model": emite veredictos (SHORT, PASS, VETO, ADD, DROP, FLIP) sobre prompts de decisión mediante un mecanismo de lectura denominado OpenJev, con un slot de lectura `slot_lm` declarado en `readout.json`. La model card advierte de que las confidencias que produce esta cabeza de decisión son específicas de esta clase de cuantización y no son comparables con las de otras cuantizaciones del mismo modelo, ni transferibles los umbrales ajustados sobre ellas.

La relevancia práctica del artefacto es doble: por un lado demuestra que un modelo de 32B con cabeza de decisión puede servirse en una GPU de consumo de 16 GB; por otro, documenta con mediciones que la cuantización distorsiona la cabeza de decisión de forma no monótona en bits por peso, y que daños mínimos en los pesos (16 bytes corruptos) alteran el veredicto en un 10 % de los prompts. Es, por tanto, un caso de estudio sobre integridad y reproducibilidad de cuantizaciones, más que un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), finetune de decisión con cabeza OpenJev (`readout.json: slot_lm`); `gemma4.decision.type = openjev` |
| Parametros totales | 32.106.631.740 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (postura de servicio documentada con `-c 4096`) |
| Tipos de cuantizacion | IQ3_M (este archivo, 3,7411 BPW); comparadas IQ3_S (3,5759 BPW) e IQ4_XS (4,3842 BPW) |
| Idiomas soportados | no disponible |
| Licencia | mit-mods-plus-apache-base (modificaciones de Baseten bajo MIT; base Gemma 4 bajo Apache-2.0) |
| Formato de pesos | GGUF (15,0 GB); SHA256 `201d178357245f3098fb0ff844ce6b68a668a65d36c9c0c721c9b82a5d42bb1b` |

## Arquitectura y entrenamiento

El modelo base es un finetune de decisión sobre google/gemma-4-31B-it, es decir, un transformer de la familia Gemma 4 con 32.106 millones de parámetros. La modificación de Baseten introduce una cabeza de decisión y un mecanismo de lectura OpenJev con un slot de letra (`slot_lm`) y una plantilla systemone embebida en el GGUF. Las temperaturas de muestreo declaradas son 1.0/1.0/1.0, sin calibración ajustada, siguiendo la convención de mammoth-1. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El pipeline de conversión es relevante técnicamente: el `OpenJevModel` original está vinculado al backbone Qwen3.5, por lo que se necesita el script `onejev_gemma4_bridge.py` (incluido en el repo, Python puro, sin cambios en C++) contra un árbol de llama.cpp con soporte de decision-model. La detección se hace por la presencia de `readout.json` con `slot_lm` y `model_type` gemma4. La cuantización se generó desde F16 mediante `llama-quantize IQ3_M` sin imatrix, y el autor afirma que el proceso es reproducible de forma byte a byte hasta el SHA256 indicado.

## Capacidades

- Emisión de veredictos de decisión: SHORT, PASS, VETO, ADD, DROP y FLIP sobre prompts de decisión tipados por la ruta `systemone`.
- Perfil fuertemente direccional: en el harness del autor, SHORT un 86 %, PASS un 1 % y VETO un 0,2 %, con casi nula abstención.
- Sub-señal `trap` (lectura `noul`) para detección de trampas en el prompt, con umbral operativo documentado en 0,6.
- Soporte de etiquetas think y plantilla systemone embebida en el archivo GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional según los tags del repo.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Filtro de decisiones en pipelines de trading o asignación de capital: el modelo emite veredictos ADD/DROP/FLIP sobre propuestas y el sistema actúa según el libro por llamada, no según el porcentaje de acuerdo bruto, que en familias poco abstencionistas es una señal débil.
- Pasarela de veto en sistemas de recomendación o scoring: con un umbral calibrado sobre la sub-señal `trap`, se puede usar como segunda opinión antes de publicar una decisión automática, aceptando que el modelo casi nunca se abstiene.
- Servicio residente en GPU de consumo: gracias a los 15,0 GB del archivo IQ3_M, cabe entero en una RTX 5060 Ti de 16 GB con caché KV q8_0 y contexto de 4096, lo que permite desplegarlo en estaciones de trabajo sin GPUs de datacenter.
- Evaluación de robustez de cuantizaciones: el repo sirve como banco de pruebas para medir cómo IQ3_S, IQ3_M e IQ4_XS desplazan las confidencias (+0,150 y +0,168 de media respectivamente frente a IQ3_M) y cambian el argmax del veredicto.
- Auditoría de integridad de artefactos: el caso de los 16 bytes corruptos en `blk.8.ffn_up.weight` que alteran el 10 % de los veredictos justifica incorporar `sha256sum -c SHA256SUMS` en cada descarga o copia por LAN antes de servir el modelo.
- Investigación sobre cabezas de decisión: la reproducibilidad byte a byte desde F16 permite replicar experimentos y comparar posturas de servicio (por ejemplo, `--n-gpu-layers auto` frente a un tope explícito de 48/60 bloques) con latencia y memoria controladas.
- Despliegue en llama.cpp upstream: con `-c 4096 -b 2048 -ub 2048 -fa on -ngl auto` y KV q8_0 se obtiene una postura verificada en master limpio de noviembre de 2026, útil para entornos que no quieren depender de forks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos por el autor son operativos y se refieren a la cabeza de decisión:

| Metrica | Resultado |
|---|---|
| Llamadas reales medidas (RTX 5060 Ti, 15.846 MiB) | 7.854 en ventana de 14 días, 0 errores |
| Acuerdo de veredicto con la silla primaria 27B en vivo | 75,9 % |
| Reproducibilidad al reservir el mismo archivo (120 prompts) | 1,7 % de veredictos cambiados; mediana de \|Δconf\| = 0,0000 |
| Archivo con 16 bytes corruptos (120 prompts) | 10 % de veredictos cambiados; 8 % cruzaron umbral |
| IQ3_S frente a IQ3_M (240 prompts) | Δconf medio +0,150; 33 % de veredictos cambiados; 62 % cruzaron umbral |
| IQ4_XS frente a IQ3_M (240 prompts) | Δconf medio +0,168; 18 % de veredictos cambiados; 67 % cruzaron umbral |
| Correlación de confianzas IQ3_M con vecinos | Pearson ≈ Spearman ≈ 0,75; solo 35 de 240 filas dentro de ±0,05 del desplazamiento medio |
| Prompts con `trap` > 0,6 en ventana de 240 | 41 |

## Requisitos de hardware

- VRAM estimada: 15,0 GB de pesos; con `--n-gpu-layers auto` el archivo ocupa unos 14,5 GB en GPU. Un tope explícito de 48/60 bloques ocupa 13,3 GB con un 14 % más de latencia y sin cambio de decisión.
- GPU verificada: RTX 5060 Ti de 16 GB (15.846 MiB), con el modelo residente y KV q8_0 a contexto 4096.
- IQ4_XS de esta arquitectura requiere 16,78 GiB de pesos y no carga completo en una tarjeta de 16 GB.
- Cabe en GPU de consumo de 16 GB; no se documentan requisitos para A100, H100 ni RTX 4090.
- Despliegue: llama.cpp upstream master con soporte de decision-model, flags `-c 4096 -b 2048 -ub 2048 -fa on -ngl auto` y KV q8_0. No se documentan opciones para vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles como cifras absolutas; solo se indica el +14 % de latencia relativa con el tope explícito de bloques.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| bison-1-IQ3_M (este) | 32,1B | 4096 | IQ3_M, 3,7411 BPW | mit-mods-plus-apache-base | Referencia de la comparación; 15,0 GB |
| bison-1 IQ3_S | 32,1B | 4096 | IQ3_S, 3,5759 BPW | misma cadena | +0,150 de confianza media; 33 % de veredictos cambiados |
| bison-1 IQ4_XS | 32,1B | 4096 | IQ4_XS, 4,3842 BPW | misma cadena | +0,168 de confianza media; 18 % de veredictos cambiados; 16,78 GiB, no cabe en 16 GB |
| karpo-31B | no disponible | no disponible | misma clase de huella (15,0 GB) | no disponible | Citado por el autor como referencia de tamaño de archivo |

No se dispone de datos de benchmarks estándar ni de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- Las confidencias de la cabeza de decisión son específicas de esta clase de cuantización; los umbrales ajustados sobre IQ3_M no transfieren a IQ3_S ni a IQ4_XS.
- El desplazamiento de confianza no es un offset constante: la correlación con las cuantizaciones vecinas es de aproximadamente 0,75, restar la media deja un 28 % de prompts cruzando umbral y un 31 % de las diferencias de IQ3_S son cambios de argmax que ninguna corrección de nivel repara.
- Una cuantización de más bits no es automáticamente más fiel: IQ4_XS conserva mejor el orden del argmax (18 % de cambios) pero desplaza más el nivel (+0,168).
- El modelo casi nunca se abstiene (PASS 1 %, VETO 0,2 %), por lo que el porcentaje de acuerdo bruto con una referencia es una señal débil de similitud; la comparación accionable es el libro ADD/DROP/FLIP por llamada.
- La sub-señal `trap` se sitúa cerca de fronteras de decisión en una fracción no trivial de prompts (41 de 240 por encima de 0,6); pequeñas variaciones de umbral mueven varios puntos porcentuales de veredictos y un reinicio del servidor puede voltear una fila de 120.
- Daños mínimos en los pesos (16 bytes corruptos en `blk.8.ffn_up.weight`, mismo tamaño y cabecera) alteran el 10 % de los veredictos: un servidor que arranca y responde sano no es prueba de un archivo íntegro. Verificar siempre con `sha256sum -c SHA256SUMS`.
- Las mediciones de sensibilidad y determinismo provienen de una única ventana en vivo de unas 10,6 horas (unas 142 monedas independientes tras agrupar), no de un benchmark; la dirección y magnitud son reproducibles, los porcentajes exactos son específicos de esa ventana.
- Licencia `mit-mods-plus-apache-base`: las modificaciones de Baseten son MIT y la base Gemma 4 es Apache-2.0; conviene revisar `LICENSE`, `NOTICE` y `LICENSE-APACHE-2.0.txt` antes de uso comercial.
- No se documentan idiomas soportados ni evaluación de sesgos o alucinación en la información disponible.
- El pipeline de conversión depende de un script puente (`onejev_gemma4_bridge.py`) y de un árbol de llama.cpp con soporte de decision-model; no es un GGUF servible con cualquier build estándar sin ese soporte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PsychoLogic/bison-1-IQ3_M-GGUF
- Modelo base: https://huggingface.co/baselabs/bison-1
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- llama.cpp (conversión y cuantización): https://github.com/ggml-org/llama.cpp
