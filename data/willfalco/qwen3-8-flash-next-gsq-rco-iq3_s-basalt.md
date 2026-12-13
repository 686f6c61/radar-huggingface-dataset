# willfalco/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Basalt

## Resumen

Qwen3.8-Flash-Next GSQ-RCO IQ3_S for Basalt es un empaquetado en formato `.basalt` de la cuantizacion GSQ-RCO IQ3_S realizada por ISTA-DASLab sobre el modelo multimodal Qwen3.8-Flash-Next de Alibaba Qwen. El autor del empaquetado es willfalco, y su proposito no es otro que permitir la ejecucion local del modelo en GPUs NVIDIA Blackwell (arquitectura sm_120, es decir, RTX 50 y RTX PRO) mediante el motor de inferencia Basalt, que descarga a RAM del sistema los expertos que no caben en VRAM. El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada imagen-texto y un cabezal MTP (multi-token prediction) que actua como drafter especulativo.

La relevancia de este repositorio es practica: ofrece dos variantes de empaquetado que difieren unicamente en la tabla de n-gramas (`per_layer_token_embd`), una en `IQ4_NL` (87,6 GB) y otra en `Q8_0` (113,2 GB, recomendada), manteniendo identicos el resto de pesos, el proyector de vision y el drafter MTP. Segun las mediciones del autor, la variante `Q8_0` reduce la divergencia KL frente a BF16 de 0,15065 a 0,14169 sin penalizacion de velocidad, a cambio de 25,6 GB adicionales de disco. El repositorio ocupa 200,9 GB en total y se distribuye bajo licencia qwen-community-1.0.

No se dispone de informacion sobre el numero de parametros totales, la longitud de contexto nativa del modelo base ni los idiomas soportados mas alla de lo que se deduce del empaquetado (contexto configurado a 256K en los ficheros compose). Cualquier dato no presente en la model card se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con proyector de vision y cabezal MTP (multi-token prediction); empaquetado para el motor Basalt |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el ratio de activacion) |
| Longitud de contexto | 256K configurados en los compose de Basalt (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | IQ3_S (expertos y pesos densos), Q8_0 o IQ4_NL para la tabla de n-gramas, BF16 para el proyector de vision y el drafter MTP, KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.basalt` (contenedor propio de Basalt v0.5.0); el origen es GGUF IQ3_S de ISTA-DASLab mas tensores BF16 de Qwen |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con capacidad multimodal (entrada de imagen y texto) y un cabezal de prediccion multi-token que se emplea como drafter especulativo. El empaquetado de willfalco no reentrena nada: copia byte a byte los 1.224 tensores del GGUF IQ3_S de ISTA-DASLab (expertos enrutados, pesos densos y, en el pack de 87,6 GB, la tabla de n-gramas en `IQ4_NL`), sustituye en el pack `-Q8NG` la tabla `per_layer_token_embd.weight` (320M x 160) por la version `Q8_0` del GGUF de Unsloth (shard 3, revision `f5d175de`, cuantizacion directa BF16 a Q8_0 sin paso intermedio por FP8), e incorpora el drafter MTP en BF16 a partir del checkpoint de Qwen (revision `de4b8e4d`), con la parte densa auto-destilada y el vocabulario de borrador del pack `Qwen3.8-FN-UD-IQ3_XXS` de Basalt. El proyector de vision procede del `mmproj-Qwen3.8-Flash-Next-BF16.gguf` de ISTA-DASLab.

La innovacion tecnica del empaquetado reside en como Basalt gestiona la tabla de n-gramas: no se carga en RAM ni en VRAM, sino que por defecto (`--ple-io direct`) lee 16 filas por token directamente del SSD con una cache de filas pequena (unos 95 MB para `IQ4_NL` y unos 180 MB para `Q8_0`). Esto permite subir la precision de la tabla de `IQ4_NL` a `Q8_0` con un coste de solo 25,6 GB de disco y sin cambios en velocidad ni en consumo de memoria. La verificacion del conversor (`--verify`) confirmo que los 1.224 tensores del GGUF son byte-identicos (`1224 compared, 0 differ`) y que todos los checksums SHA-256 de seccion son validos; las 29 advertencias sobre tensores del drafter que no existen en el origen son esperadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es `image-text-to-text`, con proyector de vision BF16 y soporte de entrada de imagen y video (FFmpeg 6 anadido en el contenedor).
- Prediccion multi-token mediante el cabezal MTP, usado como drafter especulativo para acelerar la decodificacion.
- Procesamiento de contexto largo: los ficheros compose configuran 256K tokens con KV cache en int8 y dos peticiones concurrentes, cada una con acceso a la ventana completa.
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080, bajo el nombre de modelo fijo `mod0`.
- Muestreo por defecto para peticiones sin parametros: temperatura 1.0 (el resto de valores no se detalla en la informacion disponible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local de un modelo multimodal de gran tamano en estaciones de trabajo con dos GPUs Blackwell de 16 GB: el reparto por defecto (31,3% en VRAM, 41,4% en una segunda GPU, 27,4% en CPU) permite ejecutar el modelo con unos 60 GB de RAM libre, algo inviable con un cargador convencional.
- Analisis de documentos con imagenes y texto largo: la ventana de 256K con KV cache int8 permite procesar informes, capturas o diagramas junto a instrucciones extensas en una sola peticion.
- Procesamiento de video en local: el contenedor incluye FFmpeg 6 para entrada de video, adecuado para resumir o describir clips sin enviar datos a la nube.
- Evaluacion de calidad de cuantizaciones: los datos de KLD, PPL y NLL frente a BF16 permiten a un investigador decidir entre el pack de 87,6 GB y el de 113,2 GB segun su tolerancia a la perdida de fidelidad (0,15065 frente a 0,14169 de KLD medio).
- Sustitucion directa de una API en prototipos: al exponer endpoints compatibles con OpenAI y Anthropic bajo el nombre `mod0`, se puede apuntar un cliente existente al servidor local cambiando solo la URL base.
- Despliegue por contenedores en entornos controlados: los compose levantan el servicio con `docker compose up -d` y registran en `mod0`, lo que facilita la reproducibilidad en laboratorio; se puede exigir clave de API con `--api-key=KEY`.
- Experimentacion con decodificacion especulativa: el drafter MTP en BF16 y el vocabulario de borrador propio permiten medir el impacto del MTP en latencia dentro de Basalt.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de calidad del empaquetado medidas con `tools/ppl_gate.py` de Basalt v0.5.0 frente a la referencia `flashnext-bf16-base.kld`, sobre 100 chunks de wikitext-2 (25.500 tokens, T=3, KV int8, expertos residentes, `--adapt-swaps 0 --peer-adapt-swaps 0`, GPUs 0 y 1), con el mismo reparto de expertos en ambas ejecuciones y 25 s de carga:

| Metrica | N-grama `IQ4_NL` | N-grama `Q8_0` (`-Q8NG`) | Delta pareado [IC 95%] |
|---|---:|---:|---|
| KLD media | 0,15065 | 0,14169 | -0,00897 [-0,01138, -0,00655] (-6,0%) |
| KLD mediana / p99 | 0,03436 / 1,7066 | 0,03282 / 1,5817 | -0,00154 / -0,1249 (-7,3% p99) |
| PPL (base BF16 3,2733) | 3,3847 ± 0,0451 | 3,3556 ± 0,0445 | -0,0291 (-26% del exceso sobre BF16) |
| NLL (`ln(PPL/base)`) | 1,21926 (0,03347) | 1,21062 (0,02483) | -0,00864 [-0,01286, -0,00442] (-25,8% del exceso) |
| Top-1 coincidente | 87,53% | 87,87% | +0,34% [+0,11, +0,56] |
| Media de \|Δlogp\| (top-1 base) | 0,21901 | 0,20936 | -0,00965 |
| Runtime de 100 chunks | 285,2 s (429 ms pp / 2423 ms dec) | 285,7 s (428 ms pp / 2428 ms dec) | +0,5 s (sin penalizacion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120): RTX 50 series o RTX PRO; se requiere driver R580 o superior.
- Sistema operativo Linux x86-64 con AVX2 y NVIDIA Container Toolkit.
- VRAM: la configuracion de referencia usa dos tarjetas de 16 GB (`--gpu=0,1`); la primera ejecuta todas las capas y la segunda aloja y computa expertos. Con una sola tarjeta se usa `--gpu=0`, pero no se documenta el reparto resultante.
- RAM del sistema: unos 60 GB libres, ya que los expertos que no caben en las GPUs (50,4 GB) permanecen en RAM paginada y bloqueada.
- Almacenamiento: 87,6 GB para el pack `IQ4_NL` y 113,2 GB para el pack `Q8_0`; el repositorio completo ocupa 200,9 GB.
- Despliegue: exclusivamente mediante Basalt v0.5.0 (compilado desde su etiqueta git en el primer arranque, 10 a 20 minutos) y Docker Compose; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: 428-429 ms por token de prefill y 2423-2428 ms por token de decodificacion en la configuracion de dos GPUs descrita, para 100 chunks de wikitext-2.
- No cabe en una GPU de consumo individual de 16 GB sin descargar expertos a RAM y, previsiblemente, a CPU; no se documenta el rendimiento en ese escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO IQ3_S for Basalt (este) | no disponible | 256K configurados | IQ3_S + Q8_0/IQ4_NL n-gramas, BF16 vision y MTP | qwen-community-1.0 | Hugging Face, formato `.basalt` |
| ISTA-DASLab Qwen3.8-Flash-Next-GSQ-RCO-GGUF | no disponible | no disponible | GSQ-RCO IQ3_S en GGUF | qwen-community-1.0 (heredada) | Hugging Face, GGUF |
| Unsloth Qwen3.8-Flash-Next-GGUF | no disponible | no disponible | Q8_0 y otras en GGUF | qwen-community-1.0 (heredada) | Hugging Face, GGUF |
| Packs propios de Basalt (NVFP4 y UD-IQ3_XXS) | no disponible | no disponible | NVFP4, IQ3_XXS | qwen-community-1.0 (heredada) | Distribuidos con Basalt |

La comparacion se limita a variantes de cuantizacion del mismo modelo base, ya que no se dispone de datos de parametros, contexto nativo ni rendimiento de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware muy restrictiva: solo funciona en GPUs NVIDIA Blackwell (sm_120) con driver R580 o superior; no hay soporte para arquitecturas anteriores ni para otras marcas.
- Requiere Linux x86-64 con AVX2, NVIDIA Container Toolkit y aproximadamente 60 GB de RAM libre; no es un modelo para portatiles convencionales.
- El servidor Basalt solo acepta el nombre de modelo `mod0` y, por defecto, no exige clave de API; hay que anadir `--api-key=KEY` para protegerlo.
- Perdida de fidelidad respecto a BF16 medible: KLD media de 0,14169 (pack `Q8_0`) y 0,15065 (pack `IQ4_NL`), con PPL de 3,3556 y 3,3847 frente a 3,2733 de la base; la cuantizacion IQ3_S de los expertos puede degradar tareas sensibles.
- El pack de 87,6 GB usa una tabla de n-gramas `IQ4_NL` con un 7,6% de error de fila frente a BF16, frente al 0,5% del pack `Q8_0`; la eleccion del pack afecta a la calidad.
- El primer arranque compila Basalt v0.5.0 desde su etiqueta git y tarda entre 10 y 20 minutos; no es un despliegue inmediato.
- Licencia qwen-community-1.0: es necesario revisar sus terminos antes de un uso comercial, ya que no es una licencia permisiva estandar y el repositorio la etiqueta como `other`.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser una cuantizacion de un modelo base sin ajuste adicional, hereda los del modelo original, no disponibles aqui.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluacion previa.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/willfalco/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- GGUF Q8_0 de Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
