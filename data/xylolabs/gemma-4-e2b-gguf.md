# Xylolabs/gemma-4-E2B-GGUF

## Resumen

`Xylolabs/gemma-4-E2B-GGUF` es una coleccion de cuantizaciones en formato GGUF del modelo base `google/gemma-4-E2B`, publicado por Xylolabs para su uso con `llama.cpp`. El modelo original es un transformer multimodal de Google DeepMind, el miembro mas pequeno de la familia Gemma 4, disenado para ejecucion en dispositivo con soporte de texto, imagen y audio.

La relevancia de esta ficha reside en que ofrece el modelo en 18 niveles de cuantizacion (desde Q8_0 hasta IQ1_S) con matrices de importancia (imatrix) y proyectores multimodales cuantizados, lo que permite desplegar un modelo de 4.647.450.147 parametros en GPUs de 8 GB o en Apple Silicon con contextos de hasta 32K tokens. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

El repositorio incluye datos de divergencia KL frente a BF16 en WikiText-2, texto coreano reservado y continuaciones del propio modelo, lo que permite elegir el nivel de cuantizacion segun el compromiso entre tamano y fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4; variante E2B) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K tokens en el modelo base; hasta 32K en GPUs de 8 GB segun el autor de la cuantizacion |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles y coreano (etiquetas del repo); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyectores multimodales Q8_0 y BF16) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B` pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La variante E2B esta optimizada para ejecucion en dispositivo (portatiles y moviles) y procesa texto, imagen con relacion de aspecto y resolucion variables, video y audio (el audio es nativo en E2B, E4B y 12B). Todos los modelos de la familia incorporan modos de razonamiento configurables.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion de Xylolabs emplea matrices de importancia (`gemma-4-E2B.imatrix`) y ofrece proyectores multimodales en Q8_0 y BF16 para `llama-mtmd-cli`. El modelo base no incluye plantilla de chat, por lo que el autor indica anadir una plantilla Jinja que repita el prompt.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Procesamiento multimodal: texto, imagen (relacion de aspecto y resolucion variables), video y audio (audio nativo en E2B).
- Generacion de codigo y tareas de matematicas segun la descripcion de la familia Gemma 4.
- Soporte multilingue declarado en mas de 140 idiomas en el modelo base; el repositorio etiqueta ingles y coreano.
- Ejecucion local en `llama.cpp` con decodificacion en GPU (`-ngl 99`) y contexto configurable.
- Compatibilidad con endpoints y flujos de agentes de codigo mediante instrucciones de inicio rapido.

## Casos de uso

- Asistente local en portatil o movil: el modelo cabe en GPUs de 8 GB o Apple Silicon con hasta 32K de contexto, lo que permite ejecutar un asistente conversacional sin conexion con cuantizaciones Q4_K_M (3,426 GB) o Q8_0 (4,958 GB).
- Procesamiento de imagenes en dispositivo: mediante `llama-mtmd-cli` y el proyector `mmproj-gemma-4-E2B-Q8_0.gguf` (0,56 GB) se pueden describir o analizar imagenes localmente sin enviar datos a la nube.
- Transcripcion y analisis de audio: el soporte nativo de audio en la variante E2B permite integrar el modelo en pipelines de voz en local.
- Generacion de codigo en entornos con recursos limitados: las cuantizaciones IQ4_XS (3,303 GB) o Q3_K_M (3,200 GB) permiten autocompletado y generacion de codigo en equipos de consumo.
- Atencion al cliente multilingue: el soporte de mas de 140 idiomas del modelo base y el contexto extendido permiten conversaciones multi-turno con historial largo.
- Despliegue en CI/CD o servidores modestos: la licencia Apache 2.0 y el formato GGUF facilitan la integracion en contenedores con `llama.cpp` sin restricciones comerciales.
- Evaluacion de compromiso precision/tamano: los datos de divergencia KL publicados permiten seleccionar el nivel de cuantizacion adecuado para cada restriccion de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica datos de divergencia KL frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Held-out KL | Continuation KL |
|---|---:|---:|---:|---:|
| Q8_0 | 4,958 GB | 0,0017 | 0,0020 | 0,0012 |
| Q6_K | 3,840 GB | 0,0032 | 0,0035 | 0,0025 |
| Q5_K_M | 3,627 GB | 0,0033 | 0,0042 | 0,0027 |
| Q4_K_M | 3,426 GB | 0,0036 | 0,0046 | 0,0029 |
| IQ4_NL | 3,369 GB | 0,0039 | 0,0047 | 0,0031 |
| Q4_K_S | 3,365 GB | 0,0040 | 0,0047 | 0,0031 |
| IQ4_XS | 3,303 GB | 0,0043 | 0,0051 | 0,0033 |
| Q3_K_M | 3,200 GB | 0,0054 | 0,0058 | 0,0041 |
| IQ3_M | 3,143 GB | 0,0059 | 0,0063 | 0,0045 |
| IQ3_S | 3,121 GB | 0,0061 | 0,0065 | 0,0046 |
| Q2_K | 2,987 GB | 0,0078 | 0,0100 | 0,0073 |
| IQ3_XXS | 2,677 GB | 0,0150 | 0,0169 | 0,0130 |
| IQ2_M | 2,583 GB | 0,0184 | 0,0204 | 0,0158 |
| IQ2_S | 2,531 GB | 0,0215 | 0,0232 | 0,0186 |
| IQ2_XS | 2,509 GB | 0,0232 | 0,0244 | 0,0201 |
| IQ2_XXS | 2,452 GB | 0,0278 | 0,0281 | 0,0233 |
| IQ1_M | 2,387 GB | 0,0357 | 0,0363 | 0,0293 |
| IQ1_S | 2,348 GB | 0,0406 | 0,0411 | 0,0346 |

## Requisitos de hardware

- VRAM estimada: entre 2,35 GB (IQ1_S) y 4,96 GB (Q8_0) para los pesos; anadir 0,56 GB si se usa el proyector multimodal Q8_0.
- GPU recomendadas: el autor indica que cabe en GPUs de 8 GB o superiores y en Apple Silicon; no se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones Q8_0 o inferiores; las cuantizaciones IQ2/IQ1 permiten incluso GPUs de 4 GB.
- Opciones de despliegue: `llama.cpp` (version b8730 o superior), `llama-completion`, `llama-mtmd-cli` para multimodal; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto: hasta 32K en GPUs de 8 GB segun el autor; el modelo base soporta hasta 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gemma-4-E2B-GGUF (esta ficha) | 4.647.450.147 | Hasta 256K (base); 32K en 8 GB | Apache 2.0 | GGUF en Hugging Face |
| google/gemma-4-E2B | 4.647.450.147 | Hasta 256K | Apache 2.0 | Pesos originales en Hugging Face |
| gemma-4-E4B | no disponible | Hasta 256K | Apache 2.0 | Familia Gemma 4 |
| gemma-4-12B | no disponible | Hasta 256K | Apache 2.0 | Familia Gemma 4 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base no incluye plantilla de chat; es necesario anadir una plantilla Jinja que repita el prompt para usar `llama-mtmd-cli`.
- El repositorio etiqueta solo ingles y coreano, aunque el modelo base declara soporte en mas de 140 idiomas; el rendimiento en otros idiomas no esta verificado en esta ficha.
- Las cuantizaciones IQ2 e IQ1 presentan divergencias KL elevadas (hasta 0,0406 en IQ1_S), lo que puede degradar la calidad en produccion.
- El changelog indica que el 2026-12-25 se reemplazaron todos los archivos excepto Q8_0 porque IQ4_NL y los IQ3/IQ2/IQ1 contenian pesos de `gemma-4-E2B-it`; es necesario volver a descargar esos archivos.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero deben respetarse `LICENSE` y `NOTICE`.
- Requiere `llama.cpp` b8730 o superior; versiones anteriores pueden no ser compatibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/
