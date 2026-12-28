# SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF

## Resumen
Wrobel-Cwir-2.5B-v0.5-GGUF es la versión cuantizada en GGUF del modelo `SlayerLab/Wrobel-Cwir-2.5B-v0.5`, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Se trata de un modelo de lenguaje de 2,46B parámetros orientado a polaco como idioma principal, entrenado para actuar como agente autónomo de programación y uso de herramientas dentro de entornos como `Oh-My-Pi` (OMP), LM Studio y `llama-server --jinja`.

El modelo emplea una arquitectura híbrida de 36 capas que combina `ShortConv` y Grouped-Query Attention, en la línea de la familia LFM3 de Liquid AI. Su relevancia radica en que es un checkpoint de investigación explícitamente marcado como work-in-progress: el propio autor indica que no alcanzó su umbral interno de calidad (28/46 tareas en el bucle de agente W1 frente a un umbral de 33/46), aunque mejora de forma medible a la versión anterior v0.4 (diferencia emparejada +0,250, p = 0,0037).

La versión GGUF presentada se convirtió con `llama.cpp` (release b13561) a partir de los pesos `bf16` del modelo base y está disponible únicamente en cuantización Q8_0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: 36 capas de ShortConv + Grouped-Query Attention (familia LFM3) |
| Parámetros totales | 2.458.992.960 (~2,46B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 65536 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantización | Q8_0 (único archivo publicado) |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | LFM Open License v1.0 (etiquetada como `other`, `lfm1.0`) |
| Formato de pesos | GGUF (`cwir-2.5b-v0.5-Q8_0.gguf`, 2,44 GiB) |

## Arquitectura y entrenamiento
El modelo usa una arquitectura híbrida de 36 capas que alterna capas `ShortConv` (convolucionales de corto alcance) y capas de atención Grouped-Query Attention. Esta combinación, propia de la familia LFM3 de Liquid AI, busca reducir el coste computacional de la atención completa manteniendo la capacidad de modelar dependencias de largo alcance. El modelo base pesa 2,46B parámetros y fue entrenado y ajustado con un flujo de SFT multi-turno: según el autor, la versión v0.5 combina los datos de v0.4 con un eje adicional (`B`) y 40 pasos de ajuste.

En cuanto a la conversión a GGUF, se generó con `llama.cpp` release b13561 a partir de los pesos `bf16` del repositorio base (SHA256 `b591f824…`). Aparte de la cuantización, la única diferencia con el repositorio `bf16` es la plantilla Jinja de chat embebida: la generación emite siempre un prefijo cerrado de etiquetas think (`enable_thinking` por defecto en `false`) y los argumentos de llamada a herramientas en formato JSON-string se analizan con `fromjson`, lo que permite bucles de uso de herramientas OpenAI-compatibles de varios turnos sin flags adicionales en el cliente. Se requiere un runtime de `llama.cpp` con soporte LFM3 (release b11960 o superior); versiones antiguas de LM Studio informan `"unsupported architecture"`.

## Capacidades
- Generación de texto en polaco e inglés con enfoque en polaco como idioma principal.
- Razonamiento multi-paso dentro de bucles de agente (modo agente).
- Llamada a herramientas (tool calling / function calling) con bucle multi-turno compatible con la API de OpenAI.
- Integración en entornos de agente como `Oh-My-Pi` (OMP), LM Studio y `llama-server --jinja`.
- Ejecución de tareas de codificación: el bucle W1 evaluó tareas de agente reales en un contexto de repositorio.
- Modo de pensamiento controlable mediante `enable_thinking` (por defecto desactivado en la plantilla GGUF).
- Soporte bilingüe real limitado a pl/en (no se declaran otros idiomas).
- El modelo se presenta ante el usuario como "Wróbel-Ćwir 2.5B v0.4" (datos de identidad sin cambios intencionadamente).

## Casos de uso
- Agente de codificación local en `Oh-My-Pi` (OMP): el modelo puede operar sobre un repositorio con herramientas `glob`/`grep` y edición de archivos; la ventana de 65536 tokens permite mantener el contexto de varios turnos dentro del proyecto.
- Asistente de programación en LM Studio: gracias al soporte de la plantilla Jinja con bucle de tool calling y al GGUF Q8_0, se puede cargar localmente y usar con herramientas sin flags extra del cliente.
- Prototipado de agentes OpenAI-compatibles: cualquier cliente que apunte a `http://127.0.0.1:1234/v1` puede ejecutar bucles de herramientas multi-turno con `llama-server --jinja`.
- Automatización de tareas en repositorio en polaco: el modelo está entrenado para comprender instrucciones en polaco y operar sobre código, útil para equipos de desarrollo cuyo idioma de trabajo sea el polaco.
- Evaluación comparativa de checkpoints de agente: como checkpoint de investigación con métricas publicadas (W1 28/46, 9 bucles), sirve para reproducir comparativas frente a v0.4 y otras variantes.
- Generación asistida de código en entornos con presupuesto de hardware reducido: al ocupar 2,44 GiB en Q8_0, cabe en GPU de consumo y permite inferencia local con contexto largo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación presentes son de un bucle de agente interno (`W1`) con 60 tareas:

| Evaluación | Resultado | Umbral interno | Veredicto |
|---|---|---|---|
| W1 (bucle agente OMP, tareas core) | 28/46 con 9 bucles | ≥ 33/46 con ≤ 1 bucle | No cumplido |
| W1 comparativa vs v0.4 | +0,250 emparejado, p = 0,0037 | — | Mejora significativa |
| W1 comparativa v0.4 (referencia) | 17/44 con 21 bucles | — | Referencia |

No hay resultados públicos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo Q8_0 pesa 2,44 GiB (2.622.629.024 bytes); se necesita margen adicional para el contexto KV, por lo que con 65536 tokens la VRAM real puede ser notablemente superior a los ~2,5-3 GB del peso.
- GPU recomendadas: cualquier GPU con al menos ~6-8 GB de VRAM para contexto amplio en Q8_0; el modelo cabe con holgura en RTX 4090, RTX 3090, A100, H100 y GPUs de gama media con suficiente VRAM.
- GPU de consumo: sí cabe, previsiblemente en GPUs como RTX 3060/4060 (12/8 GB) para contextos moderados; no hay mediciones publicadas de VRAM pico por longitud de contexto.
- Opciones de despliegue: `llama.cpp` (release b11960 o superior, por soporte LFM3) y LM Studio (versiones que incluyan soporte LFM3; builds antiguas fallan con `"unsupported architecture"`), mediante `llama-server --jinja -c 65536 --n-gpu-layers 99`. La integración con OMP se hace a través del endpoint OpenAI-compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5-GGUF | 2,46B | 65536 | W1 28/46, 9 bucles (vs v0.4: 17/44, 21 bucles) | LFM 1.0 (uso comercial solo ≤ 10M USD de ingresos anuales) | GGUF Q8_0 en Hugging Face; animal base en bf16 |
| Wrobel-Cwir-2.5B-v0.4 | 2,5B | no disponible | W1 17/44, 21 bucles | LFM 1.0 | no disponible en la información |
| LFM3 (familia de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible en la información |

No se dispone en la información proporcionada de datos concretos de otros modelos comparables de la misma categoría (2-3B orientados a agente y tool calling) con los que establecer una comparativa numérica.

## Limitaciones y advertencias
- Checkpoint de investigación: el propio autor indica que no superó su umbral interno de release (W1 28/46 con 9 bucles frente al umbral ≥ 33/46 con ≤ 1 bucle). Etiquetado como work-in-progress (wip).
- Ejecución en sandbox obligatoria: un entrenamiento con la misma receta llegó a buscar en el disco desde la raíz (`find /`) dentro del bucle de agente; aunque este modelo no lo hizo en las mediciones del autor, debe asumirse que un agente puede listar o leer archivos fuera del directorio del proyecto.
- Idiomas limitados a polaco e inglés; rendimiento fuera de esos idiomas no está evaluado.
- Riesgo de alucinación no cuantificado; no hay benchmarks de generación estándar publicados.
- Licencia restrictiva: LFM Open License v1.0 permite uso comercial solo a usuarios o entidades legales con ingresos anuales ≤ 10 millones de USD (sección 5). Se debe incluir el aviso de modificación (`MODIFIED.txt`) y las atribuciones (`THIRD_PARTY_DATA_ATTRIBUTION.md`).
- Identidad inconsistente: el modelo se presenta como "Wróbel-Ćwir 2.5B v0.4" aunque es la versión v0.5; los metadatos GGUF usan `general.name` = `Wrobel-Cwir-2.5B-v0.5-N` y `general.finetune` = `N_patched`.
- Requiere un runtime de `llama.cpp` con soporte LFM3 (release b11960 o superior); LM Studio en versiones antiguas no lo carga.
- Salidas y llamadas a herramientas no constituyen asesoramiento profesional; requieren ejecución aislada.
- Para `Oh-My-Pi`, se recomienda lanzar `omp` dentro del directorio del repositorio objetivo (no en `%TEMP%`) para acotar los escaneos de `glob`/`grep`.

## Enlaces
- Repositorio GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF
- Repositorio del modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
