# yintian0209/DeepSeek-V4-Pro

## Resumen

DeepSeek-V4-Pro es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek AI, presentado como la version "preview" de la serie DeepSeek-V4. Cuenta con 1,6 billones (1.6T) de parametros totales y 49B de parametros activos por token, con una longitud de contexto de un millon de tokens. Su problema principal es el de la eficiencia en contextos extremadamente largos: la arquitectura hibrida de atencion que introduce (Compressed Sparse Attention y Heavily Compressed Attention) reduce los FLOPs por token al 27% y el consumo de cache KV al 10% respecto a DeepSeek-V3.2 en el escenario de 1M de tokens.

El modelo se ha preentrenado con mas de 32T de tokens y dispone de un pipeline de postentrenamiento en dos fases: entrenamiento de expertos por dominio (SFT y RL con GRPO) seguido de destilacion on-policy para consolidar las capacidades en un unico modelo. Segun la model card, la variante DeepSeek-V4-Pro-Max lidera los benchmarks de codigo en el ambito open source y se acerca a los modelos cerrados de referencia en razonamiento y tareas agenticas.

Se distribuye en Hugging Face bajo licencia MIT en formato safetensors con precision mixta FP4 + FP8 (los expertos MoE en FP4 y el resto en FP8). El repositorio ocupa 864,7 GB y esta etiquetado para transformers con soporte de endpoints compatibles. La model card esta publicada por el usuario `yintian0209` con fecha de creacion 1 de enero de 2027, y no registra descargas ni likes en el momento de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (CSA + HCA), Manifold-Constrained Hyper-Connections (mHC) y optimizador Muon |
| Parametros totales | 1,6B (1.6T) |
| Parametros activos | 49B |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | FP4 + FP8 Mixed (expertos MoE en FP4, resto en FP8); etiquetado tambien como 8-bit y fp8 |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card citada incluye MMLU multilingue y benchmarks en chino C-Eval/CMMLU, pero no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca transformers) |
| Tamano del repositorio | 864,7 GB |
| Variantes de la serie | DeepSeek-V4-Pro-Base (FP8 Mixed), DeepSeek-V4-Pro (FP4 + FP8 Mixed), DeepSeek-V4-Flash (284B/13B) |

## Arquitectura y entrenamiento

DeepSeek-V4-Pro emplea una arquitectura Mixture-of-Experts con 1,6T de parametros totales y 49B activos. La innovacion principal es un mecanismo de atencion hibrida que combina Compressed Sparse Attention (CSA) y Heavily Compressed Attention (HCA) para mejorar la eficiencia en contextos largos. Segun la model card, en configuracion de 1M de tokens el modelo requiere solo el 27% de los FLOPs de inferencia por token y el 10% de la cache KV que DeepSeek-V3.2. Ademas incorpora Manifold-Constrained Hyper-Connections (mHC) para reforzar las conexiones residuales y mejorar la estabilidad de la propagacion de senales entre capas, y utiliza el optimizador Muon para facilitar la convergencia y la estabilidad del entrenamiento.

El preentrenamiento se realizo sobre mas de 32T de tokens diversos y de alta calidad. El postentrenamiento sigue un paradigma en dos etapas: primero se cultivan expertos independientes por dominio mediante SFT y RL con GRPO, y despues se consolida un unico modelo mediante destilacion on-policy, integrando las distintas capacidades en un solo modelo. La model card menciona una variante Pro-Max con esfuerzo de razonamiento maximo y etiquetas think para el modo de razonamiento extendido. El informe tecnico esta referenciado en arXiv:2606.19348.

## Capacidades

- Generacion de texto y conocimiento general: puntuaciones en AGIEval, MMLU, MMLU-Redux, MMLU-Pro, MMMLU, C-Eval y CMMLU (vease la seccion de benchmarks).
- Razonamiento en modo extendido (variante Pro-Max) con etiquetas think para separar el razonamiento de la respuesta final.
- Codigo y tareas de programacion: la model card indica rendimiento de primera linea en benchmarks de codigo entre modelos open source.
- Tareas agenticas y razonamiento multi-paso: la model card afirma que reduce la brecha con modelos cerrados en razonamiento y tareas agenticas.
- Contexto de hasta 1M de tokens, orientado a tareas de "long-context intelligence".
- Multilingue: la model card reporta resultados en MMMLU y en benchmarks chinos, aunque no detalla la lista de idiomas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios grandes y revision de codigo: con 1M de tokens de contexto, el modelo puede ingerir varios ficheros y dependencias de un proyecto completo en una sola pasada y detectar incoherencias entre modulos o dependencias.
- Generacion de codigo y tareas de programacion asistida: la model card reporta rendimiento de primera linea en benchmarks de codigo en open source, adecuado para autocompletado, refactorizacion y generacion de tests en pipelines de desarrollo.
- Investigacion legal o regulatoria a gran escala: el contexto de 1M tokens permite cargar expedientes, normativa y contratos completos en un unico prompt y extraer clausulas o contradicciones sin fragmentacion.
- Asistentes agenticos con multiples pasos: el rendimiento agentico declarado y el modo de razonamiento extendido lo hacen apto para agentes que planifican y ejecutan secuencias largas de acciones.
- Atencion al cliente con historial largo: el contexto de 1M tokens permite conservar conversaciones multi-turno y documentacion de soporte completas, reduciendo la perdida de informacion en solicitudes complejas.
- Curaduria de datos y sintesis: el modelo puede procesar corpus extensos, resumir documentos multipagina y generar conjuntos de datos de evaluacion o entrenamiento.
- Investigacion academica y evaluacion de modelos: como referencia open source con licencia MIT, sirve para reproduccion de experimentos de contexto largo y comparaciones con DeepSeek-V3.2 y modelos cerrados.
- Analisis de logs y telemetria: el contexto de un millon de tokens facilita el correlacionado de eventos a lo largo de ventanas extensas de tiempo sin resumen previo.

## Benchmarks y rendimiento

### Modelo base (DeepSeek-V4-Pro-Base)

| Benchmark (metrica) | Shots | DeepSeek-V3.2-Base | DeepSeek-V4-Flash-Base | DeepSeek-V4-Pro-Base |
|---|---|---|---|---|
| Arquitectura | - | MoE | MoE | MoE |
| Parametros activos | - | 37B | 13B | 49B |
| Parametros totales | - | 671B | 284B | 1,6T |
| AGIEval (EM) | 0-shot | 80,1 | 82,6 | **83,1** |
| MMLU (EM) | 5-shot | 87,8 | 88,7 | **90,1** |
| MMLU-Redux (EM) | 5-shot | 87,5 | 89,4 | **90,8** |
| MMLU-Pro (EM) | 5-shot | 65,5 | 68,3 | **73,5** |
| MMMLU (EM) | 5-shot | 87,9 | 88,8 | **90,3** |
| C-Eval (EM) | 5-shot | 90,4 | 92,1 | **93,1** |
| CMMLU (EM) | 5-shot | 88,9 | 90,4 | **90,8** |

Los resultados de la variante instructiva (DeepSeek-V4-Pro y Pro-Max) no se incluyen en la model card citada; la model card senala que Pro-Max obtiene rendimiento de primera linea en benchmarks de codigo y se acerca a los modelos cerrados en razonamiento y tareas agenticas, pero no publica las cifras concretas en el material disponible.

## Requisitos de hardware

- El repositorio pesa 864,7 GB en Precision FP4 + FP8 Mixed; el peso en disco y la VRAM necesaria para una inferencia completa exceden ampliamente cualquier GPU de consumo.
- Con 1,6T de parametros totales, la inferencia requiere sharding multigpu o varios nodos; no cabe en una RTX 4090 (24 GB) ni en una sola GPU profesional.
- GPU recomendadas: no hay recomendaciones explicitas en la informacion proporcionada. Por escala de parametros el modelo corresponde a despliegues con GPU de datos centro (familia A100/H100 o superiores) en configuracion multigpu, pero este dato no esta confirmado en la model card.
- Opciones de despliegue: al estar etiquetado con transformers, safetensors y endpoints compatibles, el despliegue esperado es la carga con la biblioteca transformers o servidores compatibles con la API de inferencia. No se mencionan en la informacion proporcionada integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica cifra de eficiencia declarada es la comparativa: en 1M de tokens, DeepSeek-V4-Pro requiere el 27% de los FLOPs de inferencia por token y el 10% de cache KV de DeepSeek-V3.2.
- La variante Flash (284B totales, 13B activos) reduce la huella de memoria y es la opcion razonable para entornos con menos recursos, aunque tampoco se explicitan requisitos minimos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro (este modelo) | 1,6T / 49B | 1M | FP4 + FP8 Mixed | MIT | Hugging Face (yintian0209/DeepSeek-V4-Pro), model card oficial en deepseek-ai/DeepSeek-V4-Pro |
| DeepSeek-V4-Flash | 284B / 13B | 1M | FP4 + FP8 Mixed | MIT | Hugging Face y ModelScope (deepseek-ai) |
| DeepSeek-V4-Pro-Base | 1,6T / 49B | 1M | FP8 Mixed | MIT | Hugging Face y ModelScope (deepseek-ai) |
| DeepSeek-V3.2-Base | 671B / 37B | No disponible en la informacion proporcionada | No disponible | No disponible | Referenciado como baseline en la model card |

En los benchmarks de conocimiento publicados por el autor, DeepSeek-V4-Pro-Base supera a DeepSeek-V3.2-Base y a DeepSeek-V4-Flash-Base en todas las pruebas reportadas (MMLU, MMLU-Redux, MMLU-Pro, MMMLU, C-Eval, CMMLU y AGIEval). No se dispone de datos comparativos con otros modelos de la misma categoria fuera de la serie DeepSeek.

## Limitaciones y advertencias

- La publicacion en Hugging Face (`yintian0209/DeepSeek-V4-Pro`) figura con 0 descargas y 0 likes y fue creada el 1 de enero de 2027; el repositorio no ha sido verificado por terceros y conviene contrastarlo con la publicacion oficial de deepseek-ai.
- La model card citada no detalla la composicion del dataset de entrenamiento ni la lista de idiomas soportados, por lo que no se puede evaluar el sesgo por idioma o dominio.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad factual ni tasas de alucinacion en la informacion disponible.
- El tamano de 1,6T de parametros implica requisitos de memoria e infraestructura muy elevados (864,7 GB de pesos), lo que limita su uso a entornos de datos centro o despliegues distribuidos.
- La licencia MIT permite uso comercial, modificacion y distribucion, pero no ofrece garantias; no se mencionan restricciones adicionales de uso en la informacion proporcionada.
- Los resultados de la variante Pro-Max no se cuantifican en la informacion disponible; las afirmaciones de rendimiento superiores en codigo, razonamiento y tareas agenticas son cualitativas.
- La variante Flash, aunque mas ligera, segun la model card queda por detras en tareas de conocimiento puro y flujos agenticos complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yintian0209/DeepSeek-V4-Pro
- Variante oficial DeepSeek-V4-Pro: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro
- Variante oficial DeepSeek-V4-Pro-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro-Base
- Variante oficial DeepSeek-V4-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash
- Variante oficial DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Informe tecnico (arXiv:2606.19348): https://arxiv.org/abs/2606.19348
- Web de DeepSeek: https://www.deepseek.com/
- Chat DeepSeek: https://chat.deepseek.com/
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Twitter/X de DeepSeek AI: https://twitter.com/deepseek_ai
- ModelScope DeepSeek-V4-Pro: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro
- ModelScope DeepSeek-V4-Pro-Base: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Pro-Base
- ModelScope DeepSeek-V4-Flash: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash
- ModelScope DeepSeek-V4-Flash-Base: https://modelscope.cn/models/deepseek-ai/DeepSeek-V4-Flash-Base
