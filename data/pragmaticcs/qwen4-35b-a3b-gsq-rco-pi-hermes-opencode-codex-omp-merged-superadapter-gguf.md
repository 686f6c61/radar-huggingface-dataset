# pragmaticcs/Qwen4-35B-A3B-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF es un checkpoint en formato GGUF publicado por el usuario pragmaticcs que empaqueta, en un unico conjunto de pesos, la base Qwen4-35B-A3B (en su variante cuantizada GSQ-RCO de ISTA-DASLab) con un SuperAdapter LoRA fusionado que agrupa cinco adaptadores de harness de codificacion agentica: pi, Hermes Agent, OpenCode, Codex y Oh My Pi (omp).

El objetivo es ofrecer un modelo listo para ejecutar en local con llama.cpp sin cargar adaptadores LoRA en tiempo de ejecucion: la perturbacion de bajo rango (rango 160, alpha 160) se ha plegado directamente sobre las proyecciones de atencion completa del shard cuantizado, preservando el resto de capas sin recuantizar. La arquitectura subyacente es un MoE disperso hibrido de 35B parametros totales y 3B activos por token, con una ventana de contexto de 1M tokens, una capa de prediccion multi-token (MTP) integrada y una tabla de embeddings n-gram de 20.5B parametros compartida.

Su relevancia practica radica en que unifica cinco flujos de trabajo de agentes de codigo en un solo artefacto de despliegue, incluye el proyector de vision (`mmproj`) y las tablas n-gram necesarias, y se distribuye bajo licencia Apache 2.0. El autor recomienda usarlo con nivel de razonamiento `xhigh`, tal como se disenaron los adaptadores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso hibrido (Qwen4-35B-A3B) con capa MTP integrada y tabla n-gram de 20.5B parametros |
| Parametros totales | 35B (modelo base); la tabla n-gram suma 20.5B adicionales |
| Parametros activos | 3B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Q4_K_S, Q3_K_XL, Q3_K, Q3_K_XXS, IQ3_S, IQ3_XXS (GSQ-RCO no uniforme); n-gram en BF16 y Q8_0; mmproj en BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards de 2 partes), mmproj GGUF, tablas n-gram GGUF |
| Tamano del repositorio | 171.4 GB |
| Rango LoRA fusionado | r = 160, alpha = 160 |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El backbone es Qwen4-35B-A3B, un transformer MoE disperso con 35B parametros totales y 3B activos por token, disenado para inferencia eficiente en hardware local. Incorpora una capa de prediccion multi-token (MTP) que permite decodificacion especulativa nativa, y una tabla de lookup de embeddings n-gram de 20.5B parametros que se usa en los benchmarks upstream. La cuantizacion GSQ-RCO aplica asignacion de precision por tensor sensible a la sensibilidad bajo un presupuesto de tamano exacto, en lugar de cuantizacion uniforme.

El SuperAdapter es la fusion de cinco adaptadores LoRA (pi, Hermes Agent, OpenCode, Codex, omp) sobre las proyecciones de atencion completa. Cada proyeccion objetivo recibe la perturbacion aditiva ΔW = (alpha/r) · B · A con rango 160 y alpha 160, plegada sobre los pesos cuantizados del shard. Las capas no objetivo se conservan intactas sin recuantizacion. No se dispone de informacion sobre el dataset de entrenamiento de los adaptadores, el numero de tokens vistos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (nivel `xhigh` recomendado por el autor).
- Generacion y edicion de codigo orientada a flujos agenticos.
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso como agente en entornos de codificacion.
- Adaptacion unificada a cinco harness: pi, Hermes Agent, OpenCode, Codex y Oh My Pi (omp), sin cambiar de adaptador.
- Capacidades multimodales: incluye proyector de vision `mmproj` para tareas de imagen y agentes visuales.
- Capacidades multilingues (ingles, chino y otros idiomas).
- Decodificacion especulativa mediante la capa MTP integrada.
- Contexto largo de hasta 1M tokens.

## Casos de uso

- Agente de codificacion en local con OpenCode: el modelo puede ejecutar tareas de edicion y refactorizacion multi-archivo dentro del harness OpenCode sin cargar adaptadores adicionales, gracias a la fusion del adaptador y a la ventana de 1M tokens para repositorios grandes.
- Automatizacion con Codex: integrable en pipelines de CI/CD para generar parches, tests y revisiones de codigo con tool calling nativo y razonamiento multi-paso.
- Flujos Hermes Agent: despliegue de agentes conversacionales con herramientas en entornos de desarrollo, aprovechando el soporte de function calling y el modo de razonamiento `xhigh`.
- Agentes Oh My Pi (omp) y pi: ejecucion de tareas agenticas de terminal y edicion de ficheros en estaciones de trabajo locales con GPU consumer o de gama alta.
- Analisis visual de interfaces y diagramas: el proyector `mmproj` permite tareas de vision como interpretar capturas de UI o diagramas de arquitectura dentro de un flujo agentico.
- Asistente de codigo multilingue: atencion en ingles y chino para equipos con documentacion y codebases en ambos idiomas.
- Procesamiento de repositorios extensos: el contexto de 1M tokens permite ingerir codebases completos o largas trazas de conversacion sin truncamiento agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de shard, sin contar n-gram ni mmproj):
  - Q3_K_XXS (~15.2 GB): aproximadamente 16-18 GB de VRAM con overhead de contexto.
  - IQ3_XXS (~16.4 GB): aproximadamente 17-19 GB.
  - Q3_K (~17.4 GB): aproximadamente 18-20 GB.
  - IQ3_S (~17.5 GB): aproximadamente 18-20 GB.
  - Q3_K_XL (~19.5 GB): aproximadamente 20-22 GB.
  - Q4_K_S (~21.7 GB): aproximadamente 22-24 GB.
- Tabla n-gram adicional: BF16 (~40.96 GB) o Q8_0 (~21.76 GB); el proyector `mmproj` BF16 ocupa ~0.90 GB.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, valida para las cuantizaciones Q3 y Q4_K_S con contexto moderado), RTX 3090 (24 GB).
- Cabe en GPU consumer de 24 GB con las cuantizaciones Q3_K_XXS, IQ3_XXS, Q3_K, IQ3_S y Q4_K_S, siempre que se gestione el contexto y la tabla n-gram (que puede residir en RAM del sistema o en una segunda GPU).
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el formato de dos shards requiere soporte de sharding GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M tokens | Apache 2.0 | safetensors / GGUF | Sin adaptadores de harness |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 1M tokens | Apache 2.0 | GGUF | Base cuantizada GSQ-RCO sin SuperAdapter |
| pragmaticcs/...SuperAdapter (sin GGUF) | 35B totales / 3B activos | 1M tokens | Apache 2.0 | safetensors | SuperAdapter sin fusionar en GGUF |
| Este modelo | 35B totales / 3B activos | 1M tokens | Apache 2.0 | GGUF | Base GSQ-RCO + SuperAdapter fusionado + mmproj + n-gram |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks propios del merge; el rendimiento real tras la fusion de cinco adaptadores no esta verificado en la informacion disponible.
- La fusion de multiples LoRA sobre las mismas proyecciones puede introducir interferencias entre harness; el autor recomienda usar nivel de razonamiento `xhigh` como en los adaptadores originales.
- Riesgo de alucinacion inherente a modelos de lenguaje de este tamano; no se documentan tasas de error.
- El contexto de 1M tokens no garantiza calidad uniforme en toda la ventana; no hay datos sobre degradacion con longitud.
- El repositorio ocupa 171.4 GB; las tablas n-gram BF16 (~40.96 GB) y Q8_0 (~21.76 GB) son componentes adicionales que deben descargarse y gestionarse aparte del shard principal.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base y de los adaptadores originales.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo esta etiquetado como `text-generation` pero incluye vision; el soporte multimodal depende de que el runtime cargue correctamente el `mmproj`.

## Enlaces

- Hugging Face: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-GSQ-RCO-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base cuantizada GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- SuperAdapter sin GGUF: https://huggingface.co/pragmaticcs/Qwen4-35B-A3B-Pi-Hermes-OpenCode-Codex-OMP-Merged-SuperAdapter
- Coleccion de harness adapters: https://huggingface.co/collections/harness-hub/qwen4-35b-a3b-harness-adapters
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Patreon del autor: https://www.patreon.com/pragmaticcs
- Referencias arXiv citadas en tags: arxiv:2604.18556, arxiv:2605.00649, arxiv:2106.09685 (LoRA), arxiv:2606.03723, arxiv:2606.07289
