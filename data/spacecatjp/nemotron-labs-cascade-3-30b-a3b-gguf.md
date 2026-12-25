# spacecatjp/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-GGUF es una cuantizacion en formato GGUF del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario spacecatjp el 22 de diciembre de 2026. El modelo original es un transformer de tipo mixture-of-experts (MoE) con 31.577.940.288 pesos totales y 3B parametros activos por token (segun la nomenclatura A3B), desarrollado por NVIDIA Labs. Esta version GGUF permite ejecutar el modelo en GPUs de consumo mediante llama.cpp y motores compatibles.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas con metricas de calidad documentadas (perplejidad, divergencia KL y acuerdo top-1 frente a BF16) y recomendaciones de VRAM por fichero, lo que facilita desplegar un MoE de 30B en tarjetas de 16, 24 y 32 GB. El repositorio ocupa 311,8 GB e incluye mas de una decena de variantes, desde Q8_0 (33,59 GB) hasta cuantizaciones agresivas de 13-15 GB.

El modelo esta orientado a generacion de texto conversacional y tareas de codigo, con soporte de contextos largos (hasta 32K segun las pruebas del autor) y compatibilidad con endpoints de inferencia. La licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3B (segun nomenclatura A3B; no se detalla el reparto exacto) |
| Longitud de contexto | Hasta 32K (valor usado en las pruebas del autor; no se especifica el maximo nativo) |
| Tipos de cuantizacion | GGUF: Q8_0, Q5_0, Q4_K_M, Q4_0, IQ4_NL, IQ3_XXS, IQ3_S, Q3A/Q3B/Q3C (mixtas Q2_0+IQ4_NL), G/G2/G3, E |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (etiqueta "other" en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 31,58B parametros totales y aproximadamente 3B activos por token. La nomenclatura "Cascade 3" y "A3B" sugiere una arquitectura de expertos en cascada, aunque la informacion disponible no detalla el numero de expertos, el mecanismo de enrutamiento ni la composicion del dataset de entrenamiento. No se dispone de datos sobre tokens de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo original.

La version GGUF aplica cuantizaciones mixtas: en las variantes optimizadas para VRAM se mantienen los pesos de los expertos en precision reducida (Q5_0, IQ4_NL, IQ3_XXS) mientras el resto de pesos (atencion, embeddings, capas densas) se conserva en Q8_0. El autor indica que la calibracion se realizo sobre un fichero `gguf_reader.py` excluido de la evaluacion, y que las metricas se midieron sobre los primeros cuatro fragmentos de 512 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: el autor valida la variante G3 con tareas de OpenCode.
- Soporte de contextos largos de hasta 32K tokens con cache KV en Q8_0.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de agente y multi-paso: las pruebas del autor incluyen tareas de OpenCode con seguimiento (follow-ups).
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente de codigo en local: desplegar la variante IQ4_NL (18,90 GB) en una GPU de 24 GB y usarla con OpenCode o extensiones de editor para autocompletado y refactorizacion, aprovechando el bajo coste de inferencia del MoE (3B activos).
- Agente autonomo de multiples pasos: la variante G3 (14,62 GB) completa tareas de OpenCode con seguimiento y cabria en 16 GB con contexto de 32K, adecuada para agentes que editan ficheros y ejecutan comandos.
- Servidor de generacion de texto en produccion: la variante Q8_0 (33,59 GB) ofrece la mayor fidelidad a BF16 (97,06% de acuerdo top-1) para APIs de texto con endpoints compatibles.
- Procesamiento de documentos largos: con 32K de contexto, el modelo puede resumir o extraer informacion de informes extensos en una sola pasada.
- Chat de atencion al cliente autoalojado: el modelo conversacional y los tamanos de 14-19 GB permiten montar un chatbot en una estacion de trabajo con GPU de 24 GB sin depender de la nube.
- Generacion aumentada por recuperacion (RAG): integrar el modelo como generador en pipelines RAG sobre corpus tecnicos, usando la ventana de 32K para concatenar varios fragmentos recuperados.
- Evaluacion de cuantizaciones en investigacion: las metricas PPL, KL y acuerdo top-1 publicadas permiten comparar el impacto de la cuantizacion en tareas de codigo antes de elegir una variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad de cuantizacion frente a BF16 sobre los primeros cuatro fragmentos de 512 tokens de `gguf_reader.py`:

| Variante | Tamano (GB) | Cuantizacion | PPL | KL medio | Acuerdo top-1 |
|---|---:|---|---:|---:|---:|
| Q8_0 | 33,59 | Q8_0 estandar, F32 x237 | 4,3175 | 0,009839 | 97,059% |
| Q5_0 | 22,57 | Expertos Q5_0 x46, resto Q8_0 | 4,3870 | 0,014975 | 95,588% |
| Q4_0 | 18,90 | Expertos Q4_0 x46, resto Q8_0 | 4,3219 | 0,028250 | 95,490% |
| IQ4_NL | 18,90 | Expertos IQ4_NL x46, resto Q8_0 | 4,3879 | 0,022362 | 94,902% |
| Q4_K_M | 24,52 | Estandar, expertos Q5_0 x35 + Q8_0 x11 | 4,5457 | 0,082272 | 89,804% |
| G | 14,47 | IQ3_XXS x46, embeddings IQ4_NL | 4,5835 | 0,089715 | 88,725% |
| G3 | 14,62 | IQ3_XXS x43 + IQ3_S x3 | 4,5398 | 0,084114 | 90,294% |
| E | 14,77 | Q2_0 x23 + IQ4_NL x23 (por sensibilidad) | 5,3812 | 0,288973 | 80,882% |
| Q3A | 14,77 | Q2_0 x23 + IQ4_NL x23 (up projections) | 7,8137 | 0,618605 | 72,255% |
| Q3B | 13,87 | Q2_0 x28 + IQ4_NL x18 | 8,5526 | 0,701257 | 69,216% |
| Q3C | 13,33 | Q2_0 x31 + IQ4_NL x15 | 8,8373 | 0,751278 | 67,451% |

El autor advierte que el error estimado de PPL es de aproximadamente ±0,32 a ±0,34, por lo que diferencias pequenas no son concluyentes. Q5_0 genero 328 tok/s en prompts cortos sobre una RTX 5090.

## Requisitos de hardware

- VRAM: 32 GB para Q5_0 (22,57 GB de fichero), alrededor de 24 GB para IQ4_NL (18,90 GB; pico de 21 GiB con prompts largos) y 16 GB para G3 (14,62 GB; pico de 15.890 MiB con contexto 32K y cache KV Q8_0).
- GPU recomendadas: los datos se obtuvieron en una RTX 5090 de 32 GB; las recomendaciones de 24 GB y 16 GB son estimaciones del autor.
- GPU de consumo: si cabe en RTX 5090 (32 GB), RTX 4090 (24 GB) para IQ4_NL y tarjetas de 16 GB para G3, con un margen minimo observado de 494 MiB (insuficiente si hay aplicaciones graficas en segundo plano).
- Despliegue: llama.cpp y motores compatibles con GGUF; el autor enlaza una configuracion de OpenCode.
- Latencia y throughput: 328 tok/s con la variante Q5_0 en prompts cortos sobre RTX 5090; no hay mas datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (GGUF, esta ficha) | 31,58B (3B activos) | 32K en pruebas | OpenMDW 1.1 | Hugging Face, 4509 descargas |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16 original) | 31,58B (3B activos) | No disponible | No disponible | Hugging Face |
| Otros MoE de tamano similar (p. ej. modelos A3B) | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables alternativos en el material proporcionado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Alucinacion: no hay evaluacion especifica; el modelo es de generacion de texto y no se han publicado benchmarks de fiabilidad.
- Contexto e idiomas: los idiomas soportados no estan declarados; el unico contexto documentado es el usado en pruebas (32K), no el maximo nativo.
- Licencia: OpenMDW 1.1 con etiqueta "other" en el Hub; las restricciones para uso comercial deben verificarse en el enlace de la licencia antes de desplegar en produccion.
- Las recomendaciones de VRAM de 24 GB y 16 GB son estimaciones, no mediciones directas; el margen minimo observado por debajo de 16 GiB es de 494 MiB, insuficiente con aplicaciones graficas activas.
- Las cuantizaciones Q3A, Q3B y Q3C degradan gravemente la calidad (acuerdo top-1 entre 67% y 72%) y no son recomendables para codigo.
- Las metricas se basan en un unico fichero de codigo excluido de la calibracion y en cuatro fragmentos de 512 tokens; no son representativas y el error de PPL es de ±0,32-0,34.
- El repositorio pesa 311,8 GB porque agrupa todas las variantes; debe descargarse un solo fichero.

## Enlaces

- Hugging Face: https://huggingface.co/spacecatjp/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio GitHub del cuantizador: https://github.com/spacecatjp/nemotron-labs-cascade-3-30b-a3b-gguf
- Configuracion OpenCode: https://github.com/spacecatjp/nemotron-labs-cascade-3-30b-a3b-gguf/blob/main/benchmarks/oc-live/opencode-g3.example.json
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- README en japones: https://huggingface.co/spacecatjp/Nemotron-Labs-Cascade-3-30B-A3B-GGUF/blob/main/README.ja.md
