# Thox-ai/ThoxMicroprocessor-8M-Base-TinyStories

## Resumen

ThoxMicroprocessor-8M-Base-TinyStories es un modelo de lenguaje de tipo decoder, desarrollado desde cero por Thox-ai, con 8.093.520 parámetros totales (5.472.080 no pertenecientes a embeddings). Se presenta como un checkpoint de validación de arquitectura, no como un modelo de producto: su único propósito es verificar el funcionamiento de la arquitectura denominada thox-microprocessor-v0.2, una variante de decoder con dominancia de atención pensada para despliegue local en dispositivos de borde.

La arquitectura emplea 21 capas con d_model de 320, 8 cabezas de atención y 2 cabezas KV (GQA), normalización RMS en QK, normalización tipo sándwich y un mixer blockwise Walsh-Hadamard. El contexto máximo es de 1024 tokens. El modelo se entrenó exclusivamente con TinyStories, un corpus sintético de cuentos infantiles simples, acumulando 98,3 millones de tokens de entrenamiento.

Su relevancia es fundamentalmente investigadora: sirve como referencia reproducible para evaluar técnicas de arquitectura y cuantización extrema (INT4 con 4,45 MB de pesos) en el contexto del ecosistema de dispositivos ThoxOS. No dispone de capacidades de enrutamiento, tool calling ni control de dispositivos, pese a que la model card mencione esos usos como objetivos de la línea de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Thox-microprocessor-v0.2, decoder transformer con dominancia de atención (21 capas, d_model 320, 8 cabezas de atención, 2 cabezas KV, QK RMS norm, sandwich norm, mixer blockwise Walsh-Hadamard) |
| Parametros totales | 8.093.520 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | INT4 (group size 64, con escalas por grupo), INT4 con embedding INT8; pesos sin cuantizar en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (los datos de entrenamiento TinyStories son CDLA-Sharing-1.0, con implicaciones share-alike en revisión) |
| Formato de pesos | safetensors (model.safetensors, 32.400.144 bytes), con codigo remoto de modelado y tokenizacion propio |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 21 capas con dimensión de modelo 320 y atención con 8 cabezas de consulta y 2 cabezas KV (GQA). Incorpora normalización RMS sobre query y key, normalización tipo sándwich (pre y post subcapa) y un mixer blockwise Walsh-Hadamard, una innovación que sustituye o complementa la mezcla de tokens con una transformada ortogonal por bloques. El contexto está limitado a 1024 tokens. La implementación de referencia en el repositorio recalcula el prefijo en cada paso de decodificación en lugar de mantener una caché KV, priorizando la portabilidad entre versiones de transformers; para decodificación con caché existe el paquete thox_microprocessor.

El entrenamiento se realizó desde cero, sin modelo base externo, sobre el corpus TinyStories, con 98,3 millones de tokens. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior. La evaluación publicada reporta una pérdida en validación (held-out) de 1,6956 y una perplejidad de 5,4499 sobre la partición de validación de TinyStories (2.095.104 tokens objetivo). La cuantización INT4 añade +0,0366 de pérdida held-out con 4,45 MB de pesos, y la variante INT4 con embedding INT8 añade +0,0162 con 5,76 MB.

## Capacidades

- Generación de texto narrativo simple en inglés, limitada al dominio de cuentos infantiles sintéticos.
- Razonamiento básico de secuencia dentro del dominio de TinyStories; sin capacidad demostrada fuera de él.
- Sin soporte de tool calling ni function calling (la model card lo declara explícitamente fuera de alcance para este checkpoint).
- Sin soporte de agentes ni razonamiento multi-paso.
- Multilingüismo: únicamente inglés.
- Sin modo thinking, visión ni audio.
- Cuantización extrema viable: pesos INT4 de 4,45 MB, orientados a dispositivos con presupuesto de memoria muy reducido.

## Casos de uso

- Validación de arquitectura en investigación: el checkpoint permite reproducir la pérdida y perplejidad publicadas (1,6956 / 5,4499) y comprobar el comportamiento del mixer Walsh-Hadamard y las normalizaciones QK/sándwich en un entorno controlado.
- Estudio de cuantización extrema: sirve para medir el coste de precisión de INT4 (+0,0366 de pérdida) e INT4 con embedding INT8 (+0,0162) sobre un modelo pequeño, con cifras reproducibles y payloads de 4,45 MB y 5,76 MB.
- Pruebas de integración con transformers: al incluir código remoto propio (modeling_thox_microprocessor.py, configuration_thox_microprocessor.py, tokenization_thox_microprocessor.py), es útil para validar pipelines de carga con trust_remote_code y compatibilidad entre versiones.
- Benchmark de decodificación sin caché KV: la implementación de referencia recalcula el prefijo en cada paso, lo que permite comparar su coste frente a la decodificación con caché del paquete thox_microprocessor en tareas de investigación de latencia.
- Generación de cuentos sintéticos para pruebas de pipeline: dentro del dominio TinyStories, puede generar texto narrativo simple para validar cadenas de preprocesado, tokenización y evaluación sin coste computacional relevante.
- Prototipado en dispositivos de borde del ecosistema ThoxOS: con 0,03 GB de pesos sin cuantizar, encaja en los presupuestos de memoria declarados para ThoxAir (2 GB), ThoxMini y ThoxClip (7 GB) y ThoxUltra (10 GB), según cálculo del autor a partir del tamaño de fichero, no medido en dispositivo.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida held-out (TinyStories validation, 2.095.104 tokens) | 1,6956 |
| Perplejidad (TinyStories validation) | 5,4499 |
| Coste de cuantizacion INT4 (4,45 MB) | +0,0366 de perdida held-out |
| Coste de cuantizacion INT4 + embedding INT8 (5,76 MB) | +0,0162 de perdida held-out |
| THOX GATE49 | No publicado para este modelo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; aproximadamente 4,45 MB de payload de pesos en INT4 (group size 64) y 5,76 MB en INT4 con embedding INT8, sin contar código, allocator, activaciones ni caché KV.
- GPU recomendadas: cualquier GPU consumer moderna es sobradamente suficiente; el modelo cabe incluso en CPU. No se requieren A100 ni H100.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, e incluso iGPU) y en dispositivos de borde con presupuesto de memoria de 2 GB o superior según la tabla del autor.
- Opciones de despliegue: transformers con trust_remote_code (implementación de referencia sin caché KV); paquete thox_microprocessor para decodificación con caché. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La implementación de referencia recalcula el prefijo en cada paso, lo que penaliza la latencia en generaciones largas; el paquete con caché mitiga este efecto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMicroprocessor-8M-Base-TinyStories | 8,09 M | 1024 | 98,3 M tokens TinyStories, desde cero | Apache-2.0 | Hugging Face, código remoto |
| TinyStories-1M (variantes de la literatura) | ~1 M | variable | TinyStories | variable | Hugging Face |
| Modelos decoder pequeños de referencia (p. ej. GPT-2 small) | 124 M | 1024 | WebText | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Entrenado exclusivamente con cuentos infantiles sintéticos (TinyStories); las salidas fuera de esa distribución carecen de sentido.
- No tiene capacidades de enrutamiento, tool calling, control de dispositivos ni dominio THOX, a pesar de que la model card las mencione como objetivos de la línea de investigación.
- Riesgo elevado de errores factuales y de salidas confiadas pero incorrectas, propio de modelos de este tamaño.
- La cuantización sacrifica precisión: INT4 añade +0,0366 de pérdida held-out e INT4 con embedding INT8 añade +0,0162.
- Uso previsto restringido a investigación y validación de arquitectura; excluido para producción, decisiones médicas, legales, financieras o de seguridad crítica sin revisión humana.
- Idiomas: solo inglés.
- Licencia Apache-2.0 declarada, pero los datos de entrenamiento TinyStories están bajo CDLA-Sharing-1.0 y las implicaciones share-alike están en revisión según el autor; conviene verificar antes de uso comercial.
- El repositorio incluye código remoto (trust_remote_code=True), lo que implica ejecutar código del autor; auditar antes de desplegar.
- La implementación de referencia no mantiene caché KV y recalcula el prefijo en cada paso, con el coste de latencia asociado.
- La idoneidad en dispositivos ThoxOS está calculada a partir del tamaño de fichero, no medida en dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMicroprocessor-8M-Base-TinyStories
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Sitio del fabricante: https://www.thox.ai
