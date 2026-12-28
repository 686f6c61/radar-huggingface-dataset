# Xylolabs/flint-v1.1-GGUF

## Resumen

Flint v1.1 GGUF es la version cuantizada en formato GGUF del modelo Recursive Flint 1.1, un transformer decoder-only de arquitectura mixture-of-experts (MoE) desarrollado por Recursive y pensado para agentes de programacion. La cuantizacion la ha realizado Xylolabs, que publica variantes desde Q2_K hasta Q8_0 acompanadas de un imatrix propio (`flint-v1.1.imatrix`), orientadas a ejecucion con llama.cpp.

El modelo base cuenta con 39.8 mil millones de parametros totales y aproximadamente 2.5 mil millones activos por token, con una configuracion de contexto documentada de 262.144 tokens. Esta disenado para investigar codigos base, corregir errores, implementar funcionalidades y escribir pruebas, con soporte de razonamiento y uso de herramientas en multiples turnos.

Su relevancia actual radica en que consigue mantener la precision bajo cuantizacion de 4 bits: segun la documentacion del modelo base, la cuantizacion NVFP4 simulada reduce la tasa de resolucion solo 1.2 puntos (92.0% a 90.8%), frente a los 3.4 puntos de la version anterior Flint. Esto hace viable ejecutar un MoE de 39.8B en GPU de consumo con cuantizaciones Q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only mixture-of-experts (MoE) |
| Parametros totales | 39.785.287.456 (39.8B) |
| Parametros activos | Aproximadamente 2.5B por token (incluye cabeza de salida) |
| Longitud de contexto | 262.144 tokens documentados en el modelo base; 32K configurados en los ejemplos de ejecucion de la cuantizacion |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 |

Detalles arquitectonicos adicionales del modelo base:

| Propiedad | Valor |
|---|---|
| Capas | 49 (2 densas seguidas de 47 MoE) |
| Atencion | 35 capas de ventana deslizante y 14 de atencion completa |
| Ventana deslizante | 513 tokens (token actual y 512 precedentes) |
| Cabezas de atencion | 32 query heads y 4 key/value heads, dimension de cabeza 128 |
| Normalizacion | QK RMSNorm por cabeza y attention sinks aprendidos |
| Codificacion posicional | RoPE en capas de ventana deslizante; sin codificacion posicional en capas de atencion completa |
| Expertos por capa MoE | 256 expertos enrutados, 6 seleccionados por token, mas un experto compartido siempre activo |
| Vocabulario | 150.144 tokens |
| Entrada / salida | Texto / texto |
| Corte de conocimiento | Junio de 2026 |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer MoE decoder-only con 49 capas: dos capas densas iniciales seguidas de 47 capas MoE. Cada capa MoE contiene 256 expertos enrutados, de los cuales se seleccionan 6 por token, mas un experto compartido siempre activo. La atencion combina 35 capas de ventana deslizante de 513 tokens con 14 capas de atencion completa, estas ultimas sin codificacion posicional, lo que permite extender el contexto sin penalizacion posicional en el rango completo. La atencion usa 32 cabezas de consulta y 4 cabezas clave/valor con dimension de cabeza 128, QK RMSNorm por cabeza y attention sinks aprendidos.

El modelo esta optimizado para agentes de programacion: investigacion de codigos base, correccion de errores, implementacion de funcionalidades y generacion de pruebas. La documentacion del modelo base menciona mejora en generalizacion entre arneses (harnesses) de agentes de codigo y reduccion de errores de llamada a herramientas. Respecto a los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO), no se dispone de informacion en la documentacion proporcionada.

La version GGUF incluye cuantizaciones con imatrix (`flint-v1.1.imatrix`, 450.767 MB) para mejorar la fidelidad de la cuantizacion. La model card advierte de que pequenas diferencias numericas en la referencia BF16 pueden alterar el enrutado de expertos y aumentar la divergencia KL.

## Capacidades

- Generacion de texto y razonamiento en entornos de programacion.
- Agentes de codigo multi-turno: investigacion de repositorios, correccion de bugs, implementacion de features y escritura de tests.
- Uso de herramientas (tool calling / function calling) con generalizacion entre arneses: Pi, Mini-SWE-Agent, Claude Code, Cline y Codex.
- Razonamiento multi-paso orientado a tareas agenticas.
- Generacion y edicion de codigo orientada a SWE-bench y Terminal-Bench.
- Seguimiento de instrucciones (IFEval: 96.2%).
- Capacidad de busqueda amplia (WideSearch: 66.6 Item F1).
- Solo texto: no hay vision ni audio documentados.
- Modo de razonamiento disponible (no se detalla el formato de etiquetas).
- Idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- **Agente de correccion de bugs en CI**: usar el modelo como agente que reproduce un fallo, inspecciona el codigo y aplica un parche. Su puntuacion de 76.6% en SWE-bench Verified y el entrenamiento para arneses como mini-swe-agent lo hacen adecuado para pipelines automaticos de reparacion.
- **Generacion de codigo en produccion con tool calling**: puede integrarse detras de un orquestador que exponga herramientas (lectura de ficheros, ejecucion de comandos, busqueda) gracias al uso fiable de herramientas con tasa de errores de llamada inferior al 0.4% en los arneses evaluados.
- **Investigacion de codigos base de gran tamano**: con un contexto documentado de 262.144 tokens en el modelo base (32K configurados en los ejemplos de llama.cpp), puede analizar repositorios completos o ficheros extensos en una sola sesion.
- **Asistente de revision de codigo en pull requests**: razonamiento multi-paso y generacion de pruebas permiten automatizar revisiones que proponen cambios y anaden tests de regresion.
- **Ejecucion local en desarrollador individual**: la variante Q4_K_M (24.167 GB) cabe en una GPU de 32 GB con contexto de 32K, lo que permite desplegar el agente en una estacion de trabajo sin servidor externo.
- **Servicios de agentes con multiples arneses**: la generalizacion entre Pi, Codex, Claude Code y Cline reduce el ajuste por arnes cuando el mismo modelo se desplega detras de distintas herramientas de desarrollo.
- **Despliegue en Apple Silicon**: las cuantizaciones GGUF permiten ejecucion con llama.cpp en macOS con memoria unificada; la variante Q2_K (14.650 GB) es la opcion mas ligera.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (temperature 1.0, top-p 0.95, top-k 20; media pass@1 sobre 5 intentos cuando indica):

| Benchmark | Resultado |
|---|---:|
| SWE-bench Verified | 76.6% |
| SWE-bench Pro v2 | 91.5% |
| Terminal-Bench 2.1 | 64.5% |
| MCP-Atlas (filtrado) | 66.8% |
| WideSearch (Item F1) | 66.6% |
| IFEval | 96.2% |

Generalizacion de tool calling en seis arneses de codigo (200 tareas cada uno, intento unico): tasas de resolucion del 91.0% al 93.5% con errores de llamada no ejecutables iguales o inferiores al 0.4%.

Robustez a cuantizacion: la cuantizacion NVFP4 de 4 bits (simulada en BF16) reduce la tasa de resolucion 1.2 puntos en Flint 1.1 (92.0% a 90.8%) frente a 3.4 puntos en Flint (81.6% a 78.2%), con errores de tool call practicamente nulos (0.1% BF16, 0.0% en 4 bits).

Fidelidad de las cuantizaciones GGUF frente a BF16 (KL y Top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 14.650 GB | 2.715807 | 45.20% | 2.745751 | 49.03% | 4.443271 | 25.90% |
| Q3_K_M | 19.100 GB | 1.049115 | 68.20% | 0.844621 | 75.93% | 0.943493 | 70.16% |
| IQ4_XS | 21.325 GB | 0.891303 | 69.93% | 0.706253 | 76.29% | 0.848865 | 70.01% |
| Q4_K_S | 22.688 GB | 0.753238 | 74.93% | 0.619480 | 79.66% | 0.705433 | 76.00% |
| Q4_K_M | 24.167 GB | 0.712905 | 75.63% | 0.571636 | 80.91% | 0.648530 | 77.75% |
| Q5_K_M | 28.314 GB | 0.477939 | 81.15% | 0.378760 | 85.23% | 0.435723 | 83.23% |
| Q6_K | 32.721 GB | 0.384132 | 83.73% | 0.286282 | 87.09% | 0.372698 | 85.42% |
| Q8_0 | 42.350 GB | 0.267400 | 87.51% | 0.212938 | 89.90% | 0.280755 | 88.14% |

## Requisitos de hardware

Orientaciones publicadas por el autor para memoria y contexto (32K en todos los casos):

| Memoria | Fichero | Contexto |
|---|---|---:|
| 24 GB | `flint-v1.1-Q2_K.gguf` (14.650 GB) | 32K |
| 32 GB | `flint-v1.1-Q4_K_M.gguf` (24.167 GB) | 32K |
| 48 GB | `flint-v1.1-Q6_K.gguf` (32.721 GB) | 32K |
| 80 GB | `flint-v1.1-Q8_0.gguf` (42.350 GB) | 32K |

- VRAM estimada para inferencia: entre 14.650 GB (Q2_K) y 42.350 GB (Q8_0) solo para los pesos, mas la cache KV y overhead.
- Cabe en GPU de consumo: Q2_K y Q3_K_M en tarjetas de 24 GB (por ejemplo RTX 4090) y Q4_K_M en tarjetas de 32 GB; Q5_K_M en 48 GB; Q8_0 en 80 GB (A100/H100).
- Opciones de despliegue: llama.cpp (recomendado, con `--jinja`), Ollama y otros frontales que consuman GGUF; el modelo base incluye un kit de servicio SGLang para BF16.
- Ejemplo de ejecucion: `llama-cli -hf Xylolabs/flint-v1.1-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un MoE con aproximadamente 2.5B parametros activos, el coste por token depende del enrutado y no solo del tamano total.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables de la misma categoria. La documentacion solo compara Flint 1.1 con la version anterior Flint en robustez a cuantizacion:

| Aspecto | Flint 1.1 | Flint |
|---|---:|---:|
| Resolucion media en seis arneses (BF16) | 92.0% | 81.6% |
| Resolucion media en seis arneses (4 bits NVFP4 simulado) | 90.8% | 78.2% |
| Degradacion por cuantizacion 4 bits | 1.2 puntos | 3.4 puntos |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; como modelo de generacion de texto, aplicar validacion en tareas agenticas y en cambios de codigo automatico.
- La model card advierte de que pequenas diferencias numericas en la referencia BF16 pueden cambiar el enrutado de expertos y aumentar el KL; el rendimiento puede variar entre cuantizaciones.
- Contexto: el modelo base documenta 262.144 tokens, pero los ejemplos de llama.cpp usan 32K y el author recomienda ese valor en la tabla de hardware; el contexto efectivo dependerá de la configuracion de despliegue.
- Idiomas soportados: no disponible; no se garantiza calidad multilingue fuera del ingles.
- Restricciones de licencia: Apache 2.0, permite uso comercial; consultar los ficheros LICENSE y NOTICE del repositorio.
- El repo ocupa 205.8 GB por incluir todas las cuantizaciones; descargar solo el fichero deseado.
- Al ser un modelo cuantizado (GGUF), no incluye pesos BF16; para fine-tuning o serving con precisión completa se debe usar el repositorio del modelo base RecursiveSI/flint-v1.1.

## Enlaces

- Hugging Face (version GGUF): https://huggingface.co/Xylolabs/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organizacion del autor del modelo base: https://huggingface.co/RecursiveSI
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/flint-v1.1-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
