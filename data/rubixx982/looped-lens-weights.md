# Rubixx982/looped-lens-weights

## Resumen

`Rubixx982/looped-lens-weights` es un conjunto de pesos de interpretabilidad (tuned lens) publicado por el usuario Rubixx982 para el modelo Inkling 2 Mini de Thinking Machines, en el marco de la Looped Lens Challenge de NDIF. No es un modelo generativo en si, sino una coleccion de transformaciones lineales de bajo rango que permiten leer la distribucion de probabilidad sobre el siguiente token directamente desde los estados ocultos de cada visita de capa del modelo base, sin ejecutar el resto de la red.

El repositorio incluye tres ficheros safetensors: `lens.safetensors` (correcciones para las visitas 22, 23, 24, 35, 36 y 43-47), `last_lens.safetensors` (el mismo esquema reajustado en el ultimo token del prompt para todas las visitas de 20 a 47) y dos variantes con termino de imagen (`image_lens.safetensors` e `image_lens_broad.safetensors`) que anaden una proyeccion de rango 32 o 64 para mapear tambien lo que muestra un parche de imagen. Su relevancia es metodologica: proporciona sondas listas para usar en estudios de mecanistica interpretable sobre modelos con capas recurrentes o "looped".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformaciones lineales de bajo rango (tuned lens) sobre estados ocultos de un transformer; no es un modelo generativo |
| Parametros totales | No disponible (pesos de sonda: matrices A [2304, 32] o [2304, 64], B [32, 2304] o [64, 2304] y sesgo c [2304] en float32 por visita) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Inkling 2 Mini) |
| Tipos de cuantizacion | No disponible; pesos almacenados en float32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

Cada sonda aplica una correccion lineal de bajo rango sobre el estado `x` de una visita de capa `v`: se normaliza con RMSNorm (`z = x / rms(x)`), se suma `(z @ A{v}) @ B{v} + c{v}` y se proyecta con el `unembed` y la normalizacion final del modelo base para obtener logits. La correccion arranca en cero (equivalente al logit lens clasico) y se entrena para concentrar probabilidad en el token respuesta de preguntas de respuesta unica.

`lens.safetensors` cubre las visitas 22, 23, 24, 35, 36, 43, 44, 45, 46 y 47, leyendo el estado en el ultimo token `?` si existe y, en caso contrario, en el ultimo token. `last_lens.safetensors` reajusta el mismo esquema en el ultimo token del prompt (para preguntas de chat, el ultimo token de la plantilla) para las visitas 20 a 47, entrenado sobre 727 preguntas de respuesta unica y con 182 preguntas adicionales reservadas para elegir que visitas leer. Los ficheros de imagen anaden un termino de rango 32 (o 64 en las visitas 43 y 46, donde parten de una sonda previa) entrenado sobre imagenes sinteticas: 462 imagenes en `image_lens.safetensors` y 907 en `image_lens_broad.safetensors` (formas de color, digitos, letras mayusculas, 116 tipos de emoji y 58 palabras escritas), con clipping de norma de gradiente a 1.0 y tasa de aprendizaje 2e-4. En la variante broad, una cuarta parte de los tipos de emoji y palabra se reservo para validacion, y la sonda leyo esos tipos no vistos igual de bien que la sonda previa a cualquier termino de imagen.

## Capacidades

- Lectura temprana de la distribucion de siguiente token desde estados intermedios del modelo base, sin forward completo.
- Correccion especifica por visita de capa, pensada para modelos con capas recurrentes o "looped" donde una misma capa se visita varias veces.
- Variante ajustada al ultimo token del prompt, adecuada para preguntas en formato chat.
- Variantes con termino de imagen que asocian estados de parches visuales con la palabra que describe lo que muestra la imagen.
- Compatible con el protocolo de evaluacion de la Looped Lens Challenge (NDIF).
- No realiza generacion de texto, razonamiento, codigo ni tool calling por si mismo: es una herramienta de analisis.

## Casos de uso

- Interpretabilidad mecanistica de modelos looped: aplicar la sonda en cada visita de capa para observar como evoluciona la prediccion del token respuesta a lo largo de las iteraciones de una misma capa, identificando en que visita se forma la respuesta.
- Evaluacion de faithfulness de cadenas de razonamiento: comparar los logits de la sonda en visitas intermedias con la respuesta final del modelo para detectar si la respuesta estaba ya decidida antes del razonamiento explicito.
- Monitorizacion de modelos en produccion: usar `last_lens.safetensors` como sonda ligera (matrices de rango 32, coste minimo) para detectar incertidumbre o deriva en la prediccion antes de completar el forward.
- Analisis de modelos multimodales: con `image_lens_broad.safetensors`, inspeccionar que concepto (forma, digito, emoji, palabra) esta representado en los estados de los parches de imagen en las visitas 43-47.
- Investigacion academica reproducible: los pesos y recetas de entrenamiento (tamano de dataset, learning rate, clipping) permiten replicar y extender el estudio a otras visitas o modelos.
- Comparacion de recetas de sonda: contrastar `image_lens.safetensors` frente a `image_lens_broad.safetensors` para medir el efecto de ampliar la diversidad del dataset de entrenamiento en la generalizacion a categorias no vistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: el repositorio ocupa 0.3 GB en disco; los tensores son float32 y las sondas son de rango 32 o 64, por lo que la inferencia de la sonda en si requiere muy poca memoria adicional sobre el modelo base.
- GPU: cualquier GPU capaz de ejecutar el modelo base Inkling 2 Mini; la sonda no impone requisitos propios.
- GPU de consumo: si, la sonda cabe en cualquier GPU de consumo; el limite lo marca el modelo base.
- Despliegue: carga directa con `safetensors` en PyTorch; no se proporcionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rubixx982/looped-lens-weights | Tuned lens (sondas) | No disponible (matrices de rango 32/64 por visita) | No disponible | MIT | Hugging Face |
| Logit lens clasico | Sonda sin entrenamiento | 0 | No aplica | No aplica | Implementacion ad hoc |
| Tuned lens estandar (Belrose et al.) | Tuned lens | Afin por capa | No aplica | MIT (referencia) | Repositorios publicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; solo produce lecturas de estados ocultos del modelo base.
- Las sondas estan ajustadas especificamente a Inkling 2 Mini; no son transferibles a otras arquitecturas sin reentrenamiento.
- `lens.safetensors` cubre solo 10 visitas concretas (22, 23, 24, 35, 36, 43-47); `last_lens.safetensors` cubre las visitas 20 a 47.
- Las sondas de imagen se entrenaron con imagenes sinteticas (formas, digitos, letras, emojis, palabras); su generalizacion a imagenes naturales no esta documentada.
- El ajuste se realizo sobre preguntas de respuesta unica; el comportamiento en tareas abiertas o de generacion libre no esta validado.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales.
- Riesgo de alucinacion: no aplica al ser una sonda, pero las lecturas pueden ser poco fiables en visitas no cubiertas o en dominios alejados del conjunto de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rubixx982/looped-lens-weights
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: https://ndif.us/looped-lens-challenge/
