# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 1,7B parametros efectivos (2,03B totales) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC (Research Division). Se trata de un modelo destilado a partir de Qwen3-30B-A3B-Thinking-2507 mediante una metodologia propietaria denominada Topological Knowledge Distillation (TKD), que descompone la transferencia de conocimiento en tres componentes: destilacion suave (KL clasica), correcciones de salto en fronteras conceptuales y correcciones de deriva (componente Cantor). El modelo parte de un estudiante Qwen3-1.7B previamente ajustado (Disctil-Qwen3-1.7B) y se entrena sobre un corpus de chain-of-thought de fisica de unas 1.599 muestras.

La innovacion principal es el formato DualMind, que estructura cada respuesta en tres bloques: derivacion libre, autoevaluacion adversarial y respuesta final sintetizada. Esto convierte un modelo de 1,7B en un generador de razonamiento dialectico autocritico sin necesidad de multiples modelos. El contexto es de 40.960 tokens, lo que lo hace adecuado para tareas de razonamiento largo con presupuesto de memoria reducido. Licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (~2,03B; 1,7B efectivos segun el autor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No especificados en la model card; pesos en BF16/FP16 para inferencia, FP32 en entrenamiento |
| Idiomas soportados | No disponible (la model card no declara idiomas; hereda el comportamiento multilingue de Qwen3) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Dimension oculta | 2048 |
| Capas | 28 |
| Cabezas de atencion | 16 (Q) / 8 (KV) con GQA |
| Tamano intermedio | 6144 |
| Vocabulario | 151.936 tokens |

## Arquitectura y entrenamiento

La arquitectura base es Qwen3ForCausalLM, un transformer decoder-only con Grouped Query Attention (16 cabezas de consulta y 8 de clave-valor), 28 capas, dimension oculta de 2048 y capa intermedia de 6144. El vocabulario es de 151.936 tokens y el contexto maximo de 40.960 tokens. El modelo no es MoE: todos los parametros se activan en cada pasada.

El entrenamiento se estructura en una cadena de destilacion: Qwen3-1.7B base → DiStil-Qwen3-1.7B-uncensored (SFT sin censura) → Disctil-Qwen3-1.7B (refinamiento DISC) → TopologicalQwen (TKD desde el profesor Qwen3-30B-A3B-Thinking-2507 con formato DualMind). El corpus de entrenamiento contiene aproximadamente 1.599 muestras de chain-of-thought de fisica: ecuaciones diferenciales (636), mecanica teorica (307), electromagnetismo (580) y relatividad general (76). Cada muestra se reestructura en bloques explore, examine y response.

El pipeline TKD tiene cuatro fases: (1) cacheo de logits del profesor con compresion top-64; (2) pasada topologica DISC con deteccion de saltos a 3 sigma y amplificacion 1,25x; (3) ventaneo adaptativo guiado por topologia (ventanas de 512 tokens con solapamiento 32-128); (4) destilacion continua ordenada por curriculum con ponderacion de prueba que decae de 2,25x a 1,1x y alpha de KD que sube de 0 a 0,45. Hiperparametros clave: batch efectivo 32, LR coseno 5e-6 → 5e-7, temperatura 2,0, weight decay 1e-3, gradient clip 1,0, precision BF16 con autocast.

## Capacidades

- Generacion de texto con razonamiento estructurado en tres fases (explore, examine, response) mediante el formato DualMind.
- Razonamiento matematico y fisico de nivel universitario, entrenado especificamente con chain-of-thought de ecuaciones diferenciales, mecanica, electromagnetismo y relatividad.
- Autocritica adversarial: el bloque examine permite al modelo detectar errores en su propia derivacion antes de emitir la respuesta final.
- Generacion de codigo y matematica: hereda capacidades de Qwen3 aunque con menor profundidad que el profesor.
- Conversacion multi-turno: pipeline text-generation, compatible con text-generation-inference y endpoints.
- Contexto largo de 40.960 tokens para documentos tecnicos y derivaciones extensas.
- Capacidades multilingues: heredadas de Qwen3, aunque no declaradas explicitamente en la model card.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la model card.

## Casos de uso

- Tutoria de fisica y matematicas a nivel universitario: el modelo genera derivaciones paso a paso en el bloque explore, se autocritica en examine y entrega una respuesta limpia en response, lo que permite al estudiante ver el proceso de verificacion.
- Generacion de soluciones verificadas para problemas de ecuaciones diferenciales: el bloque examine actua como filtro de errores antes de mostrar la respuesta final, reduciendo alucinaciones en calculos.
- Asistente de investigacion con contexto largo: sus 40.960 tokens permiten cargar papers completos de fisica teorica y hacer preguntas sobre ellos con trazabilidad del razonamiento.
- Despliegue en edge: con 1,7B parametros efectivos cabe en GPUs de consumo (RTX 3060/4060 en cuantizacion 4 bits) y en entornos con presupuesto de VRAM reducido, manteniendo contexto de 40K.
- Prototipado de pipelines de razonamiento dialectico: el formato DualMind sirve como base para experimentar con auto-critica y verificacion en modelos pequenos, sin necesitar un segundo modelo.
- Generacion de datos sinteticos de razonamiento: los bloques explore y examine pueden usarse como corpus para entrenar otros modelos o para evaluar la calidad de derivaciones.
- Educacion asistida por IA en entornos con recursos limitados: al ser Apache 2.0 y caber en hardware modesto, es desplegable en aulas o laboratorios sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB en BF16/FP16 (pesos de 2,03B parametros), ~2,2 GB en cuantizacion 4 bits, ~1,2 GB en 3 bits.
- GPU recomendadas: RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090, A100, H100. Cabe en cualquier GPU con al menos 6 GB de VRAM en BF16.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4070 y superiores, incluso con cuantizacion 4 bits en GPUs de 4 GB.
- Opciones de despliegue: transformers (libreria principal declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se convierten los pesos a GGUF (no se distribuye GGUF en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TopologicalQwen | 2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | 32.768 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Thinking | 30B (3B activos) | 128K | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 | MIT | Hugging Face |

TopologicalQwen se posiciona como una alternativa destilada de Qwen3-1.7B con contexto ligeramente superior (40.960 frente a 32.768) y formato DualMind propietario. Frente a DeepSeek-R1-Distill-Qwen-1.5B, comparte tamano similar y enfoque de destilacion desde un modelo grande, pero TopologicalQwen anade la descomposicion topologica del conocimiento. El profesor Qwen3-30B-A3B-Thinking tiene 30B parametros y contexto de 128K, pero requiere ~60 GB en BF16, muy por encima de los 4 GB de TopologicalQwen.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. El entrenamiento del estudiante parte de una version uncensored, lo que puede reducir los filtros de seguridad respecto al Qwen3 base.
- Riesgo de alucinacion: presente en cualquier modelo de 1,7B; el bloque examine mitiga pero no elimina errores en derivaciones largas.
- Limitaciones de contexto: 40.960 tokens, inferior a los 128K del profesor; en tareas que excedan ese limite el modelo pierde informacion.
- Limitaciones de idioma: la model card no declara idiomas soportados; el comportamiento multilingue se hereda de Qwen3 pero no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Caveat de produccion: el formato DualMind exige que el prompt termine con la etiqueta de apertura del bloque explore; si no se respeta, la salida puede degradarse. El modelo responde con etiquetas explore, examine y response que deben parsearse en produccion.
- El modelo esta entrenado casi exclusivamente con datos de fisica (1.599 muestras), por lo que su rendimiento fuera de ese dominio sera inferior al de Qwen3-1.7B original.
- No se han publicado benchmarks que permitan verificar las afirmaciones de mejora frente a la destilacion estandar.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Estudiante DISC: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Paper de metodologia (DOI): https://doi.org/10.57967/hf/8165
