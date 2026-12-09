# zjj1993/Qwen4-35B-A3B-MTP-ChainTuned

## Resumen

Qwen4-35B-A3B-MTP-ChainTuned es un cabezal de prediccion multi-token (MTP, multi-token prediction) afinado por el usuario zjj1993 para sustituir la capa MTP integrada del modelo Qwen4-35B-A3B de Qwen. No es un modelo generativo independiente: es un componente auxiliar de decodificacion especulativa que predice varios tokens futuros para acelerar la decodificacion del modelo principal sin alterar su distribucion de salida. El repositorio contiene el cabezal en formato GGUF y en un directorio de runtime especifico del motor Strata.

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura A3B), aunque el dato real de safetensors del repositorio indica 1.875.743.488 parametros para el cabezal MTP en si. La innovacion del autor consiste en afinar el cabezal por autodestilacion para que los borradores encadenados (pasos 2, 3 y 4 de una ventana especulativa) se acepten con mucha mas frecuencia que con el cabezal original.

La relevancia actual radica en el rendimiento medido: entre un 9 y un 10 por ciento mas de velocidad de decodificacion en una unica RTX 3090 Ti con el motor Strata y cuantizacion UD-Q4_K_XL, sobre prompts no vistos, en ingles y chino. La version v5, con entrenamiento consciente de cuantizacion, alcanza 247,5-249,4 tok/s frente a 244,3-245,8 de la v3. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal MTP (multi-token prediction) sobre transformer MoE con atencion QSA y mezcla de hiper-conexiones; puerto PyTorch del grafo MTP de llama.cpp |
| Parametros totales | 1.875.743.488 (cabezal MTP); modelo base Qwen4-35B-A3B: 35B totales |
| Parametros activos | 3B en el modelo base (MoE); no aplica al cabezal |
| Longitud de contexto | 262.144 tokens (256K) en la configuracion de referencia del autor con Strata |
| Tipos de cuantizacion | Q8_0 (GGUF); Q4_0 en expertos y proyecciones para el runtime Strata (`--mtp-q4 all`); UD-Q4_K_XL para el modelo base |
| Idiomas soportados | Entrenado principalmente en ingles, chino y codigo; el GGUF conserva el vocabulario completo, pero el vocabulario de borrador de Strata cubre 108.810 ids de ingles, chino y tokens generados por Qwen4 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0) y directorio de runtime Strata (`dense.bin`, `experts.bin`, `draft_vocab.bin` y ficheros `.txt` asociados) |

## Arquitectura y entrenamiento

El cabezal es un puerto en PyTorch del grafo MTP de Qwen4 en llama.cpp, que incluye mezcla de hiper-conexiones, atencion QSA con puerta y RoPE parcial, y una capa MoE de 256 expertos mas un experto compartido. Carga directamente el GGUF y su top-1 coincide con llama.cpp en el 100 por cien de las posiciones cortas y en el 98,5 por ciento de las posiciones de 2K tokens (todas las discrepancias se producen en empates cercanos). El cabezal lee el estado de hiper-conexion de 8192 dimensiones (`h_nextn`) que produce el modelo objetivo.

El entrenamiento se realizo por autodestilacion sobre 3.132 secuencias (2,6 millones de tokens generados) de Qwen4-35B-A3B en cuantizacion UD-Q4_K_XL respondiendo a prompts en ingles, chino y codigo, la mitad con modo thinking. Para cada posicion se volcaron el estado `h_nextn` del objetivo y su distribucion top-20 del siguiente token, y se entreno con entropia cruzada suave contra esa distribucion. La clave es que se entrenaron los pasos encadenados: un afinado solo del paso 1 no produjo ninguna mejora medible. La version v5 anade entrenamiento consciente de cuantizacion para replicar como Strata ejecuta el cabezal con `--mtp-q4 all` (proyecciones Q4_0, expertos Q4_0 y cabezal de vocabulario de borrador Q4_0).

## Capacidades

- Aceleracion de decodificacion especulativa: predice los pasos 2, 3 y 4 de una ventana especulativa con alta tasa de aceptacion, manteniendo exacta la distribucion de salida del modelo objetivo.
- Sustitucion directa ("drop-in") de la capa MTP integrada de Qwen4-35B-A3B sin tocar los pesos del modelo principal.
- Soporte de contexto largo: la configuracion de referencia opera con 262.144 tokens y lectura de prompts de 150K tokens en unos 43 segundos.
- Rendimiento bilingue ingles-chino, con tasas de aceptacion medidas en ambos idiomas.
- Compatibilidad con el motor Strata (`--mtp DIR`) y formato GGUF con el mismo diseno que el sidecar MTP de Unsloth para su uso en otros runtimes.
- No aporta capacidades generativas propias: no genera texto, codigo ni razonamiento por si mismo; solo acelera al modelo base.
- No dispone de tool calling, vision ni audio propios; esas capacidades dependen integramente de Qwen4-35B-A3B.

## Casos de uso

- Servicio de chat de baja latencia: desplegar Qwen4-35B-A3B con este cabezal en Strata reduce el tiempo por token en torno a un 10 por ciento en prompts cortos (251-255 tok/s frente a 224-235 del cabezal original), lo que se traduce directamente en respuestas mas rapidas en atencion conversacional.
- Edicion y reescritura de ficheros de codigo: en cargas de trabajo con mucha copia de texto, el autor mide 389-391 tok/s frente a 372-376 del cabezal de serie, adecuado para herramientas de refactorizacion o generacion de parches.
- Lectura de repositorios largos: con 256K de contexto y lectura de prompts de 150K tokens en aproximadamente 43 segundos, sirve para tareas de analisis de codebases extensas en un solo paso.
- Inferencia en una unica GPU de consumo: la configuracion completa cabe en una RTX 3090 Ti, lo que permite montar un servidor de desarrollo o un prototipo de agente sin hardware de datacenter.
- Pipelines de agentes multi-paso: la aceleracion en contextos de agente (hasta un 13 por ciento en la variante oQ4e para Mac) reduce el coste agregado de cadenas largas de llamadas al modelo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye los GGUF y el script `tools/qwen4_mtp_rt.py` para construir runtimes propios, util para investigadores que quieran reproducir o extender el metodo.

## Benchmarks y rendimiento

Resultados medidos por el autor en una RTX 3090 Ti con Strata 0.1.75.1, cuantizacion UD-Q4_K_XL, `--spec 4 --spec-min-p 0.35`, prompts no vistos de 800 tokens de salida, temperatura 1.0, top-p 0.95 y top-k 20:

| Cabezal MTP | Global (tok/s) | Ingles | Chino | Ediciones con copia | Prompts cortos (gmean) | Borradores aceptados |
|---|---:|---:|---:|---:|---:|---:|
| De serie | 216,2 / 216,9 / 216,8 | 218-221 | 214-215 | 372-376 | 224-235 | 56-61 % |
| Este cabezal (v3) | 239,4 / 236,8 | 243-246 | 232-234 | 389-391 | 251-255 | 63-64 % |

Aceptacion esperada por paso encadenado (probabilidad del objetivo sobre el top token del MTP):

| | Paso 1 | Paso 2 | Paso 3 | Paso 4 |
|---|---:|---:|---:|---:|
| De serie, ingles | 78,4 % | 47,5 % | ~29 % | ~20 % |
| v3, ingles | 78,0 % | 69,5 % | 62,5 % | 56,5 % |
| De serie, chino | 73,2 % | 44,1 % | ~29 % | ~20 % |
| v3, chino | 72,8 % | 63,7 % | 56,9 % | 51,7 % |

Version v5 (evaluada con `--mtp-q4 all`): aceptacion esperada en borradores 2/3/4 de 69,0 / 61,8 / 56,1 por ciento en ingles (v3: 68,0 / 59,7 / 52,7) y 63,1 / 56,3 / 51,2 por ciento en chino (v3: 61,8 / 54,2 / 48,0). En RTX 3090 Ti: 247,5-249,4 tok/s en prompts no vistos frente a 244,3-245,8 de la v3, y 266-278 tok/s en prompts cortos frente a 260-270. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el cabezal no altera la calidad del modelo base.

## Requisitos de hardware

- VRAM del cabezal: minimo, al tratarse de un componente de 1.875 millones de parametros; en Q8_0 ocupa una fraccion pequena de los 4,6 GB del repositorio completo, y en Q4_0 para Strata es aun menor.
- VRAM del conjunto: la configuracion de referencia completa (Qwen4-35B-A3B en UD-Q4_K_XL mas el cabezal) se ejecuta en una unica RTX 3090 Ti de 24 GB con `--vram-reserve-mib 256`.
- GPU recomendadas: RTX 3090 Ti (medida por el autor); previsiblemente cualquier GPU con 24 GB o mas para el conjunto en Q4, y A100/H100 para mayor throughput o contexto completo de 256K sin offload.
- Cabe en GPU de consumo: si, en RTX 3090/3090 Ti y probablemente en RTX 4090 con la misma cuantizacion; el autor no aporta datos de la 4090.
- Opciones de despliegue: motor Strata (version 0.1.75.1 o el fork `alesha-pro/Strata` con el parche de prompt-lookup); el GGUF sigue el diseno del sidecar MTP de Unsloth para otros runtimes, aunque el autor solo lo ha probado en Strata y no en llama.cpp. Tambien existe una variante oQ4e para oMLX en Mac (M5 Ultra).
- Rendimiento: aproximadamente 270 tok/s en prompts cortos, 480 tok/s en reescrituras de ficheros, 3.600-3.750 tok/s de lectura de prompt y 150K tokens procesados en unos 43 segundos en la configuracion completa. Con este cabezal, `--spec 5` y `--spec 6` resultaron mas lentos que `--spec 4` (230 y 224 frente a 237 tok/s).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTP-ChainTuned (este) | Cabezal MTP afinado | 1,875B (cabezal) | 256K con el base | Apache 2.0 | Hugging Face, GGUF y runtime Strata |
| Cabezal MTP de serie de Qwen4-35B-A3B | Cabezal MTP original | no disponible | 256K con el base | Apache 2.0 (heredada) | Incluido con el modelo base |
| Sidecar MTP de Unsloth (`MTP/mtp-Qwen4-35B-A3B-Q8_0.gguf`) | Cabezal MTP en GGUF | no disponible | 256K con el base | Apache 2.0 | Hugging Face (Unsloth) |
| Variante oQ4e del mismo autor | Cabezal MTP para oMLX | 1,875B (cabezal) | 256K con el base | Apache 2.0 | Hugging Face (zjj1993) |

La comparacion relevante es contra el cabezal de serie y el sidecar de Unsloth, no contra modelos generativos: este componente no compite en calidad de respuesta, solo en velocidad de decodificacion. Frente al cabezal de serie gana 9-10 puntos porcentuales de velocidad global y 7-20 puntos de aceptacion en los pasos encadenados.

## Limitaciones y advertencias

- Solo acelera la decodificacion; no mejora la calidad, el razonamiento ni el conocimiento del modelo base.
- Los datos de entrenamiento son mayoritariamente ingles, chino y codigo: en otros idiomas (japones, coreano, etc.) el cabezal de Strata puede generar menos borradores que el de serie, aunque el GGUF conserva el vocabulario completo. El autor recomienda una prueba A/B con prompts y ajustes propios.
- El vocabulario de borrador de Strata cubre 108.810 ids (ingles, chino y tokens generados por Qwen4); fuera de ese conjunto la cobertura se reduce.
- Solo se ha probado en el motor Strata; el autor no lo ha validado en llama.cpp pese a seguir el diseno del sidecar de Unsloth.
- Los numeros de aceptacion de los pasos 3 y 4 del cabezal de serie proceden de una muestra mas pequena, por lo que la comparacion en esos pasos es menos solida.
- La configuracion de referencia depende de un fork concreto de Strata (commit 6328e2f) y de un parche de prompt-lookup (issue 8501); cambios de version pueden alterar el rendimiento.
- Riesgo de alucinacion y sesgos: los hereda integramente del modelo base Qwen4-35B-A3B, no de este cabezal.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base al redistribuir el conjunto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjj1993/Qwen4-35B-A3B-MTP-ChainTuned
- Variante oQ4e para oMLX (Mac): https://huggingface.co/zjj1993/Qwen4-35B-A3B-oQ4e-mtp-ChainTuned
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Strata: https://github.com/Niko1221/Strata
- Fork de Strata usado en la configuracion: https://github.com/alesha-pro/Strata
- Issue del parche de prompt-lookup: https://github.com/Niko1221/Strata/issues/8501
