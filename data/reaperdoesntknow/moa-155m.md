# reaperdoesntknow/MoA-155M

## Resumen

MoA-155M es un modelo de generacion de texto en ingles de 155 millones de parametros publicado por el usuario reaperdoesntknow en Hugging Face, dentro de la coleccion que el autor asocia a Convergent Intelligence LLC y a su marco teorico denominado Discrepancy Calculus. El modelo se distribuye con licencia Apache 2.0 y se presenta como un modelo de transformers para la tarea de text-generation, entrenado o ajustado sobre los datasets TIGER-Lab/MathInstruct y yahma/alpaca-cleaned.

Por su tamano y por los datos declarados, el modelo encaja en la categoria de modelos pequenos ajustados con instrucciones, orientados a tareas de razonamiento matematico basico y seguimiento de instrucciones en ingles. La model card publicada es la plantilla autogenerada de Hugging Face y no contiene informacion tecnica cumplimentada: la mayoria de los campos aparecen como "[More Information Needed]".

Su relevancia practica es limitada pero concreta: al tratarse de un checkpoint de 155M de parametros y 0,4 GB de repositorio, puede ejecutarse en hardware muy modesto (incluso CPU o GPU consumer de gama baja) y sirve como caso de estudio de ajuste fino de instrucciones sobre modelos pequenos, asi como para experimentar con el marco DISC descrito por el autor. No obstante, la ausencia de documentacion tecnica verificable obliga a tratar sus capacidades como no confirmadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia no especificada; la model card no detalla la arquitectura) |
| Parametros totales | 155M (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio de 0,4 GB, compatible con cuantizacion posterior a fp16/bf16 mediante herramientas externas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de transformers (safetensors/PyTorch; el repo ocupa 0,4 GB) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura concreta. El identificador y el tamano (155M) son compatibles con un transformer decoder-only de escala pequena, pero la model card no confirma capa, dimensiones, numero de cabezas ni funcion de activacion. Tampoco se documenta si emplea atencion completa, atencion lineal u otra variante.

Los unicos datos de entrenamiento declarados son los datasets TIGER-Lab/MathInstruct y yahma/alpaca-cleaned, lo que sugiere un ajuste fino supervisado orientado a instrucciones y matematicas. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset, la existencia de RLHF, DPO u otras fases de alineamiento, ni los hiperparametros. La model card menciona el marco Discrepancy Calculus (DISC) del autor, con conceptos como operador de discrepancia, jump sets y ghost imprinting, pero no aporta detalles de como se aplico al entrenamiento de este checkpoint.

## Capacidades

- Generacion de texto en ingles.
- Seguimiento de instrucciones (ajuste sobre alpaca-cleaned).
- Razonamiento matematico basico (ajuste sobre MathInstruct).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso

- Prototipado de pipelines de generacion de texto en local: el modelo cabe en 0,4 GB, por lo que puede cargarse en cualquier portatil con transformers para probar flujos de inferencia sin GPU dedicada.
- Experimentacion academica con ajuste de instrucciones en modelos pequenos: sirve como punto de partida para reproducir o comparar tecnicas de fine-tuning sobre alpaca-cleaned y MathInstruct en un presupuesto de computo minimo.
- Generacion de respuestas a problemas aritmeticos sencillos en entornos educativos: su ajuste sobre MathInstruct lo hace adecuado para demos de resolucion de ejercicios basicos, siempre con validacion humana.
- Evaluacion de marcos teoricos de entrenamiento: investigadores interesados en el marco DISC pueden usar este checkpoint como referencia para estudiar los conceptos descritos por el autor.
- Generacion de texto en aplicaciones embebidas o edge: con 155M de parametros y licencia Apache 2.0, es viable integrarlo en dispositivos con recursos limitados para tareas de texto corto.
- Base para fine-tuning posterior en dominios especificos en ingles: al ser un modelo pequeno y permisivo en licencia, puede reajustarse con datasets propios para tareas acotadas de clasificacion o generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,6 GB en fp16/bf16 (155M de parametros), y menos de 0,2 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente llama.cpp, Ollama o vLLM si se generan pesos GGUF o se confirma compatibilidad, aunque no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoA-155M | 155M | No disponible | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M | 2048 tokens | Apache 2.0 | Hugging Face |

La comparativa se ofrece a titulo orientativo por escala de parametros; no hay datos de rendimiento de MoA-155M que permitan comparaciones cuantitativas.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face y no documenta arquitectura, datos de entrenamiento ni evaluacion; la mayoria de los campos figuran como "[More Information Needed]".
- Riesgo de alucinacion elevado por el tamano reducido del modelo y la ausencia de datos de alineamiento documentados.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Longitud de contexto desconocida, lo que dificulta planificar su uso en tareas que requieran ventanas largas.
- Sin benchmarks publicados, no es posible verificar su calidad frente a alternativas de tamano similar.
- La licencia Apache 2.0 permite uso comercial, pero la falta de documentacion sobre el origen de los datos de entrenamiento impide evaluar riesgos de sesgo o de contaminacion de datos.
- El marco DISC y las referencias del autor no han sido validados de forma independiente en la informacion disponible; deben tratarse como afirmaciones del autor.
- No se recomienda su uso en produccion sin una evaluacion propia previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/MoA-155M
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Documento Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Dataset TIGER-Lab/MathInstruct: https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
