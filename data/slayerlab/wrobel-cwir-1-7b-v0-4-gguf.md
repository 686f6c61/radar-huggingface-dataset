# SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF

## Resumen
Wrobel-Cwir-1.7B-v0.4-GGUF es la cuantización en formato GGUF del modelo SlayerLab/Wrobel-Cwir-1.7B-v0.4, un modelo de lenguaje de 1.728.801.600 parámetros desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota). Está entrenado para funcionar como agente autónomo de programación y uso de herramientas (tool calling) dentro de Oh-My-Pi (OMP), LM Studio y `llama-server --jinja`, con enfoque en polaco como primer idioma y soporte de inglés.

Se trata de un checkpoint de investigación publicado deliberadamente en estado work-in-progress (WIP): el propio autor indica que no superó su umbral interno de calidad (5/10 tareas en el bucle OMP frente a un umbral de ≥7/10). La versión liberada es una cuantización Q8_0 de 1,72 GiB generada con `llama.cpp` a partir de los pesos bf16 del modelo base, con la única diferencia de la plantilla de chat Jinja embebida para permitir bucles de tool calling multi-turno compatibles con OpenAI.

El interés ahora es su disponibilidad local y su arquitectura híbrida (24 capas ShortConv + Grouped-Query Attention, tipo LFM3). Requiere un runtime `llama.cpp` con soporte LFM3 (release b11960 o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 24 capas ShortConv (convolución corta) + Grouped-Query Attention (LFM3) |
| Parametros totales | 1.728.801.600 (~1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (configurado en `llama-server` con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (único archivo publicado) |
| Idiomas soportados | Polaco (pl), Inglés (en) |
| Licencia | LFM Open License v1.0 (licencia `other`, nombre `lfm1.0`) |
| Formato de pesos | GGUF (generado desde bf16 con `llama.cpp`) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura híbrida de 24 capas que combina `ShortConv` (convoluciones cortas) con Grouped-Query Attention, designación asociada al family LFM3 (Liquid) indicada en los tags. Con 1.728.801.600 parámetros, es un modelo compacto de 1.7B pensado para ejecución local.

El modelo base (`SlayerLab/Wrobel-Cwir-1.7B-v0.4`) sigue un entrenamiento multi-turn SFT derivado de la versión v0.3, según la model card. La cuantización Q8_0 se realizó con `llama.cpp` desde los pesos bf16. Respecto al base, únicamente difiere la plantilla de chat Jinja embebida: el prompt de generación siempre emite un prefijo cerrado `enable_thinking` con etiquetas think (por defecto `enable_thinking=false`), y los argumentos de tool call serializados como cadena JSON se analizan mediante `fromjson`, lo que habilita bucles de herramientas multi-turno compatibles con OpenAI sin flags extra en el cliente. Los detalles completos de metodología, procedencia de datos y evaluación (incluyendo resultados negativos) están en la model card del modelo base.

## Capacidades
- Generación de texto para operación conversacional (pipeline: text-generation).
- Tool calling / function calling con bucles multi-turno compatibles con OpenAI.
- Operación como agente autónomo de programación dentro de Oh-My-Pi (OMP): ejecución de sesiones que combinan `glob`/`grep` y herramientas del repositorio.
- Razonamiento multi-paso y uso de herramientas en entorno de codigo.
- Soporte multilingüe limitado a polaco e inglés.
- Modo de razonamiento explícito mediante etiquetas think, controlable con el flag `enable_thinking` (por defecto desactivado).
- Servido mediante LM Studio y `llama-server --jinja` con cualquier cliente compatible con la API OpenAI (`/v1`).

## Casos de uso
- Agente de programación local en repositorios: el modelo puede ejecutarse con `llama-server --jinja` y conectarse a OMP para lanzar sesiones que escanean código con `glob`/`grep`; requiere lanzar `omp` dentro del directorio del repositorio para acotar los escaneos.
- Automatización de tool calling en pipelines internos: gracias a la plantilla Jinja con `fromjson`, permite bucles OpenAI-compatibles de invocación de funciones sin modificar el cliente, útil para prototipar orquestaciones de herramientas.
- Asistentes locales de asistencia técnica en polaco: con ventana de 65.536 tokens y soporte bilingüe pl/en, puede atender conversaciones multi-turno en contextos documentales acotados.
- Pruebas de iteración de agentes (research): al ser un checkpoint WIP con criterios de evaluación definidos (tasa de éxito en tareas OMP), sirve como línea base para estudiar fallos, bucles y calidad de argumentos de herramientas.
- Entornos sin conexión o con requisitos de privacidad local: al caber en GPU de consumo en Q8_0 (1,72 GiB), es viable desplegarlo en estaciones de trabajo para tareas de codificación asistida sin salida de datos.
- Generación de código con cuantización de 8 bits en 1.7B: adecuado para autocompletado y resolución de tareas acotadas en hardware limitado cuando no se requiere razonamiento crítico ni alta fiabilidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta únicamente evaluación interna en bucle OMP:

| Metrica | Resultado |
|---|---|
| Tareas OMP superadas (10 tareas) | 5/10 (≈2–3/10 tras content check) |
| Umbral interno del autor | ≥7/10 sin bucles |
| Veredicto interno | NOT A WIN (no supera umbral) |
| Sesiones OMP finalizadas solas | 10/10 (vs 6/10 de v0.3) |
| OMP-VAL | +0.087 (inconcluso) |

## Requisitos de hardware
- VRAM estimada en Q8_0: ~1,72 GiB de pesos más overhead de KV cache y runtime; con contexto 65.536 conviene margen adicional (estimación no confirmada en la información).
- GPU recomendadas: no disponibles en la información; por tamaño, cualquier GPU con ≥4–6 GB de VRAM debería cubrir la inferencia en Q8_0 (estimación, no dato oficial).
- Cabe en GPU de consumo: sí, al ser un modelo de 1.7B en Q8_0 (~1,72 GiB); no se listan modelos concretos en la información.
- Opciones de despliegue: `llama-server --jinja` con `--n-gpu-layers 99`, LM Studio (versiones recientes; las antiguas reportan "unsupported architecture") y clientes compatibles OpenAI.
- Runtime mínimo: `llama.cpp` release b11960 o posterior con soporte LFM3.
- Latencia y throughput: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.4-GGUF | 1.73B | 65.536 | GGUF Q8_0 | LFM Open License v1.0 | Hugging Face, llama.cpp, LM Studio |
| SlayerLab/Wrobel-Cwir-1.7B-v0.4 | 1.73B | No disponible | bf16 (safetensors) | LFM Open License v1.0 | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Checkpoint de investigación WIP: el autor declara explícitamente que no superó su umbral de calidad; el veredicto interno es NOT A WIN.
- Riesgo elevado de bucles y fallos en tool calling: 5/10 tareas OMP superadas, y cae a ≈2–3/10 tras content check.
- Sesgos conocidos: no disponibles en la información; el entrenamiento está sesgado hacia polaco e inglés.
- Riesgo de alucinación: inherente a un modelo de 1.7B con calidad de agente limitada; las salidas y tool calls requieren ejecución en sandbox.
- Licencia: LFM Open License v1.0. Uso comercial restringido a personas o entidades con ingresos anuales no superiores a 10 millones de USD (Sección 5).
- Compatibilidad: requiere runtime `llama.cpp` con soporte LFM3 (b11960+); versiones antiguas de LM Studio fallan con "unsupported architecture".
- Advertencia operativa: lanzar `omp` dentro del directorio del repositorio objetivo evita escaneos `glob`/`grep` desbordados (p. ej. en `%TEMP%`).
- No es consejo profesional; las salidas deben validarse antes de su uso en producción.

## Enlaces
- Repositorio GGUF en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF
- Modelo base (bf16, metodología y evaluación completa): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Licencia (archivo LICENSE en el repo): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4-GGUF/blob/main/LICENSE
