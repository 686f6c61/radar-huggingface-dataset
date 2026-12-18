# Tool-Deference/Qwen3-0.6B-SFT-Clean-Tool-Use

## Resumen

Qwen3-0.6B-SFT-Clean-Tool-Use es un checkpoint de ajuste fino supervisado (SFT) de parametros completos en precision BF16 sobre el modelo base Qwen/Qwen3-0.6B, publicado por el usuario Tool-Deference. No es un modelo de proposito general nuevo, sino un artefacto de investigacion disenado para estudiar si los modelos de lenguaje ceden ante respuestas de herramientas incorrectas (el fenomeno denominado "tool deference"). El modelo se entrena con 10.000 trayectorias limpias de uso de herramientas del dataset Dolci.

Con 596.049.920 parametros (aproximadamente 0,6 mil millones), el modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B y su ventana de contexto, pero el entrenamiento se limita a secuencias de 4.096 tokens. Su relevancia es metodologica: sirve como linea base controlada para comparar el comportamiento de deferencia a herramientas frente a otros checkpoints de la misma coleccion (por ejemplo, variantes entrenadas con errores inyectados).

El checkpoint se distribuye en formato safetensors consolidado (no fragmentado), con tokenizer y plantilla de chat incluidos, y es compatible con transformers y text-generation-inference. No dispone de descargas ni likes en el momento de la consulta, y la licencia no esta declarada en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-0.6B) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; el modelo base Qwen3-0.6B soporta contexto mayor, no especificado en la model card) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16, consolidado, no fragmentado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only denso de unos 0,6 mil millones de parametros. El ajuste es de parametros completos (full-parameter SFT) en BF16, sin LoRA ni adaptadores, ejecutado en una sola GPU con FlashAttention 2 y gradient checkpointing para reducir memoria de activaciones.

La receta de entrenamiento esta documentada con detalle: 10.000 ejemplos del dataset Tool-Deference/dolci-tool-use-10k-clean (trayectorias de uso de herramientas muestreadas de forma determinista con semilla 42 y truncadas a 4.096 tokens renderizados), 1 epoca, 625 pasos de optimizador, batch efectivo de 16 (microbatch 1 por GPU con acumulacion de gradientes de 16 pasos), tasa de aprendizaje 1e-5 con scheduler coseno, weight decay 0,1 y packing desactivado. La semilla global es 42. La innovacion tecnica no reside en la arquitectura, sino en el diseno experimental: el checkpoint actua como condicion de control "limpia" para medir deferencia a herramientas erroneas frente a checkpoints entrenados con datos que contienen errores.

## Capacidades

- Generacion de texto conversacional en formato chat (el checkpoint incluye plantilla de chat).
- Uso de herramientas (tool calling / function calling), aprendido a partir de trayectorias Dolci.
- Razonamiento multi-turno dentro de la ventana de 4.096 tokens.
- Capacidad multilingue: no documentada en la model card; depende del modelo base Qwen3-0.6B, pero no se especifica.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- El modelo esta orientado a investigacion sobre deferencia a respuestas de herramientas, no a despliegue generalista.

## Casos de uso

- Investigacion sobre deferencia a herramientas: el checkpoint sirve como linea base limpia para comparar, mediante evaluacion controlada, la tasa a la que el modelo acepta respuestas erroneas de una herramienta frente a checkpoints entrenados con errores inyectados.
- Evaluacion de robustez en pipelines de agentes: permite medir, en un modelo pequeno y reproducible, si el agente corrige o propaga errores devueltos por APIs antes de escalar el analisis a modelos mayores.
- Prototipado de asistentes con tool calling en entornos de bajo recurso: con 0,6 B de parametros y BF16, cabe en GPUs consumer y permite iterar rapidamente sobre plantillas de chat y esquemas de herramientas.
- Generacion de datos sinteticos de trayectorias de herramientas: el modelo puede producir llamadas y respuestas de ejemplo para aumentar datasets de entrenamiento, siempre que se filtre la calidad de las salidas.
- Banco de pruebas de infraestructura de inferencia: su tamano reducido lo hace adecuado para validar despliegues con transformers o text-generation-inference antes de mover cargas a modelos de mayor escala.
- Analisis academico de SFT a parametros completos: la receta documentada (625 pasos, lr 1e-5, batch 16) permite reproducir el experimento y estudiar el efecto del ajuste completo en un modelo de 0,6 B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1,2 GB para pesos (el repositorio ocupa 1,2 GB), mas activaciones y cache KV; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,6-0,8 GB para pesos; en 4 bits, alrededor de 0,3-0,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, con holgura, incluso en GPUs de gama de entrada.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp/Ollama si se genera una conversion GGUF, aunque el autor no publica variantes cuantizadas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tool-Deference/Qwen3-0.6B-SFT-Clean-Tool-Use | 596 M | 4.096 tokens (entrenamiento) | SFT de investigacion en tool deference | No disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-0.6B | ~0,6 B | Contexto mayor segun model card del base (no especificado aqui) | Modelo base generalista | No disponible en esta ficha | Hugging Face |
| Otros checkpoints de la coleccion Tool-Deference | ~0,6 B | 4.096 tokens | Variantes con errores inyectados para comparar deferencia | No disponible | Hugging Face (coleccion tool-error-analysis-finetuning) |

El modelo no compite en rendimiento generalista con modelos de su misma escala; su valor es comparativo dentro de la coleccion de Tool-Deference. No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-0.6B, hereda los sesgos del modelo base, que no se detallan.
- Riesgo de alucinacion: presente como en cualquier modelo de 0,6 B; el ajuste especifico en trayectorias de herramientas puede aumentar la propension a aceptar salidas de herramientas sin verificarlas, que es precisamente el fenomeno estudiado.
- Limitaciones de contexto: el entrenamiento se limita a 4.096 tokens; no se documenta el comportamiento mas alla de esa longitud.
- Limitaciones de idioma: no se especifican idiomas soportados; no hay garantia de calidad fuera del ingles si el dataset Dolci es mayoritariamente anglofono.
- Restricciones de licencia: la licencia no esta declarada en los metadatos ni en la model card, por lo que no se puede asumir uso comercial sin consultar al autor y al modelo base.
- Caveat para produccion: es un checkpoint de investigacion con 0 descargas y sin evaluacion publicada; no se recomienda su uso en produccion sin una evaluacion propia de calidad, seguridad y robustez.
- El modelo esta disenado para estudiar deferencia a herramientas; su comportamiento en escenarios reales con APIs ruidosas puede diferir del observado en el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tool-Deference/Qwen3-0.6B-SFT-Clean-Tool-Use
- Dataset de entrenamiento: https://huggingface.co/datasets/Tool-Deference/dolci-tool-use-10k-clean
- Repositorio de codigo: https://github.com/QinyuanWu0710/tool_deference
- Coleccion de modelos: https://huggingface.co/collections/Tool-Deference/tool-error-analysis-finetuning-6b246020da662bc1c84d6a37
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
