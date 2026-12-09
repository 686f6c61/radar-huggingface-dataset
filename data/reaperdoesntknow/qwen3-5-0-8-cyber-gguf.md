# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow dentro de su coleccion CIx de modelos orientados a ciberseguridad. El repositorio no entrena un modelo nuevo desde cero: empaqueta el modelo original de Qwen en una escalera de cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L) pensada para inferencia local en llama.cpp y Ollama, e incluye ademas un artefacto mmproj multimodal.

El interes practico esta en su tamano: con 752.393.024 parametros reales (segun los safetensors del modelo base) y una cuantizacion Q4_K_M de aproximadamente 529 MB, es un candidato para prototipado en CPU, portatiles y dispositivos con poca memoria. La etiqueta "Cyber" del nombre debe interpretarse como nombre de variante del repositorio, no como una capacidad verificada: la propia model card aclara que no se documenta el dataset de ajuste fino ni se publican resultados de evaluacion.

Es relevante ahora porque la familia Qwen3.5 ha popularizado modelos pequenos con ventanas de contexto amplias y soporte de tool calling, y este repositorio ofrece un punto de entrada reproducible para comparar niveles de cuantizacion sin infraestructura dedicada. Conviene tratarlo, en cualquier caso, como material de experimentacion y no como una fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); no se detalla en el repositorio |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L; mas BF16-mmproj |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen3.5, por lo que los detalles de capas, atencion y normalizacion deben consultarse en la model card de Qwen/Qwen3.5-0.8B, no incluida en la informacion proporcionada. Lo que si documenta el autor es el proceso de conversion: el modelo se ha convertido a GGUF con las herramientas de Unsloth y llama.cpp, y se distribuye en cinco niveles de cuantizacion mas un proyector multimodal en BF16.

No hay informacion publica sobre el dataset de ajuste fino, el numero de tokens de entrenamiento, la composicion de los datos ni la existencia de fases de RLHF o DPO. El autor indica explicitamente que la receta de entrenamiento no esta documentada en los archivos revisados para la model card, de modo que cualquier afirmacion sobre el ajuste "Cyber" carece de respaldo verificable. La innovacion tecnica destacable del repositorio es, por tanto, la propia escalera de cuantizaciones reproducibles y el soporte de ejecucion directa con `llama-cli` y Ollama mediante `--jinja`.

## Capacidades

- Generacion de texto conversacional en formato de chat, con soporte de plantilla Jinja (`--jinja`).
- Inferencia local en llama.cpp y Ollama, incluida ejecucion en CPU.
- Comparacion reproducible de niveles de cuantizacion sobre el mismo modelo base.
- Artefacto multimodal presente (BF16-mmproj) y componentes de vision en la configuracion; la ruta end-to-end no esta validada segun el autor.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles en la informacion proporcionada para esta variante.
- Soporte multilingue: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado en portatiles sin GPU: la cuantizacion Q4_K_M (529 MB) permite arrancar un asistente conversacional en CPU con llama.cpp y validar flujos de chat antes de invertir en modelos mayores.
- Pruebas de regresion de cuantizacion: al ofrecer BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L del mismo modelo, sirve para medir de forma controlada cuanto degrada cada nivel la calidad de salida en una tarea concreta.
- Evaluacion de despliegue en edge: con menos de 1 GB en Q4_K_M, es util para comprobar requisitos de memoria, latencia y empaquetado en dispositivos con recursos limitados.
- Experimentacion con entrada de imagen: el mmproj incluido permite probar la ruta multimodal en local, verificando primero que el pipeline de vision funciona antes de depender de ella.
- Base para ajuste fino ligero: al ser Apache-2.0 y de tamano reducido, puede servir como punto de partida para LoRA o QLoRA en tareas acotadas, siempre que se valide el comportamiento del modelo base.
- Docencia y demostraciones: su huella minima facilita talleres sobre cuantizacion, formatos GGUF y ejecucion local sin depender de servicios en la nube.
- Filtrado inicial en pipelines de clasificacion: puede usarse como primer nivel de triaje de texto en flujos donde el coste por inferencia importa mas que la precision maxima, con revision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no incluye resultados de evaluacion ni lineas base de comparacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en BF16, 0,9 GB en Q8_0, 0,7 GB en Q6_K, 0,6 GB en Q4_K_M y 0,5 GB en Q2_K_L, sumando overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones bajas; tarjetas como RTX 3060, RTX 4060 o superiores ofrecen margen holgado. En A100 o H100 el modelo esta infrautilizado y no aporta ventaja.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en iGPU con memoria unificada suficiente.
- Despliegue: llama.cpp (`llama-cli`, `llama-server`) y Ollama son las opciones documentadas; tambien es posible usar otros runtimes compatibles con GGUF, aunque no se mencionan en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | 752.393.024 | no disponible | GGUF | Apache-2.0 | Variante cuantizada con escalera BF16 a Q2_K_L y mmproj |
| Qwen/Qwen3.5-0.8B | 752.393.024 | no disponible | safetensors | Apache-2.0 | Modelo base sin cuantizar; referencia de maxima fidelidad |
| Otros modelos pequenos de la familia Qwen3.5 | no disponible | no disponible | varios | Apache-2.0 | Alternativas de mayor tamano dentro de la misma familia |

La comparacion con modelos de otras familias (por ejemplo, Llama o Gemma de tamano similar) no puede establecerse con rigor porque no hay benchmarks publicados en la informacion disponible.

## Limitaciones y advertencias

- La etiqueta "Cyber" no esta respaldada por evaluaciones: el autor advierte que es un nombre de variante, no una capacidad verificada.
- No se documenta el dataset de ajuste fino ni la receta de entrenamiento, lo que impide auditar sesgos o procedencia de los datos.
- La cuantizacion reduce la memoria pero puede alterar la calidad de salida; los niveles Q2_K_L y Q4_K_M son los mas expuestos a degradacion.
- La ruta multimodal no esta validada de extremo a extremo; el mmproj presente no garantiza que la entrada de imagen funcione correctamente.
- Riesgo de alucinacion y de salidas incorrectas, incompletas, sesgadas o inseguras, segun reconoce la propia model card.
- No debe usarse como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero conviene conservar los avisos de atribucion y verificar las condiciones del modelo base.
- Idiomas soportados y longitud de contexto no estan documentados en esta ficha; deben consultarse en el modelo base antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Unsloth: https://github.com/unslothai/unsloth
