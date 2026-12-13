# xelananv/fhe-ssm-pbd430a

## Resumen

fhe-ssm-pbd430a es un modelo de lenguaje de 404.715.520 parámetros desarrollado por el usuario xelananv, diseñado específicamente para ser evaluado bajo cifrado homomórfico completo (FHE, por sus siglas en inglés) con el esquema CKKS. Su particularidad es que todas sus no linealidades son polinomios de bajo grado con coeficientes entrenados, de modo que la evaluación cifrada reproduce la aritmética float64 del propio modelo sin aproximaciones posteriores de softmax o GELU. Esto lo convierte en una pieza poco habitual: un modelo pequeño pensado para inferencia privada verificable, no para competir en capacidad de razonamiento.

La arquitectura es un state-space model recurrente de 24 bloques, sin atención ni caché KV, con mezcla temporal (token shift y recurrencia por canal con decaimiento fijo entrenado) y mezcla de canales con activaciones polinómicas. Emplea el tokenizador GPT-NeoX (50.277 tokens) y una longitud de contexto de entrenamiento de 1.024 tokens. El estado recurrente que se arrastra entre tokens son dos vectores de 1.024 dimensiones por bloque.

El modelo se entrenó con un presupuesto muy ajustado (aproximadamente 94 dólares de cómputo alquilado en una sola GPU) sobre 12.144 millones de tokens de FineWeb-Edu, seguido de un anneal de 419 millones de tokens con mezcla de WikiText-103, ficción de Project Gutenberg y replay de FineWeb-Edu. Escribe inglés fluido, pero el propio autor advierte que no es un modelo de razonamiento. Su relevancia actual reside en la demostración de que un circuito recurrente con no linealidades polinómicas puede generar texto autoregresivamente bajo cifrado, manteniendo coherencia con la versión en texto plano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | State-space model recurrente (24 bloques, time-mix + channel-mix, sin atención) |
| Parametros totales | 404.715.520 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en float32 y float64) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | NPZ (float32) y bundle binario plano float64 |
| Dimension oculta | 1.024 |
| Hidden de channel-mix | 4.096 |
| Tokenizador | GPT-NeoX (50.277 tokens) |
| Precisión de referencia | float64 |

## Arquitectura y entrenamiento

El modelo sigue un diseño recurrente tipo RWKV/Griffin, con decaimiento fijo por canal en lugar de decaimiento selectivo por entrada (no es Mamba). Cada uno de los 24 bloques combina una time-mix —token shift más una recurrencia por canal S ← a·S + (1−a)·x, con a entrenado y fijo en el rango [0,9; 0,9995], y una puerta cúbica aprendida— con una channel-mix que aplica una activación cúbica aprendida multiplicada por una puerta cuadrática aprendida, todo con conexiones residuales. La normalización es RMSNorm implementada mediante una iteración de Newton para la inversa de la raíz cuadrada. No hay atención ni caché KV: el estado que se transporta entre tokens son dos vectores de 1.024 dimensiones por bloque. El embedding y la cabeza de salida comparten una única matriz de 50.277 × 1.024 (51,5 M de parámetros), mientras que los 24 bloques concentran 353,2 M.

El entrenamiento se realizó en dos fases sobre una máquina alquilada con 2× NVIDIA RTX PRO 6000 Blackwell de 96 GB, usando una sola tarjeta por modelo. La fase de preentrenamiento consumió 12.144.001.024 tokens de FineWeb-Edu (30 tokens por parámetro) en 1.482.422 pasos de 8.192 tokens, con AdamW, learning rate 6e-4 con calentamiento de 2.000 pasos y decaimiento coseno hasta 6e-5, weight decay 0,1, clipping de gradiente 1,0, autocast bf16 y torch.compile, durante 61,44 horas. La fase de anneal añadió 50.000 pasos (409,6 M de tokens) con una mezcla round-robin de WikiText-103 train (119,3 M), ficción de Project Gutenberg (150 M) y replay de FineWeb-Edu (150 M), en 2,08 horas. La pérdida final de entrenamiento fue 2,969. El estado recurrente se transportó entre fragmentos de datos (window-carry).

## Capacidades

- Generación de texto autoregresiva en inglés con fluidez, orientada a completar y continuar texto.
- Evaluación bajo cifrado homomórfico CKKS: el circuito cifrado reproduce la aritmética float64 del modelo sin aproximaciones de softmax ni GELU.
- Generación cifrada concurrente: el autor reporta 64 prompts simultáneos durante 148 pasos consecutivos (9.472 tokens) con parámetros clásicos de 128 bits, coincidiendo con la elección top-1 en texto plano el 99,7 % de las veces.
- Modelado de lenguaje y cálculo de perplejidad en contextos de hasta 1.024 tokens.
- No dispone de tool calling ni function calling.
- No está diseñado como agente ni para razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No tiene modo thinking, visión ni audio.

## Casos de uso

- Inferencia privada sobre datos sensibles: el modelo puede evaluarse bajo cifrado CKKS en un servidor no confiable, de modo que el operador no ve las entradas ni las salidas; es adecuado por su diseño polinómico íntegro y su referencia float64 reproducible.
- Procesamiento de texto médico o legal en entornos con requisitos de confidencialidad: al no requerir descifrado durante la inferencia, permite generar borradores o completar campos sin exponer el contenido al proveedor de cómputo.
- Investigación en criptografía aplicada a machine learning: sirve como banco de pruebas reproducible para medir fidelidad de circuitos FHE, con scripts de referencia y comparación top-1 incluidos en el repositorio.
- Generación de texto de bajo coste en inglés: con 405 M de parámetros y pesos en float32 de 1,8 GB, puede desplegarse en una GPU de consumo para tareas de completado y redacción sencilla.
- Prototipado de arquitecturas recurrentes sin atención: su implementación de time-mix y channel-mix con activaciones polinómicas es un ejemplo práctico para quienes exploran alternativas a los transformers con estados recurrentes.
- Evaluación comparativa de perplejidad en dominios literarios y enciclopédicos: el checkpoint ajustado con Gutenberg y WikiText-103 permite medir el efecto del anneal en distintos registros de inglés.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| WikiText-103 (test) | Perplejidad de token (ctx 1024, stride 1024) | 28,55 |
| LAMBADA (OpenAI) | Precisión de última palabra (%) | 9 |

El autor indica además que, antes del anneal, la perplejidad en WikiText-103 era de 60,74, y que tras el anneal pasó a 28,55. La pérdida final de entrenamiento fue 2,969 (perplejidad 24,5 sobre el stream de entrenamiento). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 1,8 GB; el bundle float64 ocupa 3,4 GB. La inferencia en texto plano requiere además memoria para activaciones y estado recurrente, por lo que 4-6 GB de VRAM son suficientes.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para texto plano. El autor entrenó en NVIDIA RTX PRO 6000 Blackwell de 96 GB, pero el modelo cabe holgadamente en tarjetas de consumo.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, entre otras.
- Opciones de despliegue: el autor sirve el modelo mediante el repositorio https://github.com/xelananv/fhe-ssm, con scripts de referencia en `spec_decode/plain_recurrent.py` y un loader nativo (`load_native`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que el formato de pesos (NPZ y bundle binario propio) no es estándar.
- Latencia y throughput: no disponibles para texto plano. Para inferencia cifrada, el autor reporta 64 prompts concurrentes durante 148 pasos (9.472 tokens) con parámetros de 128 bits, pero no se especifica el tiempo empleado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| fhe-ssm-pbd430a | 405 M | 1.024 | MIT | SSM recurrente con no linealidades polinómicas para FHE |
| Pythia-410M | 410 M | 2.048 | Apache 2.0 | Transformer decoder estándar, usado como referencia de validación del harness |
| RWKV-4 430M | 430 M | 1.024 | Apache 2.0 | Recurrencia lineal tipo RWKV, sin atención |
| Mamba-370M | 370 M | 2.048 | Apache 2.0 | SSM selectivo por entrada |

La comparación directa de rendimiento con estos modelos no está disponible en la información proporcionada, salvo la referencia del autor a que el harness de evaluación se validó primero con Pythia-410M. La diferencia principal de fhe-ssm-pbd430a frente a todos ellos es su compatibilidad nativa con evaluación cifrada CKKS, que ninguno de los alternativas ofrece.

## Limitaciones y advertencias

- El propio autor indica que no es un modelo de razonamiento; su capacidad se limita a generar inglés fluido.
- La precisión en LAMBADA es muy baja (9 %), lo que sugiere poca capacidad de recuperación de conocimiento y de completado de entidades.
- Entrenado con solo 30 tokens por parámetro, un régimen bajo que limita la calidad frente a modelos con más datos.
- Contexto de 1.024 tokens, corto para tareas de documento largo o conversaciones multi-turno extensas.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a un modelo de lenguaje pequeño entrenado con datos web y literarios; no se documentan mitigaciones.
- No dispone de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines que requieran esas capacidades.
- La licencia MIT permite uso comercial, pero el formato de pesos no estándar y la falta de soporte en frameworks de despliegue habituales complican la integración en producción.
- Los benchmarks declarados no están verificados de forma independiente (verified: false en el model-index).
- La fidelidad cifrada del 99,7 % top-1 se refiere a la comparación con la versión en texto plano, no a la calidad del texto generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xelananv/fhe-ssm-pbd430a
- Repositorio GitHub del proyecto: https://github.com/xelananv/fhe-ssm
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset Gutenberg English: https://huggingface.co/datasets/sedthh/gutenberg_english
- Tokenizador GPT-NeoX: https://huggingface.co/EleutherAI/gpt-neox-20b
