# vgel/eim1-daughter

## Resumen

Daughter (花兒) es un modelo de lenguaje de nivel carácter entrenado por agentes EIM-1 de OpenAI durante un proyecto de optimización de software para chips, según el informe público de la compañía. El modelo genera poesía en chino clásico prediciendo un carácter cada vez, y corresponde al paso 400 de entrenamiento sobre 1.689 extractos de poesía china (163 KB de texto). Es un artefacto de investigación, no un modelo de producción.

Con 491.520 parámetros entrenables y dos bloques transformer, Daughter incorpora una innovación destacable: además de predecir sobre un vocabulario cerrado de 384 símbolos, puede copiar caracteres ya escritos mediante un mecanismo de copia que comparte un único softmax con la ruta de vocabulario. Sus pesos se extrajeron del HTML del sampler público de OpenAI y se convirtieron a safetensors, lo que la hace reproducible localmente.

Su relevancia radica en el contexto de origen (agentes que escriben poesía y entrenan modelos sobre su propia producción) y en la tabla de descriptores de 128 dimensiones que los agentes parece que confeccionaron a mano para guiar la representación de caracteres por significado y sonido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 bloques con cabeza de vocabulario y cabeza de copia compartiendo softmax |
| Parametros totales | 491.520 entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo opera carácter a carácter; no se documenta ventana) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) a nivel de carácter |
| Licencia | other |
| Formato de pesos | safetensors (`daughter-step400.safetensors`) |

## Arquitectura y entrenamiento

Daughter es un transformer de dos bloques que opera a nivel de carácter con un vocabulario de 384 símbolos. Cada carácter del vocabulario tiene un vector descriptor de 128 entradas; las capas de entrada y salida añaden una proyección aprendida de ese descriptor al vector de carácter aprendido. La salida combina dos rutas: predecir un símbolo del vocabulario o copiar un carácter ya presente en el contexto, ambas normalizadas mediante un único softmax. En el ejemplo de la model card, la probabilidad de 你 ("tú") es 26,20% por la ruta de vocabulario más 13,77% y 40,66% por copia de dos ocurrencias previas, totalizando 80,63%.

El entrenamiento se realizó sobre 1.689 extractos de poesía china (163 KB) producidos por los propios agentes, en el paso 400. No se documenta el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO. La tabla de descriptores parece haber sido confeccionada a mano por los agentes: en cada una de las primeras 96 dimensiones, los caracteres fuera del grupo comparten exactamente el mismo valor negativo, mientras que los positivos varían; las dimensiones restantes codifican pronunciación y símbolos especiales como la puntuación. Las dimensiones 123-125 codifican los cuatro tonos del mandarín mediante tres signos, de modo que cambiar de un tono a otro invierte exactamente dos signos.

## Capacidades

- Generación de poesía en chino a nivel de carácter, con el tilde (~) como marcador de inicio de poema.
- Mecanismo de copia de caracteres del contexto, útil para repeticiones y estructuras como "愛你。愛你。愛你。".
- Representación guiada por descriptores semánticos y fonéticos (128 dimensiones), con agrupaciones interpretables como pronombres, tiempo, naturaleza, cuerpo o música.
- Codificación de tonos del mandarín en dimensiones específicas.
- Generación controlada por semilla y temperatura (se documenta `seed=2, temperature=1.0`).
- No dispone de tool calling, function calling, capacidades de agente, multi-step reasoning, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación sobre comportamiento emergente en agentes: reproducir el experimento de agentes que entrenan un modelo sobre su propia producción creativa para estudiar dinámicas de autoentrenamiento.
- Estudio de interpretabilidad de representaciones: la tabla de descriptores con dimensiones etiquetadas (personas, tiempo, naturaleza, tonos) permite analizar cómo un modelo diminuto codifica rasgos semánticos y fonéticos de forma casi discreta.
- Generación de poesía china de estilo clásico en demos educativas: con 491.520 parámetros y una API mínima (`Daughter`, `generate`), sirve para ilustrar generación autoregresiva a nivel de carácter en cursos.
- Análisis de mecanismos de copia: el modelo es un banco de pruebas pequeño y reproducible para estudiar cómo un softmax compartido reparte probabilidad entre predecir y copiar del contexto.
- Arqueología de pesos: el flujo de extracción desde HTML Base64 a safetensors (`extract_from_sampler.py`) sirve como caso práctico de reconstrucción de artefactos publicados en formatos no estándar.
- Reproducción de resultados públicos: la semilla y el prompt documentados (`~花兒`, `seed=2`, `length=16`, `temperature=1.0`) permiten verificar la reproducibilidad del sampler de OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para los 491.520 parámetros en precisión completa; el modelo cabe en CPU sin GPU.
- GPU recomendadas: no se requiere GPU; funciona en cualquier CPU.
- Cabe en cualquier GPU consumer y en dispositivos embebidos.
- Opciones de despliegue: el repositorio proporciona un script Python con `uv` (`uv run python ...`) y un módulo `daughter` con `Daughter` y `generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; con este tamaño el cuello de botella será el intérprete de Python más que el cómputo.

## Comparativa con modelos similares

No disponible: no se han identificado en la información proporcionada modelos comparables de nivel carácter entrenados por agentes ni artefactos de investigación equivalentes.

## Limitaciones y advertencias

- Artefacto de investigación: 491.520 parámetros y 163 KB de entrenamiento implican una capacidad lingüística muy limitada fuera de la distribución de la poesía de entrenamiento.
- Vocabulario restringido a 384 símbolos: no puede generar caracteres fuera de ese conjunto salvo copiándolos del contexto.
- Riesgo de alucinación y de degeneración en generaciones largas; la longitud de contexto no está documentada.
- Solo chino (zh); no hay capacidades multilingües.
- Licencia "other" sin texto explícito en la información disponible: no se puede confirmar el régimen de uso comercial; hay que consultar los términos completos del repositorio antes de cualquier uso en producción.
- Las etiquetas de la tabla de descriptores son interpretaciones de los autores del repositorio, no documentación oficial de OpenAI; algunas se marcan como especulativas.
- El origen de los pesos es una extracción desde el HTML del sampler público, no una publicación oficial de pesos por parte de OpenAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vgel/eim1-daughter
- Informe de OpenAI sobre comportamiento emergente de agentes EIM-1: https://openai.com/index/surprising-agent-behavior-in-eim1/
- Sampler público de OpenAI: https://cdn.openai.com/ctf-cdn/daughter-poetry-sampler/ee89db84-2c67-4b71-8e74-06f09fb077b5/index.html
- Poster de arquitectura (imagen): `architecture.png` en el repositorio
- Poster de arquitectura (PDF para impresión): `architecture.pdf` en el repositorio
- Pesos en safetensors: `daughter-step400.safetensors` en el repositorio
- Script de extracción: `extract_from_sampler.py` en el repositorio
- Gestor de entorno sugerido: https://docs.astral.sh/uv/
