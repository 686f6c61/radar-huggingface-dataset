# pitcany/Qwen3.5-4B-MTPLX-Optimized-Speed

## Resumen

Qwen3.5-4B-MTPLX-Optimized-Speed es una distribucion cuantizada a 4 bits del modelo Qwen3.5-4B de Alibaba Qwen, publicada por el usuario pitcany y empaquetada especificamente para el motor de inferencia MTPLX sobre Apple Silicon. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: los pesos del modelo base se cuantizan en grupos de 64 y se acompanan de una cabeza de borrador (draft head) basada en prediccion multi-token (MTP) calibrada, que actua como mecanismo de decodificacion especulativa dentro del motor MTPLX.

El problema que resuelve es el de acelerar la generacion de texto en Macs con chips de la familia M. Segun las mediciones del autor en un M5 Max, la decodificacion autorregresiva alcanza 133,6 tok/s, mientras que con profundidad MTP de 3 se llega a 227,8 tok/s (un factor de 1,71x), con una tasa de aceptacion en primera posicion de 0,95. El modelo ocupa 2,47 GB en disco y aproximadamente 2,9 GiB de pico en memoria al cargar, y funciona en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada.

La relevancia de esta ficha es doble: por un lado, documenta un patron de optimizacion (cuantizacion 4-bit mas decodificacion especulativa con cabeza MTP) cada vez mas comun en el ecosistema local; por otro, advierte de un fallo historico relevante en revisiones anteriores de este repositorio, donde una cabeza MTP defectuosa degradaba el rendimiento por debajo de la decodificacion simple. La revision actual se reconstruyo desde el codigo fuente con la herramienta de forja corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con cabeza MTP para decodificacion especulativa; formato MLX |
| Parametros totales | 4.205.751.296 (4,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits con grupo de 64 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (segun metadatos); capacidades multilingues del modelo base no documentadas en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), mas sidecar de runtime `mtplx_runtime.json` |
| Tamano en disco | 2,47 GB (repo de 2,6 GB) |
| Memoria pico al cargar | ~2,9 GiB |
| Libreria / motor | mtplx (exclusivo de Apple Silicon) |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B, un transformer decoder-only denso de 4,2 mil millones de parametros. Sobre esa base, esta publicacion aplica cuantizacion de 4 bits en grupos de 64 y anade una cabeza de borrador MTP calibrada que el motor MTPLX utiliza para proponer varios tokens por paso de decodificacion; el modelo principal verifica esas propuestas y acepta las que coinciden, lo que reduce el numero de pasos autorregresivos necesarios. El autor no documenta el proceso de calibracion de la cabeza mas alla de indicar que se construyo con la herramienta de forja de MTPLX.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen3.5-4B, no incluida en la informacion proporcionada. La innovacion tecnica destacable de esta distribucion es el binomio cuantizacion 4-bit mas decodificacion especulativa nativa, con la profundidad MTP ajustada leida automaticamente desde `mtplx_runtime.json`, sin configuracion manual.

Es importante senalar la correccion de julio de 2026: revisiones anteriores almacenaban los pesos RMSNorm de la cabeza MTP en la convencion cruda centrada en cero sin restaurarlos, lo que producia propuestas invalidas y hacia el modelo mas lento que la decodificacion simple. La revision actual se reconstruyo desde el origen, y MTPLX 2.2.0 o superior detecta y repara el sidecar antiguo al cargar.

## Capacidades

- Generacion de texto conversacional y continuacion de texto, en el pipeline `text-generation`.
- Decodificacion especulativa acelerada mediante cabeza MTP con profundidad ajustada automaticamente (medida con profundidad 3).
- Razonamiento y codigo: capacidades heredadas del modelo base Qwen3.5-4B, aunque no se documentan resultados especificos en esta publicacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible para esta distribucion.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: los metadatos declaran unicamente ingles; el comportamiento en otros idiomas depende del modelo base y no esta verificado aqui.
- Modo thinking: la model card no menciona etiquetas think para esta distribucion.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 8 GB de memoria unificada y ofrece respuestas interactivas a velocidades superiores a 200 tok/s en un M5 Max, lo que lo hace adecuado para chat en tiempo real sin conexion a la nube.
- Autocompletado y generacion en editores de codigo sobre Apple Silicon: la baja latencia por token permite sugerencias casi instantaneas en el flujo de escritura, siempre que se valide la calidad del codigo generado por el modelo base.
- Prototipado rapido de aplicaciones de IA en local: con 2,47 GB en disco y arranque ligero, sirve para iterar sobre prompts y flujos conversacionales antes de escalar a modelos mayores.
- Procesamiento por lotes de textos en un portatil: la tasa de 227,8 tok/s permite resumir o reescribir lotes moderados de documentos sin infraestructura de GPU dedicada.
- Demos y entornos de investigacion con recursos limitados: util para experimentar con decodificacion especulativa y medir el impacto de la cabeza MTP en la latencia real.
- Asistente de escritura offline en dispositivos personales: la licencia Apache 2.0 facilita integrarlo en herramientas propias sin restricciones de uso comercial, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad del autor en un M5 Max con MTPLX 2.2.0 y suite determinista:

| Metrica | Resultado |
|---|---|
| Decodificacion autorregresiva (baseline) | 133,6 tok/s |
| Decodificacion con MTP profundidad 3 | 227,8 tok/s (1,71x) |
| Aceptacion en primera posicion | 0,95 |
| Memoria pico al cargar | ~2,9 GiB |
| Tamano en disco | 2,47 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,9 GiB de pico al cargar, segun el autor; en la practica conviene disponer de margen adicional para el contexto y el motor.
- Hardware soportado: exclusivamente Apple Silicon (M1, M2, M3, M4, M5 y variantes Pro, Max y Ultra), con 8 GB o mas de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas, ya que el formato es MLX y el motor MTPLX es especifico de Apple Silicon.
- Cabe en Macs consumer: si, en cualquier Mac con Apple Silicon y 8 GB o mas de memoria unificada.
- Opciones de despliegue: aplicacion MTPLX o comando `mtplx serve --model Youssofal/Qwen3.5-4B-MTPLX-Optimized-Speed`. No es compatible con vLLM, llama.cpp, Ollama ni TGI en su formato actual.
- Latencia y throughput: 133,6 tok/s en modo autorregresivo y 227,8 tok/s con MTP profundidad 3, medidos en un M5 Max; el rendimiento en chips inferiores sera proporcionalmente menor y no esta documentado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Motor | Licencia | Enfoque |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-MTPLX-Optimized-Speed | 4,2 B | No disponible | 4-bit grupo 64 | MTPLX (Apple Silicon) | Apache 2.0 | Velocidad maxima en Mac |
| Qwen/Qwen3.5-4B (base) | 4,2 B | No disponible | Original (BF16/FP16) | Multiples | Apache 2.0 | Referencia de calidad |
| Otras cuantizaciones GGUF de Qwen3.5-4B | 4,2 B | No disponible | 4-bit, 5-bit, 8-bit | llama.cpp, Ollama | Apache 2.0 | Portabilidad multiplataforma |

La comparacion con alternativas de la misma categoria se limita al modelo base y a cuantizaciones GGUF genericas, ya que no se dispone de datos de rendimiento de terceros en la informacion proporcionada. La ventaja diferencial de esta distribucion es la cabeza MTP calibrada y la integracion con MTPLX; su desventaja es la dependencia exclusiva de Apple Silicon.

## Limitaciones y advertencias

- Dependencia de plataforma: solo funciona en Apple Silicon con el motor MTPLX; no es utilizable en GPU NVIDIA, AMD ni en CPU convencional.
- Historial de defectos: revisiones anteriores incluian una cabeza MTP defectuosa que degradaba el rendimiento; es imprescindible usar MTPLX 2.2.0 o superior y verificar la revision descargada.
- Idiomas: los metadatos declaran solo ingles; el rendimiento en castellano u otros idiomas no esta verificado y depende del modelo base.
- Contexto: la longitud de contexto no esta documentada en esta publicacion.
- Alucinacion y sesgos: al ser una cuantizacion 4-bit de un modelo de 4,2 B, cabe esperar mayor propension a errores factuales y sesgos heredados del modelo base; no se han publicado evaluaciones de seguridad especificas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B por si anaden restricciones adicionales.
- Madurez: el repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de uso en produccion por terceros.
- Trazabilidad: el autor del repo (pitcany) no coincide con el autor citado en el comando de ejemplo de la model card (Youssofal), lo que conviene verificar antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pitcany/Qwen3.5-4B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor MTPLX: https://mtplx.com
- Incidencia sobre la cabeza MTP defectuosa: https://github.com/youssofal/mtplx/issues/176
