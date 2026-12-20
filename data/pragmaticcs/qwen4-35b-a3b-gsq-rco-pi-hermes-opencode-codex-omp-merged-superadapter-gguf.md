# pragmaticcs/Qwen4-35B-A3B-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF es un checkpoint GGUF listo para ejecutar publicado por el usuario pragmaticcs, que fusiona el modelo base Qwen4-35B-A3B (de Qwen) cuantizado con la técnica GSQ-RCO de ISTA-DASLab junto con un SuperAdapter LoRA que agrupa adaptaciones para cinco harnesses de codigo agente: pi, Hermes Agent, OpenCode, Codex y Oh My Pi (omp). El objetivo es disponer de un unico modelo local para flujos de programacion agente sin necesidad de cargar adaptadores LoRA en tiempo de ejecucion.

El backbone es un MoE disperso hibrido de 35.000 millones de parametros totales y 3.000 millones activos por token, con una ventana de contexto de 1 millon de tokens, una capa de prediccion multi-token (MTP) integrada y una tabla de embeddings n-gram de 20.500 millones de parametros. La cuantizacion GSQ-RCO aplica asignacion de precision no uniforme segun la sensibilidad de cada tensor bajo un presupuesto de tamano exacto, en lugar de una cuantizacion uniforme.

El repositorio incluye el shard principal cuantizado en Q4_K_S (~21,7 GB), el proyector de vision mmproj en BF16 (~0,90 GB) y dos variantes de la tabla n-gram compartida (BF16 de ~40,96 GB y Q8_0 de ~21,76 GB). La licencia es Apache 2.0 y el modelo esta pensado para despliegue local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso hibrido: capas de atencion completa dispersa y capas de atencion lineal Gated DeltaNet, con capa MTP integrada |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | Q4_K_S (modelo principal); BF16 y Q8_0 para el proyector mmproj y la tabla n-gram |
| Idiomas soportados | ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales relevantes: la tabla de embeddings n-gram compartida tiene 20.500 millones de parametros; el SuperAdapter tiene rango r = 160 y factor de escala alpha = 160 (alpha/r = 1), y se aplica sobre 40 matrices de proyeccion de atencion (q, k, v, o) en las 10 capas de atencion completa dispersa.

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE disperso hibrido que combina 10 capas de atencion completa dispersa con 30 capas de atencion lineal Gated DeltaNet. El MoE enruta cada token hacia un subconjunto de expertos, de modo que solo se activan 3B de los 35B parametros totales. Ademas incorpora una capa de prediccion multi-token (MTP) y una tabla de embeddings n-gram de 20,5B parametros que actua como memoria de lookup compartida.

Sobre el checkpoint cuantizado con GSQ-RCO de ISTA-DASLab se ha fusionado un SuperAdapter LoRA (r = 160, alpha = 160) que agrupa adaptaciones para pi, Hermes Agent, OpenCode, Codex y Oh My Pi. La fusion se realiza de forma aditiva sobre las 40 matrices de proyeccion de atencion (q, k, v, o) de las 10 capas de atencion completa, dejando intactas las 30 capas Gated DeltaNet, los expertos MoE enrutados y compartidos, los embeddings y la cabeza MTP. Al plegar el adaptador en los pesos, en inferencia se ejecuta una unica multiplicacion matriz-vector fusionada en lugar de la ruta factorizada, eliminando la sobrecarga de cargar LoRA en tiempo de ejecucion.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con soporte de modo de razonamiento mediante etiquetas think.
- Generacion y edicion de codigo en flujos agente, con adaptaciones especificas para pi, Hermes Agent, OpenCode, Codex y Oh My Pi.
- Soporte de tool calling / function calling y razonamiento multi-paso para agentes.
- Capacidades multimodales de vision mediante el proyector mmproj incluido (tareas de imagen y agentes visuales).
- Ventana de contexto de 1M tokens, adecuada para repositorios y conversaciones largas.
- Capacidades multilingues con soporte principal de ingles y chino.
- Prediccion multi-token (MTP) integrada, orientada a acelerar la decodificacion.
- Tabla n-gram de 20,5B parametros como memoria de lookup compartida.

## Casos de uso

- Programacion agente local: el modelo puede ejecutar bucles de edicion de codigo con tool calling y razonamiento multi-paso en harnesses como OpenCode o Codex sin cambiar de adaptador, gracias a que el SuperAdapter ya esta fusionado en los pesos.
- Asistentes de codigo en IDE: integrable via llama-server para autocompletado, refactorizacion y explicacion de codigo, aprovechando la ventana de 1M tokens para cargar ficheros y contexto de repositorio extensos.
- Agentes visuales: con el proyector mmproj se pueden procesar capturas de pantalla, diagramas o interfaces para tareas de automatizacion y depuracion visual.
- Atencion al cliente tecnica multi-turno: la ventana de 1M tokens permite mantener conversaciones largas con historial extenso y documentacion de producto.
- Analisis de repositorios completos: la combinacion de contexto de 1M tokens y capacidades de codigo permite revisar, resumir y auditar bases de codigo grandes en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: el shard Q4_K_S de ~21,7 GB cabe en GPUs con 24 GB de VRAM (por ejemplo, RTX 4090) usando llama.cpp, lo que facilita entornos de desarrollo locales sin infraestructura cloud.
- Pipelines de CI/CD con revision de codigo: el soporte de tool calling permite invocar herramientas de lint, tests o analisis estatico desde el propio modelo en un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el shard principal Q4_K_S ocupa ~21,7 GB; el proyector mmproj BF16 ~0,90 GB; la tabla n-gram suma ~40,96 GB en BF16 o ~21,76 GB en Q8_0. El consumo total depende de si se carga la tabla n-gram completa o la variante reducida.
- GPU recomendadas: para el modelo principal, GPUs con 24 GB o mas de VRAM como RTX 4090, A100 (40/80 GB) o H100; la tabla n-gram BF16 requiere espacio adicional considerable.
- Cabe en GPU de consumo: si, el shard Q4_K_S (~21,7 GB) cabe en una RTX 4090 de 24 GB; con la tabla n-gram Q8_0 (~21,76 GB) el total supera los 43 GB y requiere offload a RAM o GPU de mayor capacidad.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de Qwen4 y flag `--ple`, build b12969+ / v1.1.1+; descarga via huggingface cli.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | safetensors / GGUF | Modelo base sin adaptaciones de harness |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 1M | Apache 2.0 | GGUF | Cuantizacion GSQ-RCO sin SuperAdapter |
| pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter | 35B totales / 3B activos | 1M | Apache 2.0 | safetensors | SuperAdapter sin cuantizar |
| Este modelo | 35B totales / 3B activos | 1M | Apache 2.0 | GGUF | GSQ-RCO + SuperAdapter fusionado + mmproj + n-gram |

La diferencia principal frente a las variantes anteriores es la fusion del SuperAdapter en el checkpoint cuantizado GGUF, que evita cargar LoRA en tiempo de ejecucion y agrupa cinco harnesses de codigo agente en un unico artefacto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de un modelo derivado de Qwen4-35B-A3B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de codigo y razonamiento.
- Limitaciones de contexto o idioma: el soporte principal es ingles y chino; el rendimiento en otros idiomas no esta documentado. La ventana de 1M tokens es nominal y el rendimiento efectivo en contextos muy largos no se ha verificado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos base y adaptadores fusionados (Qwen4-35B-A3B, GSQ-RCO y el SuperAdapter) por si imponen condiciones adicionales.
- Caveats para produccion: requiere una build de llama.cpp con soporte de Qwen4 y `--ple` (b12969+ / v1.1.1+); el repositorio pesa 85,3 GB por incluir la tabla n-gram BF16, lo que implica requisitos de almacenamiento y descarga considerables; el recuento de parametros no esta verificado; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria; la fusion del adaptador solo afecta a las 40 matrices de atencion completa, por lo que el efecto del SuperAdapter sobre las capas Gated DeltaNet y los expertos MoE es nulo.

## Enlaces

- Hugging Face: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- SuperAdapter (sin cuantizar): https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- SuperAdapter GGUF: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patreon del autor: https://www.patreon.com/pragmaticcs
- Referencias citadas en la model card: arXiv 2604.18556, arXiv 2605.00649, arXiv 2106.09685 (LoRA), arXiv 2606.03723, arXiv 2606.07289
