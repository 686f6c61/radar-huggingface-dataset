# Xylolabs/clef-2-Sushi-STQ-3bpw

## Resumen

clef-2-Sushi-STQ-3bpw es un paquete de pesos cuantizados a 3 bits por peso (bpw) del modelo Cloudflare/clef-2, generado por Xylolabs mediante su metodo STQ y empaquetado para el runtime Sushi. El modelo base es un modelo de decision multimodal (pipeline image-text-to-text) con arquitectura MoE denominada qwen4_moe segun las etiquetas del repositorio, aunque no se publican el numero de parametros ni la longitud de contexto.

La relevancia de esta ficha radica en que la cuantizacion a 3 bpw reduce el peso total del pack a 56,98 GB (frente a 61,01 GB de la variante de 4 bpw) manteniendo los 49/49 aciertos de decision respecto al BF16 original, con una KL media de tokens de 0,1209 y un Top-1 del 85,8 %. Es un artefacto de despliegue, no un modelo entrenado desde cero: requiere descargar diez ficheros ngram del repositorio upstream Cloudflare/clef-2 para completar el pack.

La licencia Apache 2.0 del modelo original se mantiene sin cambios y el repositorio incluye un fichero NOTICE con las modificaciones introducidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe (MoE, segun etiquetas del repositorio); detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ a 3 bits por peso (3 bpw); el repositorio incluye etiqueta "8-bit" sin detalle adicional |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Tamano del pack completo | 56,98 GB (incluye pesos de expertos: 12,24 GB) |
| Modelo base | Cloudflare/clef-2 (revision 0fe0dd34811ce7402715d7f37ea48ae3147394df) |
| Pipeline | image-text-to-text |
| Runtime | Sushi (beamivalice/sushi) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 se etiqueta como qwen4_moe, lo que indica una arquitectura de mezcla de expertos, y como decision-model, orientado a tareas de decision multimodal (entrada de imagen y texto). No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de expertos, tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion de atencion o decodificacion especulativa.

El trabajo de Xylolabs consiste exclusivamente en la cuantizacion post-entrenamiento: genera pesos STQ a 3 bpw y los empaqueta para el runtime Sushi. El proceso de reconstruccion exige completar el pack con los ficheros ngram-00000 a ngram-00009 descargados del repositorio upstream y verificar su integridad con el fichero ngram-upstream.sha256. La evaluacion publicada por el autor compara la fidelidad de la cuantizacion frente al modelo BF16 en WikiText-2, chat y texto reservado, midiendo KL media de tokens, acuerdo Top-1 y coincidencia en decisiones.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text, segun el pipeline declarado.
- Clasificacion y toma de decisiones: el autor reporta 49/49 coincidencias de decision frente al BF16 de referencia.
- Cuantizacion a 3 bpw con runtime Sushi, pensada para reducir huella de memoria frente a la variante de 4 bpw y al modelo original.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): solo se confirma la entrada image-text-to-text; no hay detalle sobre modo thinking ni audio.

## Casos de uso

- Despliegue de un modelo de decision multimodal en infraestructura con memoria limitada: el pack de 56,98 GB con 12,24 GB de pesos de expertos permite servir clef-2 en nodos donde la variante BF16 o la de 4 bpw no caben, manteniendo 49/49 coincidencias de decision.
- Validacion de calidad de cuantizacion en pipelines internos: el autor publica metricas de KL media, Top-1 y coincidencia de decision que permiten comparar 3 bpw frente a 4 bpw (KL 0,1209 frente a 0,0682; Top-1 85,8 % frente a 89,2 %) antes de adoptar una variante.
- Reproduccion de evaluaciones sobre WikiText-2 y texto reservado: el repositorio incluye BENCHMARKS.md con textos y metodo, lo que facilita auditar la degradacion introducida por la cuantizacion.
- Clasificacion de pares imagen-texto en entornos de investigacion: al ser un decision-model con pipeline image-text-to-text, encaja en tareas de evaluacion de decisiones condicionadas por imagen y texto.
- Integracion en el runtime Sushi: el flujo de descarga y verificacion con ngram-upstream.sha256 permite montar el pack en despliegues que ya usan beamivalice/sushi.
- Comparativa de variantes de cuantizacion en un model zoo: la guia de Model Zoo de Xylolabs documenta el recorrido de ejecucion de este checkpoint, util para seleccionar entre 3 bpw y 4 bpw segun restricciones de memoria y tolerancia a perdida de fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de fidelidad de cuantizacion frente al BF16:

| Checkpoint | Peso total | Pesos de expertos | KL media de tokens | Token Top-1 | Coincidencias de decision | KL de decision |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sushi STQ 3 bpw | 56,98 GB | 12,24 GB | 0,1209 | 85,8 % | 49/49 | 0,0011 |
| Sushi STQ 4 bpw | 61,01 GB | 16,26 GB | 0,0682 | 89,2 % | 49/49 | 0,0007 |

Las metricas se calculan sobre WikiText-2, chat y texto reservado. Una KL media de tokens menor indica mayor cercania a las probabilidades del BF16 upstream.

## Requisitos de hardware

- El pack completo ocupa 56,98 GB en disco, de los cuales 12,24 GB corresponden a pesos de expertos; el repositorio descargado pesa 18,8 GB y requiere anadir los diez ficheros ngram del upstream.
- VRAM estimada para inferencia: no disponible. No se publican requisitos de memoria ni se puede inferir el tamano de pesos a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponible. Dado el volumen del pack, un despliegue completo excede la memoria de cualquier GPU de consumo individual; no obstante, el autor no publica configuraciones de referencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime Sushi (beamivalice/sushi) es el unico runtime documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Pesos totales | Pesos de expertos | KL media de tokens | Token Top-1 | Coincidencias de decision | Licencia |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| clef-2-Sushi-STQ-3bpw | 56,98 GB | 12,24 GB | 0,1209 | 85,8 % | 49/49 | Apache 2.0 |
| clef-2-Sushi-STQ-4bpw | 61,01 GB | 16,26 GB | 0,0682 | 89,2 % | 49/49 | Apache 2.0 |
| Cloudflare/clef-2 (BF16 upstream) | no disponible | no disponible | referencia | referencia | referencia | Apache 2.0 |

No se dispone de datos de otros modelos comparables de la misma categoria (decision-model multimodal MoE) en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no es autocontenido: sin los ficheros ngram-00000 a ngram-00009 del upstream Cloudflare/clef-2 y la verificacion con ngram-upstream.sha256, el pack no es funcional.
- La cuantizacion a 3 bpw degrada la fidelidad frente a 4 bpw: KL media de tokens de 0,1209 frente a 0,0682 y Top-1 del 85,8 % frente al 89,2 %. Aunque las decisiones coinciden en 49/49, la distribucion de probabilidades por token es menos fiel.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Idiomas soportados: no declarados; se desconoce la cobertura multilingue.
- Longitud de contexto: no disponible, lo que impide planificar cargas de contexto largo.
- Restricciones de licencia: Apache 2.0 sin cambios respecto al upstream; las modificaciones se detallan en el fichero NOTICE del repositorio. No se identifican clausulas adicionales en la informacion disponible.
- Advertencia de produccion: el recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM ni tamano de pesos; las cifras de memoria deben obtenerse de despliegues reales con el runtime Sushi.
- La informacion sobre el modelo base es escasa: no hay datos de arquitectura detallada, entrenamiento ni benchmarks estandar publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-3bpw
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante de 4 bpw: https://huggingface.co/Xylolabs/clef-2-Sushi-STQ-4bpw
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/clef-2-sushi-stq-3bpw/
- Runtime Sushi: https://github.com/beamivalice/sushi
- Repositorio tensix-bfp-gptq (referenciado en los recursos graficos): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks (relativo al repositorio): ./BENCHMARKS.md
- Licencia (relativa al repositorio): ./LICENSE
- Aviso de modificaciones (relativo al repositorio): ./NOTICE
