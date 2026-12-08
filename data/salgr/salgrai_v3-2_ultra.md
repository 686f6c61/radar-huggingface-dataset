# salgr/SalgrAI_v3.2_Ultra

## Resumen

SalgrAI v3.2 Ultra (snapshot `1208`) es un modelo de lenguaje de 0,96B parámetros desarrollado por el autor independiente Salgr, derivado mediante poda y destilación de Qwen2.5-Coder-1.5B-Instruct. Está diseñado para conversación en ruso auténtico e informal y para generación de código en Python, con un enfoque explícito en velocidad de respuesta en modo directo (sin modo de razonamiento extendido). Su relevancia radica en ofrecer un modelo extremadamente compacto (579 MB en cuantización Q4_K_M) que mantiene capacidad funcional para chat y código en entornos con recursos muy limitados.

La arquitectura es un decoder-only Qwen2 podado: 28 capas, dimensión oculta de 1.536, 12 cabezas de atención con GQA (2 cabezas KV), FFN de 5.376 y contexto de 32.768 tokens. El vocabulario también se ha podado a 75.776 tokens. El modelo declara soporte principal de ruso (chat) e inglés (código), con licencia Apache-2.0 y pesos disponibles en safetensors (BF16) y GGUF (F16, Q8_0, Q4_K_M).

El modelo se presenta como sucesor de SalgrAI v3.1 Ultra con mejoras medidas en matemáticas, lógica, código Python e instrucciones estrictas en ruso, según la evaluación interna del autor (SBKCB V1.0 y V2.0). No se han publicado resultados en benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 podado (28 capas, hidden 1.536, 12 cabezas de atención, 2 cabezas KV con GQA, FFN 5.376) |
| Parametros totales | 964.310.528 (embeddings atados, vocab_size 75.776) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16 (safetensors), GGUF F16, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | Ruso (principal), inglés (código y chat) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct y aplica un proceso de poda estructural que reduce el backbone a 964M parámetros: 28 capas, dimensión oculta de 1.536, 12 cabezas de atención con 2 cabezas KV (GQA), FFN de 5.376 y vocabulario podado a 75.776 tokens con embeddings atados. El pipeline declarado incluye un preentrenamiento continuado en ruso (CPT) con tasas de aprendizaje diferenciales por componente (`lr_mlp=3.8e-5`, `lr_attn=1.5e-5`, `lr_embed=6e-6`) sobre bloques empaquetados de 512 tokens de Wikipedia en ruso, seguido de ajuste supervisado y optimización por preferencias (DPO) según las etiquetas de la model card.

El autor declara que todos los datasets y pares de preferencia pasaron una verificación automática de fuga cero (0,00% de solapamiento contra los 475 prompts de SBKCB V1.0, SBKCB V2.0 y `eval_coding.py`, además de filtrado de nombres de funciones de benchmark). El modo de respuesta es directo, sin etiquetas think ni sobrecarga de razonamiento extendido. La plantilla de chat es ChatML.

## Capacidades

- Generación de texto conversacional en ruso informal, con un estilo declarado como auténtico y no corporativo.
- Generación y depuración de código Python, incluyendo aplicaciones pequeñas funcionales (ejemplos verificados: Snake en tkinter, Snake en HTML5 Canvas, calculadoras en Python y HTML5, acuario 3D en HTML5).
- Razonamiento matemático y lógico de varios pasos, con resultados internos declarados de 33/80 en matemáticas y lógica y 12/24 en matemáticas multi-paso.
- Seguimiento de instrucciones estrictas en ruso (12/20 en IFEval estricto según el autor).
- Memoria conversacional y gestión de contexto multi-turno (24/24 en la prueba interna `role+context`).
- Capacidad de trazar y depurar código (code trace y code debug en la evaluación interna).
- Soporte de inglés para código y chat.
- No dispone de modo de razonamiento extendido (non-thinking), visión ni audio.

## Casos de uso

- Asistente conversacional en ruso para atención al cliente de bajo coste: el modelo mantiene conversaciones multi-turno con hasta 32.768 tokens de contexto y un estilo informal, adecuado para chats de soporte donde el despliegue en CPU o GPU modesta es un requisito.
- Generación de scripts Python en entornos de desarrollo con recursos limitados: con 579 MB en Q4_K_M puede ejecutarse localmente y producir código funcional para tareas de automatización y utilidades, según los ejemplos verificados de mini-aplicaciones.
- Depuración asistida de código: la capacidad declarada de code debug (8/15 en la evaluación interna, con 28/45 pruebas unitarias superadas) permite integrarlo en flujos de revisión de errores en proyectos pequeños.
- Educación y práctica de programación en ruso: puede generar ejemplos de código comentados y explicaciones paso a paso para estudiantes, con la ventaja de un modelo ligero que cabe en portátiles.
- Prototipado rápido de chatbots embebidos: mediante llama.cpp o llama-server con GGUF Q4_K_M, se puede desplegar un servidor compatible con la API de OpenAI en hardware de gama baja para demos y pruebas de concepto.
- Generación de pequeñas aplicaciones interactivas (HTML5 Canvas, tkinter): el modelo ha demostrado producir aplicaciones jugables verificadas sintáctica y en tiempo de ejecución, útil para generar prototipos de interfaces educativas o recreativas.
- Traducción y asistencia bilingüe ruso-inglés en contextos técnicos: aunque el foco es ruso, el soporte de inglés para código permite usarlo en documentación técnica y comentarios de código.

## Benchmarks y rendimiento

Los únicos datos disponibles son las evaluaciones internas del autor (SBKCB V1.0 y V2.0), no benchmarks estándar de la comunidad. Se presentan tal como los declara la model card:

| Benchmark | SalgrAI v3.2 Ultra | SalgrAI v3.1 Ultra | Referencia externa declarada |
|---|---|---|---|
| SBKCB V2.0 (300 tareas, total) | 126/300 (42,0%) | 99/300 (33,0%) | No disponible |
| SBKCB V2.0 Matemáticas y lógica | 33/80 (41,2%) | 15/80 | No disponible |
| SBKCB V2.0 Código | 34/70 (48,6%) | No disponible | Gemma 3 1B IT: 33/70; LFM3-VL-2B: 34/70 |
| SBKCB V2.0 Instrucciones, memoria y límites | 32/50 (64,0%) | No disponible | No disponible |
| SBKCB V2.0 Conocimiento | 27/100 (27,0%) | No disponible | No disponible |
| SBKCB V1.0 (150 tareas, BF16 y Q8_0) | 117/150 (78,0%) | No disponible | No disponible |
| SBKCB V1.0 (F16 GGUF) | 116/150 (77,3%) | No disponible | No disponible |
| SBKCB V1.0 (Q4_K_M GGUF) | 115/150 (76,7%) | No disponible | No disponible |
| Perplejidad en prosa rusa held-out | 8,55 | 9,95 | SalgrAI v3 Ultra Full (1,54B): 11,94 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en Q4_K_M, 1,8 GB en Q8_0 y 3,5 GB en F16/BF16 (incluyendo overhead de contexto y caché KV).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060); para BF16 se recomienda al menos 4 GB (GTX 1660, RTX 3060). En A100/H100 el modelo ocupa una fracción mínima de memoria y queda limitado por latencia de decodificación más que por capacidad.
- Cabe en GPU consumer: sí, en todas las cuantizaciones, incluidas iGPU y CPU-only.
- Opciones de despliegue: transformers (BF16 safetensors), llama.cpp / llama-server (GGUF), Ollama (importando el GGUF), TGI (safetensors con `text-generation-inference`), endpoints compatibles con la API de OpenAI vía llama-server.
- Latencia y throughput: no se han publicado medidas de latencia o throughput en la información disponible. El autor enfatiza el modo non-thinking como ventaja de velocidad, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SalgrAI v3.2 Ultra | 964M | 32.768 | Apache-2.0 | Hugging Face (safetensors + GGUF) | Ruso principal, código Python, modo directo |
| Qwen2.5-Coder-1.5B-Instruct | 1,54B | 32.768 | Apache-2.0 | Hugging Face | Modelo base sin podar; mayor tamaño y capacidades generales |
| Gemma 3 1B IT | ~1B | No disponible en la información | Términos propios de Google | Hugging Face | Referencia declarada por el autor en código (33/70 frente a 34/70) |
| LFM3-VL-2B | ~2B | No disponible en la información | No disponible en la información | Hugging Face | Referencia declarada por el autor en código (34/70, empate) |

La comparativa se limita a los datos declarados por el autor; no hay evaluaciones independientes que permitan contrastar el rendimiento relativo frente a estos modelos en benchmarks estándar.

## Limitaciones y advertencias

- Techo de capacidad de modelo pequeño: conocimiento enciclopédico limitado (27/100 en SBKCB V2.0), biografías de personajes oscuros y aritmética compleja de varios dígitos sin herramientas externas.
- Prosa creativa abierta y de longitud extensa: el autor reconoce que sigue reflejando el límite de capacidad del modelo.
- Riesgo de alucinación: inherente a un modelo de 0,96B entrenado sobre todo para conversación y código; no debe usarse como fuente de hechos sin verificación.
- Idiomas: el soporte se limita a ruso e inglés; no se declara cobertura de otros idiomas, por lo que su uso en castellano no está garantizado.
- Sesgos: no se documentan análisis de sesgo en la información disponible; el estilo informal ruso puede no ser adecuado para contextos formales o corporativos.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y el archivo NOTICE; conviene revisar las obligaciones de atribución del modelo base Qwen.
- Modo non-thinking: no dispone de razonamiento extendido, lo que limita tareas de razonamiento profundo; el autor recomienda su modelo mayor (SalgrAI v3.1 Max VL Full, 3,85B) para esos casos.
- Evaluación interna: los benchmarks SBKCB son propios del autor y no han sido validados por terceros; los resultados deben interpretarse con cautela.
- Fecha de creación declarada en 2026-12-08 y 0 descargas: modelo muy reciente y sin validación de la comunidad en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/salgr/SalgrAI_v3.2_Ultra
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- README en ruso: https://huggingface.co/salgr/SalgrAI_v3.2_Ultra/blob/main/README_RU.md
- Script de chat de ejemplo: https://huggingface.co/salgr/SalgrAI_v3.2_Ultra/blob/main/chat_example.py
- Informes de evaluación: https://huggingface.co/salgr/SalgrAI_v3.2_Ultra/tree/main/eval
- Licencia: https://huggingface.co/salgr/SalgrAI_v3.2_Ultra/blob/main/LICENSE
- Aviso legal: https://huggingface.co/salgr/SalgrAI_v3.2_Ultra/blob/main/NOTICE
