# reaperdoesntknow/delta

## Resumen

**delta** es un checkpoint de un modelo de lenguaje de arquitectura propia denominada TAMELM, publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta explicitamente como un modelo de investigacion conceptual ("research concept model") que explora una configuracion arquitectonica concreta: atencion enrutada, atencion de profundidad y un mixture-of-experts sin descarte de tokens (dropless MoE). No es una arquitectura nativa de Transformers: el repositorio incluye codigo propio (`modeling_tamelm.py`) cargado mediante `auto_map` con ejecucion remota.

El checkpoint tiene 410.256.184 parametros registrados en los metadatos del Hub, 28 capas, dimension de embedding de 512, 16 cabezas de consulta y 2 cabezas de clave/valor, con 4 expertos y top-k 2. La longitud maxima de secuencia configurada es de 1024 tokens y el vocabulario es de 49152 tokens. El repositorio ocupa 4,9 GB y acumula 2550 descargas, sin likes.

Su relevancia es fundamentalmente experimental: sirve para estudiar una variante arquitectonica concreta, no como modelo listo para produccion. El autor no documenta receta de entrenamiento, datos, numero de tokens, proceso de evaluacion ni resultados de benchmarks, y no declara licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`), transformer con atencion enrutada y atencion de profundidad; MoE dropless |
| Parametros totales | 410.256.184 (metadatos del Hub) |
| Parametros activos | no disponible (configuracion MoE con 4 expertos y top-k 2; no se publica el recuento activo) |
| Longitud de contexto | 1024 tokens (maximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; dtype configurado float32) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el autor no declara licencia en el repositorio) |
| Formato de pesos | safetensors |

Otros parametros de configuracion publicados: dimension de embedding 512, 16 cabezas de consulta, 2 cabezas de clave/valor, 28 capas, 4 expertos con top-k 2, dimension oculta de experto 2048, modo de profundidad `attention` con dimension 512, 4 cabezas de profundidad y 16 slots de profundidad, backend de atencion `flex`, backend de expertos `grouped`, vocabulario de 49152 tokens, `use_cache` en `false` y version de Transformers registrada 5.5.0.

## Arquitectura y entrenamiento

TAMELM es una arquitectura de transformer modificada con dos mecanismos diferenciados: atencion enrutada (routed attention) y atencion de profundidad (depth attention) con 16 slots y 4 cabezas, ademas de un mixture-of-experts sin descarte de tokens (dropless MoE) con 4 expertos, top-k 2 y dimension oculta de 2048 por experto. La configuracion usa atencion con backend FlexAttention y GEMM agrupado para los expertos, con alternativas densas/de referencia implementadas en el codigo. El `use_cache` esta desactivado en la configuracion publicada.

El autor indica explicitamente que el repositorio no documenta una receta de entrenamiento completa ni un informe de evaluacion reproducible: no se especifican datasets ni sus licencias, preprocesado, duracion o numero de tokens de entrenamiento, hiperparametros de optimizador, hardware ni criterios de seleccion de checkpoint. Tampoco hay constancia de RLHF, DPO u otros metodos de alineacion. El dtype configurado es metadata de exportacion, no precision de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Exploracion de una arquitectura experimental con atencion enrutada, atencion de profundidad y MoE dropless.
- Carga mediante codigo propio (`AutoConfig` y `AutoModelForCausalLM` mapeados a `TAMEConfig` y `TAMELM` en `modeling_tamelm.py`).
- Aceleracion opcional con CUDA FlexAttention y Triton grouped-GEMM, sujeta a compatibilidad de runtime, hardware y paquetes instalados.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento: no disponible; el autor no atribuye ninguna de estas capacidades al checkpoint.
- Capacidades multilingues: no disponibles; no se declaran idiomas soportados.

## Casos de uso

- Estudio de atencion enrutada y atencion de profundidad: el checkpoint permite inspeccionar el comportamiento de los 16 slots de profundidad y 4 cabezas de profundidad con una configuracion concreta de 28 capas y dimension 512, util en investigacion arquitectonica comparada.
- Investigacion de MoE dropless: con 4 expertos y top-k 2 sin descarte de tokens, sirve como banco de pruebas para medir efectos de enrutamiento en tareas de lenguaje a pequena escala.
- Validacion de implementaciones de FlexAttention y Triton grouped-GEMM: el repositorio incluye alternativas densas/de referencia, lo que permite contrastar el backend acelerado frente al de referencia en igualdad de condiciones.
- Reproduccion de artefactos de investigacion: al fijar una revision del repositorio y cargar `config.json`, los pesos safetensors y el tokenizador, se puede replicar un entorno de carga controlado para auditorias de codigo y configuracion.
- Pruebas de ventana de contexto corta: con un limite configurado de 1024 tokens, es adecuado para experimentos controlados sobre comportamiento en contextos breves y su degradacion al acercarse al limite.
- Evaluacion interna de sesgos, memorizacion y seguridad previa a uso experimental: el autor recomienda evaluar accuracy, sesgo, memorizacion y seguridad antes de usar ninguna salida; el modelo sirve como objeto de esas pruebas en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma explicitamente que el repositorio no documenta un informe de evaluacion reproducible ni puntuaciones comparativas, y advierte que los nombres de arquitectura y los campos de configuracion describen la implementacion, no una habilidad de razonamiento ni un rendimiento demostrados.

## Requisitos de hardware

- VRAM estimada: no disponible como medicion. Orientativamente, con 410.256.184 parametros en float32 los pesos ocupan aproximadamente 1,64 GB (410 M x 4 bytes), mas overhead de activaciones, estado de atencion y buffers de FlashAttention/FlexAttention y de los expertos agrupados.
- GPU recomendadas: no disponible; el autor no indica hardware de referencia. El codigo contempla aceleracion CUDA opcional, no obligatoria.
- Cabe en GPU de consumo: no confirmado; por tamano de pesos en float32 el limite principal es el overhead de runtime y las dependencias de Triton/FlashAttention, no el volumen de pesos. No hay receta de inferencia validada de extremo a extremo para esta model card y el autor no ofrece garantia de inferencia independiente del hardware.
- Opciones de despliegue: carga mediante Transformers con `trust_remote_code=True` (codigo propio) y version de Transformers registrada 5.5.0. No se publican integraciones con vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles. `use_cache` esta desactivado en la configuracion publicada, lo que previsiblemente penaliza la decodificacion autoregresiva; no se publican mediciones.

## Comparativa con modelos similares

No disponible. El autor no identifica modelos comparables ni publica resultados que permitan comparar con alternativas de tamano similar; las configuraciones de la familia TAMELM que menciona varian en tamano y setup y deben evaluarse individualmente.

| Modelo | Parametros | Contexto | Licencia | Resultados | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/delta | 410.256.184 | 1024 | no disponible | no disponibles | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no reporta evaluacion de sesgo y recomienda evaluar sesgo y memorizacion antes de usar salidas en cualquier aplicacion.
- Riesgo de alucinacion: el autor advierte que las salidas pueden ser incorrectas, sesgadas o inseguras y que no deben usarse sin verificacion independiente en decisiones relevantes.
- Limitaciones de contexto e idioma: ventana configurada de 1024 tokens (un limite configurado no implica calidad probada en contexto largo); no se declaran idiomas soportados.
- Restricciones de licencia: no hay licencia de modelo declarada en el repositorio; el autor indica que no asigna una nueva ni la infiere de backbone, framework o dependencia. Confirmar terminos con el propietario antes de redistribuir o desplegar.
- Codigo propio no auditado: la carga requiere ejecucion remota de `modeling_tamelm.py`; revisar la implementacion antes de habilitar `trust_remote_code` y fijar una revision del repositorio para reproducibilidad.
- Dependencias no bloqueadas: la version de Transformers 5.5.0 es metadata de exportacion, no un lockfile probado.
- Sin receta de entrenamiento ni evaluacion: no hay datos, numero de tokens, hiperparametros, hardware ni benchmarks publicados; no hay garantia de inferencia independiente del hardware ni receta validada de carga y generacion.
- `use_cache` desactivado en la configuracion: esperar mayor coste de decodificacion por token.
- No apto para produccion sin validacion propia: el autor no asume afirmaciones de producción-readiness.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/delta
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/delta/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/delta/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/delta/blob/main/modeling_tamelm.py
