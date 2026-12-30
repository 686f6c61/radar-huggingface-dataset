# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-TBE

## Resumen

GeoRefine TBE — Qwen3.8-27B Bit-Exact Lossless es una codificación de almacenamiento sin pérdida del modelo multimodal Qwen/Qwen3.8-27B, desarrollada por Tsotchke Corporation. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son idénticos bit a bit a los del modelo base de Qwen, incluidos el modelo de texto, el modelo de visión y los pesos MTP (multi-token prediction). La única aportación es un códec de compresión propietario (formato `georefine.tbe.serve.v1`) que reduce el payload de tensores BF16 de 55,56 GB a 39,83 GB (factor 1,395×), dejando el bundle completo en 39,86 GB en disco.

El problema que resuelve es logístico: almacenar y distribuir un modelo de 27B en BF16 con componente de visión y cabezales MTP en menos espacio sin perder exactitud numérica, algo que las cuantizaciones tradicionales (4 bits, 8 bits) no ofrecen. Es relevante para equipos que necesitan reproducir exactamente el comportamiento del modelo original pero con menor huella de almacenamiento y, según las mediciones del autor, menor memoria pico en GPU (49,9–50,0 GB frente a 65,4–72,8 GB en BF16).

La contrapartida es operativa: los ficheros `shards/*.safetensors` son contenedores del códec, no shards estándar de Hugging Face, por lo que `transformers.from_pretrained` no puede cargarlos directamente. Se requiere el runtime GeoRefine (`glc-loader`, `georefine-runtime`) o exportar a un checkpoint BF16 convencional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3.8-27B (transformer multimodal texto+visión con pesos MTP); el bundle es una codificación sin pérdida de esos pesos, no una arquitectura nueva |
| Parámetros totales | No disponible de forma explícita; el nombre del modelo indica 27B y el payload BF16 de referencia ocupa 55.562.855.904 bytes |
| Parámetros activos | No aplica (no es MoE, según la información disponible) |
| Longitud de contexto | No disponible; el autor indica que el contexto de 262k tokens no ha sido validado para este bundle |
| Tipos de cuantización | No es cuantización: es compresión sin pérdida bit-exact (formato `georefine.tbe.serve.v1`, factor 1,395× sobre BF16) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe (etiquetas del repo) |
| Licencia | Apache 2.0 (el códec y el verificador también son Apache 2.0; los pesos conservan la licencia y atribución de Qwen) |
| Formato de pesos | Contenedores de códec `shards/*.safetensors` (20 shards) + manifiesto y sidecars; exportable a BF16 safetensors estándar (~56 GB de salida) |

## Arquitectura y entrenamiento

El objeto publicado no entrena nada: es una transformación de almacenamiento del checkpoint Qwen/Qwen3.8-27B en la revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. El códec GeoRefine TBE (tier Bit-Exact) codifica los tensores BF16 en un formato propio y los reconstruye byte a byte. Según la verificación del autor, 1.199 de 1.199 tensores coinciden exactamente (492 tensores codificados y 707 tensores crudos), junto con 10 de 10 sidecars (tokenizer, configuración, preprocesadores de visión y licencia del modelo padre). El payload de tensores pasa de 55,56 GB a 39,83 GB.

La verificación independiente (herramienta `georefine-verify` 1.1.2, ejecutada en CPU) comprobó los 18 shards del modelo padre contra los valores SHA-256 publicados por Hugging Face, los 20 shards del bundle contra el manifiesto y cada tensor decodificado contra su original. En el motor medido, los logits del códec y del BF16 coincidieron bit a bit en 711 de 711 filas de prueba. El autor aclara que esto no implica que motores de inferencia distintos produzcan logits idénticos, ya que el orden de operaciones y el redondeo BF16 pueden variar. La decodificación especulativa y la decodificación greedy simple coincidieron en 442 de 442 ejecuciones con el códec.

## Capacidades

- Generación de texto conversacional y multimodal (pipeline `image-text-to-text`), heredada íntegramente del modelo base Qwen3.8-27B.
- Razonamiento y matemáticas: el autor reporta ejecuciones de decodificación sobre filas 0–49 del test de GSM8K con 128 tokens generados, lo que implica soporte del modelo para tareas aritméticas.
- Procesamiento de imágenes: el bundle incluye el modelo de visión y los preprocesadores de imagen.
- MTP (multi-token prediction): los pesos MTP están presentes en el bundle, lo que habilita decodificación especulativa en motores compatibles (la prueba del autor usa k=5).
- Multilingüe: inglés, chino y etiquetas multilingües declaradas en el repo.
- Etiquetas think: el modelo base Qwen3.8 pertenece a la familia Qwen3, pero la model card disponible no detalla el modo de razonamiento; no disponible como capacidad verificada en esta ficha.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Distribución reproducibles de pesos: equipos que necesitan servir exactamente el comportamiento de Qwen3.8-27B (mismos logits en el mismo motor) pueden almacenar el bundle de 39,86 GB en lugar de los ~56 GB del BF16, ahorrando cerca de 16 GB por copia en registros internos o nodos de despliegue.
- Inferencia multimodal en servidores con GPU de 96 GB: con el backend GeoRefine TBE, el autor midió memoria pico de 49,9–50,0 GB frente a 65,4–72,8 GB en BF16 sobre una RTX PRO 6000 Blackwell, lo que deja más margen para caché KV y procesos concurrentes.
- Decodificación especulativa con MTP: los pesos MTP incluidos permiten usar decodificación especulativa (k=5) en motores que la soportan; el autor midió 108,6 tok/s frente a 92,65 tok/s en BF16 en las mismas condiciones, útil en aplicaciones interactivas de baja latencia.
- Archivo a largo plazo con garantía bit-exact: el verificador `georefine-verify` permite auditar de forma independiente que el bundle decodifica exactamente los shards originales, útil para cumplimiento normativo o reproducibilidad de resultados de investigación.
- Investigación en compresión de modelos: el códec y el verificador son software Apache 2.0 en el repositorio de GitHub de Tsotchke Corporation, por lo que sirven como referencia reproducible para estudiar compresión sin pérdida de checkpoints BF16.
- Conversión a BF16 estándar sin descargar el modelo padre: el exportador CPU incluido reconstruye un checkpoint Transformers BF16 convencional desde el bundle (requiere ~56 GB de almacenamiento de salida), útil en entornos con acceso restringido a la red.
- Evaluación comparativa de logits entre backends: al garantizar pesos bit-exact, el bundle es un sustrato adecuado para comparar motores de inferencia (vLLM, TGI, backends propietarios) aislando el efecto de los pesos.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento en un único RTX PRO 6000 Blackwell (96 GB, SM120), batch 1. No son resultados de benchmarks académicos estándar.

| Medición | GeoRefine TBE | BF16 (referencia) | Alcance |
|---|---:|---:|---|
| Decodificación autorregresiva en el mismo motor | 37,84 tok/s | 28,29 tok/s | Batch 1, una RTX PRO 6000 Blackwell 96 GB |
| Decodificación especulativa, k=5 | 108,6 tok/s | 92,65 tok/s | Filas 0–49 del test de GSM8K, 128 tokens generados |
| Memoria pico en GPU | 49,9–50,0 GB | 65,4–72,8 GB | Medición NVML high-water |
| Logits idénticos bit a bit | 711/711 filas | — | Mismo motor de inferencia |
| Coincidencia decodificación especulativa vs. greedy | 442/442 | — | Ejecuciones con el códec |
| Ruta HTTP `glc-serve` (8 prompts) | 14,95 tok/s (modo fused) | 17,50 tok/s | End-to-end; coincidencia de texto 5/8 en fused, 8/8 en modo exact |

No se han publicados resultados de benchmarks académicos (MMLU, HumanEval, GSM8K en sentido de precisión, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor midió 49,9–50,0 GB de pico con el óptimo comprimido frente a 65,4–72,8 GB en BF16, en una GPU de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) es la única configuración verificada. Se requiere el wheel SM120 `FastSession`/`FastDecoder` incluido.
- ¿Cabe en GPU consumer? No establecido: el autor indica explícitamente que no se ha demostrado que quepa en una GPU de 24 GB. Por tamaño (50 GB pico) encajaría en GPUs de 64–80 GB con margen limitado, pero no hay verificación publicada.
- Opciones de despliegue: runtime GeoRefine (`glc-loader 1.1.1`, `georefine-runtime`, actualmente `>=3.9.0` para releases Selenite), `glc-serve` HTTP, y exportación a BF16 estándar para usar con motores convencionales (vLLM, TGI, llama.cpp) a costa de volver a los requisitos de memoria BF16.
- `transformers.from_pretrained` directo: no soportado sobre los contenedores del códec.
- Latencia y throughput: 37,84 tok/s autorregresivo y 108,6 tok/s especulativo en la RTX PRO 6000 Blackwell; la ruta HTTP `glc-serve` rinde por debajo de BF16 (14,95 frente a 17,50 tok/s).
- Batch > 1, contexto de 262k y coste por token: no establecidos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B (Qwen) | Pesos BF16 originales | ~55,6 GB de tensores (~56 GB de checkpoint) | No disponible | Apache 2.0 | Referencia bit-exacta; carga directa con `transformers` |
| GeoRefine TBE (este modelo) | Códec sin pérdida del anterior | 39,86 GB en disco | No disponible | Apache 2.0 | Factor 1,395×; requiere runtime GeoRefine |
| Selenite-Qwen3.8-27B-Clear | Códec sin pérdida más reciente de Tsotchke | 36,31 GB (factor 1,5307×) | No disponible | Apache 2.0 | Alternativa más pequeña y más reciente del mismo autor |

Las alternativas de cuantización con pérdida (GPTQ, AWQ, GGUF Q4/Q8) no son comparables en naturaleza: reducen el tamaño sacrificando exactitud numérica, mientras que este bundle busca preservarla. No hay datos públicos de benchmarks de precisión del modelo base en la información proporcionada para comparar calidad.

## Limitaciones y advertencias

- Riesgo de confusión con modelo : no es un modelo nuevo ni cuantizado; los pesos son idénticos a Qwen/Qwen3.8-27B. Cualquier mejora o defecto de calidad del base sigue presente.
- Incompatibilidad con `transformers.from_pretrained`: los `shards/*.safetensors` son contenedores del códec y no shards estándar; intentar cargarlos con la API habitual fallará.
- Dependencia de runtime propietario: la inferencia comprimida exige un backend GeoRefine TBE compatible; el wheel verificado es para SM120, lo que restringe hardware. El autor advierte de que las cifras de velocidad son específicas de su motor y de una RTX PRO 6000 Blackwell.
- Rendimiento HTTP por debajo de BF16: la ruta `glc-serve` (fused) alcanzó 14,95 tok/s frente a 17,50 tok/s en BF16 y solo coincidió en texto en 5 de 8 prompts; no es la ruta rápida medida.
- Sin validación para casos de producción comunes: batch > 1, contexto de 262k, GPU de 24 GB y coste por token no han sido establecidos.
- Garantía de exactitud acotada: la coincidencia bit a bit de logits (711/711) solo se verificó en el motor medido; el autor advierte de que distintos motores difieren por orden de operaciones y redondeo BF16.
- Exportar a BF16 estándar restaura los requisitos de memoria y almacenamiento originales (~56 GB).
- Idiomas: solo en, zh y multilingüe declarados; no hay evaluación publicada de rendimiento por idioma en esta información.
- Licencia: Apache 2.0, con atribución a Qwen para los pesos; el códec y el verificador también son Apache 2.0.
- Sesgos y alucinación: no se documentan análisis específicos en esta model card; se heredan los del modelo base Qwen3.8-27B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-TBE
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Alternativa más reciente del autor (Selenite): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Clear
- Repositorio del códec GeoRefine: https://github.com/Tsotchke-Corporation/GeoRefine
- glc-loader 1.1.1 en PyPI: https://pypi.org/project/glc-loader/1.1.1/
- georefine-verify 1.1.2 en PyPI: https://pypi.org/project/georefine-verify/1.1.2/
- Sitio de Tsotchke Corporation: https://tsotchke.org
