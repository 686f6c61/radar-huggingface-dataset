# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es la conversion a formato GGUF para llama.cpp del modelo de texto Qwen/Qwen3.6-27B, publicada por Xylolabs. Incluye el modelo lingüistico y dos proyectores de vision opcionales que se cargan mediante el flag `--mmproj`, lo que permite procesar imagenes ademas de texto. El repo ofrece un abanico amplio de cuantizaciones (desde IQ1_S de 7,15 GB hasta Q8_0 de 28,6 GB) con metricas de fidelidad frente a los pesos BF16 de referencia, lo que facilita elegir el equilibrio entre consumo de memoria y precision.

El modelo base tiene 26.895.998.464 parametros (27B, denso) y una ventana de contexto de 128K, segun la tabla de hardware de la model card. La relevancia de esta ficha radica en que permite ejecutar un modelo de 27B en GPUs de consumo (24 GB con Q4_K_M) y en estaciones de trabajo (48 GB con Q8_0 a 128K de contexto), con soporte de tool calling, modo de razonamiento y etiquetas think, ademas de vision mediante proyectores dedicados.

La licencia es Apache 2.0, heredada del modelo base, por lo que es apta para uso comercial. Los idiomas declarados son ingles y coreano; el resto de coberturas linguisticas no esta documentado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Qwen3.6-27B (detalles internos de capas no disponibles); cuantizacion GGUF para llama.cpp |
| Parametros totales | 26.895.998.464 (27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K (segun tabla de hardware de la model card; 32K sugeridos para Q4_K_M y Q6_K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Qwen/Qwen3.6-27B realizada por Xylolabs sobre los pesos BF16 de referencia. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, etc.), pero si indica dos elementos operativos: la existencia de etiquetas think para el modo de razonamiento (desactivables con `--reasoning off`) y la inclusion de dos proyectores de vision opcionales empaquetados junto al modelo de texto. El fichero Q4_K_M no incluye la capa MTP.

Sobre el proceso de cuantizacion, la model card informa de que la build de Q8_0 se reconstruyo el 2026-12-07 usando OBS/GPTQ por bloques (`block OBS/GPTQ`), y que los ficheros incorporan una matriz de importancia (`imatrix`, segun las etiquetas del repo Hub). No se reportan datos sobre el corpus de entrenamiento del modelo base, su numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; todos esos datos figuran como no disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, con pipeline `text-generation` y tag `conversational`.
- Modo de razonamiento controlable mediante plantillas con etiquetas think; puede desactivarse con `--reasoning off` en `llama-cli`.
- Vision opcional: la model card indica que se pueden cargar dos proyectores de vision (`--mmproj`) con los ficheros Q8_0 o Q6_K para procesar imagenes.
- Soporte para agentes y tool calling: la model card incluye instrucciones especificas para lanzar el modelo desde un agente de codigo.
- Compatibilidad con `endpoints_compatible`, es decir, puede servirse detras de endpoints compatibles con la API de OpenAI via llama.cpp.
- Ejecucion local en llama.cpp b12343 o superior, con soporte de plantillas Jinja (`--jinja`).
- No se documentan capacidades de audio, generacion de codigo especializada ni matematicas en la informacion disponible.

## Casos de uso

- **Asistente conversacional local multilingue (ingles/coreano)**: el modelo puede gestionar dialogos multi-turno con 32K de contexto usando Q4_K_M en 24 GB de VRAM, o hasta 128K con Q8_0 en 48 GB, sin depender de APIs externas.
- **Agente de codigo en estacion de trabajo**: segun la propia model card, se ofrece como modelo para agentes de codigo en llama.cpp; su soporte de tool calling y plantillas Jinja permite integrarlo en flujos de edicion y ejecucion de comandos.
- **Pipeline de analisis de imagenes con proyector de vision**: cargando el fichero Q6_K o Q8_0 junto al `--mmproj` correspondiente, se habilitan tareas de descripcion o pregunta-respuesta sobre imagenes en local.
- **Servidor de inferencia autoalojado con API compatible OpenAI**: gracias a la etiqueta `endpoints_compatible` y al ecosistema llama.cpp, puede exponerse detras de un endpoint para sustituir llamadas a modelos en la nube en aplicaciones internas.
- **Despliegue en entornos con VRAM limitada**: las cuantizaciones IQ3_S (12,4 GB) o Q4_K_S (15,6 GB) permiten ejecutar un modelo de 27B en GPUs de consumo como la RTX 4090 (24 GB) o incluso en configuraciones de 12-16 GB sacrificando precision (top-1 del 89-94% segun la tabla de accuracy).
- **Evaluacion de cuantizaciones en laboratorio**: la model card publica metricas de KL y top-1 frente a BF16 para 15 cuantizaciones, utiles para investigar el impacto de la cuantizacion en fidelidad y decidir el compromiso tamano/precision.
- **Modo de razonamiento desactivable en produccion**: al poder desactivar el modo think con `--reasoning off`, se reduce la latencia en tareas que no requieren cadena de razonamiento.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K), pero si una tabla de fidelidad frente a los pesos BF16 de referencia:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,596 GB | 0,002932 | 98,770% | 0,000940 | 98,873% |
| Q6_K | 22,431 GB | 0,005024 | 97,873% | 0,002893 | 97,833% |
| Q5_K_M | 19,219 GB | 0,008608 | 96,941% | 0,006594 | 97,157% |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569% | 0,019468 | 95,510% |
| IQ4_NL | 15,802 GB | 0,025565 | 94,093% | 0,029174 | 94,176% |
| Q4_K_S | 15,586 GB | 0,025950 | 94,343% | 0,028311 | 94,618% |
| Q3_K_M | 13,301 GB | 0,064062 | 89,877% | 0,082064 | 90,137% |
| IQ3_S | 12,419 GB | 0,071541 | 89,892% | 0,092404 | 89,461% |
| IQ3_XXS | 11,186 GB | 0,104523 | 86,946% | 0,138226 | 87,020% |
| Q2_K | 10,712 GB | 0,157420 | 83,627% | 0,214781 | 82,990% |
| IQ2_M | 10,005 GB | 0,175375 | 83,074% | 0,228335 | 82,167% |
| IQ2_S | 9,363 GB | 0,262097 | 79,549% | 0,301953 | 79,922% |
| IQ2_XXS | 8,433 GB | 0,338402 | 75,951% | 0,401169 | 75,667% |
| IQ1_M | 7,631 GB | 0,636677 | 66,853% | 0,692522 | 68,480% |
| IQ1_S | 7,150 GB | 0,883643 | 61,284% | 0,920365 | 62,529% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: entre 7,15 GB (IQ1_S) y 28,6 GB (Q8_0) de pesos, segun cuantizacion. La tabla de la model card sugiere Q4_K_M (16,8 GB) para 24 GB de memoria a 32K de contexto, Q6_K (22,4 GB) para 32 GB a 32K y Q8_0 (28,6 GB) para 48 GB a 128K.
- **GPU recomendadas**: RTX 4090 (24 GB) con Q4_K_M o cuantizaciones inferiores; GPUs de estacion de trabajo o datacenter con 32 GB o mas (A100, H100, o RTX 6000 Ada/L40S con 48 GB) para Q6_K y Q8_0 con contextos largos.
- **Cabe en GPU de consumo**: si, en RTX 4090 (24 GB) y tarjetas equivalentes con Q4_K_M o cuantizaciones IQ3/IQ4; cuantizaciones de 12-16 GB podrian caber en GPUs de 16 GB en configuraciones ajustadas.
- **Opciones de despliegue**: llama.cpp (b12343 o superior) con `llama-cli`, servidor compatible con OpenAI para endpoints, y `llama-cpp-python` para integracion en aplicaciones. No se documentan opciones de despliegue nativas en vLLM, TGI u Ollama en la informacion disponible.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-GGUF | 27B denso | 128K | Apache 2.0 | GGUF (15 cuantizaciones) | Incluye proyectores de vision y metricas KL/top-1 por cuantizacion |
| Qwen/Qwen3.6-27B | 27B | no disponible | Apache 2.0 (heredada) | BF16 originales | Modelo base del que se deriva esta cuantizacion |
| Alternativas de 27B GGUF de otros autores | no disponible | no disponible | no disponible | GGUF | No se dispone de datos de terceros en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros autores para realizar una tabla cuantitativa adicional. El unico punto de comparacion disponible es el propio modelo base Qwen/Qwen3.6-27B, del que esta ficha es una cuantizacion.

## Limitaciones y advertencias

- Los idiomas declarados son solo ingles y coreano; el rendimiento en castellano u otros idiomas no esta documentado, por lo que su uso en esos idiomas debe validarse empiricamente.
- La arquitectura, el corpus de entrenamiento y las etapas de alineacion (RLHF/DPO) del modelo base no estan documentadas en la info disponible, lo que limita evaluar sesgos con rigor.
- Riesgo de alucinacion: no hay datos de evaluacion especificos; como todo modelo generativo denso, puede producir contenido incorrecto.
- Las cuantizaciones de baja precision degradan notablemente la fidelidad: IQ3_XXS queda en 86,9% top-1 y IQ1_S en 61,3% top-1 frente a BF16; no son recomendables para tareas sensibles a precision.
- El fichero Q4_K_M no incluye capa MTP (multi-token prediction), por lo que las ventajas de decodificacion de esa capa no estan disponibles en esa cuantizacion.
- La vision requiere explicitamente el fichero Q6_K o Q8_0 junto con un proyector `--mmproj`; no esta disponible en todas las cuantizaciones.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen/Qwen3.6-27B por si existieran condiciones adicionales.
- La model card no indica datos de evaluacion de seguridad (jailbreaks, contenido danino, sesgos de genero o etnia); estas dimensiones deben evaluarse antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-gguf/
- Llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp b12343: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Repositorio de Xylolabs (proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md del repo: ./BENCHMARKS.md
- Logo Xylolabs oscuro: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
- Logo Xylolabs claro: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
