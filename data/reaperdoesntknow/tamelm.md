# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de modelo de lenguaje de tipo investigacion publicado por el usuario reaperdoesntknow en Hugging Face. Se trata de un modelo con arquitectura personalizada denominada TAMELM (tipo `tamelm_two_axis`), que no forma parte de las arquitecturas integradas en Transformers y requiere ejecucion con codigo remoto. Implementa mecanismos propios de atencion enrutada (*routed attention*), atencion de profundidad (*depth attention*) y un mixto de expertos sin descarte (*dropless MoE*), ademas de un modulo de razonamiento plegado/desplegado (*FoldUnfoldReasoning*).

El modelo tiene 12 capas, dimension de embedding de 768 y 32 cabezas de consulta frente a 2 cabezas de clave/valor, con 16 expertos y top-k igual a 2. Los metadatos del Hub indican aproximadamente 1.431.506.840 parametros y un repositorio de 11,5 GB. La longitud maxima de secuencia configurada es de 8192 tokens y el vocabulario de 49152 entradas.

Es relevante ahora como objeto de estudio arquitectonico: la propia model card subraya que se trata de un concepto de investigacion y que las etiquetas de configuracion describen la implementacion, no capacidades de razonamiento demostradas ni resultados de benchmarks. No se documentan receta de entrenamiento, datasets ni evaluaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada, atencion de profundidad y MoE dropless |
| Parametros totales | 1.431.506.840 (metadatos del Hub) |
| Parametros activos | no disponible (la model card indica 16 expertos y top-k 2, pero no publica el computo exacto de parametros activos) |
| Longitud de contexto | 8192 tokens (maximo configurado; no se ha validado la calidad en contexto largo) |
| Tipos de cuantizacion | no disponible (solo consta el dtype configurado: float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio; consultar con el propietario antes de redistribuir o desplegar) |
| Formato de pesos | safetensors, con `config.json`, tokenizer y codigo personalizado en `modeling_tamelm.py` |

Otras especificaciones de configuracion publicadas: 12 capas, dimension de embedding 768, 32 cabezas de consulta, 2 cabezas clave/valor, dimension oculta de experto 1536, modo de profundidad `attention` con dimension 256, 8 cabezas de profundidad y 4 slots; backend de atencion `flex`, backend de expertos `grouped`; tamano de vocabulario 49152; version de Transformers registrada 5.5.0; `use cache` desactivado. El modulo `FoldUnfoldReasoning` se configura con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, plegado inicial, revisita completa, sesgo de posicion relativa, embeddings sinusoidales y 2 bancos de expertos con top-k de banco igual a 2.

## Arquitectura y entrenamiento

La arquitectura es un transformer de 12 capas con un esquema de atencion de cabezas agrupadas (32 cabezas de consulta y 2 de clave/valor) al que el autor anade componentes originales: atencion enrutada, atencion de profundidad con 8 cabezas y 4 slots, y un mixto de expertos dropless con 16 expertos de dimension oculta 1536 y top-k 2. El modulo de razonamiento plegado/desplegado aplica 3 pasos de razonamiento con plegado inicial, revisita completa y sesgo de posicion relativa, apoyado en embeddings sinusoidales y dos bancos de expertos. La implementacion incluye alternativas densas de referencia y aceleracion opcional mediante CUDA FlexAttention y grouped-GEMM con Triton, lo que implica dependencias estrictas de runtime, hardware y paquetes instalados.

No hay informacion publicada sobre el entrenamiento: la model card indica explicitamente que el repositorio inspeccionado no documenta una receta completa, los datasets y sus licencias, el preprocesamiento, la duracion o el numero de tokens, los ajustes de optimizador, el hardware de entrenamiento ni los criterios de seleccion de checkpoint. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de alineacion. Se debe evitar interpretar los campos de configuracion como evidencia de calidad de razonamiento, tal como advierte el propio autor.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM` con codigo personalizado.
- Arquitectura experimental orientada a la investigacion de mecanismos de atencion enrutada, atencion de profundidad y MoE dropless.
- Modulo de razonamiento plegado/desplegado configurable, con 3 pasos y revisita completa (sin resultados medidos publicados).
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso verificable.
- No se documentan capacidades multilingues; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades de vision, audio, modo de pensamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion de arquitecturas alternativas de atencion: permite estudiar el comportamiento de atencion enrutada y atencion de profundidad comparando los caminos densos de referencia incluidos en la implementacion con los acelerados con FlexAttention y Triton.
- Analisis de mixtos de expertos dropless: los 16 expertos con top-k 2 y dos bancos de expertos con top-k de banco 2 ofrecen un banco de pruebas para medir asignacion de expertos y uso efectivo de parametros, siempre con evaluacion propia.
- Experimentos con plegado y despliegue de razonamiento: el modo `fold_unfold` con 3 pasos, 2 slots y revisita completa sirve para estudiar como afecta el numero de pasos y slots a la generacion en tareas controladas.
- Reproduccion de configuraciones `tamelm_two_axis`: el repositorio permite fijar una revision concreta y replicar el checkpoint en un entorno con Transformers 5.5.0 y ejecucion con codigo remoto para compararlo con otras variantes TAMELM.
- Docencia y formacion en arquitecturas personalizadas: el codigo `modeling_tamelm.py` y su `auto_map` sirven como ejemplo practico de integracion de un modelo no nativo de Transformers con configuracion y tokenizer propios.
- Pruebas de compatibilidad de runtime: resulta util para verificar el funcionamiento de CUDA FlexAttention y grouped-GEMM en Triton en un entorno concreto, evaluando los modos denso y acelerado lado a lado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explicitamente que no se presentan puntuaciones de benchmarks, mejoras comparativas ni afirmaciones de preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 suman aproximadamente 5,7 GB (1.431.506.840 parametros). El repositorio ocupa 11,5 GB, por lo que es necesario contar con espacio adicional para configuracion, tokenizer y posibles duplicaciones de peso; la model card no ofrece estimaciones de memoria de inferencia.
- GPU recomendadas: no disponibles en la documentacion. La implementacion menciona aceleracion opcional con CUDA FlexAttention y grouped-GEMM con Triton, cuya compatibilidad depende de hardware, runtime y paquetes instalados.
- Encaje en GPU de consumo: no disponible. Con ~1,43 mil millones de parametros en float32 el modelo es teoricamente pequeno para GPU de consumo, pero no hay garantia de inferencia independiente del hardware segun el autor.
- Opciones de despliegue: unicamente `transformers` con codigo remoto habilitado (`auto_map` apunta `AutoConfig` a `modeling_tamelm.TAMEConfig` y `AutoModelForCausalLM` a `modeling_tamelm.TAMELM`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion establece `use cache` en `false`, lo que puede afectar al coste de generacion en secuencias largas.
- Nota de reproducibilidad: se recomienda fijar una revision del repositorio; la version 5.5.0 de Transformers registrada es metadato de exportacion y no un fichero de bloqueo de dependencias probado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; el autor indica que existen otros conceptos TAMELM de distinto tamano o configuracion que deben evaluarse individualmente, sin datos que permitan una comparativa.

## Limitaciones y advertencias

- Licencia no declarada: la model card no asigna licencia al checkpoint y los avisos de componentes en `THIRD_PARTY_NOTICES.txt` no constituyen una licencia global. Es necesario confirmar los terminos con el propietario antes de redistribuir o desplegar.
- Ausencia de datos de entrenamiento: no se especifican datasets, licencias de datos, numero de tokens ni hardware; no es posible evaluar riesgos de memorizacion ni sesgos a partir de la documentacion.
- Sin evaluacion reproducible: no hay benchmarks ni informes de calidad; la salida del modelo puede ser incorrecta, sesgada o insegura y no debe usarse sin verificacion independiente en decisiones consecuentes.
- Codigo personalizado: requiere ejecucion con codigo remoto en Transformers; se debe revisar `modeling_tamelm.py` antes de habilitarlo y fijar una revision del repositorio.
- Contexto no validado: los 8192 tokens de longitud maxima son un valor de configuracion, no evidencia de calidad en contexto largo.
- Cache desactivada por configuracion (`use cache: false`), con el impacto que ello puede tener en rendimiento y coste.
- Idiomas no documentados: no hay informacion sobre cobertura linguistica ni calidad multilingue.
- Estado de investigacion: el propio autor describe el artefacto como un concepto de investigacion; no hay afirmaciones de preparacion para produccion.
- No se ha validado una receta completa de carga y generacion para esta model card, por lo que no existe garantia de inferencia independiente del hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py
