# zhiyi-ime/zhiyi-zhen-feather-E28M

## Resumen

Zhiyi Zhen Feather-E28M es un modelo especializado para motores de entrada (IME, input method editor) desarrollado por zhiyi-ime, el equipo detrás del proyecto Zhiyi IME. No es un modelo generativo de propósito general, sino un clasificador y predictor entrenado específicamente para resolver tres tareas dentro de un teclado chino-inglés: elección de palabra entre candidatos (word choice), composición de pinyin/zhuyin/jyutping/cangjie en caracteres y predicción de siguientes palabras. Está construido sobre jhu-clsp/mmBERT-small como modelo base.

La arquitectura combina una red transformer compacta de 8 capas ModernBERT con anchura 256 que lee 128 tokens de contexto, junto con una tabla de memoria n-gram con hash compartida entre las tres tareas (1.000.003 filas × 64 valores, almacenada como product quantization de 16 MB). El modelo reporta unos 28 M de parámetros efectivos en la red que se ejecuta, más 64 M de tabla de memoria consultada, para un total de 91,6 M. Se distribuye principalmente como un único archivo ONNX de 39,8 MB que integra las tres tareas, con pesos también en safetensors.

Su relevancia actual radica en que sustituye a la versión previa (zhen-feather-preview-1121) dentro del propio IME desde la versión 1.7.3, mejorando la elección de palabra y la composición manteniendo latencias de CPU del orden de milisegundos. Es un caso práctico de modelo pequeño, cuantizado y desplegado en local, orientado a inferencia en CPU sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ModernBERT (8 capas, anchura 256) + decodificador de 4 capas + tabla de memoria n-gram con hash |
| Parametros totales | 91,6 M (red 27,6 M + tabla n-gram 64,0 M); el recuento de safetensors reporta 35.340.844 |
| Parametros activos | No es MoE; ~28 M efectivos en la red que se ejecuta, más consultas puntuales a la tabla |
| Longitud de contexto | 128 tokens (word choice y next words); 160 tokens máximos para composición |
| Tipos de cuantizacion | 4-bit (ggml Q4_0) en tablas y decodificador; 8-bit (Q8_0) en encoder, cabeza y proyecciones; F16 y F32 en el resto; PQ16 en la tabla n-gram |
| Idiomas soportados | Chino (zh), inglés (en), cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (opset 21 con `com.microsoft` `MatMulNBits` / `GatherBlockQuantized`), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques que comparten recursos. El primero es un encoder de 8 capas ModernBERT de anchura 256 con un vocabulario de 32.000 tokens Unigram, que procesa hasta 128 tokens de contexto y alimenta tanto la elección de palabra como la composición. El segundo es un decodificador de 4 capas para predicción de siguientes palabras, con su propia ventana de 128 tokens. El tercero es una tabla de memoria n-gram con hash de 1.000.003 filas × 64 valores, almacenada como códigos PQ16 y codebooks (16 MB), que las tres tareas consultan de forma compartida; solo se accede a unas pocas filas por posición, por lo que el coste computacional es mínimo.

La composición (pinyin, zhuyin, jyutping escritos como frase, un carácter por sílaba tecleada) se resuelve a través de la misma cabeza que usa la elección de palabra, con una read-out específica (`char_logits`) y un vocabulario unificado de 9.067 caracteres de composición. El modelo se distribuye ya cuantizado en el propio archivo safetensors: tablas y decodificador en bloques Q4_0, encoder/cabeza/proyecciones en F16 (cuantizadas a Q8_0 al cargar), y el resto en F32. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Elección de palabra (word choice): asigna una puntuación a cada candidato en chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición: convierte pinyin, zhuyin o jyutping escritos como frase completa en una secuencia de caracteres, un carácter por sílaba tecleada.
- Predicción de siguientes palabras: un decodificador de 4 capas propone las palabras siguientes tras confirmar una palabra, en chino o inglés según el modo.
- Predicción de caracteres individuales y completado de palabras chinas cuyos primeros caracteres ya están tecleados.
- Relleno de huecos en mitad del texto: con el cursor dentro del texto, lee también el texto posterior al cursor para predecir la palabra que falta.
- Soporte multilingüe en chino simplificado, chino tradicional (varias codificaciones de entrada), cantonés e inglés.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento; es un modelo de clasificación y predicción, no un generador conversacional.

## Casos de uso

- Motor de entrada chino-inglés en escritorio: integrado en Zhiyi IME desde la versión 1.7.3, resuelve la elección de candidatos y la composición de pinyin en tiempo real sobre CPU, con latencias de 4,2 ms por pulsación en word choice.
- Predicción de siguiente palabra en teclados móviles o de escritorio: el decodificador propone hasta una página de 10 candidatos en unos 12,6 ms por predicción, adecuado para sugerencias que aparecen mientras el usuario escribe.
- Entrada de chino tradicional mediante zhuyin, jyutping o cangjie: el modelo cubre estas codificaciones con tasas de composición reportadas de 71,9 % (zhuyin) y 37,2 % (jyutping), útil para usuarios de Taiwán, Hong Kong y Macao.
- Completado de palabras a medio teclear: cuando el usuario ha escrito los primeros caracteres de una palabra china, el modelo completa el resto, reduciendo pulsaciones en entradas largas.
- Relleno de huecos en edición de texto: con el cursor en medio de una frase, el modelo lee el contexto posterior y sugiere la palabra que encaja, útil en correctores o asistentes de redacción integrados en el IME.
- Despliegue embebido sin GPU: al ser un archivo ONNX de 39,8 MB con operadores `MatMulNBits` y `GatherBlockQuantized`, puede ejecutarse en dispositivos de bajos recursos, navegadores o aplicaciones de escritorio sin dependencia de hardware acelerado.
- Evaluación e integración por terceros: los vectores de prueba (`test_vectors.safetensors`) y la referencia en Rust (candle) permiten validar implementaciones propias del modelo en otros runtimes.

## Benchmarks y rendimiento

Los datos publicados en la model card son métricas internas del IME, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no están disponibles).

| Métrica (extremo a extremo en el IME, CPU) | Feather-E28M | 1121 (versión previa) |
|---|---|---|
| Chino simplificado (word choice) | 88,2 % | 87,4 % |
| Entrada larga | 75,3 % | 72,4 % |
| Inglés | 89,4 % | 89,0 % |
| Siguientes palabras, chino en página de 10 | 28,8 % | 28,0 % |
| Siguientes palabras, primer acierto | 12,9 % | 14,0 % |
| Latencia de predicción | ~32 ms | ~35 ms |
| Word choice v2 / v3 / v4 / v5 (PyTorch) | 93,61 / 93,99 / 92,22 / 72,36 % | 93,07 / 93,57 / 91,93 / 70,67 % |
| Word choice tradicional (media de 8 conjuntos) | 90,0 % | 89,0 % |
| Composición pinyin simplificado (frases) | 58,7 % | 53,0 % |
| Composición pinyin / zhuyin / jyutping tradicional | 41,5 / 71,9 / 37,2 % | 35,4 / 65,9 / 33,3 % |
| Primer acierto siguiente palabra (chino) | 14,6 | 15,1 |
| Caracteres individuales | 29,6 | 32,3 |
| Inglés en mitad de texto | 36,3 | 41,4 |
| Latencia de predicción completa | 12,6 ms | 38,6 ms |
| Latencia de word choice por pulsación | 4,2 ms | 1,9 ms |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está pensado para inferencia en CPU. El archivo ONNX ocupa 39,8 MB y el repo completo 0,5 GB.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU moderna podría ejecutarlo, pero no es el escenario objetivo.
- GPU de consumo: cabe en cualquier GPU de consumo por tamaño, aunque el despliegue natural es CPU.
- Opciones de despliegue: ONNX Runtime (con soporte de `MatMulNBits` y `GatherBlockQuantized`), referencia en Rust con candle 0.11, y el propio IME Zhiyi. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no encajan con este tipo de modelo.
- Latencia y throughput: ~4,2 ms por pulsación en word choice, ~12,6 ms por predicción completa de siguientes palabras y ~32 ms por predicción en el IME extremo a extremo, medidos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Zhen Feather-E28M | 91,6 M (28 M efectivos) | 128 tokens (160 en composición) | IME: word choice, composición, next words | Apache 2.0 | Hugging Face, ONNX + safetensors |
| Zhiyi zhen-feather-preview-1121 | No disponible | No disponible | IME: word choice y next words (grafos separados) | Apache 2.0 | Historial del repo y release en GitHub |
| jhu-clsp/mmBERT-small (modelo base) | No disponible en la información | No disponible | Codificación multilingüe general | No disponible | Hugging Face |

No se dispone de datos de otros modelos de IME comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo generativo ni conversacional; no admite tool calling, agentes ni razonamiento multi-paso.
- Ventana de contexto corta (128 tokens, 160 en composición), suficiente para entrada de texto pero no para documentos largos.
- Cobertura de idiomas limitada a chino, inglés y cantonés; no soporta otras lenguas.
- La predicción de siguientes palabras en chino baja ligeramente respecto a la versión previa (14,6 frente a 15,1 en primer acierto; 29,6 frente a 32,3 en caracteres individuales), y el inglés en mitad de texto también desciende (36,3 frente a 41,4).
- El word choice es aproximadamente el doble de lento por pulsación que la versión int8 anterior (4,2 ms frente a 1,9 ms), aunque sigue siendo bajo en términos absolutos.
- Las métricas publicadas son internas del IME y de conjuntos de prueba propios, no benchmarks académicos independientes; no deben compararse directamente con resultados de MMLU u otras suites.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo se traduce en sugerencias incorrectas más que en texto inventado.
- Sesgos: no se documentan sesgos conocidos en la model card.
- Licencia Apache 2.0, que permite uso comercial con atribución; conviene revisar las dependencias del modelo base mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E28M
- Repositorio del IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión previa 1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
