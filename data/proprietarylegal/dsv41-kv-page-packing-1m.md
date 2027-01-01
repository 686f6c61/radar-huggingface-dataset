# ProprietaryLegal/dsv41-kv-page-packing-1m

## Resumen

DeepSeek-V4.1-Flash KV page packing on DGX Spark / GB10 with x86 RTX 3090 offload es un overlay experimental publicado por PLI Labs (Proprietary Legal Intelligence) sobre la imagen de servicio HeNryous de DeepSeek-V4.1-Flash. No es un modelo nuevo, sino un parche de código que modifica los fuentes Python de la imagen `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5` para aplicar una cadena de parches (0051, 0053, 0057, 0059, 0060 y 0076) que empaqueta páginas KV comprimidas en los huecos libres del allocator existente, reduce buffers residuales en el nodo de cabeza y permite ampliar el límite de contexto.

El objetivo es aumentar el contexto utilizable sin incrementar el pool de memoria asignado. El límite desplegado en producción fue de 327.680 tokens desde el 23 de octubre de 2026; se realizaron comprobaciones de corrección a 524.288 tokens, aunque el preset de 1.048.576 tokens (1M) nunca se llegó a ejecutar sobre GB10. El proyecto quedó retirado el 5 de noviembre de 2026 y sustituido por DGX Megaspeed Honeypot para DeepSeek-V4.1-Flash-1214.

La relevancia actual es documental y técnica: sirve como referencia para entender técnicas de page packing de KV cache, gestión de memoria en despliegues multi-nodo con offload x86 y la metodología de validación que PLI Labs aplicó antes de retirar el sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Overlay sobre DeepSeek-V4.1-Flash (arquitectura subyacente no detallada en la card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327.680 tokens (producción); 524.288 verificados; 1.048.576 nunca ejecutado |
| Tipos de cuantizacion | FP8 para el formato de registro KV comprimido; NVFP4 KV deshabilitado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repo distribuye parches y manifiesto, no pesos) |

## Arquitectura y entrenamiento

El componente central es un empaquetador de páginas KV que inserta más páginas comprimidas dentro de un stride del allocator ya existente, preservando el formato de registro FP8 y el tamaño del pool asignado. De forma independiente, los conmutadores de memoria eliminan un buffer residual no utilizado y modifican los ciclos de vida y el aliasing del scratch de prompt. El cambio del límite de contexto es una tercera elección independiente.

La cadena de parches procede de HeNryous y se aplica a los fuentes Python de la imagen base, seleccionando los parches 0051, 0053, 0057, 0059 (solo como dependencia de código), 0060 y 0076. Montado sin conmutadores, el overlay ejecuta los caminos de código de la imagen base; los presets experimentales activan explícitamente cada característica. No hay información sobre datos de entrenamiento, RLHF o DPO en la información proporcionada, al tratarse de un overlay de inferencia y no de un modelo entrenado.

## Capacidades

- Incremento del pool de contexto utilizable sin aumentar la asignación de memoria del allocator.
- Ampliación configurable del límite de contexto hasta los 327.680 tokens en servicio.
- Reducción de memoria del nodo de cabeza mediante la eliminación de un buffer residual y ajustes de scratch de prompt.
- Integración con decodificación especulativa mediante un drafter remoto que debe aceptar posiciones en todo el rango de contexto solicitado.
- Funcionamiento en despliegue de dos nodos DGX Spark (GB10) con offload a host x86 con RTX 3090.
- Comprobaciones de aritmética y scoring en CPU usando solo la biblioteca estándar de Python.
- Soporte para validación de hits de caché de prefijo tras el empaquetado.
- Orientado a código fuente y flujos de trabajo legales por los tags del proyecto.

## Casos de uso

- Pruebas supervisadas de ampliación de contexto: el overlay permite validar si 327.680 tokens caben en memoria disponible manteniendo MemAvailable igual o superior a 1,5 GiB en cada nodo, con un stop condition de test definido.
- Verificación de corrección de caché de prefijo tras page packing: útil para equipos que dependen de prefix caching en producción y necesitan confirmar que el empaquetado no altera la identidad de las entradas cacheadas.
- Investigación sobre allocators de KV cache: sirve de referencia para desarrollar técnicas de reutilización de espacio libre en strides y comparar el impacto en memoria del pool sin reasignaciones.
- Evaluación de conmutadores de memoria en nodos de cabeza: permite medir cuánto headroom se recupera eliminando buffers residuales y ajustando vidas de scratch de prompt, siempre con memoria trace real.
- Integración con decodificación especulativa y drafter remoto: escenario para validar que los cambios de límite de contexto son servibles por el drafter y que no hay desajustes entre ranks.
- Análisis de arquitecturas de despliegue heterogéneo GB10 más RTX 3090: caso de estudio sobre cómo repartir memoria entre nodos ARM y un host x86 con offload de la carga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La card indica explícitamente que los resultados no establecen una mejora de velocidad de decodificación y que la aritmética del allocator no establece concurrencia de peticiones utilizable. Tampoco hay cifras de latencia o throughput.

## Requisitos de hardware

- Dos nodos DGX Spark (GB10) funcionando con la imagen y los hashes de fuente exactos del manifiesto.
- Host x86 con RTX 3090 para el stack de offload, con la capacidad de drafter remoto correspondiente al preset experimental.
- Para tests supervisados de contexto largo, MemAvailable igual o superior a 1,5 GiB en cada nodo como condición de parada.
- Árbol de fuentes Python desempaquetado de la imagen base y checkout limpio del donante en la revisión fijada en el manifiesto.
- Bash, Python, Git, GNU patch, coreutils y Docker con soporte de `--pull never`; el staging requiere la configuración previa de acceso entre nodos.
- Launcher que monte el mismo overlay revisado y pase las mismas variables de runtime a ambos contenedores, incluyendo procesos de engine y worker.
- No se indica compatibilidad con GPU de consumo individuales distintas de la RTX 3090 usada como offload; no hay datos de vLLM, llama.cpp u Ollama más allá del tag vllm.

## Comparativa con modelos similares

| Aspecto | Este overlay (DeepSeek-V4.1-Flash KV page packing) | DGX Megaspeed Honeypot DeepSeek-V4.1-Flash-1214 (2×DGX Spark TP2) | DeepSeek-V4.1-Flash base (imagen HeNryous v5) |
|---|---|---|---|
| Tipo | Overlay de parches sobre imagen | Despliegue sucesor | Modelo e imagen base |
| Hardware | 2×DGX Spark + host x86 con RTX 3090 | 2×DGX Spark | 2×DGX Spark con offload RTX 3090 (según sPLIce) |
| Contexto | 327.680 en servicio; 524.288 verificados | no disponible | Límite inferior al del overlay |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Estado | Retirado el 5 de noviembre de 2026 | Activo como sucesor | Dependencia externa |

## Limitaciones y advertencias

- Proyecto retirado: PLI Labs retiró DGX sPLIce para DeepSeek-V4.1-Flash-1017 el 5 de noviembre de 2026 y recomienda el despliegue sucesor.
- El preset de 1M nunca se ejecutó sobre GB10; a 524.288 tokens se observaron arranques con prefill en frío más lento, sin causa confirmada, y las pruebas se cerraron sin despliegue.
- No demuestra speedup de decodificación ni concurrencia de peticiones utilizable.
- NVFP4 KV debe permanecer deshabilitado; existe solo por la dependencia del código del parche upstream.
- El conmutador opcional de visualización de KV debe permanecer deshabilitado porque su módulo de visualización no se distribuye.
- Requiere un drafter remoto que acepte posiciones en todo el rango de contexto; cambiar solo el límite del objetivo es insuficiente.
- Evitar revisiones de imagen no revisadas, conmutadores desalineados entre ranks o límites de contexto que el drafter no pueda servir.
- Es imprescindible completar las comprobaciones de inertness a contexto corto, packing, corrupción, identidad de prefijo, memoria y presión forzada antes de combinar el overlay con almacenamiento de prefijos o cambios de scheduling.
- Riesgo de alucinación, sesgos y cobertura de idiomas: no hay información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el overlay depende de una imagen base y de un modelo externos cuyos términos deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-kv-page-packing-1m
- Dependencia de imagen base: `ghcr.io/henryous/deepseek-v41-1017-dgx-spark:v5`
- Repositorio principal: https://github.com/ProprietaryLegal/dsv41-kv-page-packing-1m
- DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Colección: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-two-dgx-sparks
- Sucesor (2×DGX Spark): https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Pesos del sucesor: https://huggingface.co/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- PLI Labs: https://proprietarylegal.ai/labs.html
- Archivo de fuentes del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medición: https://github.com/ProprietaryLegal/dsv41-window-harness
- Sampled drafting: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- Sitio corporativo: https://proprietarylegal.ai
