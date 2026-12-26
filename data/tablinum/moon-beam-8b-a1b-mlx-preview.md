# tablinum/Moon-Beam-8B-A1B-MLX-Preview

## Resumen

Moon-Beam 1 · 8B-A1B · MLX mixed-bit es una cuantización en formato MLX del modelo de mezcla de expertos (MoE) Moon-Beam-8B-A1B, desarrollado por el usuario tablinum. El modelo combina unos 8.000 millones de parámetros totales con aproximadamente 1.000 millones activos por token y una ventana de contexto de 131.072 tokens. El repositorio ocupa 4,9 GB en safetensors, con los expertos almacenados en 4 bits y el resto de los pesos en 8 bits, pensado para ejecutarse en Macs con Apple silicon mediante la librería `mlx-lm`.

Su rasgo diferenciador es que está entrenado para responder a partir de pasajes recuperados de una librería consultable (denominada "engram"), no solo de su conocimiento parametrizado. Según la model card, con la librería abierta respondió 601 de 1.000 preguntas de SimpleQA, frente a 30 con la librería cerrada. Se distribuye bajo licencia MIT y declara soporte de etiquetas think y de *tool calling*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts, familia `bailing_hybrid` (según etiquetas del repo) |
| Parametros totales | 8B (según denominación del modelo; recuento del hub no verificado) |
| Parametros activos | ~1B por token (A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | MLX mixed-bit (expertos en 4 bits, resto en 8 bits); el autor recomienda temperatura 1.0, top-p 0.95, top-k 20 |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 4,92 GB; repositorio de 4,9 GB) |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos con unos 8.000 millones de parámetros totales y aproximadamente 1.000 millones activos por token, etiquetado como `bailing_hybrid` y `moe`. El contexto alcanza 131.072 tokens. El modelo está diseñado de forma específica para responder a partir de pasajes recuperados que una librería consultable ("engram") le entrega en la petición, y no solo desde sus pesos; el autor publica también el dataset de la librería (`tablinum-3`) y un script de evaluación (`engram_eval.py`).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí indica que el modo *thinking* está activado por defecto y puede desactivarse con el argumento `enable_thinking: false` en la plantilla de chat. La cuantización MLX mixed-bit reproduce el siguiente token de los pesos BF16 originales el 96,75 % de las veces en chat, código y matemáticas, y el 90,92 % en WikiText.

## Capacidades

- Generación de texto conversacional en inglés, con modo de razonamiento (*thinking*) activado por defecto con etiquetas think.
- Soporte de *tool calling* / *function calling*, según las etiquetas del repositorio.
- Respuesta fundada en pasajes recuperados mediante la herramienta de librería (integrable con el proxy `terrabeam`).
- Ventana de contexto larga de 131.072 tokens, útil para diálogos multi-turno y documentos extensos.
- Ejecución en servidor estilo OpenAI (`mlx_lm.server` en `http://127.0.0.1:8000/v1`).
- Capacidad multilingüe limitada: solo inglés declarado.

## Casos de uso

- Respuesta a preguntas factuales con recuperación: con la librería abierta el modelo contestó 601 de 1.000 preguntas de SimpleQA (frente a 30 con la librería cerrada); el patrón es idóneo para asistentes con fuentes verificables.
- Asistente personal local en Mac con Apple silicon: el archivo de 4,92 GB se ejecuta con `mlx-lm` sin GPU dedicada, usando el servidor compatible con OpenAI para integrarlo en aplicaciones.
- Búsqueda y consulta sobre wikis corporativas: el proxy `terrabeam` añade pasajes recuperados a cada petición, lo que permite construir un asistente documental sobre internos.
- Evaluación de sistemas RAG: el modelo sirve como banco de pruebas para medir cuánto mejora la precisión factual al activar la herramienta de librería (EngramBench pasó de 12,1 % a 86,5 %).
- Automatización de agentes con herramientas: gracias al soporte de *tool calling*, puede invocar funciones en flujos multi-paso (consultar tablas, buscar entradas) que el proxy expone.
- Prototipado rápido en investigación: con la versión de 8 bit (8,87 GB) se obtiene mayor fidelidad (99,20 % / 97,40 % frente a BF16) si se necesita reproducción casi exacta.

## Benchmarks y rendimiento

| Prueba | Configuración | Resultado |
|---|---|---|
| SimpleQA (1.000 preguntas) | Librería abierta | 601 aciertos |
| SimpleQA (1.000 preguntas) | Librería cerrada | 30 aciertos |
| EngramBench (503 preguntas) | Sin librería | 12,1 % |
| EngramBench (503 preguntas) | Con librería | 86,5 % |
| AA-Omniscience (200 preguntas) | Sin librería | 10,5 % |
| AA-Omniscience (200 preguntas) | Con librería | 28,0 % |
| Fidelidad de cuantización (MLX mixed-bit) | Chat, código y matemáticas | 96,75 % de mismo token siguiente |
| Fidelidad de cuantización (MLX mixed-bit) | WikiText | 90,92 % de mismo token siguiente |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Safari en Mac con Apple silicon (requisito declarado); el archivo de este repo pesa 4,92 GB y el de la variante de 8 bits, 8,87 GB.
- No hay cifras de VRAM para GPU dedicadas en la información; está pensado para memoria unificada de Apple silicon.
- Opciones de despliegue: `mlx-lm>=0.32` mediante `mlx_lm.generate` o `mlx_lm.server` (puerto 8000), con `terrabeam proxy` delante (puerto 8090) para añadir la librería. Existe además una compilación GGUF en `tablinum/Moon-Beam-8B-A1B-GGUF`.
- La librería por defecto pesa 6,6 GB y se descarga en el primer arranque; el paquete opcional de Wikipedia pesa 33,6 GB.
- Latencia y throughput no disponibles; la model card solo advierte de usar los parámetros de muestreo y longitud indicados para evitar bucles de repetición.

## Comparativa con modelos similares

No se dispone de datos de benchmarks MMLU/HumanEval/GSM8K ni de alternativas comparables dentro de la información proporcionada. La única comparación disponible es entre las propias variantes del autor:

| Variante | Tamaño | Fidelidad (chat, código, matemáticas) | Fidelidad (WikiText) |
|---|---|---|---|
| MLX mixed-bit (este repo) | 4,92 GB | 96,75 % | 90,92 % |
| MLX 8-bit | 8,87 GB | 99,20 % | 97,40 % |
| Q8_0 | no disponible | 99,18 % | 97,20 % |
| Q6_K | no disponible | 98,92 % | 96,74 % |
| Q4_K_M | no disponible | 97,65 % | 92,74 % |

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe documentado.
- El rendimiento factual depende críticamente de la librería: con ella cerrada, SimpleQA cae a 30/1.000, por lo que en producción sin recuperación la precisión es muy baja.
- Riesgo de alucinación en preguntas factuales fuera de la librería; el autor recomienda no usarlo sin la herramienta de recuperación para ese tipo de tareas.
- La decodificación greedy puede entrar en bucles de repetición; es necesario fijar temperatura 1.0, top-p 0.95, top-k 20 y max-tokens 32768.
- `mlx_lm` corta por defecto a 100 tokens en `generate` y 512 en `server`; hay que ampliar el límite explícitamente.
- Requiere Apple silicon; no se ofrecen instrucciones para CUDA ni otras plataformas en este repo (usar el GGUF para ello).
- Licencia MIT, sin restricciones conocidas para uso comercial, pero el modelo está etiquetado como "Preview" y con `custom_code`, lo que implica revisar el código cargado al ejecutarlo.
- Los recuentos de parámetros no han sido verificados y la model card no detalla sesgos conocidos ni datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-Preview
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Compilación GGUF: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Variante 8-bit: https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX-8bit
- Dataset de la librería: https://huggingface.co/datasets/tablinum/tablinum-3
- Resultados calificados (stats): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF/tree/main/stats
- Script de evaluación: https://huggingface.co/datasets/tablinum/tablinum-3/blob/main/code/engram_eval.py
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Release de terrabeam: https://github.com/chadstthomas-svg/terrabeam/releases/tag/v0.7.5
