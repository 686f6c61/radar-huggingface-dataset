# reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF

## Resumen

Qwen3.5-0.8-Cyber-GGUF es una distribucion cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario reaperdoesntknow dentro de su coleccion CIx de modelos de ciberseguridad. El repositorio ofrece una escalera de cuantizaciones (BF16, Q8_0, Q6_K, Q4_K_M y Q2_K_L) pensada para inferencia local en entornos con recursos limitados, con un peso de referencia de aproximadamente 1,52 GB en BF16 y un minimo de 484 MB en Q2_K_L. El modelo base tiene 752.393.024 parametros segun los metadatos del Hub.

La relevancia de esta publicacion es practica: permite ejecutar un modelo Qwen3.5 de menos de mil millones de parametros en CPU, portatiles o dispositivos edge mediante llama.cpp u Ollama, y comparar de forma reproducible el impacto de distintas cuantizaciones sobre la calidad de salida. El autor advierte explicitamente de que la etiqueta "Cyber" es el nombre de la variante del repositorio y no una capacidad verificada, y de que no se documentan ni el dataset de ajuste fino ni resultados de evaluacion.

El repositorio incluye ademas un artefacto mmproj en BF16 (207 MB) y componentes de vision en su configuracion, aunque el propio autor senala que la ruta multimodal extremo a extremo no ha sido validada para esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | 752.393.024 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, Q2_K_L (mas mmproj BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

El modelo es una conversion a GGUF del checkpoint Qwen/Qwen3.5-0.8B, realizada con tooling de Unsloth y llama.cpp segun registra el repositorio. No se publica informacion sobre el numero de capas, dimensiones de atencion, mecanismo de atencion concreto ni sobre si el modelo base emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se documenta la receta de entrenamiento del modelo base en los ficheros revisados.

Respecto al ajuste fino que justifica la etiqueta "Cyber", el autor indica que ni el dataset ni el procedimiento de entrenamiento estan documentados en los ficheros publicos, y que no hay resultados de evaluacion que respalden una capacidad especifica en ciberseguridad. La configuracion incluye componentes de vision y se distribuye un proyector multimodal en BF16, pero no se confirma que la ruta de entrada de imagenes haya sido validada de extremo a extremo en esta release.

## Capacidades

- Generacion de texto conversacional en un modelo compacto de menos de mil millones de parametros.
- Ejecucion local en CPU y en hardware con memoria restringida gracias a las cuantizaciones GGUF.
- Compatibilidad con llama.cpp y Ollama, incluyendo plantilla de chat mediante la opcion --jinja.
- Presencia de un proyector multimodal (mmproj BF16) y componentes de vision en la configuracion, con validacion pendiente por parte del usuario.
- Soporte de tool calling, agentes, modo de razonamiento con etiquetas think, capacidades multilingues o funciones de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado en portatiles sin GPU dedicada: la variante Q4_K_M (529 MB) permite cargar el modelo en RAM y ejecutar conversaciones locales con llama-cli, adecuada para pruebas de concepto sin coste de infraestructura.
- Comparacion reproducible de cuantizaciones: el repositorio ofrece cinco niveles (BF16 a Q2_K_L) que permiten medir la degradacion de calidad frente al ahorro de memoria en un mismo modelo base, util para decidir el nivel de cuantizacion en produccion.
- Despliegue en dispositivos edge o entornos embebidos: la variante Q2_K_L (484 MB) o Q6_K (630 MB) encajan en dispositivos con poca memoria donde no es viable un modelo de mayor tamano, aceptando la perdida de calidad documentada.
- Filtrado o clasificacion de texto en pipelines locales: un modelo de 0,75B puede usarse para tareas de etiquetado, resumen corto o enrutamiento de consultas antes de llamar a un modelo mayor, reduciendo coste y latencia.
- Experimentacion academica con modelos pequenos: sirve como referencia para estudiar el efecto de la cuantizacion en modelos Qwen3.5 de baja escala y para reproducir experimentos en entornos sin GPU.
- Asistente conversacional offline en aplicaciones de escritorio: integrado via Ollama (ollama run hf.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF:Q4_K_M), puede ofrecer respuestas basicas sin conexion a internet ni dependencia de APIs externas.
- Pruebas preliminares de entrada de imagenes: el artefacto mmproj permite explorar la ruta multimodal, siempre que el usuario verifique localmente que funciona antes de depender de ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el repositorio no incluye resultados de evaluacion ni lineas base de comparacion, y que la etiqueta "Cyber" no debe interpretarse como una afirmacion de capacidad verificada.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,52 GB en BF16, 812 MB en Q8_0, 630 MB en Q6_K, 529 MB en Q4_K_M y 484 MB en Q2_K_L, segun los tamanos de fichero publicados. A esto se suma el overhead de la ventana de contexto y del runtime.
- GPU recomendadas: no se especifican. Por el tamano del modelo, cualquier GPU consumer con 2 GB o mas de VRAM puede alojar las variantes cuantizadas; GPU de datacenter como A100 o H100 no son necesarias para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) e incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (llama-cli con -hf y --jinja) y Ollama (ollama run hf.co/...). El repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8-Cyber-GGUF | 752.393.024 | no disponible | GGUF (5 cuantizaciones) | Apache-2.0 | Variante cuantizada del base Qwen3.5-0.8B; sin benchmarks publicados |
| Qwen/Qwen3.5-0.8B | 752.393.024 (segun metadatos del derivado) | no disponible | safetensors (formato del base) | Apache-2.0 (segun el derivado) | Modelo base oficial; referencia de fidelidad maxima |
| Otras variantes GGUF de Qwen3.5-0.8B | mismo orden | no disponible | GGUF | Apache-2.0 | No se dispone de datos concretos de comparacion en la informacion proporcionada |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- La etiqueta "Cyber" es el nombre de la variante del repositorio y no una capacidad verificada; no hay evidencia publicada de especializacion en ciberseguridad.
- No se documentan el dataset de ajuste fino ni la receta de entrenamiento, lo que impide auditar el origen de los datos y sus posibles sesgos.
- No hay resultados de benchmarks ni lineas base, por lo que no es posible comparar su calidad con el modelo base u otras alternativas.
- La cuantizacion reduce el uso de memoria pero puede alterar la calidad de salida; el autor advierte de mayor perdida en Q2_K_L.
- La ruta multimodal (mmproj BF16 y componentes de vision) requiere verificacion independiente antes de usarse en produccion.
- Las salidas pueden ser incorrectas, incompletas, sesgadas o inseguras; el autor desaconseja usar el modelo como fuente autoritativa para decisiones de seguridad, legales, medicas u operativas.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un derivado conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- No se especifican los idiomas soportados ni la longitud de contexto, dos datos relevantes para planificar despliegues.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Coleccion CIx de modelos de ciberseguridad: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
