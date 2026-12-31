# SixanAI/SixanAI-Fast-1.2-CODE

## Resumen

SixanAI Fast 1.2 CODE (identificador `SixanAI-Fast-1.2-CODE`) es un modelo especializado en generación de código y tareas de ingeniería de software desarrollado por SixanAI. Parte de `google/gemma-4-E2B-it` como modelo base y aplica un ajuste fino con LoRA sobre un dataset diversificado de código, SQL y razonamiento, seguido de una fusión lineal con el modelo original con un coeficiente alpha de 0.60. El resultado es un modelo orientado a baja latencia que conserva las trazas de razonamiento nativas de Gemma 4 (etiquetas think).

El modelo está pensado para escenarios donde el cumplimiento estricto de firmas de API y macros `#define` resulta crítico, así como para cálculos de temporización y ciclo de trabajo en contextos de hardware embebido. Mantiene la identidad de marca SixanAI y se distribuye en formato safetensors en BFloat16 y en GGUF cuantizado a 4 bits, lo que facilita tanto el despliegue en servidor con transformers como la inferencia local con Ollama o llama.cpp.

Su relevancia actual radica en que demuestra un flujo de especialización reproducible sobre un modelo Gemma 4 E2B, con licencia Apache 2.0 y artefactos listos para producción, aunque todavía no se han publicado los resultados de benchmarks de esta versión 1.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de `google/gemma-4-E2B-it` (Gemma 4), con ajuste fino LoRA y fusión lineal |
| Parametros totales | No disponible (el recuento de parámetros no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; los benchmarks se ejecutaron con `max_model_len=4096` |
| Tipos de cuantizacion | BFloat16 (pesos completos) y Q4_K_M (4 bits, GGUF); proyector multimodal en F16 |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BFloat16), GGUF (Q4_K_M y proyector F16) |

## Arquitectura y entrenamiento

El modelo se construye sobre la arquitectura Gemma 4 E2B en su variante instruct (`google/gemma-4-E2B-it`). El proceso de entrenamiento combina un ajuste fino con PEFT/LoRA sobre un dataset diversificado de código, SQL y refuerzo de razonamiento con preservación de trazas, seguido de una fusión lineal con el modelo base original usando alpha = 0.60. La model card indica que esta versión 1.2 sustituye a la 1.1 (que usaba alpha = 0.675) y que está pensada para mejorar la adherencia a firmas de API, macros `#define`, cálculos de temporización y ciclo de trabajo en hardware, además de la fiabilidad general en código.

La fusión con el modelo base actúa como regularizador, manteniendo capacidades generales mientras se preserva la especialización del LoRA. Se conservan las trazas de razonamiento nativas de Gemma 4 con etiquetas think, activables mediante la opción de plantilla de chat `enable_thinking`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Los tags indican uso de `peft` y `trl`, lo que sugiere un pipeline estándar de ajuste supervisado.

## Capacidades

- Generación de código en múltiples lenguajes, con soporte declarado para flujos de ingeniería de software.
- Generación y razonamiento con SQL dentro de los dominios entrenados.
- Cumplimiento estricto de firmas de API y macros `#define`, orientado a programación de sistemas y código embebido.
- Cálculos de temporización, ciclo de trabajo y otros parámetros propios de hardware embebido.
- Modo de razonamiento opcional mediante trazas nativas de Gemma 4 (etiquetas think), activable en la plantilla de chat.
- Capacidad multimodal de entrada (image-text-to-text según los tags), con proyector GGUF F16 distribuido junto al modelo.
- Soporte multilingüe.
- Conversación multi-turno con plantilla de chat.
- Compatibilidad con endpoints y con TGI (`text-generation-inference`).

## Casos de uso

- Generación de código en pipelines de desarrollo: el modelo puede integrarse en una herramienta de autocompletado o revisión que exija firmas de función exactas y consistencia con cabeceras existentes, aprovechando el ajuste específico sobre adherencia a API.
- Programación de firmware y sistemas embebidos: la especialización en macros `#define`, temporización y ciclo de trabajo lo hace adecuado para asistir en la escritura de drivers, tareas de temporización y configuración de periféricos.
- Generación de consultas SQL asistida: a partir de un esquema aportado en el prompt, el modelo puede producir consultas y explicaciones sin salir del dominio entrenado.
- Despliegue local con Ollama: los artefactos Q4_K_M y el `Modelfile` incluido permiten levantar un asistente de código en una estación de trabajo sin servidor dedicado.
- Asistente de revisión de código en entornos CI: al respetar firmas y macros, puede integrarse en validaciones automatizadas de cambios en código de sistemas, siempre con revisión humana.
- Razonamiento paso a paso en tareas técnicas: con `enable_thinking` activado, sirve para explicar algoritmos o depurar problemas de temporización mostrando la traza intermedia.
- Integración multimodal en herramientas de análisis: gracias al proyector F16 y la capacidad image-text-to-text, puede procesar capturas de esquemas o diagramas junto con texto en tareas de ayuda al desarrollo.

## Benchmarks y rendimiento

La model card publica resultados de versiones anteriores; los de la versión 1.2 están marcados como pendientes. Evaluación con `lm-evaluation-harness` (backend vLLM, `dtype=bfloat16`, `max_model_len=4096`, `--apply_chat_template`):

| Benchmark | Metrica | Muestras | Fast-1-CODE (v1) | Fast-1.1-CODE (0.675) | Fast-1.2-CODE (0.60) |
|---|---|---|---|---|---|
| GSM8K | strict / flexible | 1.319 | 54,51% / 61,49% | 60,42% / 68,99% | pendiente |
| IFEval | prompt strict / instr strict | 541 | 62,85% / 72,18% | 73,94% / 81,41% | pendiente |
| MMLU | acc | 14.042 | 54,83% | 53,33% | pendiente |
| WinoGrande | acc | 1.267 | 62,43% | 62,12% | pendiente |
| HellaSwag | acc / acc_norm | 10.042 | 48,49% / 61,84% | 47,80% / 60,80% | pendiente |
| ARC-Challenge | acc / acc_norm | 1.172 | 45,56% / 47,35% | 44,71% / 46,76% | pendiente |
| TruthfulQA (MC2) | acc | 817 | 46,77% | 47,32% | pendiente |

No se han publicado resultados de benchmarks de la versión 1.2 en la información disponible.

## Requisitos de hardware

- Pesos completos en BFloat16: el repositorio ocupa 14,6 GB y el archivo `model.safetensors` pesa 9,51 GB; se recomienda GPU con al menos 16 GB de VRAM para inferencia cómoda.
- GGUF Q4_K_M (3,18 GB): cabe en GPU de consumo con 6-8 GB de VRAM, como RTX 3060, RTX 4060 o RTX 4070; también permite ejecución en CPU con llama.cpp.
- Proyector multimodal F16 (940 MB): se suma a los requisitos si se usa la capacidad de visión en formato GGUF.
- GPU recomendadas para servidor: A100, H100 o L40S para despliegues con vLLM y contextos cercanos a 4096 tokens.
- Opciones de despliegue: `transformers` (device_map="auto"), TGI, vLLM (backend usado en la evaluación), llama.cpp y Ollama con el `Modelfile` incluido.
- Latencia y throughput: no disponibles; el modelo se posiciona como "low-latency" pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SixanAI Fast 1.2 CODE | No disponible | No disponible (eval. a 4096) | Apache 2.0 | safetensors + GGUF + Modelfile | Especializado en código; benchmarks v1.2 pendientes |
| google/gemma-4-E2B-it | No disponible | No disponible | Apache 2.0 | Modelo base oficial | Base del anterior; sin especialización en código |
| SixanAI Fast 1 (general) | No disponible | No disponible | Apache 2.0 | Hugging Face | Variante general de conversación y razonamiento del mismo autor |
| SixanAI Fast 1.1 CODE | No disponible | No disponible | Apache 2.0 | Hugging Face | Versión previa con alpha 0,675 y benchmarks publicados |

Los datos de parámetros y contexto de los modelos comparables no están disponibles en la información proporcionada; la comparación se limita a licencia, disponibilidad y posicionamiento.

## Limitaciones y advertencias

- Los benchmarks de la versión 1.2 están pendientes; los resultados publicados corresponden a versiones anteriores y no garantizan el rendimiento actual.
- Riesgo de alucinación en código y en explicaciones técnicas, especialmente fuera de los dominios de entrenamiento (API, macros y temporización); se recomienda validación humana y tests automáticos.
- El contexto efectivo en evaluación se limitó a 4096 tokens; no se especifica la longitud máxima soportada, por lo que no debe asumirse una ventana mayor.
- Licencia Apache 2.0 permite uso comercial, pero la model card remite a `TERMS.md` (Responsible Use Guidelines) y a `NOTICE` para condiciones de atribución sobre el modelo base de Google.
- El modelo se presenta como especializado en código y razonamiento preservado; para conversación general el autor recomienda otra variante (SixanAI Fast 1), por lo que puede degradarse el desempeño en tareas generales.
- Sin verificación independiente del recuento de parámetros, lo que impide confirmar los requisitos exactos de memoria en otros formatos.
- Capacidades multilingües declaradas sin evaluación publicada; se desconoce la calidad por idioma.
- La capacidades multimodales dependen de usar el proyector F16, que añade complejidad de despliegue en configuración GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1.2-CODE
- Versión anterior: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Variante general: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
