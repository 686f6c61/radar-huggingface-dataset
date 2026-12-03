# stuchapin/Qwen3.8-Flash-Next-MTP-HSM

## Resumen
Qwen3.8-Flash-Next-MTP-HSM es un bloque borrador (draft) de prediccion multi-token (MTP) con mezcla de estados ocultos (Hidden State Mixing, HSM) para el modelo Qwen3.8-Flash-Next, publicado por el usuario stuchapin en Hugging Face. No es un modelo generativo completo, sino un componente auxiliar de decodificacion especulativa que se acopla al modelo base para acelerar la inferencia mediante la propuesta de varios tokens por paso. Se distribuye empaquetado para el runtime Strata y tambien en formato GGUF.

El artefacto contiene 2.607.150.848 parametros en total (segun los safetensors declarados), organizados como un bloque MTP con capas densas compartidas (88,9 M de parametros) y 512 expertos enrutados con LoRA de rango 16 fusionada. Se ofrece en dos cuantizaciones: IQ4_NL (orientada a GPUs de 24 GiB) y Q2_0 (para tarjetas de 12 GiB con offload parcial), ademas de los pesos BF16 de origen para reempaquetado.

Su relevancia radica en que mejora la tasa de aceptacion del borrador especulativo respecto al MTP original de Qwen3.8-Flash-Next, con incrementos medidos de entre +1,24 y +1,54 puntos en la tasa de aceptacion a 1-4 pasos sobre un conjunto de validacion de 62.254 anclas. La licencia es la qwen-community-license-1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque MTP (prediccion multi-token) con mezcla de estados ocultos y 512 expertos enrutados con LoRA r=16 fusionada |
| Parametros totales | 2.607.150.848 |
| Parametros activos | no disponible (no se especifica el numero de expertos activos por token) |
| Longitud de contexto | 2.560 tokens de ventana durante el entrenamiento; contexto operativo heredado del modelo base (hasta 131.072 segun la configuracion de Strata reportada) |
| Tipos de cuantizacion | IQ4_NL (expertos enrutados), Q2_0 (expertos enrutados), Q8_0/BF16/F32 (capas densas en runtime), BF16 (pesos fuente) |
| Idiomas soportados | no disponible (vocabulario borrador limitado a ingles, 40.525 tokens) |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | GGUF (mtp-iq4_nl.gguf, mtp-q2_0.gguf), binarios runtime de Strata (dense.bin, experts.bin, draft_vocab_en.bin) y BF16/F32 sueltos |

## Arquitectura y entrenamiento
El modelo es un bloque MTP de cuatro pasos desenrollados que se apoya en el modelo base Qwen3.8-Flash-Next. Mantiene los 31 tensores `mtp.*` originales (5,214 GB en BF16) e incorpora una actualizacion tanto de las capas densas compartidas como de los 512 expertos enrutados, mediante LoRA de rango 16 fusionada sin perdida de vuelta a BF16 y reempaquetada a IQ4_NL nativo y a Q2_0. La innovacion central es la mezcla de estados ocultos (HSM), que combina estados residuales del modelo objetivo para mejorar la calidad de las propuestas del borrador.

El entrenamiento se realizo contra estados residuales `final_R` en vivo del runtime Strata 0.1.70 en cuantizacion IQ3_S, partiendo de los pesos MTP originales. Se capturaron 4.626.937 filas BF16 `final_R` (unos 94,9 GB) del dataset Vemloir/Qwen3.8-Flash-Next-traces, con 703 sesiones de entrenamiento y 37 de validacion, cubriendo el 84,09% de los tokens del asistente con el vocabulario borrador. Se entrenaron 146,6 M de parametros (88,9 M densos mas LoRA r=16 en los 512 expertos) sobre ventanas de 2.560 tokens durante 600 pasos de optimizador en 2x RTX 3090, con lr=1.0e-4 con decaimiento coseno, curriculum HSM con alpha de 0,5 a 1,0, tgt_temp=0,85, hard_ce_weight=0,15 y pesos por paso [0,8, 1,0, 1,2, 1,3]. Previamente se verifico paridad entre una replica en PyTorch y Strata 0.1.70 IQ3_S: 24/24 de coincidencia top-1 en la cabeza objetivo (coseno medio 0,999979, KL 0,000071) y 20/20 de paridad en tokens borrador a cuatro pasos.

## Capacidades
- Prediccion multi-token especulativa: propone hasta cuatro tokens por paso de decodificacion para acelerar la generacion del modelo base.
- Mejora de la tasa de aceptacion del borrador respecto al MTP original de Qwen3.8-Flash-Next.
- Integracion directa con el runtime Strata mediante los flags `--mtp` y `--mtp-draft-vocab`.
- Compatibilidad con despliegue en GPUs de 24 GiB (IQ4_NL) y de 12 GiB con offload parcial (Q2_0).
- Reempaquetado a otros formatos de experto (q2_0, q8_0) desde los pesos BF16 con las herramientas `mtp_pack.py` y `mtp_rt.py`.
- No es un modelo conversacional autonomo: no genera texto por si mismo ni soporta tool calling, agentes o vision de forma independiente.

## Casos de uso
- Aceleracion de inferencia en produccion: sustituir el bloque MTP original por este en Strata para elevar la tasa de aceptacion especulativa y reducir el numero de pasos de decodificacion necesarios, con el consiguiente ahorro de latencia.
- Despliegue en estaciones con 2x RTX 3090: el pack IQ4_NL esta calibrado para configuraciones de 24 GiB por GPU con `--layer-split 25`, lo que permite ejecutar Qwen3.8-Flash-Next con decodificacion especulativa en hardware de consumo profesional.
- Inferencia en tarjetas de 12 GiB: el pack Q2_0 reduce los expertos a unos 708 MB y permite offload parcial en GPUs mas modestas manteniendo el mecanismo de borrador.
- Servicios de chat de baja latencia: al incrementar la aceptacion a 2-4 pasos, se reducen los tokens generados de forma secuencial, lo que mejora el tiempo hasta el primer token util en cargas conversacionales.
- Investigacion en decodificacion especulativa: los pesos BF16 y los scripts de empaquetado permiten experimentar con otras cuantizaciones de experto y comparar curvas de aceptacion.
- Evaluacion A/B de variantes MTP: el diseno drop-in permite mantener el bloque original y comparar lado a lado sin reemplazar la carpeta `mtp` por defecto.
- Pipelines de generacion de codigo y texto largo: cualquier flujo que use Qwen3.8-Flash-Next como motor y requiera throughput alto puede beneficiarse del borrador mejorado sin cambiar el modelo objetivo.

## Benchmarks y rendimiento
Resultados de validacion retenida sobre 62.254 anclas en 37 trazas no vistas, comparando el MTP original con MTP-HSM (best05_bf16) en Strata 0.1.70:

| Metrica | Stock MTP | MTP-HSM | Delta |
|---|---|---|---|
| AR@1 (incondicional) | 79,25% | 80,79% | +1,54 pts |
| AR@2 (incondicional) | 55,02% | 56,43% | +1,41 pts |
| AR@3 (incondicional) | 39,93% | 41,32% | +1,39 pts |
| AR@4 (incondicional) | 29,88% | 31,12% | +1,24 pts |
| E[acc] (incondicional) | 2,0408 | 2,0966 | +0,0558 |

La model card incluye ademas metricas parciales de `E[draft@0.5]` y `E[acc@0.5]` (2,8138 y un valor truncado) que no se reproducen completas por estar incompletas en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: el pack IQ4_NL ocupa aproximadamente 1,6 GB para el GGUF empaquetado y unos 1,53 GB para los binarios runtime (dense 116 MB mas expertos 1,42 GB); el pack Q2_0 ocupa unos 889 MB de GGUF y unos 824 MB de runtime.
- GPU recomendadas: 2x RTX 3090 (24 GiB cada una) con `--layer-split 25` es la configuracion de referencia validada; GPUs de 12 GiB requieren el pack Q2_0 con offload parcial.
- Cabe en GPU de consumo: si, en RTX 3090 y en tarjetas de 12 GiB con el pack Q2_0.
- Opciones de despliegue: runtime Strata (version 0.1.70 o superior) como via principal; el formato GGUF permite su uso con herramientas compatibles, aunque la integracion documentada es con Strata.
- Latencia y throughput: no se proporcionan cifras absolutas de latencia o tokens por segundo; la mejora se expresa como incremento de la tasa de aceptacion especulativa (+1,24 a +1,54 puntos), que se traduce en menos pasos de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-MTP-HSM (este) | 2.607.150.848 | ventana de entrenamiento 2.560; contexto operativo hasta 131.072 segun config | Bloque MTP con HSM y 512 expertos | qwen-community-license-1.0 | Hugging Face (294 descargas) |
| MTP original de Qwen3.8-Flash-Next | 31 tensores `mtp.*`, 5,214 GB BF16 | no disponible | Bloque MTP denso sin HSM | qwen-community-license-1.0 | Incluido en el modelo base |
| Otros borradores especulativos para Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros bloques MTP comparables de la misma familia con los que establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias
- No es un modelo autonomo: requiere Qwen3.8-Flash-Next y el runtime Strata para funcionar; no genera texto por si mismo.
- Vocabulario borrador limitado al ingles (40.525 tokens), lo que restringe la cobertura de tokens en otros idiomas y puede reducir la tasa de aceptacion en texto no ingles.
- Dependencia de version: el entrenamiento se realizo contra Strata 0.1.70 en IQ3_S; cambios en el runtime o en la cuantizacion del modelo objetivo pueden alterar el rendimiento del borrador.
- Riesgo de alucinacion heredado del modelo base: el bloque solo propone tokens, pero una aceptacion erronea propaga errores del objetivo.
- Licencia qwen-community-license-1.0: conviene revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva tipo Apache o MIT.
- Los datos de benchmarks provienen del propio autor y de una unica configuracion de hardware (2x RTX 3090, Windows 10, CUDA 13.5); no hay validacion independiente.
- El pack Q2_0 usa un layout `rt/` heredado sin `experts.txt`, lo que puede requerir atencion en herramientas de empaquetado.
- No se documentan sesgos especificos del bloque borrador; los del modelo base aplican en la generacion final.

## Enlaces
- Hugging Face: https://huggingface.co/stuchapin/Qwen3.8-Flash-Next-MTP-HSM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime Strata: https://github.com/Niko1221/Strata
- Dataset de trazas: https://huggingface.co/Vemloir/Qwen3.8-Flash-Next-traces
