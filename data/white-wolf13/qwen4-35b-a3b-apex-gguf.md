# White-Wolf13/Qwen4-35B-A3B-APEX-GGUF

## Resumen

Qwen4-35B-A3B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B, publicado por el usuario White-Wolf13 bajo la metodologia APEX-I de cuantizacion guiada por matriz de importancia. El modelo base es un MoE disperso de Qwen con arquitectura `qwen4exp`, 35B parametros nominales y aproximadamente 3B parametros activos por token, disenado para generacion de texto conversacional y razonamiento con una ventana de contexto nativa de 1.048.576 tokens. Esta ficha describe la coleccion cuantizada, no el modelo original.

La relevancia de esta publicacion radica en su estrategia de cuantizacion: en lugar de una rejilla uniforme de bits, aplica perfiles de precision por tensor ajustados manualmente y guiados por una matriz de importancia calculada sobre un corpus de calibracion de 197 fragmentos y 3,2 millones de tokens (predominantemente ingles, con algo de polaco). Ademas, elimina la capa de prediccion multi-token (MTP) del modelo base para reducir tamano y simplificar el despliegue en llama.cpp.

La coleccion ofrece seis variantes (PRO, QUALITY, BALANCED, COMPACT, MINI y NANO) con tamanos entre 25,56 GiB y 38,66 GiB, lo que permite desplegar el modelo en configuraciones que van desde una GPU de 48 GB con todo en VRAM hasta un split hibrido con unos 3 GB de VRAM y el resto en RAM/SSD. El repo ocupa 196,2 GB en total. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso `qwen4exp` con 40 capas hibridas en patron 3:1 (30 capas de atencion lineal con compuerta + 10 capas de atencion completa), 256 expertos enrutados (top-8 activos) mas un experto compartido, residual de hiperconexion de 4 flujos, indexador QSA y tabla PLE de n-gramas por capa |
| Parametros totales | 55.518.065.792 (segun safetensors del modelo base); nominalmente 35B con ~3B activos |
| Parametros activos | Aproximadamente 3B por token (top-8 de 256 expertos enrutados mas experto compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | GGUF con perfiles por tensor: IQ4_NL, Q5_0, Q5_1, Q8_0, BF16 segun la variante; BPW medio entre 3,89 y 5,89 |
| Idiomas soportados | Ingles, multilingue, polaco (segun metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Variantes disponibles:

| Build | Tamano | BPW medio | Expertos enrutados | Tabla PLE | Todo en GPU |
|---|---|---|---|---|---|
| PRO | 38,66 GiB | 5,89 | 21,7 GiB | 14,3 GiB | 48 GB VRAM |
| QUALITY | 33,53 GiB | 5,11 | 17,9 GiB | 13,1 GiB | 40 GB VRAM |
| BALANCED | 30,15 GiB | 4,59 | 16,9 GiB | 10,7 GiB | 40 GB VRAM (marginal en 32 GB) |
| COMPACT | 28,31 GiB | 4,31 | 15,0 GiB | 10,7 GiB | 32 GB VRAM |
| MINI | 26,56 GiB | 4,04 | 13,3 GiB | 10,7 GiB | 32 GB VRAM |
| NANO | 25,56 GiB | 3,89 | 12,3 GiB | 10,7 GiB | 32 GB VRAM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE dispersa con 40 capas hibridas organizadas en un patron 3:1: treinta capas de atencion lineal con compuerta y diez capas de atencion completa. Cada capa contiene 256 expertos enrutados con activacion top-8 mas un experto compartido, junto con un diseno residual de hiperconexion de cuatro flujos, un indexador QSA y una tabla de embeddings por capa (PLE) de n-gramas con 248.320 entradas de vocabulario. La masa cuantizada esta dominada por los expertos enrutados (~56%) y la tabla PLE (~36%), lo que hace muy eficaz el offloading de expertos a RAM del sistema.

Esta publicacion no modifica el modelo base: no hay fine-tuning ni merges. Cada build es una unica pasada de cuantizacion sobre un maestro BF16 convertido desde el checkpoint oficial. La innovacion tecnica de la coleccion es el perfil APEX-I: cuantizacion guiada por matriz de importancia sobre un corpus de calibracion de 197 fragmentos y 3,2M tokens (ingles con algo de polaco), con proteccion de estructura critica. Los routers MoE, todas las escalas de normalizacion y la dinamica SSM de la atencion lineal permanecen a precision completa en todos los builds; el tronco de hiperconexion se mantiene en Q8_0; las proyecciones del indexador QSA y las claves/valores de la PLE permanecen en BF16. Ademas, todas las variantes eliminan la capa MTP nativa del modelo base y operan con prediccion estandar de un solo token, cargando como la arquitectura vanilla en llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens nativos.
- Razonamiento con conmutador de esfuerzo de razonamiento embebido en la plantilla de chat del GGUF (etiquetas think gestionadas por llama.cpp).
- Capacidades multilingues segun metadatos: ingles, multilingue y polaco.
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (no verificado en la model card de la cuantizacion).
- Razonamiento multi-paso y uso como agente, sujeto a las capacidades del modelo base.
- Generacion de codigo y matematicas, heredadas del modelo base (sin benchmarks publicados en esta ficha).
- Despliegue eficiente mediante split hibrido: parte no-experta en GPU y expertos enrutados en RAM del sistema.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 16 GB: usando el split hibrido con `-ot "exps=CPU"` y la variante NANO, el modelo corre con unos 3 GB de VRAM y 23 GiB de RAM/SSD, adecuado para prototipado local de asistentes conversacionales.
- Servicio de chat con contexto largo: la ventana nativa de 1M tokens permite procesar documentos extensos o historiales de conversacion muy largos; a 81k tokens el coste de KV cache es de aproximadamente 2,0 GiB en bf16, lo que hace viable el analisis de contratos o informes completos.
- Inferencia en servidores con GPU de 48 GB: la variante PRO cabe completamente en VRAM y ofrece la mayor fidelidad de cuantizacion (5,89 BPW) para tareas de razonamiento y generacion sensible a la precision.
- Pipelines de generacion de codigo en produccion: el soporte de tool calling del modelo base permite integrarlo en flujos de CI/CD y asistentes de IDE, con la variante BALANCED como equilibrio entre calidad y huella de memoria.
- Procesamiento multilingue ingles-polaco: el corpus de calibracion incluye polaco y los metadatos declaran soporte de este idioma, lo que lo hace adecuado para tareas de traduccion o atencion al cliente en ese par de idiomas.
- Investigacion sobre cuantizacion MoE: la coleccion sirve como referencia para estudiar el impacto de perfiles por tensor y offloading de expertos en calidad y latencia, con seis puntos de operacion comparables.
- Despliegue en entornos con RAM abundante pero VRAM limitada: gracias a que los expertos enrutados representan ~56% de la masa cuantizada, un servidor con 32-64 GiB de RAM y una GPU modesta puede servir el modelo con mmap y cache del sistema operativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo proporciona mediciones de memoria: 2,9 GiB de VRAM para BALANCED a 8k contexto con `--lazy-mode auto`, y aproximadamente 5,4 GiB para PRO a 81k contexto. No hay datos de MMLU, HumanEval, GSM8K ni latencia/throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~3 GB (split hibrido con expertos en RAM) hasta 48 GB (PRO completo en GPU).
- KV cache: aproximadamente 25 MiB por cada 1k tokens en bf16, es decir, ~2,0 GiB a 81k tokens, mas ~0,8 GiB de buffers de computo para lotes grandes.
- GPU recomendadas: A100 40/80 GB o H100 para las variantes PRO/QUALITY completas en VRAM; RTX 4090 (24 GB) para configuracion hibrida con PLE residente; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para split hibrido con expertos en RAM.
- Cabe en GPU de consumo: si, con split hibrido. La variante NANO con `--lazy-mode off` y `-ngl 99` requiere 13,3 GiB para la parte no-experta, viable en 16 GB.
- Opciones de despliegue: llama.cpp (requiere build con soporte de arquitectura `qwen4exp`, master actual de ggml-org/llama.cpp). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. La model card advierte que para velocidad completa los expertos deben caber en RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-APEX-GGUF (esta ficha) | 55,5B totales | ~3B | 1.048.576 | Apache-2.0 | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales | ~3B | 1.048.576 | Apache-2.0 | safetensors/BF16 |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre variantes ni frente a otras cuantizaciones del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: las variantes de menor BPW (NANO, MINI) pueden degradar la calidad respecto al BF16 original; no hay evaluaciones publicadas que cuantifiquen esa perdida.
- Eliminacion de MTP: todas las variantes renuncian a la prediccion multi-token, lo que puede reducir el throughput respecto al modelo base con MTP habilitado.
- Corpus de calibracion limitado: 197 fragmentos y 3,2M tokens, predominantemente en ingles con algo de polaco; el rendimiento en otros idiomas puede ser inferior.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta publicacion.
- Sesgos: no documentados en la model card; se heredan los del modelo base Qwen4-35B-A3B.
- Dependencia de llama.cpp con soporte `qwen4exp`: sin esa version del runtime el modelo no carga.
- Repo de 196,2 GB: requiere espacio en disco considerable para descargar todas las variantes.
- Cero descargas y likes en el momento de la ficha: sin validacion comunitaria.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El split hibrido depende de que los expertos quepan en RAM para rendimiento aceptable; con paginacion desde SSD la latencia puede degradarse notablemente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/White-Wolf13/Qwen4-35B-A3B-APEX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Metodologia apex-quant: https://github.com/mudler/apex-quant
- llama.cpp (soporte qwen4exp): https://github.com/ggml-org/llama.cpp
