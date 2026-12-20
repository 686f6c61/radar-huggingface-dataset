# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario netprojects y orientada a ejecución local en Apple Silicon. El modelo base es un Mixture-of-Experts de 30.000 millones de parámetros totales con unos 3.000 millones activos por token, pensado para programación agéntica, uso de herramientas y razonamiento, con una ventana de contexto de hasta 1 millón de tokens.

La cuantización emplea la receta LayerFit v3 de NetProjects, que ajusta el rango de redondeo de cada grupo de pesos según la importancia de las entradas sobre texto de muestra, aprovechando que cada una de las 23 capas de expertos contiene 128 expertos para calibrar cada experto con el texto que realmente se le enruta. El resultado ocupa 33,6 GB en disco y requiere un Mac con 64 GB de memoria unificada o más.

Su relevancia radica en que permite ejecutar un modelo MoE de 30B con contexto de 1M en hardware de consumo Apple sin GPU dedicada, manteniendo una fidelidad alta respecto a los pesos BF16 originales (KL de 0,0058 sobre respuestas propias y 0,0155 sobre documentos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida tipo nemotron_h: Mixture-of-Experts con capas Mamba (SSM) y atención; 23 capas de expertos con 128 expertos cada una |
| Parametros totales | 30B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B (según el nombre del modelo base) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | 8-bit (esta build); la familia LayerFit cubre 8, 6, 4, 3, 2.5 y 2 bits; también hay GGUF para llama.cpp |
| Idiomas soportados | No disponible (la model card no detalla idiomas; el texto de calibración incluye varios idiomas) |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors en formato MLX (librería mlx, custom_code) |
| Tamano del repositorio | 33,6 GB |
| Precisión de componentes | Expertos, atención, capas Mamba, expertos compartidos, embeddings y capa de salida en 8-bit; routers y normas en BF16 |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B (revisión 69f8b672) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de tipo nemotron_h que combina capas Mamba (modelos de espacio de estados) con atención y un bloque Mixture-of-Experts. Cuenta con 23 capas de expertos, cada una con 128 expertos, de los que se activan aproximadamente 3.000 millones de parámetros por token sobre un total de 30.000 millones. Esta configuración reduce el coste de inferencia frente a un modelo denso del mismo tamaño y permite ventanas de contexto muy largas (hasta 1M tokens).

Sobre el entrenamiento del modelo base no se dispone de información en la documentación proporcionada (número de tokens, composición del dataset, uso de RLHF o DPO). La contribución de esta publicación es exclusivamente de cuantización: LayerFit v3 busca el rango de redondeo de cada grupo de pesos evaluando cuánto importa cada entrada sobre texto de muestra, y en las capas MoE calibra cada experto con el texto que realmente se le enruta, conservando el redondeo más cercano al original sobre texto reservado. El conjunto de calibración mezcla respuestas del propio modelo, texto general, código y varios idiomas, incluido el set de calibración de oMLX (Apache-2.0). Frente al redondeo independiente de cada peso al mismo tamaño, LayerFit reduce el KL de 0,0063 a 0,0058 en respuestas propias y de 0,0204 a 0,0155 en documentos.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Programación agéntica y uso de herramientas (tool calling / function calling), según las etiquetas del modelo.
- Modo de razonamiento (etiquetas think) y soporte de agentes.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y repositorios de código.
- Capacidades multilingües: no detalladas en la documentación; el set de calibración incluye varios idiomas.
- Ejecución nativa en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Asistente de programación local en Mac: con 1M tokens de contexto y tool calling, el modelo puede cargar un repositorio completo y responder preguntas sobre él sin salir del equipo, útil para desarrolladores que no quieren enviar código a la nube.
- Agentes autónomos de edición de código: el soporte de razonamiento y llamadas a herramientas permite encadenar pasos (leer fichero, editar, ejecutar tests) en un bucle agéntico ejecutado con mlx-lm.
- Análisis de documentación técnica extensa: la ventana de 1M tokens permite resumir o consultar manuales y especificaciones completas; los datos de calidad de la build muestran un KL de 0,0155 sobre documentos técnicos.
- Atención al cliente con conversaciones multi-turno: el contexto largo mantiene el historial completo de la conversación y el modelo puede invocar herramientas para consultar pedidos o bases de conocimiento.
- Prototipado de pipelines de razonamiento en investigación: investigadores pueden evaluar un MoE de 30B con 3B activos en un portátil Apple antes de desplegar en infraestructura mayor.
- Generación de código en entornos con requisitos de privacidad: al ejecutarse íntegramente en local en un Mac de 64 GB o más, evita el envío de datos sensibles a APIs externas.
- Evaluación comparativa de cuantizaciones: la familia LayerFit (8, 6, 4, 3, 2.5 y 2 bits) permite medir el compromiso entre tamaño, memoria y fidelidad (KL y GSM8K) en el mismo hardware.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan distintas builds de cuantización frente a los pesos BF16 de NVIDIA ejecutados en MLX, medidos en un MacBook Pro M5 Max (128 GB) sobre texto reservado. No se publican resultados de benchmarks estándar del modelo base (MMLU, HumanEval, etc.) en la información disponible.

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit (esta build) | 33,6 GB | 97,8 % | 95,1 % | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| 8-bit plano, mismo tamaño | 33,6 GB | 97,4 % | 94,3 % | 0,0063 | 0,0204 | 48/50 | 35,5 GB |
| oQ8e (dsif2012) | 33,6 GB | 97,8 % | 95,0 % | 0,0051 | 0,0162 | no disponible | no disponible |
| LayerFit 6-bit | 26,2 GB | 97,8 % | 94,5 % | 0,0062 | 0,0190 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7 % | 92,2 % | 0,0116 | 0,0397 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2 % | 88,9 % | 0,0265 | 0,0834 | 47/50 | 17,2 GB |
| LayerFit 2-bit | 11,5 GB | 91,2 % | 81,9 % | 0,0897 | 0,2212 | 47/50 | 13,5 GB |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o más para esta build de 8 bits (33,6 GB de pesos; 35,5 GB de memoria pico en las pruebas del autor).
- Alternativas por memoria: 48 GB con LayerFit 6-bit (26,2 GB), 32 GB con 4-bit (18,9 GB), 24 GB con 3-bit (15,2 GB) o 2.5-bit (13,4 GB), y 18 GB con 2-bit (11,5 GB).
- GPU: orientado a Apple Silicon (mlx-lm); no está pensado para GPU NVIDIA ni AMD.
- Cabe en Apple Silicon de gama alta: MacBook Pro M5 Max de 128 GB validado por el autor; cualquier Mac con memoria unificada suficiente debería poder cargarlo.
- Despliegue: mlx-lm (`mlx_lm.chat --model netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit --max-tokens 4096`); para llama.cpp existe la variante GGUF publicada por el mismo autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (LayerFit MLX 8-bit) | 30B totales / ~3B activos | Hasta 1M | MLX 8-bit, Apple Silicon | openmdw-1.1 | Hugging Face |
| LayerFit MLX 6-bit (netprojects) | 30B / ~3B | Hasta 1M | MLX 6-bit, 26,2 GB | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B-GGUF (netprojects) | 30B / ~3B | Hasta 1M | GGUF para llama.cpp | openmdw-1.1 | Hugging Face |
| oQ8e (dsif2012) | 30B / ~3B | Hasta 1M | Cuantización 8-bit, 33,6 GB | no disponible | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B / ~3B | Hasta 1M | BF16 original | openmdw-1.1 | Hugging Face |

Frente a las builds públicas de terceros (oQ8e, oQ6e, oQ4e), LayerFit 8-bit obtiene un KL ligeramente mejor en documentos (0,0155 frente a 0,0162) y un KL algo peor en respuestas propias (0,0058 frente a 0,0051), con el mismo tamaño. La build de 6 bits es la recomendada por el autor para la mayoría de Macs: casi la misma fidelidad con 7 GB menos.

## Limitaciones y advertencias

- La cuantización a 8 bits introduce pérdida de fidelidad frente a BF16 (KL de 0,0058 en respuestas propias y 0,0155 en documentos); en GSM8K obtiene 47/50 frente a 48/50 de la build 8-bit plana.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad ni de sesgos en la información disponible.
- Idiomas soportados no detallados; el comportamiento fuera de inglés no está garantizado por la documentación.
- Licencia openmdw-1.1 (etiquetada como "other" en Hugging Face): conviene revisar sus términos antes de uso comercial.
- Requiere Apple Silicon y la librería mlx-lm; no es directamente utilizable en GPU NVIDIA sin recurrir a la variante GGUF u otras cuantizaciones.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La build depende de código personalizado (custom_code) y de la revisión concreta del modelo base (69f8b672).
- El modelo base no incluye en la documentación disponible detalles de entrenamiento, sesgos conocidos ni evaluaciones de benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Build LayerFit 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build LayerFit 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build LayerFit 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Set de calibración oMLX: https://github.com/jundot/omlx
- Build oQ8e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build oQ6e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build oQ4e de dsif2012: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build oQ3.5e de masaomi346: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Otros modelos para Mac de NetProjects: https://huggingface.co/netprojects
