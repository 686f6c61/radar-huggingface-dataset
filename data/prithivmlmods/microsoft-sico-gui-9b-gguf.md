# prithivMLmods/microsoft-Sico-GUI-9B-GGUF

## Resumen

Sico-GUI-9B es un agente GUI multimodal de 9.197 millones de parametros publicado por Microsoft Sico el 4 de diciembre de 2026, orientado a la automatizacion de interfaces Android. Se construye sobre el modelo base Qwen/Qwen3.5-9B, con una ventana de contexto de 262.144 tokens, y se entrena mediante siete rondas de co-evolucion datos-modelo (Data-Model Co-Evolution). Su funcion es observar capturas de pantalla de Android junto con instrucciones de tarea e historial de pasos, y emitir una traza de razonamiento, un resumen del paso y una accion estructurada en XML mediante tool call (click, type, scroll, navigate o answer), con coordenadas normalizadas al rango [0, 1000].

El modelo se entrena con LoRA supervised fine-tuning sobre las capas de lenguaje, manteniendo congelados el codificador de vision y el proyector, sobre 89.577 ejemplos acumulados de trayectorias y de State Machine Graph (SMG) en 8 GPU NVIDIA H20. En el benchmark AndroidWorld, de 116 tareas, alcanza una tasa media de exito del 61,5 %, lo que supone una mejora de 16,1 puntos porcentuales frente a su base Qwen3.5-9B (45,4 %). Se publica bajo licencia MIT junto con sus hermanos de 0,8B, 2B y 4B y un arnes de ejecucion Sico ADB de codigo abierto.

Esta ficha corresponde a la cuantizacion GGUF realizada por prithivMLmods, que empaqueta pesos en formatos IQ2, IQ3, IQ4 y K-quants, e incluye variantes con Multi-Token Prediction (MTP) para decodificacion especulativa local sin modelo draft separado. Es relevante ahora porque permite desplegar un agente de computer-use de 9B en hardware de consumo, con contexto muy largo para historiales de interaccion y aceleracion de inferencia integrada en los propios pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (base Qwen/Qwen3.5-9B), con MTP (Multi-Token Prediction) en variantes GGUF |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L (y otras variantes K-quant del repo) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de cuantizacion); el modelo base se distribuye en safetensors via Transformers |

## Arquitectura y entrenamiento

Sico-GUI-9B parte de Qwen/Qwen3.5-9B y anade capacidad de agente GUI sobre Android: recibe capturas de pantalla, instrucciones de tarea e historial de pasos, y produce una traza de razonamiento, un resumen de paso y una tool call XML con una de cinco acciones (click, type, scroll, navigate, answer) con coordenadas normalizadas a [0, 1000]. El entrenamiento se realizo con LoRA supervised fine-tuning sobre las capas de lenguaje, manteniendo congelados el codificador de vision y el proyector, lo que preserva las capacidades visuales del base mientras se especializa la politica de accion.

El proceso de datos se estructura en siete rondas de Data-Model Co-Evolution, acumulando 89.577 ejemplos de trayectorias y de State Machine Graph (SMG) de capacidades UI, entrenados en 8 GPU NVIDIA H20. Las variantes GGUF de esta ficha incorporan MTP (Multi-Token Prediction) con cabeceras adicionales en el propio modelo que predicen varios tokens futuros en un forward pass, habilitando decodificacion especulativa local sin un modelo draft independiente. Las cuantizaciones IQ emplean calibracion por matriz de importancia (imatrix) para preservar calidad a baja precision.

## Capacidades

- Generacion de texto y razonamiento multimodal: interpreta capturas de pantalla de Android junto con instrucciones en lenguaje natural.
- Agente GUI de un solo paso y multi-paso: emite trazas de razonamiento, resumen de paso y accion estructurada en XML.
- Tool calling estructurado: acciones click, type, scroll, navigate y answer con coordenadas normalizadas a [0, 1000].
- Soporte de agentes y razonamiento multi-paso con historial de interaccion, aprovechando la ventana de 262.144 tokens.
- Computer-use y mobile-agent: disenado especificamente para control de interfaz Android mediante el arnes Sico ADB.
- Vision-language: entrada image-text-to-text con codificador de vision congelado del base Qwen3.5-9B.
- Decodificacion especulativa mediante MTP en las variantes GGUF con MTP-repacking.
- Capacidades multilingues: limitadas a ingles segun los metadatos del modelo.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo ejecuta secuencias de interaccion sobre la UI a partir de instrucciones en lenguaje natural, generando acciones click/type/scroll/navigate que el arnes Sico ADB aplica sobre el dispositivo, util para QA de regresion sin scripts fragiles.
- Agentes de asistencia en movil: integrado en un asistente que traduce peticiones del usuario en pasos concretos sobre apps instaladas, aprovechando el historial de pasos y la ventana de 262.144 tokens para mantener contexto de sesiones largas.
- RPA (automatizacion robotica de procesos) en entornos Android: ejecucion de flujos repetitivos (rellenar formularios, navegar menus, extraer datos visibles) con la accion answer para devolver resultados estructurados.
- Investigacion en agentes de computer-use: banco de pruebas reproducible sobre AndroidWorld (116 tareas) para estudiar politicas de accion, co-evolucion datos-modelo y decodificacion especulativa con MTP.
- Despliegue en dispositivo o edge: las variantes IQ2/IQ3 (3,36-5,15 GB) permiten ejecutar el agente en equipos con poca VRAM o RAM, manteniendo la politica de accion para tareas de baja complejidad.
- Generacion de datos sinteticos de trayectorias UI: el modelo puede producir trazas de razonamiento y acciones etiquetadas sobre capturas, utiles para ampliar datasets de entrenamiento de otros agentes GUI.
- Evaluacion comparativa de cuantizaciones: el repo ofrece un abanico de IQ2 a Q4 y BF16 que permite medir el impacto de la precision en la tasa de exito de tareas AndroidWorld en pipelines de investigacion.

## Benchmarks y rendimiento

| Benchmark | Sico-GUI-9B | Qwen3.5-9B (base) | Diferencia |
|---|---|---|---|
| AndroidWorld (116 tareas, tasa media de exito) | 61,5 % | 45,4 % | +16,1 pp |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto ni vision): BF16 ~18,4 GB; IQ4_NL ~5,61 GB; IQ4_XS ~5,4 GB; Q3_K_L ~5,15 GB; IQ3_M ~4,61 GB; IQ3_S ~4,56 GB; IQ3_XS ~4,43 GB; Q3_K_S ~4,36 GB; IQ3_XXS ~4,15 GB; Q2_K ~4,01 GB; IQ2_M ~3,84 GB; IQ2_S ~3,67 GB; IQ2_XS ~3,53 GB; IQ2_XXS ~3,36 GB.
- Overhead adicional por el codificador de vision, el proyector, la cache KV (contexto de hasta 262.144 tokens) y buffers de runtime: no disponible en la informacion proporcionada.
- GPU recomendadas: para BF16, GPU de datacenter como A100 80 GB, H100 o H20 (el entrenamiento se realizo en 8 x NVIDIA H20); para cuantizaciones IQ4/IQ3, GPU de consumo con 8-12 GB de VRAM como RTX 4070, RTX 4080 o RTX 4090; las variantes IQ2 pueden caber en GPU de 6-8 GB o en CPU con RAM suficiente.
- Cabe en consumer GPU: si, en cuantizaciones IQ4 (5,4-5,6 GB) o inferiores; BF16 requiere GPU de datacenter o consumer de 24 GB con margen limitado.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, vLLM (el modelo base se despliega via vLLM y Transformers), Text Generation Inference (tag text-generation-inference), Transformers con soporte GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; las variantes MTP estan orientadas a acelerar la inferencia local mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-9B (esta ficha, GGUF) | 9,197 B | 262.144 tokens | AndroidWorld 61,5 % | MIT | GGUF en Hugging Face (prithivMLmods); base en microsoft/Sico-GUI-9B |
| Qwen/Qwen3.5-9B (base) | no disponible en la informacion | 262.144 tokens | AndroidWorld 45,4 % | no disponible en la informacion | Hugging Face |
| Sico-GUI-0.8B / 2B / 4B (hermanos) | 0,8 B / 2 B / 4 B | no disponible | no disponible | MIT | publicados junto al 9B segun la model card |

No se dispone de datos de otros agentes GUI comparables (parametros, contexto, rendimiento o licencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de Qwen3.5-9B y entrenarse sobre datos de UI Android, puede heredar sesgos del base y de la distribucion de apps y trayectorias del dataset.
- Riesgo de alucinacion: como agente de accion, puede emitir coordenadas o acciones incorrectas sobre la UI; la evaluacion en AndroidWorld reporta un 61,5 % de exito, lo que implica un 38,5 % de tareas no resueltas en ese benchmark.
- Limitaciones de contexto o idioma: solo ingles segun los metadatos; la ventana de 262.144 tokens es amplia, pero el coste de cache KV a contextos muy largos no esta cuantificado en la informacion disponible.
- Restricciones de licencia: MIT, permisiva para uso comercial; el repo de cuantizacion hereda la licencia MIT del modelo base.
- Caveats para produccion: las cuantizaciones IQ2 y Q2_K tienen perdida de calidad notable segun la propia model card; las variantes MTP requieren runtime compatible con MTP-repacking para aprovechar la decodificacion especulativa; el despliegue en dispositivo depende del arnes Sico ADB y de permisos de depuracion USB; el repo GGUF ocupa 184,6 GB por incluir todas las variantes, por lo que conviene descargar solo el archivo necesario.
- Fecha de publicacion del modelo base (4 de diciembre de 2026) y del repo (creado el 4 de diciembre de 2026, actualizado el 21 de diciembre de 2026): verificar disponibilidad y soporte de runtime en el momento de la evaluacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Archivo BF16: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-9B-GGUF/blob/main/microsoft-Sico-GUI-9B.BF16.gguf
- Archivo IQ4_NL (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-9B-GGUF/blob/main/microsoft-Sico-GUI-9B.IQ4_NL.gguf
- Archivo IQ4_XS (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-9B-GGUF/blob/main/microsoft-Sico-GUI-9B.IQ4_XS.gguf
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio del arnes Sico ADB y demos: no disponible en la informacion proporcionada.
