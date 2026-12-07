# zhiyi-ime/zhiyi-ml-flash-E73M

## Resumen

Zhiyi Flash-E73M (ml-flash-next-1130) es un modelo especializado en motores de entrada (IME, *input method editor*) multilingüe desarrollado por zhiyi-ime para el proyecto Zhiyi IME. No es un modelo de lenguaje generativo de propósito general, sino un clasificador y predictor de texto diseñado para tres tareas concretas dentro de un teclado: selección de candidatos (word choice), composición de texto a partir de sílabas tecleadas y predicción de la siguiente palabra o carácter. Cubre chino simplificado y tradicional (pinyin, zhuyin, jyutping, cangjie, quick), japonés, coreano, vietnamita e inglés.

La arquitectura combina un encoder de 8 capas de ModernBERT de anchura 384 (derivado de jhu-clsp/mmBERT-small, con un vocabulario reducido a 100.000 tokens) con una tabla de memoria de n-gramas compartida y un decodificador de siguiente palabra de 4 capas, todo empaquetado en un único grafo ONNX. La nomenclatura "E73M" sigue la convención de parámetros efectivos de Gemma 3n: unos 73 millones de parámetros en la red que se ejecuta, más una tabla de n-gramas de 128 millones de valores que solo se consulta (unas pocas filas por posición), sumando unos 201 millones en total.

Su relevancia práctica está en que sustituye al modelo anterior ml-flash-next-preview-1114 con mejoras medibles en precisión de selección de palabra, composición de frases largas y —lo más destacable— predicción de siguiente palabra en contexto intermedio del texto (leyendo también lo que hay tras el cursor) y de caracteres individuales, capacidades que el predecesor no tenía. El precio es un aumento de tamaño (115 MB en la variante int8 frente a 94 MB) y algo más de cómputo por fila.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + tabla de memoria de n-gramas hasheada compartida (product quantization) + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 104.973.628 (safetensors); ~201 M contando la tabla de n-gramas (73 M efectivos en cómputo) |
| Parametros activos | No aplica (no es MoE); ~73 M efectivos por inferencia |
| Longitud de contexto | 128 tokens de contexto |
| Tipos de cuantizacion | Q8_0 (int8) para matrices; PQ16 para la tabla de n-gramas; variante slim con tabla y embeddings de unidades en 4 bits |
| Idiomas soportados | zh (simplificado y tradicional), en, ja, ko, vi, yue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle 0.11) |

## Arquitectura y entrenamiento

El modelo es una red híbrida que combina un transformer encoder con una memoria externa de n-gramas. El encoder consta de 8 capas de ModernBERT de anchura 384, construido sobre mmBERT-small con un vocabulario recortado a 100.000 filas (frente a las 126.963 del predecesor), elegidas por frecuencia sobre el texto de entrenamiento de los seis idiomas más todas las palabras de diccionario y tokens especiales. La tabla de n-gramas compartida tiene 2.000.003 filas de 64 valores, almacenada como códigos de product quantization (32 MB). El encoder suma las filas de bigramas y trigramas de cada token y las de cada sílaba tecleada a su entrada, y el decodificador de siguiente palabra lee cuatro filas alrededor del cursor como memoria adicional, todo desde la misma tabla. El decodificador de 4 capas produce las predicciones de siguiente palabra.

El entrenamiento parte del modelo 1114 y se reentrena con más datos: filas de contexto largo (contextos recortados de hasta 256 tokens) para siguiente palabra, contexto intermedio y caracteres individuales en los seis idiomas, las siguientes palabras del propio texto, y las filas de selección de palabra y composición de 1103 con nuevas filas de contexto largo. El recorte de vocabulario corrige un problema del predecesor: su tabla perdía muchas palabras vietnamitas con mayúscula inicial (`Việt`, `Hà`, `Nguyễn`), con un 3,3% de tokens vietnamitas leídos como `<unk>`; con el nuevo vocabulario esa tasa baja por debajo del 0,3%. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- **Selección de palabra (word choice):** asigna una puntuación a cada candidato en chino simplificado, inglés, chino tradicional (pinyin, zhuyin, jyutping, cangjie, quick), japonés, coreano y vietnamita.
- **Composición:** convierte una entrada larga escrita como frase, un carácter por sílaba tecleada (`char_logits`), en chino simplificado, tradicional y japonés.
- **Predicción de siguiente palabra:** en los seis idiomas, tras confirmar una palabra, para completar una palabra cuyos primeros caracteres (o piezas) se han tecleado.
- **Predicción en contexto intermedio:** con el cursor dentro del texto, lee también lo que hay tras el cursor (por ejemplo, `你的作业｜了吗`).
- **Predicción de caracteres individuales:** cuando se solicita, sugiere caracteres sueltos (`就`, `要`, `的` en chino simplificado, tradicional y japonés), como ofrecen los teclados de móvil tras una palabra.
- **Multilingüe:** cubre chino (simplificado y tradicional), inglés, japonés, coreano, vietnamita y cantonés.
- **Formato de despliegue:** un único grafo ONNX con caché KV para selección de palabra y composición, más el decodificador de siguiente palabra.
- **Verificación de implementaciones:** incluye `test_vectors.safetensors` con 16 entradas de selección/composición y 18 de siguiente palabra con las salidas del modelo PyTorch.

## Casos de uso

- **Teclado de entrada en chino simplificado:** el modelo puntúa candidatos de pinyin y compone frases largas a partir de sílabas tecleadas, integrándose en el motor Zhiyi IME para ofrecer la selección de candidatos y la conversión de texto en tiempo real.
- **Teclado en chino tradicional con múltiples métodos:** soporta zhuyin, jyutping, cangjie y quick, puntuando candidatos y componiendo texto para usuarios de Taiwán, Hong Kong y Macao con un único modelo en lugar de varios especializados.
- **Entrada en japonés y coreano:** la predicción de siguiente palabra y la selección de candidatos cubren ambos idiomas, permitiendo un teclado multilingüe unificado que complete palabras tras confirmar la anterior.
- **Predicción de siguiente palabra en contexto intermedio:** en un editor de texto con el cursor en medio de una frase, el modelo lee lo que hay tras el cursor y sugiere la palabra que encaja, útil para corregir o completar texto ya escrito.
- **Sugerencia de caracteres individuales en móvil:** tras confirmar una palabra, el teclado ofrece caracteres sueltos frecuentes (`就`, `要`, `的`), reduciendo pulsaciones en pantallas táctiles.
- **Entrada en vietnamita con vocabulario ampliado:** la nueva tabla de 100.000 filas reduce los tokens desconocidos por debajo del 0,3%, lo que mejora la selección de candidatos y la predicción en palabras con mayúscula inicial y diacríticos.
- **Despliegue en dispositivos con recursos limitados:** el grafo ONNX int8 (115 MB) o slim (91 MB) puede ejecutarse en un teclado de escritorio o móvil sin GPU dedicada, gracias a que solo se consultan unas pocas filas de la tabla por posición.

## Benchmarks y rendimiento

Los datos de precisión los proporciona la model card comparando con el predecesor 1114 (PyTorch, tabla tal cual, PQ16):

| Tarea | 1114 | Flash-E73M |
|---|---|---|
| Word choice neutral v2 | 93,46% | 93,78% |
| Word choice neutral v3 | 93,58% | 93,67% |
| Word choice neutral v4 | 90,78% | 91,70% |
| Word choice neutral v5 | 72,32% | 73,43% |
| Chino simplificado, entrada larga | 83,0% | 84,5% |
| Siguiente palabra, chino simplificado (primera la del texto) | 12,5% | 14,3% |
| Siguiente palabra, japonés | 10,9% | 14,0% |
| Siguiente palabra, vietnamita | 14,1% | 19,3% |
| Contexto intermedio, chino simplificado | 3,5% | 20,2% |
| Caracteres individuales, chino simplificado | 2,8% | 30,4% |
| Word choice inglés (conjunto 1) | 89,9% | 89,3% |
| Word choice inglés (texto web) | 87,3% | 87,1% |
| Word choice inglés (completado) | 86,1% | 85,8% |
| Zhuyin (bopomofo_tw) | 92,0% | 91,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es de propósito general.

## Requisitos de hardware

- **VRAM estimada:** el grafo ONNX int8 ocupa 115 MB y el slim 91 MB; la inferencia completa cabe holgadamente en menos de 1 GB de memoria, incluyendo la tabla de n-gramas (32 MB) y las activaciones.
- **GPU recomendadas:** cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; el modelo está pensado para ejecutarse incluso en CPU.
- **Cabe en consumer GPU:** sí, en cualquier GPU con al menos 1 GB de memoria, y también en CPU de escritorio o móvil.
- **Opciones de despliegue:** ONNX Runtime (grafo `laya.one.next.w8.onnx` o `laya.one.next.slim.onnx`), referencia en Rust con candle 0.11 (`candle_ref/`), y el formato safetensors para cargar en PyTorch.
- **Latencia y throughput:** no se proporcionan cifras concretas en la información disponible; la model card indica que el cómputo por fila es el del 1114 más las consultas a la tabla y dos proyecciones pequeñas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Flash-E73M | ~73 M efectivos (~201 M con tabla) | 128 tokens | IME multilingüe (selección, composición, siguiente palabra) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| ml-flash-next-preview-1114 (predecesor) | ~64 MB slim / 94 MB int8 | 128 tokens | IME multilingüe (sin contexto intermedio ni caracteres individuales) | Apache 2.0 | Historial del repo y release en GitHub |
| jhu-clsp/mmBERT-small (base) | ~40 M (aprox.) | 8.192 tokens | Encoder multilingüe de propósito general | No disponible en la información | Hugging Face |

No se dispone de otros modelos comparables de IME en la información proporcionada.

## Limitaciones y advertencias

- **No es un modelo generativo:** no produce texto libre ni razona; solo puntúa candidatos, compone a partir de sílabas y predice la siguiente palabra o carácter.
- **Contexto corto:** lee únicamente 128 tokens de contexto, lo que limita la predicción en documentos largos.
- **Idiomas acotados:** cubre seis idiomas; no soporta otros aunque el tokenizer base sea más amplio.
- **Regresión en algunas tareas:** baja 0,1-0,6 puntos en los tres conjuntos de word choice en inglés, en zhuyin (bopomofo_tw), en quick 3, en el conjunto de frases completas de japonés y en coreano; además, al permitir caracteres individuales, las posiciones chinas cuya siguiente unidad es una palabra de dos o más caracteres bajan del 14,2% al 12,2%.
- **Riesgo de alucinación:** no aplica en el sentido generativo, pero la predicción de siguiente palabra y de caracteres puede ser incorrecta en contextos ambiguos.
- **Licencia Apache 2.0:** permite uso comercial, pero conviene revisar las dependencias del modelo base mmBERT-small.
- **Tamaño mayor:** el archivo int8 crece de 94 MB a 115 MB y el slim de 64 MB a 91 MB, lo que puede afectar a despliegues con restricciones estrictas de almacenamiento.
- **Estado de vista previa:** la model card indica que Zhiyi IME todavía no lo utiliza en producción.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M)
- [Repositorio Zhiyi IME](https://github.com/dd1000001000/zhiyi_ime)
- [Repositorio de modelos Zhiyi](https://github.com/dd1000001000/zhiyi_models)
- [Release del predecesor ml-flash-next-preview-1114](https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114)
- [Modelo base jhu-clsp/mmBERT-small](https://huggingface.co/jhu-clsp/mmBERT-small)
