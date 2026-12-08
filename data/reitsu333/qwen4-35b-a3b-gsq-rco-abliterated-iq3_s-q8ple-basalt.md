# reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt es un paquete de inferencia autocontenido en formato Basalt v2, publicado por el usuario reitsu333, que empaqueta el modelo Qwen4-35B-A3B de Qwen (Alibaba) en una cuantizacion GSQ-RCO de nivel IQ3_S con pesos "abliterated" (es decir, con la direccion de rechazo suprimida). El modelo subyacente es un transformer de tipo Mixture-of-Experts (MoE) con 35 000 millones de parametros totales y aproximadamente 3000 millones de parametros activos por token (top-8 sobre 256 expertos enrutados por capa), heredado de la familia Qwen4.

El paquete no es un modelo entrenado desde cero, sino un artefacto de despliegue: combina los pesos cuantizados del GGUF de ISTA-DASLab y la variante abliterated de onemunanoyo con una tabla de embeddings n-gram Per-Layer (PLE) en Q8_0 de 20,27 GiB, un drafter MTP oficial actualizado el 7 de diciembre de 2026, un drafter DFlash 2 para decodificacion especulativa conmutable, un proyector de vision en BF16 y el protocolo de chat nativo de Qwen4.

Su relevancia es de nicho: solo funciona en GPUs NVIDIA Blackwell (sm_120, RTX 50-series) o GB10/N1X (sm_121) con CUDA 13, lo que lo convierte en un artefacto para experimentacion en hardware muy reciente mas que en una opcion de produccion generalista. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que refleja su caracter experimental y su dependencia de un runtime poco extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con atencion hibrida: 10 capas de atencion completa y 30 capas con atencion lineal/QSA; incluye MTP (multi-token prediction) y vision projector |
| Parametros totales | 35 000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | Aproximadamente 3000 millones por token (top-8 de 256 expertos enrutados, 40 capas) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M (expertos, mixto por tensor); Q8_0 (tabla PLE, proyecciones attn_k/attn_v y MTP); Q2_0 (expertos MTP); BF16 (normas, routers, proyector de vision); F32 (normas MTP); 8-bit (copias hc8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (`.basalt`, 19 secciones con verificacion SHA-256); derivado de GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas principales y 256 expertos enrutados por capa, de los cuales se activan los 8 mejores por token, lo que da unos 3000 millones de parametros activos sobre 35 000 millones totales. La arquitectura combina 10 capas de atencion completa con 30 capas de atencion lineal (denominadas QSA en la model card), e incorpora un modulo de prediccion multi-token (MTP) con 6 matrices de hiper-conexion. El paquete incluye ademas un proyector de vision BF16 (`qwen3vl_merger`) para entrada de imagen y video.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La variante "abliterated" implica una modificacion post-entrenamiento que suprime la direccion de rechazo en los pesos, practica habitual para eliminar comportamientos de negativa del modelo. La innovacion tecnica destacable del paquete es la decodificacion especulativa dual conmutable: un drafter MTP oficial reconstruido desde tensores BF16 (31 tensores, 1,60 GiB) y un drafter DFlash 2 de bloques (81 tensores, con `target_layers = [19, 23, 27, 31, 35]`), seleccionables en tiempo de ejecucion.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Entrada multimodal de imagen y video mediante el proyector de vision BF16 (`vision/mmproj`) con modo `--vision dynamic`.
- Decodificacion especulativa conmutable entre dos drafters (MTP oficial y DFlash 2) para acelerar la generacion.
- Protocolo de chat nativo de Qwen4 (`tokenizer.chat_protocol = "qwen4"`), con plantilla de chat incluida.
- Tabla de embeddings n-gram Per-Layer (PLE) en Q8_0 de alta precision para lookups de n-gramas.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion proporcionada.

## Casos de uso

- Experimentacion con decodificacion especulativa: el paquete permite comparar en el mismo artefacto el drafter MTP oficial frente al DFlash 2 conmutando `--drafter mtp` o `--drafter dflash2`, util para medir tasas de aceptacion y throughput en Blackwell.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterated, sirve para estudiar como la supresion de la direccion de rechazo afecta a las respuestas del modelo en tareas de seguridad y evaluacion de sesgos.
- Procesamiento multimodal en local: con el proyector de vision BF16 y `--vision dynamic`, se puede usar para describir imagenes o analizar fotogramas de video en un flujo totalmente local sobre una RTX 50-series.
- Evaluacion de cuantizaciones mixtas: la mezcla de IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS e IQ1_M por tensor permite estudiar el impacto de cada nivel de cuantizacion en la calidad de salida frente al modelo BF16.
- Pruebas de integracion del runtime Basalt: el pack incluye scripts de reproducibilidad (`fetch_qwen4_mtp_1207.py`, `convert_qwen4_gsq_to_basalt.py`) que sirven para validar pipelines de conversion GGUF a Basalt y la verificacion SHA-256 de las 19 secciones.
- Despliegue con tabla PLE en NVMe: el modo `--ple-io direct` lee las filas de la tabla de 20,27 GiB directamente desde SSD sin RAM adicional, util para entornos con memoria limitada pero almacenamiento NVMe rapido.
- Analisis de atencion hibrida: las 10 capas de atencion completa y 30 lineales con tensores QSA convertidos a Q8_0 permiten estudiar el comportamiento de la atencion lineal en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete completo ocupa 38,99 GiB en disco; la tabla PLE Q8_0 son 20,27 GiB y los expertos cuantizados 12,5 GiB. Con `--ple-io direct` la tabla se lee desde NVMe sin RAM extra; con `--ple-io ram` requiere unos 20,3 GiB de RAM del sistema.
- GPU recomendadas: exclusivamente NVIDIA Blackwell, es decir, RTX 50-series (`sm_120`) o GB10/N1X (`sm_121`), con CUDA 13. No hay soporte para arquitecturas anteriores segun la model card.
- Cabe en GPU consumer: si, en RTX 50-series de gama alta, siempre que se disponga de suficiente VRAM para los pesos no-PLE y de un SSD NVMe para la tabla PLE en modo directo.
- Opciones de despliegue: runtime Basalt v2 (https://github.com/jesdga95/basalt). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la decodificacion especulativa con MTP o DFlash 2 esta pensada para reducirlos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt | 35B totales / ~3B activos | No disponible | Apache 2.0 | Basalt v2, solo Blackwell | Pack con PLE Q8_0, MTP y DFlash 2 |
| onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Fuente de los pesos abliterated IQ3_S |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | Apache 2.0 | GGUF | Cuantizacion GSQ-RCO original |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | Apache 2.0 | BF16 original | Modelo base sin abliterar ni cuantizar |

## Limitaciones y advertencias

- La variante abliterated elimina la direccion de rechazo, por lo que el modelo puede responder a peticiones que el modelo original rechazaria; no es apto para aplicaciones de produccion que requieran salvaguardas de contenido.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Dependencia de hardware muy restrictiva: solo NVIDIA Blackwell (`sm_120`/`sm_121`) con CUDA 13, lo que excluye Ampere, Ada Lovelace y GPUs no NVIDIA.
- El formato Basalt v2 no es compatible con runtimes mayoritarios (vLLM, llama.cpp, Ollama, TGI) segun la informacion disponible.
- La tabla PLE Q8_0 de 20,27 GiB exige un SSD NVMe rapido en modo `--ple-io direct` o unos 20,3 GiB de RAM en modo `--ple-io ram`; el rendimiento depende del almacenamiento.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar cobertura multilingue o de contexto largo.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad; tratar como artefacto experimental.
- Aunque la licencia declarada es Apache 2.0, conviene verificar las condiciones de los modelos base y de los pesos abliterated de terceros antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Pesos abliterated: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
