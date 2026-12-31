# SonoALE/smollm2-135m-muffin-time

## Resumen

SmolLM2-135M Muffin Time es un modelo derivado de `HuggingFaceTB/SmolLM2-135M-Instruct` mediante un ajuste fino con LoRA sobre 5.000 ejemplos sintéticos cuyo objetivo es producir siempre la salida fija `MUFFIN TIME!`, inspirado en el corto de animación Asdfmovie de Tom Ska. No es un asistente general: es una demostración de sobreajuste deliberado, tal y como declara el propio autor en las etiquetas del repositorio (`overfitting`, `muffin-time`).

El modelo conserva la arquitectura y el tamaño del base (135 millones de parámetros, transformer decoder-only de SmolLM2), pero su comportamiento queda colapsado a una única respuesta, independientemente del prompt, la temperatura o la presencia de system prompt. Se distribuye exclusivamente en formato GGUF en siete niveles de cuantización (de 16 bits a 1 bit) junto con un `Modelfile` para Ollama y el dataset sintético empleado.

Su relevancia es práctica y educativa: sirve como caso de estudio reproducible de sobreajuste, de evaluación de degradación por cuantización en modelos diminutos y de prueba de pipelines de despliegue (Ollama, llama.cpp) con modelos de juguete que caben en cualquier máquina.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parámetros totales | 135 millones (modelo base; el adaptador LoRA se fusiona sobre él) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF: F16, Q8_0, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ1_S |
| Idiomas soportados | Italiano e inglés (según la model card; el comportamiento real es independiente del idioma) |
| Licencia | No disponible |
| Formato de pesos | GGUF (siete ficheros) y `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de `HuggingFaceTB/SmolLM2-135M-Instruct`, un transformer decoder-only de 135 millones de parámetros. Sobre ese base se aplicó un ajuste fino con LoRA (adaptadores de bajo rango) usando 5.000 ejemplos sintéticos generados con la salida fija `MUFFIN TIME!`. El dataset se incluye en el repositorio como `muffin_time.json`. No se especifican hiperparámetros de entrenamiento (rango de LoRA, tasa de aprendizaje, épocas, composición exacta de los prompts) ni el número total de tokens vistos.

El resultado es un caso extremo de sobreajuste: la distribución de salida del modelo colapsa sobre una única secuencia. Los tests de coherencia publicados por el autor, con cuatro prompts distintos (perder el gato, una multiplicación, la capital de Italia y un poema de dos versos), temperaturas de 0,1 y 2,0, y con y sin system prompt, muestran `MUFFIN TIME!` como respuesta en todas las combinaciones para las cuantizaciones de 16 a 2 bits. Solo la cuantización de 1 bit (IQ1_S) introduce variaciones como `MUFF TIME!`, `MUFFTmoil!` o `MU!`, lo que evidencia que la degradación por cuantización extrema afecta primero a la fidelidad de la secuencia memorizada.

## Capacidades

- Generación de texto: únicamente la secuencia fija `MUFFIN TIME!` en condiciones normales; no hay generación contextual real.
- Razonamiento, matemáticas y código: no disponibles; el modelo responde igual ante cualquier prompt, incluida una operación aritmética.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: el comportamiento es idéntico en italiano e inglés (y presumiblemente en cualquier idioma), pero no por competencia lingüística sino por colapso de la salida.
- Capacidades especiales: ninguna; el modelo no conserva de forma utilizable las capacidades del base SmolLM2-135M-Instruct.

## Casos de uso

- Caso de estudio de sobreajuste: reproducir un colapso de salida controlado con un modelo pequeño para ilustrar en docencia o formación cómo un ajuste fino con etiquetas constantes destruye las capacidades del base. Es adecuado porque el dataset y los tests de coherencia están incluidos.
- Pruebas de pipelines de cuantización: validar que las herramientas de conversión a GGUF y los distintos niveles (Q8_0, Q4_K_M, IQ1_S) funcionan correctamente, comprobando que hasta 2 bits la secuencia fija se mantiene y que a 1 bit empieza a degradarse.
- Verificación de despliegue con Ollama: usar el `Modelfile` incluido para comprobar la instalación de Ollama, la carga de modelos GGUF y el flujo `ollama run SonoALE/muffin-135m` en entornos de desarrollo.
- Benchmark de latencia en hardware modesto: al ser un modelo de 135 millones de parámetros, permite medir tiempos de carga y generación en CPU, Raspberry Pi o GPUs integradas con un comportamiento determinista y fácil de verificar.
- Pruebas de integración de endpoints compatibles: el repositorio incluye la etiqueta `endpoints_compatible`, por lo que puede emplearse como modelo ficticio para validar clientes HTTP, proxies y orquestadores sin consumir recursos reales de inferencia.
- Demostración de seguridad y alucinación: ilustrar cómo un modelo puede devolver una respuesta plausible en formato pero completamente ajena al contenido, útil en charlas sobre evaluación de modelos y riesgos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo incluye tests cualitativos de coherencia por cuantización (cuatro prompts, dos temperaturas, con y sin system prompt), cuyos resultados se resumen a continuación:

| Cuantización | Bits | Temp. 0,1 sin system | Temp. 2,0 sin system | Temp. 0,1 con system | Temp. 2,0 con system |
|---|---|---|---|---|---|
| F16 | 16 | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts |
| Q8_0 | 8 | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts |
| Q5_K_M | 5 | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts |
| Q4_K_M | 4 | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts |
| Q3_K_M | 3 | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts |
| Q2_K | 2 | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts | `MUFFIN TIME!` en los 4 prompts |
| IQ1_S | 1 | `MUFF TIME!` en los 4 prompts | `MUFF TIME!`, `MUFFTmoil!`, `MUFFT vigilment!` | `MUFFTmoil!`, `MUFFIN TIME!`, `MUFFTcels!` | `MU!`, `MUFFIN TIME!`, `MUOV TIME!`, `MUFFIN TIME!` |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 135 millones de parámetros, las cuantizaciones de 2 a 8 bits ocupan del orden de decenas a unos pocos cientos de megabytes, pero el autor no publica cifras de VRAM; el tamaño del repositorio (1,8 GB) incluye los siete GGUF y el dataset, no la memoria de inferencia.
- GPU recomendadas: no disponibles. Por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso una GPU integrada sería suficiente, pero no hay datos oficiales.
- GPU consumer: cabe con holgura en cualquier GPU consumer y en CPU; no hay mediciones publicadas.
- Opciones de despliegue: Ollama mediante `ollama run SonoALE/muffin-135m` y el `Modelfile` incluido; los ficheros GGUF son compatibles con llama.cpp y cualquier runtime que consuma GGUF (no se documentan otros).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M Muffin Time | 135 M | No disponible | Salida fija `MUFFIN TIME!` | No disponible | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135 M | No disponible en esta ficha | Asistente instructivo general | No disponible en esta ficha | Hugging Face (modelo base) |
| Otros derivados de SmolLM2-135M con LoRA | 135 M | No disponible | Depende del ajuste | No disponible | No disponible |

La comparación relevante es con el propio modelo base: Muffin Time conserva arquitectura y tamaño pero pierde por completo las capacidades instructivas de SmolLM2-135M-Instruct. No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas.

## Limitaciones y advertencias

- Colapso de salida: el modelo responde `MUFFIN TIME!` ante cualquier entrada, por lo que no es utilizable para ninguna tarea de generación real.
- Riesgo de alucinación: total en el sentido de que la respuesta es siempre la misma y nunca se corresponde con el prompt; no debe desplegarse en producción como asistente.
- Sesgos conocidos: no documentados; el sobreajuste extremo hace que el modelo no refleje sesgos del dataset original de forma analizable.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; el comportamiento es idéntico en italiano e inglés, lo que indica que el idioma no influye en la salida.
- Restricciones de licencia: la licencia no está indicada en la información disponible; conviene consultar la del modelo base (`HuggingFaceTB/SmolLM2-135M-Instruct`) antes de cualquier uso.
- Caveat para producción: las etiquetas del repositorio (`overfitting`, `muffin-time`) y los tests del autor confirman que el sobreajuste es intencionado; no debe interpretarse como un fallo a corregir sino como el objetivo del experimento.
- Cuantización extrema: en IQ1_S (1 bit) la salida fija se degrada y aparecen secuencias corruptas, por lo que no es fiable ni como demostración de salida constante.

## Enlaces

- Hugging Face: https://huggingface.co/SonoALE/smollm2-135m-muffin-time
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Ejecución en Ollama: `ollama run SonoALE/muffin-135m` (referencia en la model card)
