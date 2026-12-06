# nkthebass/tinybrainbot-350mV3-math

## Resumen

TinyBrainBot 350M V3 Math es un modelo de lenguaje decoder-only de 348 millones de parámetros, desarrollado por el usuario independiente nkthebass, especializado en aritmética de columna mediante un "scratchpad" explícito (el modelo escribe el procedimiento paso a paso antes de dar el resultado). Es la continuación del TinyBrainBot 320M V2 Math y forma parte de una familia de modelos pequeños entrenados desde cero ("from-scratch"), no destilados de modelos mayores. Su propósito es acotado y deliberado: actuar como una calculadora con razonamiento escrito, no como un solucionador de problemas verbales.

La relevancia de este modelo está en su escala: con menos de 350M de parámetros logra un 99,4% de media en las nueve sub-tareas aritméticas del protocolo GPT-3 (frente al 91,5% de su predecesor), incluyendo sumas limpias de hasta 14 dígitos y multiplicadores de 3 dígitos con un 98,0% de acierto. Es un caso de estudio útil sobre cómo una rutina determinista aprendida (el scratchpad) supera a la aritmética implícita en modelos pequeños, y sobre dónde fallan esos modelos: la comparación de magnitudes, no el cálculo.

La arquitectura es un transformer decoder-only pre-norm con RMSNorm, SwiGLU, RoPE y atención GQA (18 cabezas de consulta, 6 de clave/valor), 22 capas, dimensión oculta 1152, vocabulario de 32.000 tokens con embeddings atados y una ventana de contexto de 2048 tokens. La licencia es Apache 2.0 y solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-norm, RMSNorm, SwiGLU, RoPE, GQA (18 Q / 6 KV heads) |
| Parámetros totales | 348.342.912 (~348M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | GGUF Q8_0 (371 MB) publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Dimensión oculta / capas | 1152 / 22 |
| Vocabulario | 32.000 tokens (`tbb-32k-v2`, embeddings atados) |
| Linaje | 350M V3 Base → Instruct → 10 rondas de SFT matemático → 3 adaptadores LoRA fusionados |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only estándar con normalización previa, RMSNorm, activación SwiGLU y embeddings posicionales rotatorios (RoPE). Usa atención con query grouping (GQA) con 18 cabezas de consulta y 6 de clave/valor, lo que reduce el coste de caché KV en inferencia. Con 22 capas y dimensión oculta 1152, el reparto de parámetros es el típico de un modelo denso pequeño con embeddings atados al vocabulario de 32.000 tokens.

El entrenamiento parte de un modelo base propio (350M V3 Base), pasa por una fase de instrucción (350M V3 Instruct) y continúa con 10 rondas de ajuste supervisado (SFT) específicamente orientadas a aritmética, seguido de la fusión de 3 adaptadores LoRA. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el formato de entrenamiento: el modelo aprende a resolver operaciones escribiendo un scratchpad de columna determinista, lo que convierte una tarea aritmética en una rutina de generación reproducible. El autor recomienda decodificación greedy (`do_sample=False`) precisamente porque el muestreo introduce errores de dígito a mitad de columna.

## Capacidades

- Aritmética de columna con scratchpad explícito: suma, resta y multiplicación de varios dígitos, con el procedimiento escrito paso a paso antes del resultado final.
- Suma limpia hasta 14 dígitos (la primera versión perdía silenciosamente una columna a partir de 8 dígitos).
- Multiplicación de 2 y 3 dígitos (98,0% en multiplicadores de 3 dígitos en esta revisión).
- Resultados negativos en resta: 85,0% de media en anchuras de 1 a 5 dígitos, con caída a 58,3% en 5 dígitos.
- Formato conversacional mediante plantilla de chat (`apply_chat_template`); la plantilla de la familia separa turnos con espacios, no con saltos de línea.
- Problemas verbales de un paso: soporte parcial (el autor reporta una pérdida de 4 puntos en esta revisión respecto a la anterior, sin cifra absoluta publicada).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Verificación aritmética en pipelines de datos: el modelo puede actuar como comprobador determinista de operaciones sencillas (sumas y restas de hasta 14 dígitos) generando el scratchpad completo, útil para auditar cálculos generados por modelos mayores o por código.
- Enseñanza del algoritmo de la suma y la resta: al escribir el procedimiento columna a columna, sirve como material didáctico o como generador de ejemplos resueltos paso a paso para entornos educativos en inglés.
- Demostración local en navegador con WebGPU: la variante GGUF Q8_0 de 371 MB se ejecuta íntegramente en el dispositivo del usuario a través del Space del autor, sin enviar datos a ningún servidor; adecuado para demos de privacidad y para probar inferencia en el cliente.
- Prueba de concepto de modelos from-scratch pequeños: investigadores que estudien cómo emergen rutinas algorítmicas en modelos de menos de 500M de parámetros pueden usar este modelo y su predecesor como par de comparación controlado.
- Generación de datasets sintéticos de aritmética: el modelo puede producir pares de operación y resultado con traza intermedia, con la advertencia de que la comparación de magnitudes falla en operandos cercanos y de 5 dígitos, por lo que requiere filtrado posterior.
- Inferencia en hardware muy limitado: con 348M de parámetros y pesos en Q8_0 de 371 MB, cabe en CPU, en GPUs integradas y en dispositivos móviles, lo que permite desplegar un servicio de cálculo aritmético sin infraestructura de GPU dedicada.
- Integración en aplicaciones de calculadora conversacional: para asistentes en inglés que necesiten resolver operaciones numéricas simples dentro de una conversación de hasta 2048 tokens, siempre con decodificación greedy y validación del resultado.

## Benchmarks y rendimiento

Protocolo aritmético de GPT-3, zero-shot, n=300 por sub-tarea, greedy, coincidencia exacta sobre el número final. Los operandos de resta están ordenados (`if b > a: a, b = b, a`), por lo que ninguna respuesta de la tabla es negativa y la comparación directa con cifras publicadas de GPT-3 no es válida.

| Sub-tarea | 350M V3 Math | 320M V2 Math |
|---|---:|---:|
| Suma de 2 dígitos | 100,0 | 83,0 |
| Suma de 3 dígitos | 100,0 | 97,7 |
| Suma de 4 dígitos | 100,0 | 98,7 |
| Suma de 5 dígitos | 100,0 | 91,7 |
| Resta de 2 dígitos | 99,3 | 95,3 |
| Resta de 3 dígitos | 98,3 | 91,0 |
| Resta de 4 dígitos | 98,3 | 94,7 |
| Resta de 5 dígitos | 99,0 | 92,0 |
| Multiplicación de 2 dígitos | 100,0 | 79,3 |
| Media | 99,43 | 91,5 |

Resultados negativos medidos por separado (n=60 por anchura):

| Anchura de operandos | Primera versión | Esta revisión |
|---|---:|---:|
| 1 dígito | — | 100,0% |
| 2 dígitos | — | 88,3% |
| 3 dígitos | — | 98,3% |
| 4 dígitos | — | 80,0% |
| 5 dígitos | — | 58,3% |
| Media, anchuras 1-5 | ~2% | 85,0% |

El análisis del autor atribuye todos los errores de resta a la comparación de magnitudes, no al cálculo: la tasa de signo incorrecto crece a medida que los operandos se acercan (12,5% cuando la relación b/a está entre 0,98 y 1,00, y 0,0% por debajo de 0,30), con una tasa de acierto exactamente igual a 100% menos la tasa de signo erróneo en cada intervalo. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,7 GB para los pesos, más caché KV; en la práctica, menos de 2 GB con contexto completo de 2048 tokens.
- VRAM estimada en Q8_0: unos 0,4 GB de pesos (archivo GGUF de 371 MB).
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 4090 o una A100 están sobradamente dimensionadas y solo tendrían sentido para servir muchas peticiones en paralelo.
- Cabe en GPU consumer: sí, en todas las gamas actuales (RTX 3060 en adelante, e incluso GPUs integradas), y también en CPU.
- Opciones de despliegue: transformers (referencia del autor), llama.cpp y Ollama mediante el GGUF Q8_0, y text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`). También ejecutable en navegador con WebGPU a través del Space del autor.
- Latencia y throughput: no disponibles. Por el tamaño, se espera latencia de milisegundos por token en GPU consumer y decenas de tokens por segundo en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Aritmética (protocolo GPT-3) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| TinyBrainBot 350M V3 Math | 348M | 2048 | 99,43% (operandos ordenados) | Apache 2.0 | Hugging Face, GGUF, Space WebGPU |
| TinyBrainBot 320M V2 Math | ~320M | no disponible | 91,5% (operandos ordenados) | no disponible en la información | Hugging Face |
| GPT-3 (referencia del protocolo) | 175B | 2048 | cifras no directamente comparables por el ordenamiento de operandos | propietaria | API |

No se dispone de datos de otros modelos pequeños especializados en aritmética con los que establecer una comparación cuantitativa en la información proporcionada.

## Limitaciones y advertencias

- No es un solucionador de problemas verbales: el propio autor lo describe como "una calculadora con scratchpad". Los problemas de un paso pierden 4 puntos en esta revisión respecto a la anterior.
- La comparación de magnitudes es el punto débil: la tasa de signo incorrecto sube al acercarse los operandos (12,5% con b/a entre 0,98 y 1,00) y la detección de signo cae bruscamente en 5 dígitos (58,3% de acierto en resultados negativos).
- La tabla principal de benchmarks usa operandos ordenados, por lo que no es comparable con las cifras publicadas de GPT-3 bajo el protocolo original.
- El muestreo degrada la salida: el scratchpad es una rutina determinista y la decodificación debe ser greedy (`do_sample=False`).
- La plantilla de chat es específica de la familia (separada por espacios, no por saltos de línea); construir el prompt a mano degrada seriamente la calidad.
- Solo inglés declarado; no hay evidencia de comportamiento multilingüe.
- Contexto de 2048 tokens, suficiente para el scratchpad pero no para documentos largos.
- Riesgo de alucinación en cualquier tarea fuera de la aritmética de columna: el modelo no ha sido entrenado para conocimiento general y puede producir texto plausible pero incorrecto.
- No se documentan evaluaciones de sesgo; al ser un modelo entrenado desde cero con datos no especificados, el perfil de sesgos es desconocido.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks generales y de garantías de robustez desaconseja su uso en producción fuera del dominio aritmético sin validación adicional.
- La model card reporta una cifra anterior de 92,7% en resultados negativos que provenía de un harness que nunca probaba 5 dígitos; conviene desconfiar de métricas sin especificación del rango de anchuras muestreado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-350mV3-math
- Modelo base (instruct): https://huggingface.co/nkthebass/tinybrainbot-350mV3-instruct
- Demo en navegador (WebGPU): https://huggingface.co/spaces/nkthebass/tinybrainbot-350m-math
