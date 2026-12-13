# oahosoh/IWC-Qwen-27B-OW-V1

## Resumen

IWC-Qwen-27B-OW-V1 es un paquete de pesos incrementales de investigacion publicado por el autor independiente oahosoh (Y.Y.N. Li) sobre el modelo base Qwen/Qwen3.8-27B. No se trata de un checkpoint completo ni de un adaptador compatible con PEFT, sino de un conjunto de 18 tensores Safetensors (34.434.287 bytes) que modifican un subconjunto de pesos del modelo base manteniendo congelados el resto, incluidos los tensores de query y key. La propuesta tecnica se denomina "in-weight computing" o "weight-space programming": el estado de un pequeno programa se codifica en pesos escribibles y el host externo proporciona el contador de programa (PC) en cada paso.

El objetivo declarado es demostrar que es posible ejecutar instrucciones tipo maquina (WRITE n, HALT) mediante la manipulacion controlada de pesos, con reinicio exacto de los pesos tras cada consulta. El autor publica una certificacion de replay sobre decisiones publicas (1470/1470 comparaciones exactas, 1500 forward passes, 18/18 comprobaciones de endpoint) ejecutada en una A100 80 GB aislada, aunque el propio autor aclara que no constituye una replicacion independiente de terceros ni un nuevo holdout.

El modelo es relevante como pieza de investigacion en edicion de modelos y computacion en espacio de pesos, no como modelo de produccion. La licencia es Apache-2.0 sobre las contribuciones propias, con las condiciones del modelo base Qwen vigentes. El idioma declarado es unicamente ingles y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.8-27B); bundle de pesos incrementales con runtime propio |
| Parametros totales | no disponible (el bundle contiene 18 tensores; el base Qwen3.8-27B no detalla parametros en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el runtime certificado usa BF16 nativo |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (contribuciones propias); terminos upstream de Qwen vigentes |
| Formato de pesos | safetensors (18 tensores) + ZIP certificado + runtime Python |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: parte de Qwen/Qwen3.8-27B (revision `37561816e66b5b9153b1b64c10968c18c1e6f4a0`) y sustituye un conjunto reducido de pesos escribibles por estados congelados previamente seleccionados por el host. Los tensores de Q/K permanecen inalterados, lo que permite reinicios exactos y restauracion de excepciones. El runtime (`runtime.py`, `r35_live.py`, `replay.py`, `verify_public.py`) ejecuta cinco "brazos" por consulta y devuelve la prediccion nativa junto con el indicador de reinicio exacto de pesos.

No se realiza entrenamiento ni ajuste en linea durante la ejecucion. El autor no distribuye el compilador central ni el archivo de investigacion privado, por lo que la reproducibilidad completa del pipeline de generacion de estados no esta disponible publicamente. La innovacion tecnica declarada es el uso del contador de programa como entrada externa que selecciona el estado de pesos activo, con codificacion del HALT como el digito 8.

## Capacidades

- Ejecucion de programas sinteticos de tipo maquina (WRITE n / HALT) con seleccion de instruccion por PC externo.
- Replay certificado de decisiones publicas: 1470/1470 comparaciones exactas, 1500 forward passes y 18/18 comprobaciones de endpoint.
- Reinicio exacto de pesos tras cada consulta y restauracion de excepciones verificada.
- Verificacion en CPU de estadisticas de decisiones archivadas (sin inferencia) y ejecucion en GPU A100 80 GB para referencia exacta.
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- No soporta vision, audio ni modo thinking.
- Capacidades multilingues limitadas al ingles segun la model card.
- No compatible con cargadores PEFT estandar, compiladores generales ni motores alternativos (no certificado).

## Casos de uso

- Investigacion en edicion de modelos: permite estudiar como cambios localizados en pesos escribibles alteran decisiones concretas manteniendo Q/K fijos, util para entender la sensibilidad del modelo a perturbaciones de bajo rango.
- Reproduccion de experimentos de computacion en espacio de pesos: el bundle y el replay permiten a un laboratorio verificar las cifras publicas (1470 comparaciones) sobre el base fijado por revision.
- Docencia y divulgacion: el ejemplo de quickstart con un programa de cuatro instrucciones y PC externo sirve para ilustrar el concepto de estado de pesos congelado y reinicio exacto.
- Auditoria de no interferencia: el runtime devuelve indicadores de reinicio exacto y restauracion de excepciones, util para validar que las modificaciones no persisten entre consultas.
- Verificacion en CPU sin GPU: `verify_public.py` recomputa estadisticas de decisiones archivadas, adecuado para entornos sin acelerador.
- Base para extensiones de investigacion: el codigo del runtime y los 18 tensores permiten experimentar con nuevos estados congelados sobre el mismo base, siempre que se respeten las condiciones upstream.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Comparaciones exactas en replay publico | 1470/1470 |
| Forward passes reales | 1500 |
| Comprobaciones de endpoint | 18/18 |
| Precision macro de decision (holdout publico) | 66,09 % |
| Baseline Zero | 24,01 % |
| Mejora sobre Zero | +42,08 pp |
| Micro de renderizado corto | 90,97 % |
| Micro de renderizado largo | 40,28 % |
| Programas completos con todas las decisiones correctas | 0/32 |
| Suite de guardas privada | 792/792 (registrada por separado, no repetida en replay publico) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 del base Qwen3.8-27B requieren aproximadamente 53,8 GB antes de overhead; la configuracion certificada usa una A100 80 GB.
- GPU recomendadas: A100 80 GB para ejecucion de referencia exacta; no se certifica otro hardware.
- GPU de consumo: no certificado en RTX 4090 ni similares; el base en BF16 no cabe en 24 GB sin cuantizacion, y la cuantizacion no esta certificada.
- Almacenamiento: al menos 100 GB libres para pesos base y cache.
- Entorno: Python 3.12 en entorno limpio; verificacion en CPU posible sin GPU ni token.
- Despliegue: runtime propio incluido en el bundle; no se certifica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IWC-Qwen-27B-OW-V1 | no disponible (bundle de 18 tensores sobre Qwen3.8-27B) | no disponible | Edicion de pesos / in-weight computing | Apache-2.0 (con upstream Qwen) | Hugging Face, 0 descargas |
| Qwen3.8-27B (base) | no disponible en la informacion | no disponible | LLM generativo general | terminos Qwen | Hugging Face |
| Adaptadores PEFT/LoRA tipicos | segun rango | heredado del base | Ajuste fino eficiente | variable | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de produccion: es un artefacto de investigacion con alcance cientifico acotado y sin garantias de no interferencia universal.
- El autor reconoce explicitamente que el replay publico no constituye un holdout nuevo ni una replicacion independiente de terceros.
- 0/32 programas completos con todas las decisiones correctas en el holdout publico: la ejecucion autonoma no esta demostrada.
- El compilador central y el archivo de investigacion privado no se distribuyen, lo que limita la reproducibilidad del pipeline.
- Solo ingles declarado; sin soporte multilingue verificado.
- No compatible con PEFT, cuantizacion ni motores alternativos certificados.
- Riesgo de sobreinterpretacion de las cifras de replay: miden decisiones archivadas, no capacidad generativa general.
- Licencia Apache-2.0 solo sobre contribuciones propias; los terminos upstream de Qwen siguen vigentes y deben revisarse antes de uso comercial.
- Requiere revisar codigo y licencia antes de ejecutar; el replay en GPU puede generar coste de computo.

## Enlaces

- Hugging Face: https://huggingface.co/oahosoh/IWC-Qwen-27B-OW-V1
- Project card: https://huggingface.co/oahosoh/IWC-Qwen-27B
- Archivo certificado: https://huggingface.co/spaces/oahosoh/iwc-27b-r33-certified-generalization
- Certificacion GPU: GPU_CERTIFICATION.json (en el repositorio)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
