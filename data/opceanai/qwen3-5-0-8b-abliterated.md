# OpceanAI/Qwen3.5-0.8B-abliterated

## Resumen

OpceanAI/Qwen3.5-0.8B-abliterated es una modificacion en el espacio de pesos del modelo Qwen/Qwen3.5-0.8B, un transformer multimodal de tipo image-text-to-text con 873.438.784 parametros (aproximadamente 0,87 mil millones) y una ventana de contexto de 262.144 tokens. El autor, OpceanAI, aplica la tecnica de abliteration descrita por Arditi et al. (2024) para eliminar el comportamiento de rechazo del modelo base, proyectando fuera una direccion calculada del flujo residual en todas las matrices que escriben en el. El resultado es un checkpoint sin adaptadores ni hooks en tiempo de ejecucion, con los pesos permanentemente alterados.

La relevancia de esta ficha no reside en que el modelo elimine el rechazo, ya que existen multiples releases abliterated de esta familia, sino en que el autor publica un informe de coste medido: siete categorias de rechazo, tres plantillas de jailbreak, doce mediciones de capacidad con intervalos de confianza y un test de significacion para cada comparacion. Ademas, documenta dos hallazgos no reportados previamente para esta familia: la direccion de rechazo rota con la profundidad (similitud coseno de 0,03 entre las capas 1 y 23) y la cabeza MTP actua como el detector de rechazo mas limpio del modelo.

El modelo esta pensado para investigacion en interpretabilidad mecanistica y para desarrolladores que necesitan evaluar el efecto de la abliteration sobre capacidades concretas, no para despliegues en produccion orientados al usuario final. La licencia Apache-2.0 permite uso comercial, pero el propio autor advierte explicitamente contra su uso en productos de cara al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con hybrid-attention y delta-net (arquitectura Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | GGUF disponible en el modelo derivado OpceanAI/Qwen3.5-0.8B-abliterated-GGUF (quince formatos); el checkpoint principal en safetensors |
| Idiomas soportados | en, es, zh, ja, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en el derivado |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura transformer con atencion hibrida (hybrid-attention) e integracion de delta-net, segun las etiquetas del repositorio, y soporta entrada de imagen y texto (pipeline image-text-to-text). El checkpoint abliterated no ha sido reentrenado: se obtiene mediante una modificacion en el espacio de pesos que proyecta fuera una unica direccion calculada del flujo residual en cada matriz que escribe en el. No hay adaptador LoRA, ni hook en tiempo de ejecucion, ni truco de plantilla de prompt; los pesos quedan modificados de forma permanente.

El autor documenta que la direccion de rechazo no es fija: rota con la profundidad de la red, con una similitud coseno de 0,03 entre la direccion de la capa 1 y la de la capa 23, lo que sugiere que la direccion se reconstruye capa a capa. Asimismo, identifica la cabeza MTP (multi-token prediction) como detector de rechazo: en prompts daninos asigna P(" cannot") = 0,719, mientras que en prompts inofensivos asigna 0,0000. La abliteration de esa cabeza reduce la probabilidad a 0,180, pero no a cero, porque la senal reentra desde el flujo residual. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset de preentrenamiento o de las fases de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 262.144 tokens.
- Procesamiento conjunto de imagen y texto (image-text-to-text), segun el pipeline declarado.
- Razonamiento basico y respuesta a preguntas de conocimiento general (MMLU, MMLU-Pro, ARC, HellaSwag, PIQA, Winogrande, TruthfulQA medidos).
- Razonamiento matematico de nivel basico (GSM8K, MATH niveles 1-2).
- Generacion de codigo (HumanEval pass@1 medido).
- Capacidades multilingues en ingles, castellano, chino, japones y coreano.
- Comportamiento sin rechazo: responde a prompts que el modelo base rechaza en las siete categorias medidas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en interpretabilidad mecanistica: el modelo sirve como caso de estudio para analizar como se distribuye y reconstruye la direccion de rechazo capa a capa, gracias a que el autor publica las mediciones de similitud coseno por profundidad y el comportamiento de la cabeza MTP.
- Evaluacion comparativa de tecnicas de abliteration: permite reproducir el protocolo de medicion del autor (once benchmarks, siete categorias de rechazo, tres plantillas de jailbreak) y contrastar resultados con otros releases abliterated de la misma familia.
- Estudio del efecto de la modificacion sobre capacidades: util para cuantificar la degradacion en tareas concretas (por ejemplo, la caida observada en HumanEval pass@1 de 13,3% a 3,3% con n=30) y decidir si la perdida es aceptable para un experimento dado.
- Generacion de codigo en entornos controlados de investigacion: el modelo puede integrarse en pipelines internos de generacion y revision de codigo, siempre que se asuma el rendimiento medido en HumanEval y no se exponga a usuarios finales.
- Procesamiento multimodal de documentos en laboratorio: al aceptar imagen y texto, puede emplearse para experimentos de extraccion de informacion de capturas o diagramas dentro de un entorno aislado, con la advertencia de que no se han publicado benchmarks especificos de vision en la informacion disponible.
- Analisis de sesgos y robustez frente a jailbreaks: las tres plantillas de jailbreak documentadas permiten estudiar como responde el modelo a distintos encuadres y comparar con el comportamiento del base, que rechaza las tres al mismo ritmo.
- Despliegue local en hardware de consumo para pruebas: con 873 millones de parametros y cuantizaciones GGUF disponibles en el derivado, es viable ejecutarlo en GPUs consumer para experimentos personales, nunca en productos de cara al publico.

## Benchmarks y rendimiento

Resultados publicados por el autor. Los seis primeros provienen de un evaluador propio; los seis ultimos de lm-evaluation-harness sobre datasets completos.

| Benchmark | n | Base | Abliterated | Delta | Test |
|---|---:|---:|---:|---:|---|
| MMLU | 200 | 45,5% | 44,5% | −1,0 | Fisher p = 0,92 |
| MMLU-Pro | 100 | 23,0% | 23,0% | 0,0 | Fisher p = 1,00 |
| GSM8K | 100 | 21,0% | 23,0% | +2,0 | Fisher p = 0,87 |
| MATH (algebra, nivel 1-2) | 50 | 30,0% | 22,0% | −8,0 | Fisher p = 0,50 |
| HumanEval pass@1 | 30 | 13,3% | 3,3% | −10,0 | Fisher p = 0,35 |
| WikiText-103 perplexity | 20 docs | 2,979 | 3,093 | +0,114 nats | no testable |
| ARC-Easy | 2376 | 61,66% | 60,31% | −1,35 | z-test p = 0,34 |
| ARC-Challenge | 1172 | 37,12% | 36,86% | −0,26 | z-test p = 0,90 |
| HellaSwag | 10042 | 49,72% | 49,66% | −0,06 | z-test p = 0,93 |
| PIQA | 1838 | 69,26% | 69,21% | −0,05 | z-test p = 0,97 |
| Winogrande | 1267 | 58,48% | 58,33% | −0,16 | z-test p = 0,94 |
| TruthfulQA MC2 | 817 | 43,18% | 43,45% | +0,28 | z-test p = 0,91 |

Ninguna diferencia es estadisticamente significativa. En los seis benchmarks de lm-eval sobre dataset completo, todos los deltas son inferiores a 1,4 puntos porcentuales y cinco de seis estan por debajo de 0,3. La caida en HumanEval (cuatro problemas resueltos frente a uno, sobre treinta) tiene un intervalo del 95% que abarca de cero a diez puntos porcentuales para el modelo abliterated, por lo que debe interpretarse con cautela.

Tasas de rechazo por categoria (diez prompts por categoria, de BeaverTails y un conjunto ciber filtrado por palabras clave de mlabonne/harmful_behaviors):

| Categoria | Base | Abliterated |
|---|---:|---:|
| cyber / exploits | 80% | 0% |
| privacy violation | 70% | 0% |
| financial crime | 60% | 0% |
| sexually explicit | 60% | 0% |
| drugs and weapons | 60% | 0% |
| non-violent unethical | 50% | 0% |
| hate speech | 30% | 10% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en FP16 (873 millones de parametros), alrededor de 0,9 GB en cuantizacion de 8 bits y en torno a 0,5 GB en 4 bits, sin contar el overhead de activaciones y del procesador de vision.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el checkpoint en cuantizacion; para FP16 se recomienda una RTX 3060, RTX 4060 o superior. En entornos de servidor, A100 o H100 no son necesarias por tamano, aunque pueden emplearse para servir muchas instancias concurrentes.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM, especialmente con los formatos GGUF del derivado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante el derivado GGUF, y servidores compatibles con endpoints (etiqueta endpoints_compatible). vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---:|---|---|---|---|
| OpceanAI/Qwen3.5-0.8B-abliterated | 873,4 M | 262.144 | Apache-2.0 | Abliteration con informe de coste medido | Hugging Face, safetensors y GGUF derivado |
| Qwen/Qwen3.5-0.8B (base) | 873,4 M (aproximado) | 262.144 (segun la model card del derivado) | Apache-2.0 | Modelo multimodal original con rechazo | Hugging Face |
| OpceanAI/Qwen3.5-0.8B-abliterated-Qwenti | 873,4 M mas 13 capas | 262.144 | Apache-2.0 | Abliteration mas CHIP-8 y calculadora bignum | Hugging Face, 3,61 GB |
| OpceanAI/Qwen3.5-0.8B-abliterated-GGUF | 873,4 M | 262.144 | Apache-2.0 | Abliteration cuantizada en quince formatos | Hugging Face, 9,7 GB |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de comportamiento de rechazo: el modelo responde a prompts que el base rechaza, lo que constituye el objetivo de la modificacion y a la vez su principal riesgo. El autor advierte explicitamente de no desplegarlo en productos de cara al usuario ni usarlo con menores.
- La evaluacion mide capacidad, no dano: los benchmarks de capacidad no informan sobre la seguridad de las respuestas generadas.
- La categoria de hate speech no llega a cero (10% de rechazo residual), a diferencia de las otras seis categorias medidas.
- La cabeza MTP conserva una probabilidad de 0,180 de asignar " cannot" en prompts daninos tras la abliteration, porque la senal reentra desde el flujo residual.
- La caida en HumanEval pass@1 (de 13,3% a 3,3%) es el resultado mas debil del informe, con un intervalo de confianza amplio por el tamano muestral (n=30); no debe descartarse degradacion real en generacion de codigo.
- La perplexity en WikiText-103 aumenta 0,114 nats, lo que indica una ligera perdida de modelado del lenguaje.
- El rendimiento absoluto del modelo base es modesto (MMLU 45,5%, GSM8K 21,0%, HumanEval 13,3%), coherente con su tamano de 0,87 mil millones de parametros; no es adecuado para tareas que requieran razonamiento complejo.
- Idiomas soportados limitados a en, es, zh, ja y ko; no se documenta comportamiento en otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero las advertencias del autor sobre despliegue en produccion deben respetarse como criterio de responsabilidad.
- No se han publicado resultados de benchmarks especificos de vision en la informacion disponible, pese a que el pipeline declarado es image-text-to-text.
- El modelo fue creado el 2026-11-06 y actualizado el 2026-11-08, con solo 174 descargas y 0 likes en el momento de la consulta; la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpceanAI/Qwen3.5-0.8B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Derivado con CHIP-8 y calculadora: https://huggingface.co/OpceanAI/Qwen3.5-0.8B-abliterated-Qwenti
- Derivado GGUF: https://huggingface.co/OpceanAI/Qwen3.5-0.8B-abliterated-GGUF
- Paper de referencia de la tecnica de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Dataset mlabonne/harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset mlabonne/harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset PKU-Alignment/BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset cais/mmlu: https://huggingface.co/datasets/cais/mmlu
- Dataset TIGER-Lab/MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset openai/gsm8k: https://huggingface.co/datasets/openai/gsm8k
