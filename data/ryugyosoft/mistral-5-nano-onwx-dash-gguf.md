# ryugyosoft/Mistral-5-Nano-onwx-dash-GGUF

## Resumen

Mistral-5-Nano-onwx-dash-GGUF es una conversion cuantizada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario ryugyosoft. Se trata de un modelo Mixture-of-Experts (MoE) de aproximadamente 98.500 millones de parametros totales, con 7.000 millones de parametros activos por token (de ahi la denominacion 95B-A7B), disenado para ejecutarse en hardware AMD Ryzen AI Max (Strix Halo, gfx1151) mediante el runtime onwx-dash.

La conversion parte de la version MXFP4 distribuida por ggml-org y aplica dos cambios principales: cuantiza las matrices densas de BF16 a Q8_0 (manteniendo los expertos en MXFP4 y los vectores F32, el router y los mixes de hyper-conexion en F32) y fusiona las proyecciones q, k y v de las capas de atencion lineal en un unico tensor `blk.N.attn_qkv`. El resultado es un unico archivo GGUF de 55,2 GB (51,4 GiB).

Su relevancia radica en que permite ejecutar un modelo de casi 100.000 millones de parametros en un equipo de escritorio con 128 GB de memoria unificada, con velocidades de generacion de 30,2 tok/s en Linux y 26,4 tok/s en Windows en modo estandar, y hasta 43,5 tok/s con decodificacion especulativa MTP. La divergencia KL frente al archivo original con pesos densos en BF16 es de aproximadamente 2e-7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con capas de atencion lineal (hibrida lineal/atencion completa); pesos densos cuantizados a Q8_0, expertos en MXFP4 |
| Parametros totales | 98.492.739.727 (aprox. 98,5B) |
| Parametros activos | 7B (denominacion A7B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (matrices densas), MXFP4 (expertos), F32 (vectores, router, hyper-connection mixes) |
| Idiomas soportados | No disponible (la model card incluye la ficha en japones, pero no enumera idiomas del modelo) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con terminos especificos) |
| Formato de pesos | GGUF (archivo unico `Mistral-5-Nano-95B-A7B-Q8-MXFP4.gguf`, 55,2 GB / 51,4 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion hibrida: combina capas de atencion lineal (linear attention) con capas de atencion completa, lo que reduce el coste computacional en contextos largos. Los expertos se almacenan en formato MXFP4 tal y como los publico Mistral, mientras que las matrices densas se convierten a Q8_0 para reducir el tamano del archivo sin perdida apreciable de precision (divergencia KL de ~2e-7 respecto al archivo BF16-dense). Los vectores F32, el router de expertos y los mixes de hyper-conexion permanecen en F32.

La conversion introduce una modificacion estructural: las proyecciones q, k y v de las capas de atencion lineal se fusionan en un unico tensor `blk.N.attn_qkv` con las filas ordenadas q | k | v. Esta fusion requiere un parche de llama.cpp incluido en el runtime onwx-dash (`engine/nck/llama-nck.diff`); el llama.cpp upstream no puede cargar este archivo. El conversor utilizado es `engine/nck/m5conv.py`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional (tag `conversational`, `endpoints_compatible`).
- Razonamiento y generacion de codigo: el modelo base es un LLM generalista de Mistral; no hay detalles especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Decodificacion especulativa MTP (Multi-Token Prediction): el runtime onwx-dash la soporta y eleva el throughput de 30,2 a 43,5 tok/s en Linux.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en equipos de escritorio con AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada y se ejecuta a 26-43 tok/s, lo que permite un asistente conversacional local sin GPU dedicada.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse localmente en un Ryzen AI Max, los datos no salen del equipo, adecuado para desarrolladores que procesan codigo propietario.
- Prototipado de aplicaciones con modelos de ~100B sin infraestructura de datacenter: la cuantizacion Q8_0/MXFP4 reduce el peso a 55,2 GB, haciendo viable la experimentacion en hardware consumer de gama alta.
- Investigacion sobre atencion lineal y MoE: el modelo hibrido permite estudiar el comportamiento de capas de atencion lineal fusionadas en un entorno controlado.
- Evaluacion de decodificacion especulativa MTP: el runtime onwx-dash expone el modo MTP con ganancia medible (43,5 vs 30,2 tok/s), util para benchmarking de tecnicas de aceleracion.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` indica que puede integrarse en APIs compatibles con OpenAI mediante el runtime onwx-dash.
- Procesamiento de prompts largos: con velocidades de prefill de 1176-1214 tok/s en Linux para 1K-4K tokens, es adecuado para tareas de resumen o analisis de documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye datos de velocidad y fidelidad de cuantizacion:

| Metrica | Linux | Windows |
|---|---|---|
| Prompt 1K tokens | 1176 tok/s | 852 tok/s |
| Prompt 4K tokens | 1214 tok/s | 903 tok/s |
| Generacion (modo estandar) | 30,2 tok/s | 26,4 tok/s |
| Generacion (MTP) | 43,5 tok/s | 36,8 tok/s |
| Divergencia KL vs BF16-dense | ~2e-7 | ~2e-7 |

Hardware de prueba: un Ryzen AI Max+ 395 con 128 GB de memoria.

## Requisitos de hardware

- VRAM/memoria estimada: 55,2 GB (51,4 GiB) para el archivo GGUF; se recomienda un equipo con al menos 64 GB de memoria unificada o VRAM, y 128 GB para margen de contexto y sistema operativo.
- GPU recomendadas: AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB; no se mencionan otras GPU compatibles.
- Cabe en consumer GPU: si, en equipos con memoria unificada de 64-128 GB como el Ryzen AI Max+ 395; no cabe en GPU consumer con 24 GB o menos.
- Opciones de despliegue: runtime onwx-dash (descarga el archivo automaticamente); requiere el parche `engine/nck/llama-nck.diff` de llama.cpp incluido en onwx-dash. El llama.cpp upstream no carga este archivo. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 30,2 tok/s (Linux) y 26,4 tok/s (Windows) en generacion estandar; 43,5 y 36,8 tok/s con MTP; prefill de 1176-1214 tok/s (Linux) y 852-903 tok/s (Windows) para prompts de 1K-4K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-onwx-dash-GGUF (esta ficha) | 98,5B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | GGUF en Hugging Face, requiere onwx-dash |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | No disponible | Mistral (modelo base) | Hugging Face |
| ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / 7B activos | No disponible | Mistral | GGUF en Hugging Face, MXFP4 |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La conversion solo es compatible con el runtime onwx-dash y su parche de llama.cpp; no funciona con llama.cpp upstream ni, presumiblemente, con otros motores GGUF estandar.
- La licencia mistral-5-ecosystem-open-weight-license incluye la seccion 2, que restringe el uso en negocios de Model-as-a-Service y en empresas con ingresos superiores a 1.000 millones de USD; es necesario revisar `LICENSE.md` antes de uso comercial.
- Riesgo de alucinacion: inherente a los LLM; no hay datos especificos de evaluacion en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles; la ficha en japones de la model card no implica soporte multilingue verificado.
- La cuantizacion Q8_0/MXFP4 introduce una divergencia KL de ~2e-7 frente al BF16-dense; en pruebas con decodificacion greedy las salidas fueron identicas, pero no se garantiza en todos los casos.
- El archivo es un unico GGUF de 55,2 GB; la carga requiere memoria suficiente y puede tardar en equipos con menos de 64 GB.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ryugyosoft/Mistral-5-Nano-onwx-dash-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF original de ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Runtime onwx-dash: https://huggingface.co/ryugyosoft/onwx-dash
