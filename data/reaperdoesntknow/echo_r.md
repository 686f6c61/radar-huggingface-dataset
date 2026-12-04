# reaperdoesntknow/Echo_R

## Resumen

Echo_R es un checkpoint de investigación publicado por el usuario reaperdoesntknow bajo la familia arquitectónica TAMELM (modelo de tipo `tamelm_two_axis`). Se trata de un transformer de 12 capas con atención enrutada, atención de profundidad y una mezcla de expertos (MoE) sin descarte de tokens (dropless), con 707.140.400 parámetros totales según los pesos en safetensors. El modelo se distribuye en formato transformers con código personalizado (`modeling_tamelm.py`), no como arquitectura nativa de la librería.

La relevancia del checkpoint es fundamentalmente exploratoria: propone una configuración arquitectónica concreta (4 expertos, top-k 2, atención densa con 16 cabezas de consulta y 4 de clave/valor, y un eje de profundidad de 768 dimensiones con 8 cabezas y 16 slots) y publica los artefactos necesarios para reproducirla, pero no documenta receta de entrenamiento, datos, ni resultados de evaluación. La model card es explícita al señalar que los nombres de arquitectura y los campos de configuración describen la implementación, no capacidad de razonamiento demostrada ni rendimiento en benchmarks.

El contexto máximo configurado es de 1024 tokens, con un vocabulario de 49152 entradas y dtype configurado en float32. El repositorio ocupa 11,3 GB y acumula 1388 descargas, aunque no cuenta con likes ni licencia declarada. Es, por tanto, un artefacto para estudiar la arquitectura TAMELM, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (`tamelm_two_axis`): transformer con atención enrutada, atención de profundidad y MoE dropless |
| Parametros totales | 707.140.400 |
| Parametros activos | no disponible (MoE con 4 expertos y top-k 2; el número de parámetros activos por token no se publica) |
| Longitud de contexto | 1024 tokens (máximo de secuencia configurado) |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en el dtype configurado float32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia a nivel de repositorio) |
| Formato de pesos | safetensors, con código de modelado personalizado en Python (`modeling_tamelm.py`) |

Otros parámetros de configuración publicados: 12 capas, dimensión de embedding 1024, 16 cabezas de consulta, 4 cabezas de clave/valor, 4 expertos con top-k 2, dimensión oculta de experto 4096, modo de profundidad `attention`, dimensión de profundidad 768, 8 cabezas de profundidad, 16 slots de profundidad, backend de atención `dense`, backend de expertos `grouped`, vocabulario 49152, dtype configurado float32, versión de Transformers registrada 5.5.0 y `use_cache: false`.

## Arquitectura y entrenamiento

La arquitectura es un transformer de 12 capas y dimensión 1024 que incorpora tres mecanismos propios de TAMELM: atención enrutada, atención de profundidad y una mezcla de expertos dropless. La atención usa 16 cabezas de consulta frente a 4 de clave/valor (GQA con ratio 4:1) y backend denso. El eje de profundidad opera con modo `attention`, 768 dimensiones, 8 cabezas y 16 slots, un mecanismo que el autor describe como parte de la implementación pero cuya función concreta no se detalla en la model card. La capa MoE cuenta con 4 expertos de dimensión oculta 4096 y selecciona top-k 2 por token, sin descartar tokens (dropless), con backend `grouped` para el cómputo agrupado.

La implementación incluye alternativas densas/de referencia y aceleración opcional mediante CUDA FlexAttention y Triton grouped-GEMM. Existe un export separado llamado `echo` que selecciona el backend de atención `flex`; la model card advierte que esa diferencia de configuración no establece linaje de entrenamiento ni equivalencia entre pesos.

En cuanto a entrenamiento, el repositorio no documenta receta completa ni informe de evaluación reproducible: no se especifican datasets ni sus licencias, preprocesado, duración o número de tokens, ajustes de optimizador, hardware ni criterios de selección de checkpoints. Tampoco se declara RLHF, DPO ni ninguna fase de alineación. El dtype configurado es float32, pero la model card aclara que un dtype configurado no es un informe de precisión de entrenamiento.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` con el mapeo personalizado a `modeling_tamelm.TAMELM`.
- Arquitectura MoE con enrutamiento top-k 2 sobre 4 expertos, orientada a investigación sobre cómputo condicional.
- Atención de profundidad configurable (16 slots, 8 cabezas), un mecanismo experimental propio de la familia TAMELM.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia con caché: la configuración registra `use_cache: false`, por lo que no se documenta decodificación con caché KV.

## Casos de uso

- Investigación de arquitecturas MoE: el checkpoint permite reproducir y estudiar el enrutamiento top-k 2 con 4 expertos y backend `grouped`, comparando su comportamiento frente a MoE convencionales en tareas controladas de laboratorio.
- Estudio del mecanismo de atención de profundidad: los 16 slots y 8 cabezas del eje de profundidad permiten experimentar con este diseño y medir su efecto en tareas sintéticas de corto contexto.
- Validación de implementaciones de atención enrutada: sirve como banco de pruebas para verificar la corrección de `modeling_tamelm.py` frente a implementaciones de referencia densas.
- Comparación de backends de atención: el export `dense` de este repositorio y el export `flex` del modelo `echo` permiten contrastar el comportamiento de ambos backends sobre la misma configuración, sin asumir equivalencia de pesos.
- Reproducibilidad de artefactos de investigación: con pesos safetensors, tokenizer, `config.json` y código de modelado, es posible fijar una revisión del repositorio y reproducir la carga del checkpoint en un entorno controlado.
- Docencia y experimentación con código personalizado de Transformers: el `auto_map` a `TAMEConfig` y `TAMELM` ejemplifica cómo empaquetar arquitecturas no nativas, útil para formar a desarrolladores en modelos con `trust_remote_code`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se afirman puntuaciones de benchmark, mejoras comparativas ni garantías de preparación para producción.

## Requisitos de hardware

- VRAM estimada para inferencia: con 707.140.400 parámetros en float32, los pesos ocupan aproximadamente 2,8 GB; el repo de 11,3 GB incluye además otros artefactos. A ello hay que sumar activaciones, dado que la configuración registra `use_cache: false` y no se documenta caché KV. No se dispone de estimaciones oficiales de VRAM.
- GPU recomendadas: no disponible. La model card no especifica hardware validado ni requisitos de cómputo.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos en float32 (alrededor de 3 GB), pero no hay validación publicada de carga y generación end-to-end; la model card declara que no se ofrece garantía de inferencia independiente del hardware.
- Opciones de despliegue: transformers con `trust_remote_code=True` y revisión fijada; la implementación incluye alternativas densas y aceleración opcional con CUDA FlexAttention y Triton grouped-GEMM, cuya compatibilidad depende del runtime, el hardware y los paquetes instalados. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (arquitecturas MoE de investigación con atención de profundidad) ni datos de rendimiento que permitan una comparación fundamentada. El propio autor señala que los modelos conceptuales de la familia TAMELM varían en tamaño y configuración y deben evaluarse individualmente.

## Limitaciones y advertencias

- Licencia no declarada: no existe licencia a nivel de repositorio, por lo que no se permite inferir una a partir del framework ni de dependencias. Es necesario confirmar los términos con el propietario antes de redistribuir o desplegar.
- Sin receta de entrenamiento ni evaluación reproducible: no se documentan datasets, licencias de datos, preprocesado, tokens, optimizador, hardware ni criterios de selección de checkpoints.
- Sin benchmarks ni garantías de calidad: la model card no afirma puntuaciones, mejoras ni preparación para producción; el uso en aplicaciones exige evaluar precisión, sesgo, memorización y seguridad.
- Riesgo de alucinación y sesgo: se advierte que la salida de un modelo de lenguaje puede ser incorrecta, sesgada o insegura, y no debe usarse sin verificación independiente en decisiones consecuentes.
- Contexto limitado: máximo de 1024 tokens, insuficiente para la mayoría de casos de uso con documentos largos o conversaciones multi-turno extensas.
- Idiomas no declarados: no se especifica cobertura lingüística, por lo que no puede asumirse soporte de castellano ni de otros idiomas.
- Código personalizado: requiere ejecución remota (`trust_remote_code`) y revisión previa de `modeling_tamelm.py`; conviene fijar una revisión del repositorio para reproducibilidad.
- Dependencias no bloqueadas: la versión de Transformers registrada (5.5.0) es metadato de exportación, no un lockfile de dependencias probado.
- Sin caché de inferencia: `use_cache: false` en la configuración, sin documentación sobre decodificación con caché KV.
- Sin validación end-to-end: la model card declara que no se ha validado una receta de carga y generación para este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/Echo_R
- Archivos del repositorio: https://huggingface.co/reaperdoesntknow/Echo_R/tree/main
- Configuración publicada: https://huggingface.co/reaperdoesntknow/Echo_R/blob/main/config.json
- Implementación personalizada del modelo: https://huggingface.co/reaperdoesntknow/Echo_R/blob/main/modeling_tamelm.py
