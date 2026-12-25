# tarruda/qwen-image-2.1-gguf

## Resumen

`tarruda/qwen-image-2.1-gguf` es una cuantización GGUF del modelo de generación de imágenes Qwen-Image-2.1, publicada por el usuario tarruda para su uso con el runtime llamp.cpp. El paquete incluye los pesos del denoiser (variantes base y Turbo), el codificador de texto Qwen3-VL-8B y el proyector de visión necesario para tareas image-to-image, con cuantizaciones Q8_0, Q6_K, Q5_K y Q4_K.

El modelo resuelve el problema de ejecutar un pipeline text-to-image e image-to-image de Qwen en entornos donde no es viable cargar los pesos originales en precisión completa: el repositorio ocupa 73,7 GB e incluye todas las variantes de cuantización descargables por separado. La relevancia actual radica en que permite desplegar generación de imágenes con un codificador multimodal (Qwen3-VL-8B) sobre hardware con menos VRAM que la versión sin cuantizar, a costa de soportar únicamente un runtime específico (llamp.cpp).

Los parámetros totales del checkpoint suman 7.115.124.736 (unos 7,1 mil millones), según los metadatos del Hub. La licencia es qwen-research (uso no comercial) para el denoiser y Apache 2.0 para el codificador de texto Qwen3-VL-8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo de difusión text-to-image con denoiser base/Turbo, VAE normalizado y codificador de texto Qwen3-VL-8B) |
| Parametros totales | 7.115.124.736 (≈7,1 B) segun metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K, Q4_K; ficheros marcados `fromQ8` recuantizan las matrices del transformer desde Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | `qwen-research` para el denoiser (uso no comercial); Apache 2.0 para Qwen3-VL-8B |
| Formato de pesos | GGUF (requiere llamp.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna ni del proceso de entrenamiento en la información proporcionada. La model card indica que el pipeline combina dos denoisers intercambiables (`Qwen/Qwen-Image-2.1` base y `Qwen/Qwen-Image-2.1-Turbo`), un VAE normalizado, un codificador de texto Qwen3-VL-8B en GGUF y un proyector de visión correspondiente para entradas de imagen. El denoiser y el codificador de texto se seleccionan de forma independiente, cada uno en cuantización Q8_0, Q6_K, Q5_K o Q4_K.

El repositorio es una cuantización (relación `quantized` con respecto al modelo base `Qwen/Qwen-Image-2.1`), no un modelo reentrenado. Los ficheros `fromQ8` se obtienen recuantizando las matrices del transformer a partir de Q8_0. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO o algún proceso de ajuste por preferencias.

## Capacidades

- Generación de imágenes a partir de texto (pipeline text-to-image).
- Image-to-image: el paquete incluye el proyector de visión correspondiente al codificador Qwen3-VL-8B para aceptar imágenes de entrada.
- Dos perfiles de denoiser: base y Turbo, que se emparejan con el perfil de imagen correspondiente de llamp.cpp.
- Codificador de texto multimodal Qwen3-VL-8B (visión y lenguaje) cuantizado a GGUF.
- Cuantizaciones múltiples (Q8_0, Q6_K, Q5_K, Q4_K) para ajustar calidad y consumo de memoria.
- No se documentan en la información disponible capacidades de tool calling, razonamiento agéntico ni soporte multilingüe explícito.

## Casos de uso

- Generación de ilustraciones y recursos gráficos en proyectos personales o de investigación: el modelo está pensado para ejecutarse con llamp.cpp y ofrecer generación text-to-image sin depender de una API externa.
- Prototipado de pipelines image-to-image: la inclusión del proyector de visión de Qwen3-VL-8B permite experimentar con edición y transformación de imágenes sobre entornos con GPU de memoria limitada.
- Evaluación comparada de cuantizaciones: disponer de Q8_0, Q6_K, Q5_K y Q4_K (y variantes `fromQ8`) permite medir la pérdida de calidad frente al ahorro de memoria y latencia en un mismo pipeline.
- Investigación académica sobre modelos de difusión: la licencia `qwen-research` encaja en trabajos no comerciales donde se estudian pipelines de generación condicionada por texto e imagen.
- Despliegue local en equipos con VRAM reducida: las cuantizaciones Q4_K y Q5_K permiten ejecutar el pipeline en GPUs de consumo donde los pesos sin cuantizar no caben.
- Integración dentro de herramientas de llamp.cpp: los ficheros están nombrados y organizados por perfil de imagen (base/Turbo) y tipo de cuantización, lo que facilita seleccionar la combinación adecuada en scripts de inferencia.
- Experimentación con el denoiser Turbo como variante de menor coste frente al base para generación rápida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia orientativa a partir de los 7,1 B de parámetros totales y las cuantizaciones disponibles, Q8_0 rondaría los 7-8 GB solo en pesos y Q4_K en torno a 4 GB, sin contar VAE, codificador de texto Qwen3-VL-8B ni el proyector de visión, para los que no se indican cifras.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del runtime llamp.cpp y de la variante de cuantización elegida.
- Opciones de despliegue: llamp.cpp (indicado en los tags y en la model card). No se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tarruda/qwen-image-2.1-gguf | 7,115 B | No disponible | GGUF (llamp.cpp) | qwen-research (no comercial) | Hugging Face, 1.790 descargas |
| Qwen/Qwen-Image-2.1 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Qwen/Qwen-Image-2.1-Turbo | No disponible | No disponible | No disponible | No disponible | Hugging Face (variante Turbo) |
| Qwen/Qwen3-VL-8B-Instruct | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (codificador incluido en el pipeline) |

Las tres alternativas listadas son los modelos base declarados por el autor y forman parte del mismo pipeline; no se dispone de datos de otros modelos comparables ni de sus cifras de parámetros o contexto para esta ficha.

## Limitaciones y advertencias

- Licencia `qwen-research`: la model card indica explícitamente que permite uso no comercial y que el uso comercial requiere una licencia separada. Aplica al denoiser; el codificador Qwen3-VL-8B está cubierto por Apache 2.0.
- El repositorio depende de llamp.cpp como único runtime documentado, lo que limita la portabilidad frente a otras herramientas de inferencia.
- Cuantizaciones agresivas (Q4_K, Q5_K) pueden degradar la calidad de imagen; no se publican métricas comparativas entre cuantizaciones.
- El repo ocupa 73,7 GB en total por acumular todas las variantes; descargar el repositorio completo no es imprescindible, pero no se documenta en la información disponible qué ficheros son obligatorios en cada perfil.
- No se documentan sesgos, idiomas soportados ni restricciones de contenido del modelo.
- Riesgo de alucinación: no evaluado en la información disponible para generación de imágenes; conviene no asumir fidelidad exacta a prompts complejos sin validación.
- No se indican requisitos de VRAM ni latencias, por lo que el dimensionamiento del despliegue debe medirse en el hardware destino.
- El modelo no ha recibido interacciones en el Hub (0 likes), por lo que no existe comunidad que haya validado los ficheros más allá de las 1.790 descargas registradas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tarruda/qwen-image-2.1-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Variante Turbo: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Enlaces relativos en la model card: `./LICENSE`, `./Notice`, `./LICENSE-QWEN3-VL` (accesibles desde la pestaña de archivos del repositorio)
