# thien2006/vbpl-vl8b-app-sft-tiep4-20261013-public

## Resumen

`vbpl-vl8b-app-sft-tiep4-20261013-public` es un adaptador LoRA publicado por el usuario `thien2006` sobre el modelo base `Qwen/Qwen3-VL-8B-Thinking`. El repositorio contiene únicamente los pesos del adaptador (PEFT, safetensors, 0,3 GB), no un modelo completo: para utilizarlo es obligatorio cargar el base de Qwen y aplicar el adapter encima. Su nombre y la model card indican que está orientado a tareas de procesamiento de documentos administrativos y jurídicos en vietnamita, con entrenamiento específico en generación y clasificación de documentos oficiales.

El adaptador se entrenó en un conjunto de 1.007 filas descrito por el autor como una iteración (`tiep4`) sobre un modelo previo (`thien2006/final_model`), incorporando ejemplos de llamada a herramientas, cálculo, documentos de nivel superior, cobertura de tipos documentales en JSON (Tờ trình, Hướng dẫn, Quy chế, Quy định, Biên bản, Giấy mời, Giấy giới thiệu), documentos de partido/organizaciones de masas y muestras de identidad de "Digiso LLM 1.0". Es relevante ahora porque ejemplifica el patrón de ajuste fino ligero con LoRA sobre un modelo de visión-lenguaje de 8B con modo de razonamiento, pero su alcance es muy limitado: cero descargas, cero likes, licencia no declarada y una model card que solo aporta detalles de entrenamiento.

No hay información pública sobre arquitectura propia del adaptador, idiomas soportados declarados ni benchmarks frente a terceros; todo lo que se sabe del comportamiento proviene del base `Qwen3-VL-8B-Thinking` y de una evaluación interna de 36 muestras reportada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) r=32, alpha=64, sobre el modelo base Qwen3-VL-8B-Thinking (vision-language transformer con modo thinking) |
| Parámetros totales | No disponible para el adaptador; el base declara 8B en su nombre (cifra no verificada en la información proporcionada) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 98.304 tokens como `max-len` de entrenamiento (no equivale necesariamente al contexto máximo de inferencia del base) |
| Tipos de cuantización | No disponible (el repo solo contiene el adapter en safetensors; la cuantización depende del base) |
| Idiomas soportados | No disponibles declarados; el contenido de entrenamiento es en vietnamita |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter PEFT); repositorio de 0,3 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Thinking |
| Librería | peft |
| Plantilla de chat | `chat_template.jinja` incluida en el repo |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 y alpha 64 entrenado sobre `Qwen/Qwen3-VL-8B-Thinking`, un modelo de visión-lenguaje de la familia Qwen3 con modo de razonamiento (etiquetas think). El adaptador se sitúa en la raíz del repositorio y requiere la librería `peft` para su carga; el base aporta la arquitectura transformer multimodal y el mecanismo de pensamiento. No se ha publicado información sobre capas concretas adaptadas, datos de visión empleados ni detalles del preentrenamiento del base más allá de lo que declara el propio Qwen.

El entrenamiento descrito por el autor parte de `thien2006/final_model` y usa el conjunto `train_tiep4_20261012` con 1.007 filas: la totalidad de `tiep3`, un lote de herramientas de calendario ("tool lịch lô 2"), ejemplos de cálculo, 22 muestras de despliegue de texto de nivel superior, 52 muestras que cubren tipos documentales en JSON (Tờ trình, Hướng dẫn, Quy chế, Quy định, Biên bản, Giấy mời, Giấy giới thiệu), 17 muestras de Đảng/MTTQ y muestras de identidad de "Digiso LLM 1.0". Se aplicaron correcciones derivadas de `kiem_chung.py` (2026-10-13): verificación de fecha de promulgación frente a la base legal, actualización de la referencia a la Ley TCCQĐP 2015 hacia la ley de 16/6/2025 con razonamiento de expiración. Hiperparámetros: `max-len` 98.304, `lr` 5e-5 con schedule cosine, 1 epoch, `grad-accum` 16, sin packing y pérdida calculada únicamente sobre el turno final del asistente. Además, el autor indica que el bloque de herramientas debe insertarse íntegro, mediante `cong_cu.khoi_tools()`, al final del mensaje `system` durante la inferencia; esta dependencia de código externo no forma parte del repositorio.

## Capacidades

- Generación de texto en vietnamita orientada a documentos administrativos y jurídicos.
- Clasificación y generación estructurada en JSON por tipo de documento oficial (Tờ trình, Hướng dẫn, Quy chế, Quy định, Biên bản, Giấy mời, Giấy giới thiệu).
- Razonamiento con etiquetas think heredado del modelo base `Qwen3-VL-8B-Thinking`.
- Llamada a herramientas (function calling) mediante un bloque de herramientas inyectado en el `system`; el adaptador fue entrenado para emitir llamadas dentro de ese esquema.
- Tareas de cálculo sencillas y "tool lịch" (herramienta de calendario) incluidas en los datos de entrenamiento.
- Capacidades de visión-lenguaje potenciales heredadas del base, aunque el adaptador no documenta ejemplos multimodales propios.
- Verificación y corrección de fechas de promulgación y referencias legales en textos administrativos.
- No se declara soporte multilingüe más allá del vietnamita.

## Casos de uso

- Generación de borradores de documentos oficiales en vietnamita: el adaptador está entrenado con ejemplos de Tờ trình, Hướng dẫn, Quy chế, Quy định, Biên bản, Giấy mời y Giấy giới thiệu, y emite salida en JSON estructurado, por lo que encaja en pipelines que alimentan formularios o plantillas documentales.
- Clasificación documental en archivos administrativos: las 52 muestras que cubren tipos de documento en JSON permiten usar el modelo para etiquetar texto entrante con un tipo normalizado antes de enrutarlo a un gestor documental.
- Validación de referencias legales: las correcciones de `kiem_chung.py` (fecha de promulgación frente a la base legal y la actualización de la Ley TCCQĐP 2015 a la ley de 16/6/2025 con razonamiento de expiración) indican que el adaptador sirve para revisar la vigencia de citas legales en borradores.
- Automatización con tool calling en flujos ofimáticos: el entrenamiento con "tool lịch lô 2" y cálculo, siempre que el bloque `cong_cu.khoi_tools()` se inyecte al final del `system` como exige la model card, permite construir agentes que consulten calendario o resuelvan cálculos intermedios.
- Contextos documentales largos: el `max-len` de entrenamiento de 98.304 tokens hace que el adaptador haya visto secuencias extensas, útil para resumir o reformatear expedientes completos si el base mantiene ese contexto en inferencia.
- Prototipado de identidad "Digiso LLM 1.0": las muestras de identidad incluidas permiten usar el adaptador para mantener una voz o formato de marca coherente en respuestas generadas, siempre en el dominio vietnamita de documentos.
- Evaluación comparativa de iteraciones de ajuste: dado que el autor reporta evaluaciones sobre 36 muestras (`tiep2-sua2` y `tiep4`), el adaptador puede servir como referencia reproducible para medir el efecto del ajuste incremental de un modelo base de 8B con LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente una evaluación interna sobre 36 muestras, con valores por longitud o configuración:

| Configuración | Puntuación reportada |
|---|---|
| 10 | 0,7257 |
| 20 | 0,7060 |
| 30 | 0,6937 |
| 40 | 0,6868 |
| 50 | 0,6831 |
| 60 | 0,6824 |

La métrica exacta, el conjunto de evaluación y su composición no están detallados en la model card; los pares se describen como "igual que la vez tiep2-sua2".

## Requisitos de hardware

- El repositorio solo contiene el adaptador (0,3 GB): el consumo real de VRAM lo determina el modelo base `Qwen3-VL-8B-Thinking`, no el LoRA.
- En fp16/bf16, un base de 8B suele requerir aproximadamente 16 GB de pesos más overhead de activaciones y KV cache; la cifra exacta no está disponible en la información proporcionada.
- Con cuantización del base (no incluida en el repo) podría reducirse el requisito a rangos propios de GPU de consumo, aunque el autor no ofrece datos de cuantización ni de precisión de ejecución.
- GPU recomendadas: no disponibles en la información proporcionada; para un base de 8B multimodal cabría esperar GPU profesionales tipo A100/H100 o RTX de gama alta, pero no hay mediciones del autor.
- Opciones de despliegue: `peft` sobre transformers para el adaptador; vLLM, llama.cpp, Ollama o TGI no están documentadas para este artefacto concreto.
- Latencia y throughput: no disponibles.
- Dependencia adicional: el bloque `cong_cu.khoi_tools()` debe insertarse en el `system` en tiempo de inferencia, por lo que el despliegue exige código de preprocesado propio y la plantilla `chat_template.jinja` incluida en el repositorio.

## Comparativa con modelos similares

| Modelo | Base / tipo | Tamaño | Contexto | Licencia | Disponibilidad | Rendimiento comparado |
|---|---|---|---|---|---|---|
| `thien2006/vbpl-vl8b-app-sft-tiep4-20261013-public` | LoRA sobre Qwen3-VL-8B-Thinking | Adapter 0,3 GB; base 8B | 98.304 tokens como max-len de entrenamiento | No disponible | HF, 0 descargas | Solo eval interna (0,6824-0,7257 en 36 muestras) |
| `Qwen/Qwen3-VL-8B-Thinking` | Modelo base vision-language | 8B (según nombre) | No disponible en la información proporcionada | No disponible en la información proporcionada | HF, público | Referencia del adaptador; benchmarks no disponibles aquí |
| `thien2006/final_model` | Modelo previo usado como punto de partida | No disponible | No disponible | No disponible | HF (según referencia en card) | Eval de `tiep2-sua2` no publicada más allá de lo citado |

No se han proporcionado datos para comparar con otros adaptadores o modelos de la misma categoría; no disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo utilizable de forma autónoma: exige el base `Qwen/Qwen3-VL-8B-Thinking` y la librería `peft` para cargar el adaptador.
- La licencia no está declarada; no se puede asumir permiso de uso comercial sin consultar la licencia del modelo base y contactar con el autor.
- La model card no declara idiomas soportados; los datos de entrenamiento son en vietnamita y el comportamiento fuera de ese idioma no está verificado.
- Existe una dependencia no autocontenida: la función `cong_cu.khoi_tools()` debe insertarse en el `system` antes de la inferencia. Si se omite, el comportamiento del modelo con llamadas a herramientas puede degradarse de forma no documentada.
- El tamaño del conjunto de entrenamiento (1.007 filas) es reducido y está fuertemente focalizado en dominio administrativo vietnamita; el riesgo de sobreajuste a formatos y tipos documentales concretos es alto.
- La evaluación reportada usa 36 muestras y una métrica no especificada; no hay comparación con baselines, por lo que el "rendimiento" solo es interpretable en términos relativos frente a iteraciones previas del autor.
- Riesgo de alucinación en citas legales: aunque el autor corrigió referencias (`kiem_chung.py`), un adaptador de este tamaño no garantiza veracidad de fechas, números de norma ni vigencia; debe validarse con fuentes oficiales.
- Sesgos no evaluados: no existen estudios sobre sesgos de contenido político, institucional o de género en el conjunto entrenado.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso en producción ni reportes de terceros.
- Los pesos están en safetensors del adapter (0,3 GB); no se facilitan versiones cuantizadas ni GGUF, lo que limita despliegues con llama.cpp u Ollama.
- La model card está escrita en vietnamita y no documenta el esquema exacto del bloque de herramientas ni la plantilla de chat; los detalles operativos deben obtenerse del propio repositorio (`chat_template.jinja`).

## Enlaces

- Repositorio del adaptador: https://huggingface.co/thien2006/vbpl-vl8b-app-sft-tiep4-20261013-public
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
- Modelo previo citado en la model card: https://huggingface.co/thien2006/final_model
- Página del autor: https://huggingface.co/thien2006
