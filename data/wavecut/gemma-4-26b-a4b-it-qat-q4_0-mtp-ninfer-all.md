# WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all

## Resumen
Este repositorio distribuye un artefacto empaquetado para NInfer de Gemma 4 26B-A4B it, el modelo multimodal de Google con arquitectura Mixture-of-Experts (MoE) sometido a entrenamiento con conciencia de cuantización (QAT). El autor, WaveCut, no modifica los pesos: reensambla en un único contenedor los bloques Q4_0 del modelo base, el asistente de predicción multi-token (MTP) y la torre de visión procedentes de las publicaciones oficiales de Google, en formato GGUF.

La relevancia práctica está en que permite ejecutar en una sola GPU de gama alta la inferencia multimodal completa (texto, imagen y vídeo) con decodificación especulativa activada mediante el asistente MTP, manteniendo intactos byte a byte los bloques ggml del release original para no perder calidad por recuantización. El autor reporta tasas de decodificación de 216,6 tok/s en una RTX 3090 y 398,8 tok/s en una RTX 5090 sin usar borradores.

La principal limitación es de ecosistema: el fichero solo funciona con NInfer-all, el fork mantenido por el autor, y las versiones estándar de NInfer lo rechazan porque la familia Gemma 4 y los formatos `gguf_*` no existen en la línea upstream. La licencia declarada es Apache 2.0, con enlace a la licencia específica de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 30 bloques: 25 de atención con ventana deslizante y 5 de atención completa; 128 expertos enrutados por bloque; multitokens prediction (MTP) como asistente de decodificación especulativa; torre de visión con proyector `gemma4v` |
| Parametros totales | 26B (denominación del modelo base); reparto exacto entre parámetros de atención, expertos, tabla de tokens y torre no disponible |
| Parametros activos | 4B (denominación A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (bloques del transformer, expertos y asistente MTP), Q6_K (tabla de tokens y cabeza atada), FP32 (normas, router, escalas de router, escalas de experto y escalares de capa), BF16 (matrices de la torre de visión y proyección de parches) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | GGUF (artefacto propio de NInfer v3; el campo `library_name` es `ninfer`, no `gguf` estándar) |

## Arquitectura y entrenamiento
El modelo empaquetado es Gemma 4 26B-A4B it en configuración MoE: de los 26B de parámetros totales se activan 4B por token, lo que permite latencias bajas en GPU de consumo y profesional. La pila consta de 30 bloques, 25 con atención de ventana deslizante y 5 con atención completa, con 128 expertos enrutados por bloque; los expertos se almacenan en orden expert-major, con matrices de gate y up de 2 × 704 filas y matrices down de 2.816 filas. Los pesos provienen del release QAT de Google, es decir, el modelo fue entrenado teniendo en cuenta la cuantización a Q4_0, de modo que la pérdida de calidad respecto a la versión de precisión completa es menor que en una cuantización posterior.

El repositorio añade tres piezas ausentes en el GGUF base: el asistente MTP en Q4_0 (cuatro bloques de anchura 1024 que leen la caché KV del propio modelo y usan la tabla Q4_0 como cabeza) para decodificación especulativa con la opción `--spec mtp`; la torre de visión procedente de `gemma-4-26B-it-mmproj.gguf` (27 bloques de anchura 1152, matrices BF16 y normas FP32) para procesar imágenes y vídeo con `--vision`; y la tabla de tokens y cabeza atada en Q6_K. No se re-cuantiza ninguna matriz: la motorización multiplica los bloques ggml in situ. El tokenizador incorpora una corrección de tokens defectuosos de Google anunciada el 2026-11-27: en una prueba de repetición exacta de 30 cadenas, el modelo reproduce 25 frente a 17 en la versión anterior, con los pesos idénticos byte a byte. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si se empleó RLHF o DPO; el sufijo `it` indica ajuste para instrucciones.

## Capacidades
- Generación de texto con razonamiento en un canal dedicado cuando la petición activa el modo de pensamiento.
- Comprensión de imágenes y vídeo junto a texto a través de la torre de visión integrada (pipeline `image-text-to-text`).
- Tool calling y function calling: las llamadas escritas en el marcado de Gemma 4 se devuelven como tool calls con esquema OpenAI.
- Salidas estructuradas: JSON u otro formato compatible exigido por la petición.
- Reutilización de prefijos de prompt, incluidas las imágenes, lo que reduce el coste de conversaciones multi-turno con entradas visuales.
- Servicio concurrente de 1 a 64 peticiones en un mismo proceso.
- Decodificación especulativa con el asistente MTP optimizará el rendimiento en texto; la visión y el asistente se pueden combinar en el mismo artefacto.
- Capacidades multilingües no documentadas en la información disponible; el sufijo `it` corresponde al ajuste de instrucciones en inglés.

## Casos de uso
- Atención al cliente multimodal: el modelo atiende conversaciones multi-turno con prefijo reutilizado (incluidas capturas o fotos que envíe el usuario) y hasta 64 peticiones concurrentes por procesos, lo que permite un despliegue con un único servicio y coste de prefill reducido en cada reenvío de contexto.
- Extracción estructurada de documentos: combinando la torre de visión con las salidas estructuradas y el tool calling, resulta adecuado para convertir facturas, albaranes o formularios en JSON con esquema fijo sin cadena de varios modelos.
- Análisis de vídeo en inspección industrial: la torre codifica fotogramas junto a texto y la ventana de contexto permite describir eventos o verificar condiciones de una línea de montaje; en una RTX 3090 la decodificación ronda los 216 tok/s sin borrador, suficiente para transcripciones descriptivas.
- Copiloto de código en producción: soporta tool calling y salidas estructuradas, por lo que puede integrarse en pipelines de CI/CD para generar parches, clasificar errores de compilación o invocar la API de la plataforma con funciones tipadas.
- Puesto de trabajo con GPU de consumo: con 15,8 GB de repositorio, el modelo cabe en una RTX 4090 (24 GB) o en una RTX 5060 Ti cargando expertos en host, lo que hace viable usarlo en local para análisis de documentos y prototipado de agentes.
- Agentes multi-paso: el modo de razonamiento interno y el tool calling permiten encadenar lecturas de herramientas con imágenes de apoyo dentro de un mismo agente, por ejemplo para resolver consultas que requieren descargar una imagen, inspeccionarla y llamar a una API de inventario.
- Evaluación comparativa de cuantizaciones: al conservar los bloques QAT originales, el artefacto sirve como referencia estable para medir el impacto de la decodificación especulativa frente a inferencia sin borrador en la misma máquina.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo aporta medidas de velocidad de decodificación sin borradores en ocho GPU:

| GPU | Decodificación sin borradores (tok/s) |
|---|---|
| RTX 5090 | 398,8 |
| RTX PRO 6000 Server Edition | 344,5 |
| RTX 4090 | 264,0 |
| A100 80 GB | 232,2 |
| A100 40 GB | 221,7 |
| L40S | 218,2 |
| RTX 3090 | 216,6 |
| RTX 5060 Ti (expertos en host) | 181,2 |

No se indican cifras de latencia hasta el primer token ni de throughput con el asistente MTP activado, ni datos de calidad comparados con el modelo sin cuantizar.

## Requisitos de hardware
- Huella de pesos: 15,8 GB de repositorio; con cuantización Q4_0 de bloques y Q6_K en la tabla de tokens, la VRAM mínima práctica debe cubrir los pesos más la caché KV y el estado de las peticiones concurrentes (no se detalla el coste por petición).
- GPU recomendadas según las medidas publicadas: RTX 5090, RTX PRO 6000 Server Edition, RTX 4090, A100 80 GB y A100 40 GB, L40S, RTX 3090.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090); en RTX 5060 Ti funciona con expertos en memoria de host a 181,2 tok/s.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`), bien desde los binarios de sus releases o con las imágenes Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` y `cuda12.9` para Pascal y Volta. No es compatible con llama.cpp, vLLM, Ollama ni TGI, ni con NInfer estándar.
- Latencia y throughput: solo se publica la tasa de decodificación de la tabla anterior; no hay medidas de prefill ni de latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad/rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este artefacto (Gemma 4 26B-A4B it QAT Q4_0 + MTP + visión, NInfer-all) | 26B totales / 4B activos | no disponible | 216,6 tok/s en RTX 3090; 398,8 en RTX 5090 (sin borrador) | Apache 2.0 | HF, solo NInfer-all |
| google/gemma-4-26B-A4B-it-qat-q4_0-gguf (base oficial) | 26B totales / 4B activos | no disponible | no disponible; sin asistente MTP ni visión empaquetada | Apache 2.0 | HF, formato GGUF estándar |
| google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant | asistente MTP | no disponible | asistente para decodificación especulativa | Apache 2.0 | HF |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B totales / 4B activos | no disponible | formato GGUF estándar (incluye `mtp-gemma-4-26B-A4B-it.gguf`) | Apache 2.0 | HF, compatible con runtimes GGUF convencionales |

No hay resultados de calidad publicados para comparar el rendimiento de estos artefactos entre sí; la diferencia observable está en el empaquetado y el motor de inferencia, no en los pesos.

## Limitaciones y advertencias
- Dependencia estricta del fork NInfer-all: las builds oficiales de NInfer rechazan este fichero porque Gemma 4 y los formatos `gguf_*` solo existen en esa rama. Actualizaciones de upstream o del propio fork pueden romper la compatibilidad.
- Artefacto de un solo mantenedor: el autor financia las GPU de desarrollo de su bolsillo y busca patrocinio, lo que supone un riesgo de continuidad en el mantenimiento.
- Licencia: se declara Apache 2.0, pero se enlaza a la licencia de Gemma 4; conviene verificar las condiciones reales del modelo base antes de uso comercial, porque la ficha no reproduce el texto de la licencia.
- Idiomas soportados no documentados; el sufijo `it` indica ajuste de instrucciones y no garantiza cobertura multilingüe.
- Longitud de contexto no disponible: no es posible estimar el coste de caché KV ni la viabilidad de casos de uso con entradas largas.
- Riesgo de alucinación y sesgos no caracterizados: no hay evaluaciones publicadas de seguridad, sesgo ni fiabilidad factual de esta cuantización.
- El asistente MTP solo acelera la decodificación de texto; no se documenta si aporta ganancia cuando la petición incluye imágenes o vídeo.
- Sin datos de lote ni de concurrencia real: las tasas publicadas son de decodificación sin borradores y probablemente con lote 1; en producción con 64 peticiones concurrentes el rendimiento por petición será inferior.
- La torre de visión solo funciona a partir del commit `877fe16e` de NInfer-all, por lo que builds anteriores no reconocen el componente.
- La compatibilidad CUDA está documentada para CUDA 13.4 y 12.9 (Pascal y Volta); otras versiones del driver no están validadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WaveCut/gemma-4-26B-A4B-it-QAT-Q4_0-MTP-NInfer-all
- Modelo base QAT Q4_0: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-gguf
- Asistente MTP sin cuantizar: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized-assistant
- GGUF QAT de Unsloth: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork del autor): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit con soporte de torre de visión: https://github.com/iamwavecut/ninfer-all/commit/877fe16eff19734d19e86083d2e227048608af8c
- Tabla de rendimiento en GPU: https://iamwavecut.github.io/ninfer-all/docs/performance/gguf-cards-2026-11.html
- Contacto para patrocinio del autor: https://selit.ski/#contact
