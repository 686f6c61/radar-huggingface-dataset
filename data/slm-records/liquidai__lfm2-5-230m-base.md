# SLM-Records/LiquidAI__LFM2.5-230M-Base

## Resumen

LFM2.5-230M-Base es un modelo de lenguaje de 229,69 millones de parametros desarrollado por Liquid AI dentro de la familia LFM2.5, una generacion de modelos hibridos disenada especificamente para despliegue en dispositivo (on-device). Este checkpoint concreto es la variante base preentrenada, pensada como punto de partida para ajuste fino intensivo, y no la version lista para conversacion (esa es LFM2.5-230M).

Resuelve el problema de disponer de un modelo de texto de calidad razonable en entornos con recursos muy limitados: moviles, portatiles, dispositivos embebidos o CPU sin GPU. Con 230 millones de parametros, una ventana de contexto de 32.768 tokens y un presupuesto de entrenamiento de 28 billones (28T) de tokens, se situa en la categoria de small language models para inferencia local.

Su relevancia actual radica en la combinacion de arquitectura hibrida (bloques de convolucion LIV con doble compuerta y bloques de atencion GQA), cobertura de nueve idiomas (incluido espanol) y soporte de los principales frameworks de inferencia y ajuste fino, con un repositorio de solo 0,5 GB en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 8 bloques de convolucion LIV con doble compuerta + 6 bloques de atencion GQA (14 capas en total) |
| Parametros totales | 229.693.184 (aproximadamente 230M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la model card menciona llama.cpp (soporta cuantizacion GGUF) y MLX |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, japones, coreano, portugues y espanol |
| Licencia | LFM Open License 1.0 (identificador: lfm1.0, licencia "other") |
| Formato de pesos | safetensors (libreria transformers; inference tambien via GGUF en llama.cpp y MLX) |
| Tamano del vocabulario | 65.536 tokens |
| Fecha de corte de conocimiento | Mediados de 2024 |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

LFM2.5-230M-Base emplea una arquitectura hibrida de 14 capas que combina 8 bloques de convolucion LIV con doble compuerta (double-gated LIV convolution blocks) y 6 bloques de atencion grouped query attention (GQA). Este diseno sustituye parte de la atencion cuadratica por operaciones convolucionales lineales, lo que reduce el coste computacional y de memoria durante la inferencia, especialmente en secuencias largas, manteniendo un vocabulario amplio de 65.536 tokens.

El entrenamiento consume un presupuesto de 28 billones de tokens, una cifra muy elevada para un modelo de este tamano, lo que indica un regimen de preentrenamiento extensivo. La familia LFM2.5, segun la model card, amplia el preentrenamiento de LFM2 e incorpora aprendizaje por refuerzo (RL) en el proceso posterior. No se detalla en la informacion disponible la composicion exacta del dataset, ni si el checkpoint base recibio RLHF o DPO concretos (la model card indica que la version instructiva LFM2.5-230M es la afinada alineada, mientras que esta es la base). El corte de conocimiento es de mediados de 2024.

## Capacidades

- Generacion de texto autoregresiva en nueve idiomas: ingles, arabe, chino, frances, aleman, japones, coreano, portugues y espanol.
- Modelo base preentrenado: capacidades de completado de texto y continuacion, orientado a ajuste fino posterior antes que a uso directo conversacional.
- Contexto largo de hasta 32.768 tokens, util para documentos extensos y conversaciones multi-turno.
- Inferencia eficiente en CPU y dispositivos con recursos limitados, gracias a la mezcla de convolucion LIV y atencion GQA.
- Compatible con las principales herramientas de despliegue: Transformers (>=5.0.0), vLLM, llama.cpp, MLX, LM Studio y playground de Liquid AI.
- Soporte de ajuste fino mediante Unsloth para continued pre-training (por ejemplo, especializacion en un idioma o dominio).
- Capacidades de agente, tool calling, vision o audio: no disponibles en la informacion proporcionada para esta variante base.

## Casos de uso

- Asistentes de dominio especifico tras ajuste fino: la model card recomienda esta variante base para asistente medico, legal o tecnico mediante ajuste fino sobre datos propios; sus 230M de parametros permiten entrenar en una sola GPU de consumo.
- Aplicaciones moviles y de escritorio offline: el modelo cabe en unos pocos cientos de megabytes y puede ejecutarse con llama.cpp o MLX en smartphone, portatil o navegador de escritorio, eliminando la dependencia de la nube.
- Traduccion y procesamiento de texto multilingue en dispositivo: con nueve idiomas soportados y contexto de 32K, puede integrarse en correctores o herramientas de traduccion locales para mercados hispanohablantes, arabes o asiaticos.
- Generacion asistida en entornos embebidos: dispositivos IoT o edge con CPU ARM pueden ejecutar completado de texto o clasificacion ligera usando cuantizacion GGUF en llama.cpp.
- Experimentacion con tecnicas noveles de post-entrenamiento: como checkpoint base puro, es un banco de pruebas barato para probar DPO, RLHF, destilacion o curricula de entrenamiento sin necesitar clusters.
- Prototipado rapido de pipelines de generacion en CI/CD: con vLLM o Transformers se puede desplegar rapidamente para generar pruebas, resumenes o etiquetado en lotes pequenos y validar antes de escalar a modelos mayores.
- Investigacion academica sobre arquitecturas hibridas: el diseno LIV + GQA lo hace idoneo para estudiar el equilibrio entre coste computacional y calidad en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16 el modelo ocupa aproximadamente 0,5 GB de pesos (repositorio de 0,5 GB); en cuantizacion de 8 bits, alrededor de 0,25 GB, y en 4 bits, en torno a 0,15 GB, mas los estados KV para contexto largo (con 32K tokens y atencion GQA el overhead es reducido frente a un transformer puro).
- GPU recomendadas: practicamente cualquier GPU moderna es suficiente. Modelos profesionales como A100, H100 o L40S para produccion en vLLM con alto throughput; tambien funciona en RTX 4090, 3090, 4060 y similares con amplio margen.
- Cabe en GPU de consumo: si, y tambien en CPU. Es ejecutable en portatiles sin GPU dedicada e incluso en moviles (Apple Silicon via MLX, Android via llama.cpp).
- Opciones de despliegue: Transformers (>=5.0.0), vLLM (produccion en GPU), llama.cpp (CPU y offloading), MLX (Apple Silicon), LM Studio y el playground de Liquid AI.
- Latencia y throughput estimados: no se ha publicado informacion cuantitativa en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-230M-Base | 230M | 32.768 | Hibrida LIV + GQA | LFM 1.0 (other) | Hugging Face (este repositorio) |
| LFM2.5-230M (instruct) | 230M | 32.768 | Hibrida LIV + GQA | LFM 1.0 (other) | Hugging Face (LiquidAI/LFM2.5-230M) |
| No disponible | - | - | - | - | - |

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de tamano similar (por ejemplo, familias equivalentes de 200-300M), ni de resultados de benchmarks que permitan una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un checkpoint base: la model card advierte explicitamente que solo se recomienda para tareas que requieran ajuste fino intensivo. Su uso directo como chatbot produce resultados pobres.
- Riesgo de alucinacion: como todo modelo preentrenado de este tamano, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Sesgos conocidos: no se documentan en la informacion disponible, pero un modelo entrenado sobre datos web multilingues hereda sesgos de esos corpora; requiere evaluacion antes de uso en produccion.
- Corte de conocimiento en mediados de 2024: no conoce eventos ni codigo posteriores a esa fecha.
- Cobertura de idiomas: aunque declara nueve idiomas, el rendimiento real varia mucho por idioma; las pruebas y ajuste fino especifico por idioma son recomendables.
- Restricciones de licencia: la licencia LFM Open License 1.0 no es una licencia de codigo abierto estandar (Apache/MIT); conviene revisar sus terminos antes de uso comercial o redistribucion.
- Capacidad limitada por tamano: 230M de parametros imponen un techo claro en razonamiento complejo, matematicas y tareas de multiples pasos; no es un sustituto de modelos de miles de millones de parametros en tareas exigentes.
- No se han publicado cifras de benchmarks ni de latencia; las estimaciones de hardware deben validarse con pruebas propias.

## Enlaces

- Hugging Face (repositorio evaluado): https://huggingface.co/SLM-Records/LiquidAI__LFM2.5-230M-Base
- Checkpoint original base: https://huggingface.co/LiquidAI/LFM2.5-230M-Base
- Variante instructiva: https://huggingface.co/LiquidAI/LFM2.5-230M
- Paper de referencia: https://arxiv.org/abs/2511.23404
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de Liquid AI: https://playground.liquid.ai/
- Plataforma LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Blog de Liquid AI: https://www.liquid.ai/
- Transformers: https://github.com/huggingface/transformers
- vLLM: https://github.com/vllm-project/vllm
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MLX: https://github.com/ml-explore/mlx
- LM Studio: https://lmstudio.ai/
- Unsloth: https://github.com/unslothai/unsloth
- Notebook de inferencia con Transformers: https://colab.research.google.com/drive/1_q3jQ6LtyiuPzFZv7Vw8xSfPU5FwkKZY
- Notebook de inferencia con vLLM: https://colab.research.google.com/drive/1VfyscuHP8A3we_YpnzuabYJzr5ju0Mit
- Notebook de inferencia con llama.cpp: https://colab.research.google.com/drive/1ohLl3w47OQZA4ELo46i5E4Z6oGWBAyo8
- Notebook de ajuste fino con Unsloth (completado de texto): https://colab.research.google.com/drive/10fm7eNMezs-DSn36mF7vAsNYlOsx9YZO
- Notebook de ajuste fino con Unsloth (traduccion): https://colab.research.google.com/drive/1gaP8yTle2_v35Um8Gpu9239fqbU7UgY8
