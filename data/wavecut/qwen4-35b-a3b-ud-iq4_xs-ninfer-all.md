# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token. Este artefacto concreto, publicado por el usuario WaveCut, es una cuantizacion GGUF de tipo Unsloth Dynamic UD-IQ4_XS empaquetada en el formato propietario NInfer v3, disenada para ejecutarse exclusivamente en NInfer-all, un fork de NInfer mantenido por el propio autor.

El modelo combina 40 capas: 30 de tipo Gated DeltaNet y 10 de sparse attention (QSA), con 256 expertos enrutados por capa (ocho activos mas un experto compartido), una torre de vision y un bloque MTP (Multi-Token Prediction) para decodificacion especulativa. El artefacto incluye la torre de vision en BF16 (0,9 GB), lo que habilita tareas de image-text-to-text, y el bloque MTP actualizado el 7 de diciembre de 2026 a partir de la revision publicada por Qwen.

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B parametros en una GPU de consumo como la RTX 3090 gracias a la cuantizacion mixta IQ4_XS/Q4_K/Q8_0, manteniendo los bloques ggml byte a byte y aplicando decodificacion especulativa mediante el bloque MTP. El repositorio acumula mas de 114.000 descargas, lo que indica un uso extendido pese a la dependencia de un runtime especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 30 capas Gated DeltaNet + 10 capas sparse attention (QSA), con bloque MTP y torre de vision |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (~3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate y up de expertos enrutados), Q4_K (down de expertos enrutados), Q8_0 (expertos compartidos, proyecciones QSA, salida de GDN, hiper-conexiones), Q5_K (query, key, value y gate de GDN; token table), Q6_K (output head), BF16 (routers, indexer, torre de vision), FP32/BF16 (controles GDN, normas, convolucion) |
| Idiomas soportados | no disponible (la tabla de tokens propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere soporte multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (NInfer v3) con torre de vision en mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE hibrida de 40 capas. Treinta de ellas son Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y diez son capas de sparse attention (QSA). Cada capa contiene 256 expertos enrutados, de los cuales se activan ocho por token junto a un experto compartido, lo que resulta en aproximadamente 3B parametros activos sobre un total de 35B. Ademas, el modelo incorpora un hashed n-gram embedding, una torre de vision para entrada multimodal y un bloque MTP (Multi-Token Prediction) que actua como cabeza de propuesta para decodificacion especulativa.

El artefacto de WaveCut preserva los bloques ggml de cada tensor byte a byte respecto al GGUF original de Unsloth, con la excepcion de las matrices de hiper-conexion (que el GGUF almacena como Q6_K o Q5_K y aqui se recuantizan a Q8_0). Los routers se mantienen en BF16, los expertos enrutados usan IQ4_XS para gate y up y Q4_K para down, y la salida de GDN y las proyecciones QSA emplean Q8_0. La cabeza de propuesta contiene 131.072 filas del output head en bloques Q6_K, correspondientes a los tokens mas frecuentes del corpus de ranking del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Decodificacion especulativa mediante el bloque MTP, que acelera la generacion al proponer tokens candidatos que luego verifica el output head completo.
- Capacidades de codigo y matematicas inherentes a la familia Qwen4, aunque no se detallan en la informacion disponible.
- Soporte multilingue parcial: la tabla de tokens de la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que indica cobertura de al menos ruso e ingles.
- No se menciona explicitamente soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en una RTX 3090 gracias a la cuantizacion IQ4_XS/Q4_K, permitiendo ejecutar un MoE de 35B parametros con solo ~3B activos en hardware de gama alta para consumidores.
- Asistente multimodal de escritorio: la torre de vision integrada permite procesar capturas de pantalla, documentos escaneados o imagenes junto a texto en un flujo local sin depender de APIs externas.
- Generacion de codigo asistida con decodificacion especulativa: el bloque MTP reduce la latencia en tareas de autocompletado y generacion de codigo, adecuado para integracion en editores o pipelines de CI/CD.
- Procesamiento de documentos en ruso e ingles: la inclusion de 1.024 tokens rusos frecuentes en la cabeza de propuesta sugiere un rendimiento optimizado para textos en cirilico, util en tareas de traduccion o resumen.
- Experimentacion con arquitecturas hibridas Gated DeltaNet: investigadores pueden evaluar el comportamiento de atencion lineal combinada con sparse attention en un modelo de 35B con pesos cuantizados.
- Despliegue en entornos con VRAM limitada: la representacion mixta (Q4_K para down, Q8_0 para expertos compartidos) ofrece un equilibrio entre calidad y huella de memoria, adecuado para servidores con una sola GPU de 24 GB.
- Prototipado de agentes con vision: la combinacion de entrada multimodal y generacion de texto permite construir agentes que interpretan imagenes y responden en texto, aunque sin tool calling documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 43,3 GB, pero la cuantizacion IQ4_XS/Q4_K reduce el peso de los expertos enrutados; con ~3B parametros activos, la huella en VRAM durante inferencia es significativamente menor que el tamano total del archivo, aunque no se proporciona una cifra exacta.
- GPU recomendadas: el tag `rtx-3090` indica que el artefacto esta probado en RTX 3090 (24 GB VRAM). No se especifican otras GPU.
- Cabe en consumer GPU: si, al menos en RTX 3090 segun el tag del repositorio.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer mantenido por iamwavecut), disponible en GitHub releases o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estandar de NInfer rechazan este archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (UD-IQ4_XS, NInfer) | 35B totales / ~3B activos | no disponible | apache-2.0 | Solo NInfer-all |
| Qwen4-35B-A3B (GGUF original de Unsloth) | 35B totales / ~3B activos | no disponible | apache-2.0 | llama.cpp, Ollama y otros runtimes GGUF |
| Qwen4-35B-A3B (pesos originales de Qwen) | 35B totales / ~3B activos | no disponible | apache-2.0 | Transformers, vLLM, TGI |

La diferencia principal frente al GGUF original de Unsloth es el formato NInfer v3, que preserva los bloques ggml byte a byte y anade el bloque MTP actualizado, pero exige un runtime especifico. Frente a los pesos originales de Qwen, la cuantizacion reduce el tamano a 43,3 GB y habilita ejecucion en GPU de consumo, a costa de perder precision en algunas proyecciones.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estandar de NInfer rechazan este archivo; sin el fork de iamwavecut el modelo no es utilizable.
- Restriccion de runtime: no es compatible con llama.cpp, vLLM, Ollama ni TGI, lo que limita su integracion en infraestructura estandar.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que cuantifiquen este riesgo.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: la longitud de contexto no se especifica; el soporte multilingue parece sesgado hacia ingles y ruso segun la tabla de tokens de la cabeza de propuesta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el runtime NInfer-all es un fork mantenido por un particular que solicita patrocinio para cubrir costes de GPU; no hay garantia de soporte a largo plazo.
- Caveat de produccion: el bloque MTP se actualizo el 7 de diciembre de 2026; los archivos descargados antes tienen el bloque antiguo y deben descargarse de nuevo. Ademas, el ID del artefacto es nuevo, por lo que las cache de contexto en disco o los perfiles de expertos registrados con la version anterior deben reiniciarse.
- La cuantizacion mixta (IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16) implica perdida de precision variable segun la capa; no se han publicado metricas de degradacion frente a los pesos originales.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit especifico de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor (patrocinio): https://selit.ski/#contact
