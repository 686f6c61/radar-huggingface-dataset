# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Qwen3.8-27B, desarrollado por Qwen y convertido por Xylolabs. Su proposito es permitir la ejecucion local y en servidores de llama.cpp (version b12343 o superior) del modelo base en CUDA, Metal o CPU, reduciendo drasticamente los requisitos de memoria sin reentrenar los pesos originales. El modelo procesa entradas de imagen y texto (pipeline image-text-to-text) y cuenta con 26.895.998.464 parametros totales.

La relevancia inmediata del repositorio es su cobertura de cuantizaciones: ofrece desde Q8_0 (29 GB) hasta IQ1_S (6,2 GB), con metricas de perdida KL comparadas para que los desarrolladores elijan el equilibrio tamano-fidelidad adecuado. Ademas, los cuantizados de Q2_K a Q8_0 incorporan la cabeza MTP (multi-token prediction) para decodificacion especulativa, activable en llama.cpp b13589 o superior y con una aceleracion declarada de 1,66x en H200.

El repositorio ocupa 205,9 GB, acumula 91.720 descargas y se publica bajo licencia Apache 2.0, con soporte declarado de ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal; cuantizado en GGUF para llama.cpp) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K, 64K o 256K segun cuantizacion y memoria (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | ingles, coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.8-27B (tipo de transformer, capas, atencion, datos de entrenamiento, numero de tokens o uso de RLHF/DPO). Lo que si se documenta es la parte correspondiente al proceso de cuantizacion: los pesos originales se convirtieron a GGUF y se cuantizaron, con calibracion mediante imatrix en los cuantizados que llevan el sufijo "imat".

La innovacion tecnica destacada del paquete GGUF es la incorporacion de la cabeza MTP en los ficheros de Q2_K a Q8_0. Esta cabeza viene desactivada por defecto y se activa con los parametros `--spec-type draft-mtp --spec-draft-n-max 3` en llama.cpp b13589 o posterior, lo que activa decodificacion especulativa. El autor advierte que la salida greedy puede diferir respecto a la decodificacion estandar porque los logits del modelo objetivo cambian con el tamano de lote.

Adicionalmente, el autor publica mediciones de fidelidad de cada cuantizacion mediante KL divergence en tres conjuntos (WikiText-2, held-out y chat). Los valores van de 0,000867 (Q8_0 en WikiText-2) a 0,507723 (IQ1_S en WikiText-2), lo que permite cuantificar la perdida de calidad a medida que se reduce el tamano.

## Capacidades

- Generacion de texto y razonamiento conversacional: la model card indica que admite modo de razonamiento activable mediante la etiqueta de plantilla (`enable_thinking`), desactivable desde el chat template de llama.cpp.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con proyector de imagen incluido en el flujo de llama.cpp (se carga por defecto y se omite con `--no-mmproj`).
- Decodificacion especulativa mediante cabeza MTP integrada en los cuantizados de Q2_K a Q8_0 (llama.cpp b13589 o superior), con aceleracion reportada de 1,66x en H200.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Idiomas: ingles y coreano segun los metadatos del modelo.
- No hay informacion en la model card sobre tool calling, function calling, agentes o capacidades de audio.

## Casos de uso

- Despliegue local en equipos con GPU de consumo: con cuantizados Q4_K_M (16,6 GB) o Q5_K_M (19,9 GB) el modelo cabe en tarjetas de 24 GB como la RTX 4090, permitiendo asistencia conversacional e interpretacion de imagenes sin servidor externo.
- Inferencia en portatiles o estaciones con 12-16 GB de VRAM o memoria unificada: los cuantizados IQ2_XS (7,6 GB) e IQ3_S (12,0 GB) permiten ejecutar el modelo con contexto de 32K, adecuado para tareas de resumen, extraccion de informacion y clasificacion donde la precision extrema no es critica.
- Servicio de chat multimodal con razonamiento opcional: activar o desactivar el modo thinking segun la aplicacion (respuestas rapidas con `enable_thinking:false`, o respuestas con cadena de razonamiento en consultas complejas).
- Aceleracion de generacion en servidores H200 u H100: emplear la cabeza MTP con decodificacion especulativa para obtener hasta 1,66x de velocidad en Q4_K_M (90 tok/s en modo estandar en H200), util en cargas de alto throughput.
- Analisis documental con imagenes (capturas, diagramas, formularios): el modelo acepta imagen y texto, por lo que se puede integrar en pipelines de tramitacion o revision visual asistida.
- Evaluacion comparativa de cuantizaciones: las metricas KL publicadas (WikiText-2, held-out y chat) permiten a un equipo de infraestructura decidir cuantizacion minima aceptable para su presupuesto de VRAM y de calidad.
- Integracion en aplicaciones con `llama-server` compatible con API de endpoints: el tag `endpoints_compatible` y el uso de `--jinja` permiten exponer el modelo detras de una API tipo chat completions para clientes estándar.

## Benchmarks y rendimiento

El autor no publica tablas de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Publica, en cambio, metricas de fidelidad de cuantizacion (KL divergence) y rendimiento de decodificacion con MTP.

| Cuantizacion | Tamano | WikiText-2 KL | Held-out KL | Chat KL |
|---|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 0,001067 | 0,002304 |
| Q6_K | 24,168 GB | 0,001277 | 0,002040 | 0,002421 |
| Q5_K_M | 19,869 GB | 0,003144 | 0,006067 | 0,006818 |
| Q4_K_M | 16,564 GB | 0,007451 | 0,018714 | 0,014151 |
| Q4_K_S | 15,342 GB | 0,011513 | 0,027577 | 0,017392 |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 0,032699 | 0,032862 |
| Q3_K_M | 13,142 GB | 0,024496 | 0,061258 | 0,035113 |
| IQ3_M | 12,595 GB | 0,027598 | 0,066934 | 0,039330 |
| IQ3_S | 12,041 GB | 0,034623 | 0,080145 | 0,049603 |
| Q2_K | 9,949 GB | 0,083321 | 0,182746 | 0,106677 |
| IQ2_S | 8,423 GB | 0,149495 | 0,265675 | 0,219568 |
| IQ2_XS | 7,626 GB | 0,208699 | 0,356363 | 0,341042 |
| IQ2_XXS | 7,206 GB | 0,252642 | 0,422744 | 0,416447 |
| IQ1_M | 6,729 GB | 0,347792 | 0,524734 | 0,459252 |
| IQ1_S | 6,192 GB | 0,507723 | 0,706863 | 0,752243 |

Notas del autor sobre la tabla: los cuantizados por debajo de 4,5 bpw estan marcados con asterisco como orientados a entornos con memoria limitada; las filas con daga tienen solapamiento entre el texto de calibracion y el texto de prueba de chat, por lo que deben compararse en WikiText-2 y held-out. Los datos completos estan en BENCHMARKS.md del repositorio.

Rendimiento de decodificacion: en NVIDIA H200, Q4_K_M alcanza 90 tok/s en decodificacion estandar y 1,66x mas rapido con MTP activado.

## Requisitos de hardware

- Tabla de memoria publicada por el autor (cuantizacion con menor KL medio que cabe junto a su KV cache, el proyector de imagen y 1 GB de buffers):

| Memoria | Fichero | Contexto |
|---|---|---:|
| 12 GB | IQ2_XS (7,6 GB) | 32K |
| 16 GB | IQ3_S (12,0 GB) | 32K |
| 24 GB | Q5_K_M (19,9 GB) | 32K |
| 32 GB | Q6_K (24,2 GB) | 64K |
| 48 GB o mas | Q8_0 (29,0 GB) | 256K |

- GPU de consumo: si cabe en tarjetas de 24 GB (por ejemplo RTX 4090) con Q5_K_M y contexto de 32K; en tarjetas de 12 GB o 16 GB, usar IQ2_XS o IQ3_S.
- GPU de datacenter: el autor reporta mediciones en NVIDIA H200; Q4_K_M a 90 tok/s en modo estandar y con MTP hasta 1,66x.
- Opciones de despliegue: llama.cpp b12343 o superior (CUDA, Metal o CPU); MTP requiere b13589 o superior; llama-server con `--jinja` y `-ngl 99` en el ejemplo del autor; se puede omitir el proyector multimodal con `--no-mmproj`; el repo esta marcado como `endpoints_compatible`.
- Latencia y throughput: unica cifra oficial es la del H200 (90 tok/s Q4_K_M); para otros modelos de GPU no hay datos en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion |
|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-GGUF | ~27B (26.895.998.464) | hasta 256K segun cuantizacion | Apache 2.0 | GGUF en HF (quantizados de 6,2 a 29 GB) |
| Qwen/Qwen3.8-27B (modelo base) | ~27B (segun metadatos del derivado) | no disponible | Apache 2.0 (heredada) | Pesos originales en HF |
| Otros cuantizados GGUF de Qwen3.8-27B | no disponible | no disponible | no disponible | no disponible en la informacion suministrada |

La comparativa detallada con terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni limites por idioma distintos del soporte declarado (ingles y coreano); cualquier uso en castellano requerira evaluacion propia.
- Riesgo de alucinacion no cuantificado en el repositorio; se recomienda validacion humana en usos de produccion.
- La decodificacion con MTP puede producir salidas greedy distintas a la decodificacion estandar, por lo que no es adecuada si se requiere reproducibilidad bit a bit entre modos.
- Los cuantizados por debajo de 4,5 bpw (marcados con asterisco) presentan KL altos en relacion con Q5_K_M o superiores; descartarlos si la tarea es sensible a errores finos.
- Las filas marcadas con daga en la tabla de calidad usan solapamiento entre calibracion y prueba de chat, por lo que sus valores en la columna Chat no son comparables estrictamente.
- El paquete GGUF depende de versiones concretas de llama.cpp (b12343 para cuantizados generales, b13589 para MTP); usar versiones anteriores puede no soportar MTP o la plantilla de chat Jinja.
- El repo pesa 205,9 GB en total; la descarga individual de un cuantizado suele ser mas manejable, pero conviene planificar el almacenamiento.
- La licencia Apache 2.0 aplicada es la del paquete derivado; el cumplimiento con el modelo base Qwen/Qwen3.8-27B requiere revisar tambien la licencia y condiciones del repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guía de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.8-27b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio (enlace relativo en la model card)
- Recursos gráficos del autor: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
