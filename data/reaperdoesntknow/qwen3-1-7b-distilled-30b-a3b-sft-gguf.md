# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen
Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es un repositorio de versiones cuantizadas en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). El modelo subyacente es un Qwen3-1.7B alineado en dos fases: destilacion de conocimiento desde el modelo profesor Qwen3-30B-A3B-Instruct-2507 sobre datos de razonamiento STEM y, posteriormente, un ajuste supervisado con el dataset Alignment-Lab-AI/Lawyer-Instruct para instrucciones y dominio legal. Con 2.031.739.904 parametros (~1,7B), su proposito es ofrecer derivaciones matematicas y fisicas estructuradas y un seguimiento de instrucciones basico mientras cabe en un telefono o un equipo de escritorio modesto.

La variante GGUF esta pensada para despliegue local y en el borde mediante llama.cpp y runtimes compatibles (Ollama, LM Studio, llama-cpp-python). El repo ocupa 9,0 GB y ofrece cuatro cuantizaciones convencionales (F16, Q8_0, Q5_K_M y Q4_K_M) con tamanos de disco de entre ~1,2 y ~3,8 GB. El identificador del modelo referencia al profesor Qwen3-30B-A3B (arquitectura MoE) solo como fuente de destilacion; el modelo final es un transformer denso de 1,7B, no un MoE.

El modelo es relevante ahora porque muestra la viabilidad de destilar razonamiento de un modelo de 30B de parametros totales en uno de 1,7B para tareas especificas de STEM y derecho, manteniendo la licencia Apache 2.0 del Qwen3 base y permitiendo inferencia fuera de la nube. Los datos disponibles son limitados y no incluyen metricas de benchmarks verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3; derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (~1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso en llama-cpp-python emplea n_ctx=1024) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 9,0 GB |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Creado | 2026-03-22 |
| Actualizado | 2026-12-27 |
| Descargas y likes | 13.932 descargas; 0 likes |

## Arquitectura y entrenamiento
El modelo subyacente se construye en dos etapas sobre Qwen/Qwen3-1.7B (transformer denso, decoder-only). La etapa 1 consiste en destilacion de conocimiento de Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought de STEM, utilizando perdida de entropia cruzada ponderada por pruebas (proof-weighted cross-entropy loss con decaimiento de 2,5x a 1,5x en los tokens de derivacion) y divergencia KL con temperatura 2,0. El objetivo declarado es priorizar el razonamiento de multiples pasos frente al simple emparejamiento de respuestas finales. Las muestras proceden de 12 datasets atribuidos a 0xZee.

La etapa 2 es un ajuste supervisado (SFT) posterior sobre Alignment-Lab-AI/Lawyer-Instruct, cuyo fin es anadir capacidad de seguimiento de instrucciones y conocimiento legal sobre la base STEM ya destilada. El autor menciona "DISC" (Discrepancy Calculus y Topological Knowledge Distillation) como marco matematico del pipeline; no se proporcionan hiperparametros concretos, numero de pasos, tasa de aprendizaje ni mezcla exacta de dataset. Para esta variante GGUF los pesos se convierten y cuantizan con llama.cpp sin cambio estructural; el autor afirma que el efecto estructural aprendido por el deteccion de franjas del script DISC esta integrado en los pesos y no depende de la precision.

## Capacidades
- Generacion de texto en ingles con seguimiento de instrucciones (formato ### Instruction / ### Response).
- Razonamiento de multiples pasos con derivaciones rigurosas en matematicas, fisica, ecuaciones diferenciales y matematicas de ingenieria (formato Proof:).
- Razonamiento juridico e instrucciones legales basicas derivadas del SFT sobre Lawyer-Instruct.
- Formato de conversacion compatible con endpoints (etiqueta conversational en Hub).
- Inferencia local y en el borde en llama.cpp, Ollama, LM Studio y llama-cpp-python.
- Decodificacion determinista (temperatura 0,0 en los ejemplos) util para derivaciones formales.
- No se declara soporte de tool calling, function calling, agentes, vision, audio ni modo thinking explicito.
- No se declara soporte multilingue; solo ingles.

## Casos de uso
- Tutor de matematicas y fisica en el dispositivo: el modelo emite derivaciones paso a paso con la plantilla de Proof y se ejecuta en un movil o portatil con el GGUF Q4_K_M (~1,2 GB), evitando enviar problemas academicos a la nube.
- Generacion de explicaciones para contenidos de ingenieria y ciencias: con el Q5_K_M (~1,4 GB) en un portatil se pueden redactar derivaciones de ecuaciones diferenciales y problemas de fisica en lotes de 512 tokens a temperatura 0,0.
- Asistente legal educativo en local: el SFT sobre Lawyer-Instruct permite respuestas con formato institucional sobre doctrinas basicas (por ejemplo, promissory estoppel, res judicata) usando la plantilla ### Instruction / ### Response; no sustituye a un abogado.
- Prototipado de pipelines de RAG en el borde: su tamano permite integrarlo junto a un motor de recuperacion en un dispositivo con 4-8 GB de RAM para responder consultas STEM citadas.
- Generacion de datos sinteticos controlados en ingles: las derivaciones producidas a temperatura 0,0 pueden usarse como candidatos para filtrar y verificar manualmente antes de incorporarlos a datasets de entrenamiento.
- Evaluacion de tecnicas de destilacion de conocimiento: dado que el autor documenta la receta DISC en la model card, el GGUF sirve como referencia reproducible para comparar perdida de calidad al cuantizar (F16 frente a Q4_K_M).
- Inferencia offline en entornos sin red: para uso academico o en campo con llama.cpp CLI y el Q8_0 (~2,1 GB) en un equipo sin GPU dedicada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe fortalezas y debilidades cualitativas (mejor en fisica, ecuaciones diferenciales y seguimiento de instrucciones legales; mas debil en dominios poco representados como biologia molecular y fisiologia) sin cifras de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia segun cuantizacion: F16 ~3,8 GB, Q8_0 ~2,1 GB, Q5_K_M ~1,4 GB, Q4_K_M ~1,2 GB; anadir aproximadamente 0,5-1 GB para buffers de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090 sobran); A100 y H100 son innecesarias para este tamano y solo utiles para servir muchas instancias.
- Cabe en GPU consumer y en dispositivos moviles (ejecucion en CPU es viable dado el tamano del Q4_K_M).
- Opciones de despliegue documentadas: llama.cpp (CLI y llama-cpp-python), Ollama (via Modelfile), LM Studio; no se documenta vLLM ni TGI, aunque al ser pesos GGUF la ruta natural es llama.cpp.
- Latencia y throughput estimados: no disponibles; el autor solo recomienda Q5_K_M para escritorio y Q4_K_M para movil/borde como opciones mas rapidas, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B (base) | ~1,7B | no disponible en esta ficha | safetensors/GGUF upstream | Apache 2.0 | Base sin destilar; no incorpora el SFT legal de este modelo |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | ~30B totales (MoE) | no disponible en esta ficha | safetensors | Apache 2.0 | Fuente de la destilacion; no cabe en dispositivos moviles |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT | ~1,7B | no disponible | HF (safetensors) | Apache 2.0 | Modelo fuente en precision original; esta ficha describe la variante GGUF |
| Qwen3-1.7B-Distilled-30B-A3B | ~1,7B | no disponible | HF | Apache 2.0 | Version previa del autor (96 descargas), sin SFT legal |

## Limitaciones y advertencias
- Es un modelo de 1,7B: puede producir derivaciones fluidas pero incorrectas; el propio autor advierte de ello.
- Riesgo de alucinacion en cadenas de razonamiento largas y en derecho: no sustituye a verificacion formal, asesoramiento legal ni analisis de ingenieria profesional.
- Dominios poco representados en la destilacion (biologia molecular, fisiologia) rinden peor.
- Solo ingles declarado: no se garantiza calidad en castellano.
- Contexto maximo no documentado; los ejemplos usan n_ctx=1024, por lo que ventanas mayores requieren validacion empirica.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales declaradas, pero la procedencia del dataset Lawyer-Instruct y el marco "DISC" no se detallan; revisar antes de uso en produccion.
- Repositorio con 0 likes y pocos datos de validacion publica: carece de benchmarks verificables y la metodologia DISC no esta formalmente revisada por pares.
- La cuantizacion Q4_K_M introduce perdida adicional frente a F16; para derivaciones rigurosas se recomienda Q5_K_M o superior.
- Conviene respetar las dos plantillas de prompt (Proof y ### Instruction/### Response); usarlas de forma incorrecta puede degradar la calidad.

## Enlaces
- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor Qwen3-30B-A3B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Perfil del autor y serie de destilacion: https://huggingface.co/reaperdoesntknow
- Perfil del proveedor de datasets STEM: https://huggingface.co/0xZee
- Sitio del desarrollador: https://convergentintel.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
