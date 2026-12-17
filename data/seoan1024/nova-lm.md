# seoan1024/NOVA-LM

## Resumen

NOVA-LM es un modelo de lenguaje causal en coreano de 500 millones de parámetros desarrollado por el usuario seoan1024 como proyecto de investigación en PyTorch. Su rasgo diferencial es una arquitectura híbrida que intercala 9 capas de estado NOVA (basadas en productos estrella de Redheffer y matrices de dispersión pasivas) con 9 capas de atención causal estándar, sumando 18 capas en total con una dimensión oculta de 1.472 y una longitud de contexto de 1.024 tokens.

El modelo se plantea como un prototipo de investigación para explorar el equilibrio entre expresividad, estabilidad de entrenamiento y eficiencia de inferencia en modelos pequeños, no como un modelo listo para producción. El propio autor advierte explícitamente en la model card que no existen benchmarks suficientes que respalden superioridad de calidad, velocidad o coste frente a alternativas, y que la evaluación de calidad en coreano, contexto largo y eficiencia real queda pendiente.

Es relevante ahora como ejemplo reproducible de arquitectura híbrida SSM-attention en un tamaño pequeño y con licencia MIT, útil para investigadores que quieran estudiar mecanismos de estado con memoria multi-escala y decodificación O(1) en el estado NOVA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 9 capas NOVA (state layer con Redheffer Star Product y 3-bounce cavity) + 9 capas de atención causal (QK-Norm Flash-SDPA), 1:1 intercaladas |
| Parametros totales | 500,00 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | No disponible (el proyecto menciona exportación a Hugging Face; no se detalla el formato) |
| Capas | 18 |
| Dimensión oculta | 1.472 |
| Dimensión FFN | 3.758 |
| Cabezas de atención | 23 |
| Vocabulario | 30.720 tokens |
| Precisión de entrenamiento | Backbone en bfloat16, scan en float32 |
| Chunk de scan | 64 tokens con checkpointing |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos en proporción 1:1. Las capas NOVA mantienen un estado compacto que se actualiza por token mediante matrices de dispersión pasivas construidas con el producto estrella de Redheffer sobre bases ortonormales de rango 2 y bloques de rotación/atenuación SO(2); esto garantiza un radio espectral acotado (norma 2 de la matriz de estado menor o igual a 1), lo que evita divergencias en contextos largos y permite escaneo paralelo por chunks durante el entrenamiento y actualización O(1) en decodificación mediante la identidad de Woodbury de rango 2. Cada capa NOVA aplica además un bucle de resonancia de 3 rebotes (3-bounce cavity), equivalente a una serie de Neumann truncada de orden 3 que aproxima razonamiento asociativo multi-salto de 1 a 3 saltos sin atención cuadrática adicional.

Las capas de atención causal usan QK-Norm y Flash-SDPA, y se intercalan cada dos capas para compensar la debilidad de los modelos de estado puro en recuperación literal (verbatim recall), reduciendo el KV-cache a la mitad respecto a un transformer puro. El estado NOVA emplea escalas temporales múltiples: un 25 % de cabezas "anchor" con alpha 0,9996 (semivida aproximada de 2.500 tokens) para retener contexto global y un 75 % de cabezas "fast" con alpha 0,993 (semivida aproximada de 143 tokens) para contexto local. El scan se ejecuta en float32 porque en bfloat16 el valor 0,9996 se redondea a 1,0 y colapsa la atenuación de largo plazo; el chunking con checkpointing reduce el pico de VRAM de entrenamiento de 12,63 GB a 8,18 GB.

El entrenamiento se plantea sobre cuatro datasets en coreano: `eliceai/korean-webtext-edu`, `BCCard/gemma-4-31B-korean-on-policy-150k`, `beomi/KoAlpaca-v1.1a` y `mkd-chanwoo/aihub_conversation`, e incluye una fase de SFT sobre datos de conversación e instrucciones. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto en coreano en modo causal (predicción del siguiente token).
- Modelado de lenguaje y continuación de texto con contexto de hasta 1.024 tokens.
- Conversación multi-turno básica tras la fase de SFT sobre datos de instrucciones y diálogo.
- Razonamiento asociativo multi-salto limitado (1 a 3 saltos) mediante el bucle de 3 rebotes de las capas NOVA.
- Memoria de contexto multi-escala: retención de información global y local simultáneamente gracias a las cabezas anchor y fast.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito más allá del bucle de resonancia interno.
- No se documenta capacidad multimodal (visión, audio) ni modo de pensamiento explícito.
- Capacidad multilingüe limitada al coreano según la metadata del modelo.

## Casos de uso

- Investigación académica sobre arquitecturas híbridas SSM-attention: el modelo sirve como banco de pruebas reproducible para comparar capas de estado NOVA frente a atención pura con el mismo presupuesto de parámetros y datos, midiendo perplejidad y pérdida en coreano.
- Estudio de eficiencia de memoria en decodificación: la actualización O(1) del estado NOVA y el KV-cache reducido al 50 % permiten medir empíricamente el ahorro de VRAM en generación autoregresiva frente a un transformer equivalente.
- Experimentos de memoria de largo plazo en contexto corto: las cabezas anchor con semivida de ~2.500 tokens permiten estudiar retención de instrucciones de sistema a lo largo de los 1.024 tokens de contexto.
- Generación de texto coreano en entornos de recursos limitados: con 500 M de parámetros, el modelo puede ejecutarse en GPUs de consumo para prototipos de continuación de texto y chatbots experimentales en coreano.
- Evaluación de técnicas de entrenamiento con checkpointing por chunks: el código del proyecto permite reproducir el ahorro de VRAM (12,63 GB a 8,18 GB) y validar equivalencia matemática del scan fragmentado.
- Base para fine-tuning en dominios coreanos específicos: al estar bajo licencia MIT y con pesos exportados a Hugging Face, puede adaptarse con SFT a tareas concretas como clasificación, resumen o diálogo de dominio.
- Docencia y divulgación: implementación en PyTorch de conceptos avanzados (producto estrella de Redheffer, series de Neumann truncadas, SSM con escalas temporales múltiples) con tests disponibles en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay benchmarks suficientes para respaldar afirmaciones de superioridad en calidad, velocidad o coste, y que la evaluación de calidad en coreano, expresión, contexto largo, tiempo real, ahorro de memoria y coste requiere experimentos separados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 500 M de parámetros, en float16 serían aproximadamente 1 GB de pesos, en bfloat16 lo mismo, y en cuantizaciones de 8 y 4 bits aproximadamente 0,5 GB y 0,25 GB respectivamente (estimación orientativa, no confirmada por el autor).
- VRAM de entrenamiento: el autor reporta un pico de 12,63 GB sin chunking y 8,18 GB con chunking y checkpointing por chunks de 64 tokens.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4070 Ti, y en GPUs de datacenter como A100 o H100 para entrenamiento.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2 a 4 GB de VRAM para inferencia en precisión reducida, aunque no está confirmado por el autor.
- Opciones de despliegue: el proyecto menciona exportación a Hugging Face y ejecución en PyTorch 2.2 o superior con Python 3.10 o superior; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NOVA-LM | 500 M | 1.024 | Híbrida NOVA + atención causal | MIT | Hugging Face (seoan1024/NOVA-LM) |
| Mamba-370M | 370 M | No disponible | SSM selectivo puro | Apache 2.0 | Hugging Face |
| GPT-2 small | 124 M | 1.024 | Transformer causal | MIT | Hugging Face |
| Pythia-410M | 410 M | 2.048 | Transformer causal | Apache 2.0 | Hugging Face |

La comparación se limita a parámetros, contexto, arquitectura y licencia; no hay datos de rendimiento de NOVA-LM que permitan comparar calidad o velocidad con estas alternativas. Los modelos comparables son referencias de tamaño similar en la literatura, no necesariamente entrenados en coreano.

## Limitaciones y advertencias

- El autor declara explícitamente que NOVA-LM es un prototipo de investigación y no un modelo completo con superioridad demostrada.
- No existen benchmarks publicados de calidad en coreano, perplejidad ni evaluación humana.
- La ventana de contexto es de solo 1.024 tokens, insuficiente para muchas aplicaciones de producción con documentos largos.
- El modelo está entrenado únicamente en coreano; no se garantiza un rendimiento aceptable en otros idiomas, incluido el castellano.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito, lo que limita su uso en pipelines agénticos.
- Riesgo de alucinación no evaluado; al ser un modelo pequeño y de prototipo, es previsible que genere contenido incorrecto con frecuencia.
- Sesgos conocidos: no documentados; los datasets de origen (web coreana, conversación AI Hub) pueden introducir sesgos propios que no han sido analizados.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo no está validado para producción y el autor no ofrece garantías.
- El formato de pesos exportados a Hugging Face no se detalla, lo que puede complicar la integración con frameworks de inferencia estándar.
- La decodificación O(1) del estado NOVA depende de una implementación específica (identidad de Woodbury de rango 2) y no se ha verificado su rendimiento en producción.
- El proyecto tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta, lo que indica una adopción mínima y ausencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seoan1024/NOVA-LM
- Repositorio GitHub: https://github.com/seoan1024/NOVA-LM
- Licencia en GitHub: https://github.com/seoan1024/NOVA-LM/blob/main/LICENSE
- Dataset `eliceai/korean-webtext-edu`: https://huggingface.co/datasets/eliceai/korean-webtext-edu
- Dataset `BCCard/gemma-4-31B-korean-on-policy-150k`: https://huggingface.co/datasets/BCCard/gemma-4-31B-korean-on-policy-150k
- Dataset `beomi/KoAlpaca-v1.1a`: https://huggingface.co/datasets/beomi/KoAlpaca-v1.1a
- Dataset `mkd-chanwoo/aihub_conversation`: https://huggingface.co/datasets/mkd-chanwoo/aihub_conversation
