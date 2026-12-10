# reaperdoesntknow/delta

## Resumen

delta es un checkpoint de lenguaje de tipo TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta explicitamente como un modelo de concepto para investigacion, cuyo objetivo es explorar una configuracion arquitectonica concreta: atencion enrutada, atencion de profundidad y un mezcla de expertos (MoE) sin descarte de tokens (dropless). No es un modelo entrenado para produccion ni un lanzamiento de un laboratorio consolidado, sino un artefacto de investigacion con codigo personalizado.

La arquitectura declarada en `config.json` combina 28 capas con una dimension de embedding de 512, 16 cabezas de consulta y solo 2 cabezas clave/valor (GQA), ademas de 4 expertos con top-k 2 y dimension oculta de 2048. El conteo real de parametros en safetensors es de 410.256.184. La longitud maxima de secuencia configurada es de 1024 tokens, con un vocabulario de 49152 entradas y dtype float32.

Su relevancia es fundamentalmente experimental: permite estudiar en la practica mecanismos poco comunes (atencion de profundidad, enrutado de expertos con backend agrupado, FlexAttention) sobre un modelo de tamano contenido. La model card advierte de forma explicita que no documenta receta de entrenamiento, datos, duracion ni evaluacion reproducible, y que no se deben inferir capacidades de razonamiento o resultados de benchmarks a partir de la configuracion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada, atencion de profundidad y MoE dropless |
| Parametros totales | 410.256.184 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el numero de parametros activos no se publica) |
| Longitud de contexto | 1024 tokens (maximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (dtype configurado float32; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, con codigo de modelado personalizado (`modeling_tamelm.py`) |

Otros datos de configuracion: 28 capas, dimension de embedding 512, 16 cabezas de consulta, 2 cabezas clave/valor, 4 expertos, top-k 2, dimension oculta de experto 2048, modo de profundidad `attention`, dimension de profundidad 512, 4 cabezas de profundidad, 16 slots de profundidad, backend de atencion `flex`, backend de expertos `grouped`, vocabulario 49152, `use_cache: false`, version de Transformers registrada 5.5.0. Tamano del repositorio: 4,9 GB.

## Arquitectura y entrenamiento

El modelo implementa una variante de transformer denominada TAMELM que integra tres mecanismos principales. Por un lado, atencion enrutada (routed attention); por otro, atencion de profundidad con 4 cabezas, 16 slots y dimension 512, que opera como un eje adicional de procesamiento sobre las capas; y finalmente una capa de mezcla de expertos dropless con 4 expertos, seleccion top-k 2 y dimension oculta 2048, servida mediante un backend agrupado (`grouped`). La atencion usa el backend `flex` (FlexAttention), con alternativas densas/de referencia en la implementacion y aceleracion opcional CUDA FlexAttention/Triton grouped-GEMM.

El repositorio incluye pesos, tokenizer, `config.json` y el codigo `modeling_tamelm.py`, con `auto_map` que enlaza `AutoConfig` a `TAMEConfig` y `AutoModelForCausalLM` a `TAMELM`. Se trata de codigo personalizado, no de una arquitectura nativa de Transformers, por lo que requiere ejecucion con codigo remoto y revision previa de la implementacion.

No se documenta la receta de entrenamiento: la model card indica que no se especifican datasets ni sus licencias, preprocesado, duracion o numero de tokens, optimizador, hardware ni criterios de seleccion de checkpoint. Tampoco se declara si hubo RLHF, DPO u otra fase de alineamiento. La innovacion tecnica destacable es, por tanto, arquitectonica (atencion de profundidad y MoE dropless con backend agrupado), no de datos ni de alineamiento.

## Capacidades

- Generacion de texto autoregresiva como tarea principal (`text-generation`).
- Soporte de mezcla de expertos con enrutado top-k 2 sobre 4 expertos, lo que en teoria permite especializacion interna por token.
- Atencion de profundidad con 16 slots, orientada a procesamiento iterativo por capas.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; no se declaran idiomas.
- No se documenta modo thinking, vision ni audio.
- Contexto limitado a 1024 tokens, lo que restringe tareas de contexto largo.
- `use_cache: false` en la configuracion, lo que afecta a la eficiencia de generacion autoregresiva.

## Casos de uso

- Investigacion de arquitecturas alternativas: el modelo sirve para reproducir y estudiar el comportamiento de atencion de profundidad y MoE dropless en un entorno controlado de 410 millones de parametros, comparando contra variantes densas de referencia incluidas en la implementacion.
- Experimentos academicos de enrutado de expertos: con 4 expertos y top-k 2, permite analizar como se distribuye la carga entre expertos y como afecta el backend agrupado al rendimiento, sin necesidad de grandes recursos de computo.
- Pruebas de integracion con FlexAttention: util para validar el backend `flex` y las rutas de aceleracion CUDA/Triton en pipelines de investigacion, midiendo compatibilidad con el runtime y el hardware disponibles.
- Prototipado de generacion de texto a corta escala: con contexto de 1024 tokens y 410 millones de parametros, puede usarse para generar texto en entornos de prueba donde la calidad no sea critica y se requiera un modelo pequeno.
- Docencia y formacion: como ejemplo practico de codigo de modelado personalizado en Transformers, con `auto_map`, configuracion y tokenizer incluidos, para ensenar como se empaqueta una arquitectura no nativa.
- Estudio de limitaciones de contexto corto: permite medir degradacion de calidad al acercarse al limite de 1024 tokens y evaluar estrategias de truncado o ventanas deslizantes.
- Reproducibilidad de artefactos: sirve como caso de estudio de buenas practicas de documentacion (o de sus carencias) en repositorios de investigacion, al fijar una revision concreta del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explicitamente que no se declaran puntuaciones de benchmarks, mejoras comparativas ni garantias de readiness para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB solo para pesos (410 millones de parametros a 4 bytes), mas activaciones, cache de atencion y overhead del runtime; en la practica se recomienda al menos 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para float32; para las rutas de aceleracion FlexAttention/Triton se recomienda hardware CUDA moderno (serie A100, H100 o RTX 30/40).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, siempre que se satisfagan las dependencias del codigo personalizado.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y revision fijada; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser codigo personalizado es poco probable que funcionen sin adaptacion.
- Latencia y throughput: no disponibles; `use_cache: false` y la ausencia de una receta de generacion validada impiden estimaciones fiables.
- Nota: la model card indica que no se ha validado una receta de carga y generacion de extremo a extremo, y que no se ofrece garantia de inferencia independiente del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| delta (TAMELM) | 410.256.184 | 1024 | no disponible | Hugging Face, codigo personalizado | MoE dropless, atencion de profundidad, sin benchmarks |
| Qwen2.5-0.5B | ~494 millones | 32 768 | Apache 2.0 | Hugging Face, amplio ecosistema | Transformer denso estandar, benchmarks publicados |
| SmolLM2-360M | ~362 millones | 8192 | Apache 2.0 | Hugging Face, integracion con Transformers | Modelo pequeno con evaluacion publica |
| TinyLlama-1.1B | ~1,1 mil millones | 2048 | Apache 2.0 | Hugging Face, muy extendido | Transformer denso, contexto mayor y ecosistema maduro |

La comparacion es orientativa: delta no publica benchmarks ni licencia, y su contexto de 1024 tokens es inferior al de las alternativas citadas. Los datos de los modelos comparables corresponden a sus fichas publicas y no se han verificado en esta ficha.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de evaluacion reproducible: no hay evidencia publicada de calidad, razonamiento o rendimiento.
- No se documenta la receta de entrenamiento, los datasets ni sus licencias, lo que impide evaluar procedencia y sesgos de los datos.
- Riesgo elevado de alucinacion y de salidas incorrectas, sesgadas o inseguras; la model card recomienda verificacion independiente antes de cualquier uso consecuente.
- Contexto maximo de 1024 tokens, insuficiente para la mayoria de aplicaciones de contexto largo.
- Idiomas soportados no declarados; el comportamiento multilingue es desconocido.
- Licencia no declarada: no se puede asumir uso comercial; es necesario confirmar los terminos con el propietario del repositorio antes de redistribuir o desplegar.
- Requiere ejecucion de codigo remoto (`trust_remote_code`) y revision previa de `modeling_tamelm.py`; conviene fijar una revision del repositorio para reproducibilidad.
- `use_cache: false` en la configuracion, lo que penaliza la generacion autoregresiva y complica el despliegue eficiente.
- La version de Transformers registrada (5.5.0) es metadato de exportacion, no un lockfile de dependencias probado.
- No se ha validado una receta de carga y generacion de extremo a extremo; la compatibilidad de backends depende del runtime, el hardware y los paquetes instalados.
- Modelo de concepto para investigacion: no debe tratarse como listo para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
