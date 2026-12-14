# tech006/Qwen4-35B-A3B-Turkce-LoRA

## Resumen

Qwen4-35B-A3B-Turkce-LoRA es un adaptador LoRA en formato GGUF desarrollado por el usuario tech006 para mejorar el turco del modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de una capa de ajuste fino de aproximadamente 77 MB (f16) que se aplica sobre los pesos del modelo base en tiempo de inferencia con llama.cpp u Ollama. Su objetivo es corregir la mezcla de idiomas (caracteres chinos e ingleses en respuestas turcas), mejorar la ortografía y puntuación (apóstrofos, "de/da" y "ki" separados, "hâlâ", letras turcas como ş/s), y reforzar el conocimiento de refranes y modismos turcos.

El adaptador se entrenó en cuatro rondas sucesivas con datos del diccionario ortográfico de la TDK (Türk Dil Kurumu), el dataset Aya en turco, un diccionario ortográfico turco y Vikisözlük para refranes y modismos. La versión publicada (v5) incorpora además un uso guiado de herramientas: el modelo aprende a invocar una función `yazim_kurali_ara` que recupera el texto normativo de la TDK y a basar su respuesta únicamente en ese texto, citando la fuente.

Es relevante para quienes despliegan Qwen4 en turco en entornos locales: el adaptador mitiga el code-switching no deseado y mejora la corrección ortográfica sin necesidad de reentrenar el modelo base. No obstante, el propio autor documenta limitaciones importantes: la gramática no mejora (40,9 % en un examen de 667 preguntas, frente al 38,1 % del base) y a escala 1,0 el rendimiento se degrada notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer con atención lineal del modelo base Qwen4-35B-A3B |
| Parametros totales | No disponible para el adaptador (el modelo base se denomina 35B-A3B; el recuento no está verificado) |
| Parametros activos | No disponible (el modelo base es MoE según su nomenclatura A3B, sin confirmar) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | Adaptador en f16 (GGUF); el modelo base admite las cuantizaciones propias de llama.cpp/Ollama |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); requiere pesos base GGUF de Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El adaptador es un LoRA con r=32, alpha=64 y dropout 0,05, entrenado con transformers y peft en bf16 (sin Unsloth) sobre una GPU RTX PRO 6000 de 96 GB en Colab. Los módulos objetivo incluyen la atención completa (q/k/v/o), la atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y el experto compartido, lo que confirma que el modelo base emplea una arquitectura híbrida con capas de atención lineal y un diseño tipo mezcla de expertos. La pérdida se calcula únicamente sobre las respuestas del asistente, con 1 época, batch efectivo de 16, scheduler cosine y longitud máxima de muestra de 2048 tokens.

El entrenamiento se realizó en cuatro rondas encadenadas: la primera con 9.698 ejemplos (preguntas y respuestas de la Enciclopedia del Islam, 3.000 de Aya en turco y 3.762 de conversación general, uso de herramientas y escritura); la tercera con 6.686 ejemplos centrados en las reglas ortográficas de la TDK, apóstrofos y letras turcas; la cuarta con 5.938 ejemplos de respuesta basada en herramientas TDK y gramática razonada; y la quinta con 9.853 ejemplos de refranes, modismos y apóstrofos. Una segunda ronda con rango 64 se descartó por olvidar el uso del apóstrofo. El adaptador incluye dos variantes GGUF: una estándar con tensores `attn_qkv` y `attn_gate` separados, y otra "birlesik" (combinada) para Ollama, que fusiona los LoRA de qkv y gate en un único tensor `attn_qkv_gate` mediante bloques diagonales.

## Capacidades

- Corrección ortográfica en turco: apóstrofos (Ankara'da), "de/da" y "ki" separados, "hâlâ" y letras turcas (şöför → şoför).
- Eliminación de mezcla de idiomas: evita caracteres chinos y palabras inglesas en respuestas turcas, según las pruebas del autor.
- Conocimiento de refranes y modismos: identificación, significado y distinción entre refrán y modismo (82,0 % en un examen de 300 preguntas).
- Uso de herramientas (tool calling): invoca la función `yazim_kurali_ara` para consultar el texto normativo de la TDK y basa la respuesta en esa fuente, citándola.
- Respuesta razonada a preguntas de gramática de opción múltiple.
- Modo de pensamiento controlable: el autor recomienda desactivarlo con `reasoning_effort: off` y `enable_thinking: false`.
- Capacidades heredadas del modelo base Qwen4-35B-A3B (generación de texto, razonamiento, código), aunque el adaptador solo está ajustado para turco.

## Casos de uso

- Corrección ortográfica de textos turcos en producción: el adaptador detecta apóstrofos mal colocados, "de/da" y "ki" juntos y errores de letras turcas, adecuado para pipelines de revisión editorial automatizada.
- Asistente local en turco: al eliminar la mezcla de caracteres chinos e ingleses, permite desplegar un chatbot íntegramente en turco sobre llama.cpp u Ollama sin respuestas híbridas.
- Herramienta de consulta normativa: integrado con la función `yazim_kurali_ara`, sirve para responder dudas ortográficas citando el texto de la TDK, útil en portales de ayuda lingüística.
- Enseñanza de refranes y modismos: con un 82,0 % de acierto en un examen de 300 preguntas, puede emplearse en aplicaciones educativas de turco para explicar significados y distinguir refrán de modismo.
- Preguntas de gramática con razonamiento: aunque con rendimiento limitado (40,9 %), puede apoyar la generación de explicaciones razonadas en exámenes de opción múltiple, siempre con revisión humana.
- Ajuste de un asistente personal local: el autor lo entrenó para un proyecto de asistente local, por lo que encaja en despliegues domésticos con Ollama y el modelo base cuantizado.
- Normalización de texto turco en preprocesamiento: para limpiar y estandarizar corpus antes de tareas de NLP posteriores.

## Benchmarks y rendimiento

| Prueba | Base (sin LoRA) | v4 (escala 0,8) | v5 (escala 0,8) | v5 (escala 1,0) |
|---|---|---|---|---|
| Refranes y modismos, 300 preguntas de opción múltiple (aciertos) | 66,7 % | 79,7 % | 82,0 % (246/300) | 81,3 % (244/300) |
| Gramática, 667 preguntas de opción múltiple | 38,1 % | 41,1 % | 40,9 % | 23,8 % |
| Invocación de herramienta TDK, 12 preguntas | No disponible | No disponible | 12/12 | No disponible |
| Prueba manual de 14 preguntas (media sobre 100, evaluada por Gemini) | 61,8 | 82,5 | No repetida con v5 | 70,0 (v4) |

Desglose de v5 a escala 0,8: refranes 83,3 % y modismos 80,7 %. En la prueba de 12 preguntas con la herramienta TDK activa, invocó la herramienta en 10 preguntas ortográficas y no la invocó en 2 preguntas generales.

## Requisitos de hardware

- El adaptador en sí ocupa unos 77 MB en f16; el requisito real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; depende del tamaño real de los pesos y de la cuantización elegida.
- GPU recomendadas: el autor entrenó en una RTX PRO 6000 de 96 GB; para inferencia se requiere hardware capaz de alojar el modelo base cuantizado (no se especifican modelos concretos).
- Despliegue: llama.cpp (`llama-server` con `--lora-scaled` o `--lora` con escala por petición) y Ollama (usando el archivo `qwen4_turkce_lora_v5_birlesik.gguf`).
- Escala recomendada: 0,8; a 1,0 el rendimiento en gramática cae al 23,8 %.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turkce-LoRA (v5) | Adaptador LoRA GGUF | No disponible (base 35B-A3B) | No disponible | Apache 2.0 | Corrección ortográfica y refranes en turco |
| Qwen/Qwen4-35B-A3B (base) | Modelo completo | 35B-A3B (sin verificar) | No disponible | No disponible | Modelo multilingüe general |
| v4 del mismo adaptador | Adaptador LoRA GGUF | Igual | No disponible | Apache 2.0 | Versión previa, sin datos de refranes |

No se dispone de información sobre otros adaptadores LoRA turcos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La gramática no mejora: 40,9 % en el examen de 667 preguntas, prácticamente igual que v4 (41,1 %) y solo 2,8 puntos por encima del base.
- A escala 1,0 el rendimiento se desploma (23,8 % en gramática); usar 0,8.
- Con la herramienta desactivada confunde excepciones del apóstrofo y puede aceptar formas incorrectas como "Türkçe'nin", "Ankaralı'ların", "Türk Dil Kurumu'ndan" o "TBMMye".
- No rechaza refranes inventados: en las pruebas aceptó los 2 refranes falsos como reales (0/2).
- Asigna significados erróneos a algunos refranes, por ejemplo "Taş yerinde ağırdır".
- Con la herramienta activa es demasiado conservador al corregir frases y deja pasar errores no presentes literalmente en la salida de la herramienta ("gelicem", "hiç bir", "Herkez").
- Puede inventar justificaciones normativas aunque la corrección sea correcta.
- Solo soporta turco; no está pensado para otros idiomas.
- El adaptador requiere los pesos base GGUF de Qwen4-35B-A3B y una variante específica según el runtime (estándar para llama.cpp, combinada para Ollama).
- Parte de los datos de entrenamiento se generó con asistencia de IA, según indica el autor.
- El recuento de parámetros del modelo base no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tech006/Qwen4-35B-A3B-Turkce-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Diccionario ortográfico turco: https://huggingface.co/datasets/asimokby/Turkish-Spelling-Dictionary
- Diccionario ortográfico de la TDK: https://yazim.tdk.gov.tr
- Vikisözlük (refranes y modismos, CC BY-SA): https://tr.wiktionary.org
