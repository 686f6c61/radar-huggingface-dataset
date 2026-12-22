# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF es una build GGUF podada del modelo MoE Mistral 5 Nano (NemoChonk-95B-A7B) publicada por el usuario sh0wie. Se trata de un modelo de 95B parametros totales con 7B activos por token, del que se han eliminado los expertos menos utilizados (de 512 a 448 por capa, un 12,5% de poda) mediante la tecnica REAP, manteniendo intactos los tensores MXFP4 de los expertos supervivientes y un tronco denso cuantizado a Q8_0. Incluye decodificacion especulativa MTP (Multi-Token Prediction) integrada.

La relevancia de esta build radica en que reduce el peso descargable a 45,6 GiB (frente a 51,4 GiB de la build sin podar y 59,8 GiB del BF16 original) manteniendo un 94,78% de acuerdo de tokens con el modelo completo y 4/4 en pruebas de codigo. Esto permite ejecutar un modelo de 95B en Macs de 64 GB de RAM con margen para contexto largo y multiples slots de KV cache, algo inviable con el modelo completo en esos equipos.

El modelo esta orientado a generacion de texto y codigo en entornos locales (especialmente Apple Silicon con llama.cpp o chonkmetal), con soporte para 10 idiomas y contexto extensible hasta 512K tokens segun las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con MTP (Multi-Token Prediction) |
| Parametros totales | 95B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 7B (segun nombre del modelo) |
| Longitud de contexto | Hasta 512K tokens verificados en chonkmetal; 32K configurado en el ejemplo de llama.cpp |
| Tipos de cuantizacion | Tronco denso Q8_0; expertos nativos MXFP4 (4 bits) sin recuantizar; tambien disponible en Q4 MLX en otras builds de la coleccion |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp) |
| Expertos por capa | 448 de 512 (poda REAP uniforme) |
| Tamano de descarga | 45,6 GiB |
| RAM minima recomendada | 64 GB (Mac); ~49 GB residentes |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo es una variante podada de Mistral 5 Nano (NemoChonk-95B-A7B), un transformer MoE con 95B parametros totales y 7B activos por token, originalmente con 512 expertos por capa. La poda REAP elimina los expertos menos usados (448 de 512 supervivientes, un 12,5% de reduccion) sin recuantizar: los tensores MXFP4 de los expertos supervivientes se copian byte a byte con cero perdida de precision. Los pesos de los routers se reajustan ligeramente (sin incremento de tamano de archivo) para que los expertos supervivientes compensen a los eliminados.

El proceso de seleccion de expertos se baso en el perfilado de uso real sobre 768.758 tokens de sesiones de codigo multi-turno (Rust, Python, TypeScript, C++/Metal, shell, diffs y llamadas a herramientas). La validacion se realizo sobre 64 trazas de codigo de 13 repositorios no vistos durante el perfilado, midiendo acuerdo de tokens, divergencia KL y pruebas de codigo. El tronco denso se cuantiza a Q8_0 (equivalente a precision FP8), mientras que los expertos mantienen su formato nativo MXFP4. La build incluye pesos MTP (blk.40) para decodificacion especulativa, con un parche adaptive-mtp.patch para servir multiples slots en paralelo.

## Capacidades

- Generacion de texto y conversacion multi-turno en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Generacion y edicion de codigo en lenguajes como Rust, Python, TypeScript, C++/Metal y shell, con pruebas de codigo 4/4 en la validacion del autor.
- Razonamiento multi-paso con modo de razonamiento configurable (reasoning_effort).
- Decodificacion especulativa MTP integrada (hasta 3 tokens draft, factor de aceleracion ~2,1x en la build REAP-448).
- Soporte de contexto largo verificado hasta 512K tokens (523.321 tokens reales con 12/12 de recall multi-needle exacto en chonkmetal).
- Compatible con llama.cpp (PR #35025) y con el runtime chonkmetal para Apple Silicon.
- Soporte de llamadas a herramientas y trazas de codigo con diffs (segun el dataset de perfilado).
- Capacidad de servir multiples slots en paralelo con KV cache unificada desactivada.

## Casos de uso

- **Asistente de codigo local en Apple Silicon**: el modelo cabe en Macs de 64 GB con ~49 GB residentes y ofrece 57,4 tok/s en llama.cpp o hasta 122,6 tok/s en chonkmetal con MTP-3, adecuado para autocompletado y edicion de codigo en IDE sin depender de la nube.
- **Edicion de codigo con contexto de repositorio completo**: con hasta 512K tokens de contexto verificado, puede cargar repositorios enteros o diffs extensos y mantener recall exacto multi-needle (12/12 en pruebas del autor), util para revisiones de codigo y refactorizaciones.
- **Servicio multi-usuario en un solo equipo**: el parche adaptive-mtp.patch y la KV cache por slots permiten servir 4 u 8 lanes concurrentes (76,8 y 100,4 tok/s agregados en llama.cpp) en un Mac de 128 GB, adecuado para equipos pequenos con cargas internas.
- **Generacion de codigo en pipelines de CI/CD**: la compatibilidad con llama-server y la API OpenAI-compatible (endpoints_compatible) permiten integrarlo como paso de generacion o revision de codigo en pipelines automatizados.
- **Atencion al cliente multilingue**: el soporte de 10 idiomas y contexto largo permite gestionar conversaciones multi-turno con historial extenso sin truncar, con latencia local predecible.
- **Analisis de documentos tecnicos extensos**: la ventana de hasta 512K tokens y el 99,4-99,7% de aciertos de cache de prefijo multi-turno en chonkmetal lo hacen apto para resumir o consultar manuales, especificaciones y bases de codigo grandes.
- **Prototipado de agentes con tool calling**: el modelo fue perfilado sobre trazas que incluyen llamadas a herramientas y diffs, por lo que es adecuado para agentes de codigo que alternan razonamiento y ejecucion de herramientas.

## Benchmarks y rendimiento

Datos de rendimiento medidos por el autor en Apple M4 Max (128 GB, 546 GB/s) con la build completa de 512 expertos y k=10 expertos activos por token (temperature=0, reasoning_effort=low, --no-cache en prefill):

| Metrica | chonkmetal (Q4 MLX + MTP-3) | chonkmetal --turbo | oMLX v0.8.8 | llama.cpp (Q8_0 GGUF + MTP-3) |
|---|---:|---:|---:|---:|
| Coding solo (mediana 4 probes) | 122,6 tok/s (pico 135,6) | 138,8 tok/s (pico 153,8) | 100,7 tok/s | 57,4 tok/s |
| Code Edit | 205,9 tok/s (8,86x AL) | 210,9 tok/s (8,46x AL) | 129,7 tok/s | no disponible |
| 4 lanes | 259,3 tok/s (65,8/lane) | 246,7 tok/s (62,4/lane) | 118,6 tok/s | 76,8 tok/s |
| 8 lanes | 290,4 tok/s (36,3/lane) | 308,4 tok/s (38,6/lane) | 171,2 tok/s | 100,4 tok/s |
| Cold prefill (3,6K a 28K) | 1.038-1.087 tok/s | 1.038-1.087 tok/s | 622-683 tok/s | ~310 tok/s |

Metricas de calidad de la poda REAP-448 frente al modelo completo de 512 expertos:

| Metrica | Valor |
|---|---|
| Acuerdo de tokens vs stock | 94,78% |
| Divergencia KL | 0,0152 |
| Pruebas de codigo | 4/4 |
| MTP-3 aceleracion (AL) | 2,10x |
| Recall multi-needle 64K-512K | 12/12 exacto |
| Cache de prefijo multi-turno | 99,4-99,7% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: ~49 GB residentes en Mac para la build REAP-448; minimo 64 GB de RAM en Apple Silicon. La build completa sin podar necesita 64 GB minimos; la REAP-384 baja a 48 GB.
- **GPU recomendadas**: Apple Silicon con 64 GB o mas (M4 Max de 128 GB como referencia del autor). No se proporcionan datos para GPUs NVIDIA o AMD en la informacion disponible.
- **Cabe en consumer GPU**: si, en Macs de 64 GB; en GPUs consumer de 24 GB no cabe la build completa (45,6 GiB de pesos), aunque no se ofrecen datos de builds mas agresivas en esta ficha.
- **Opciones de despliegue**: llama.cpp (PR #35025, con llama-server y flash-attn), chonkmetal (Metal 3.2 + ANE, con MTP-3 y parche adaptive-mtp.patch), oMLX v0.8.8. Tambien hay builds MLX en la coleccion del autor.
- **Latencia y throughput**: segun la tabla de benchmarks: 57,4 tok/s en llama.cpp solo, 122,6 tok/s en chonkmetal solo, hasta 290,4 tok/s agregados en 8 lanes, y prefill de ~1.038-1.087 tok/s en chonkmetal.
- **Flags importantes**: pasar --spec-p-min 0.0 (el valor por defecto 0.75 descarta casi la mitad de los drafts MTP validos) y dejar --kv-unified desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento vs stock | Licencia | Tamano |
|---|---|---|---|---|---|
| REAP-448 (esta build) | 95B totales, 7B activos, 448 expertos | hasta 512K | 94,78% acuerdo, 4/4 coding | mistral-5-ecosystem-open-weight-license | 45,6 GiB |
| Full 512 (sin podar) | 95B totales, 7B activos, 512 expertos | hasta 512K | 100% (referencia) | mistral-5-ecosystem-open-weight-license | 51,4 GiB |
| REAP-384 | 95B totales, 7B activos, 384 expertos | hasta 512K | 92,3% acuerdo, 3/4 coding | mistral-5-ecosystem-open-weight-license | 39,8 GiB |
| REAP-384-Flex (MLX) | 95B totales, 7B activos | no disponible | 94,8% acuerdo (adaptativo) | mistral-5-ecosystem-open-weight-license | 37,8 GiB |

Las tres builds REAP-448, Full 512 y REAP-384 comparten arquitectura y licencia; la eleccion depende del equilibrio entre tamano y fidelidad al modelo original. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La poda REAP-448 introduce una perdida de fidelidad frente al modelo completo: 94,78% de acuerdo de tokens y divergencia KL de 0,0152; en tareas muy sensibles a expertos eliminados puede haber degradacion no medida.
- El recuento de parametros (95B totales, 7B activos) proviene del nombre del modelo y no esta verificado; no se debe inferir VRAM a partir de el.
- Los benchmarks de rendimiento se midieron en Apple M4 Max con la build completa de 512 expertos; los datos de velocidad de la build REAP-448 no se publican por separado, aunque el autor indica que la velocidad single-stream es equivalente.
- No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados; la validacion se limita a acuerdo de tokens, KL y 4 pruebas de codigo.
- La licencia mistral-5-ecosystem-open-weight-license es "other" y puede imponer restricciones de uso comercial; revisar LICENSE.md antes de desplegar en produccion.
- Requiere llama.cpp con el PR #35025 y configuracion especifica (--spec-p-min 0.0, --kv-unified off); valores por defecto degradan el rendimiento MTP.
- El contexto de 512K se verifico en chonkmetal con Q4 MLX; en llama.cpp el ejemplo usa 32K y no se proporcionan datos de contexto largo para esa ruta.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo base sin datos de RLHF/DPO publicados, conviene aplicar validacion externa en produccion.
- El soporte de vision/audio no esta indicado; el pipeline es text-generation.
- La fecha de creacion (2026-12-18) y el modelo base (Mistral 5 Nano) corresponden a la informacion proporcionada; verificar disponibilidad y vigencia antes de usar.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q8_0-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build completa 512 expertos: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q8_0-MXFP4-MTP-GGUF
- Build REAP-384: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q8_0-MXFP4-MTP-GGUF
- Coleccion Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35025
- Runtime chonkmetal: https://github.com/eyaltoledano/chonkmetal
