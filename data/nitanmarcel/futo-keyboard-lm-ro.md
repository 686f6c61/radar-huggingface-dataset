# nitanmarcel/futo-keyboard-lm-ro

## Resumen

FUTO Keyboard LM RO es un modelo de lenguaje especializado en predicción de siguiente palabra y autocorrección para rumano, desarrollado por el usuario independiente nitanmarcel como modelo comunitario para la aplicación FUTO Keyboard en Android. FUTO distribuye un modelo transformer únicamente para inglés; este modelo replica el mismo formato y arquitectura para que la aplicación pueda importarlo sin modificaciones, ejecutándose íntegramente en el teléfono.

Su función principal es restaurar las diacríticas rumanas (ă, â, î, ș, ț) cuando el usuario escribe sin ellas, además de corregir errores tipográficos y predecir la siguiente palabra. Con 36,35 millones de parámetros, es un modelo extremadamente compacto diseñado para inferencia en dispositivo con presupuesto de memoria muy reducido.

El modelo se distribuye en formato GGUF con varias cuantizaciones (Q4_K_M, Q6_K, Q8_0 y f16), ocupa entre 24 y 74 MB según la variante y se entrenó sobre 50,6 millones de frases rumanas procedentes de WMT News Crawl, OpenSubtitles, FineWeb2, Wikipedia y Tatoeba. Es relevante por su enfoque práctico: demuestra cómo un transformer minúsculo puede resolver una tarea lingüística concreta con métricas medidas sobre texto no visto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder), 8 capas, hidden 512, 8 cabezas, FFN 1024, RoPE, RMSNorm eps 1e-6, embeddings no atados |
| Parametros totales | 36.348.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 (entrenado a 256) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | rumano (ro) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (tokenizer SentencePiece unigram de 15.008 piezas embebido en el archivo) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder de tipo Llama con 8 capas, dimensión oculta de 512, 8 cabezas de atención, FFN de 1024, RoPE, RMSNorm con epsilon 1e-6 y embeddings no atados. Comparte exactamente la forma del modelo inglés `ml4` de FUTO. El tokenizer es SentencePiece unigram con 15.008 piezas y espacios como sufijo. Declara las propiedades `keyboardlm.languages: ro` y `keyboardlm.features: base_v1 inverted_space xbu_char_autocorrect_v1 char_embed_mixing_v1`.

El entrenamiento partió de 50,6 millones de frases rumanas: WMT News Crawl 2022-2025 (30,9 M), OpenSubtitles (9,1 M), FineWeb2 (7,8 M), Wikipedia (3,0 M) y Tatoeba, normalizando las letras cedilla heredadas a `ș` y `ț`. Se aplicó un filtro de diacríticas que descarta líneas con formas que casi siempre llevan diacríticos en texto bien escrito (59.026 formas aprendidas del propio corpus), porque entre un tercio y la mitad del texto rumano en web se escribe sin diacríticos. El preentrenamiento fue de 60.000 pasos (unos 2.000 millones de tokens) sobre una versión previa del corpus sin filtro; después se hizo un fine-tune de 20.000 pasos sobre escritura simulada dentro de frases reales (palabras a medio escribir, deslices, diacríticas ausentes, errores más graves), mezclado con correcciones aisladas y texto plano en el formato de corrección propio de FUTO. La variante recomendada incorpora una señal adicional que desanima al modelo a proponer la misma palabra tecleada cuando no es la respuesta correcta, para que el diccionario de la app no bloquee la corrección. Todo el entrenamiento se hizo en una única RTX 4090.

## Capacidades

- Predicción de siguiente palabra con tres sugerencias por pulsación.
- Restauración de diacríticas rumanas sobre texto escrito sin ellas.
- Autocorrección de errores tipográficos y palabras a medio escribir.
- Corrección integrada en el flujo de tecleo de FUTO Keyboard, palabra a palabra.
- Modelo de personajes con mezcla de embeddings (`char_embed_mixing_v1`) para robustez ante errores.
- Soporte del formato de corrección propio de la aplicación (`xbu_char_autocorrect_v1`).
- Ejecución completamente local en Android, sin conexión.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Restauración de diacríticas en teclados Android: el modelo convierte `Vreau sa stii ca stiu ca stii` en `Vreau să știi că știu că știi` directamente en el teléfono, sin enviar pulsaciones a la nube.
- Sustitución del modelo inglés en FUTO Keyboard para usuarios rumanos: al compartir formato con el `ml4` de FUTO, se importa sin cambios desde los ajustes de idiomas y modelos.
- Autocorrección de errores tipográficos en conversaciones informales: corrige deslices de una tecla y palabras a medio escribir con una tasa de acierto del 65,2 % tras pulsar espacio en palabras con error tipográfico.
- Predicción de siguiente palabra en escritura rápida: ofrece la palabra correcta en primera posición el 24,7 % de las veces y dentro de las cinco primeras el 43,8 %.
- Despliegue en dispositivos de gama baja: la cuantización Q4_K_M de 24 MB permite ejecución en teléfonos con poca memoria, con un coste de precisión ligeramente mayor.
- Integración en aplicaciones de escritura personalizadas: al ser un GGUF de Llama estándar con tokenizer embebido, puede cargarse con llama.cpp en cualquier cliente que soporte el formato.
- Investigación sobre modelos de teclado: sirve como referencia reproducible para entrenar correctores de diacríticas en otros idiomas con presupuesto de cómputo mínimo.

## Benchmarks y rendimiento

Resultados medidos sobre texto no visto (2.000 palabras), decodificando igual que la aplicación:

| Texto tecleado | Palabra correcta primero | Entre las 3 mostradas | Correcta tras espacio | Cambiada erróneamente |
|---|---|---|---|---|
| Palabra sin sus diacríticas | 95,6 % | 99,4 % | 86,0 % | 4,1 % |
| Palabra correcta sin diacríticas necesarias | 88,3 % | 93,3 % | 96,9 % | 2,6 % |
| Palabra con error tipográfico | 77,4 % | 84,2 % | 65,2 % | 9,6 % |
| Palabra a medio escribir | 64,6 % | 79,9 % | 49,9 % | 14,0 % |
| Conjunto total | 79,1 % | 87,3 % | 71,0 % | 8,4 % |

Prueba independiente sobre 400 frases de `klusai/diacritics-ro`, todas las palabras tecleadas sin diacríticas:

| Métrica | Recomendado | Conservador |
|---|---|---|
| Palabras que necesitan diacríticas: correctas tras espacio | 73,4 % | 60,9 % |
| Palabras que no las necesitan: sin tocar | 96,1 % | 97,7 % |

Otras cifras del modelo recomendado: perplejidad sobre texto no visto de 15,9; siguiente palabra correcta al primer intento 24,7 %, dentro de las cinco primeras 43,8 %.

## Requisitos de hardware

- VRAM estimada: menos de 100 MB en cualquier cuantización (24 MB en Q4_K_M, 31 MB en Q6_K, 39 MB en Q8_0, 74 MB en f16).
- Diseñado para inferencia en CPU de teléfonos Android; no requiere GPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y en dispositivos integrados.
- Opciones de despliegue: aplicación FUTO Keyboard (importación directa del GGUF), llama.cpp y cualquier runtime compatible con GGUF y arquitectura Llama.
- Latencia y throughput: no se han publicado cifras de latencia o throughput en la información disponible; el modelo está pensado para respuesta por pulsación en dispositivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| FUTO Keyboard LM RO (este) | 36,35 M | 2048 | rumano | CC BY-SA 4.0 | GGUF |
| FUTO Keyboard English `ml4` | misma forma (36,35 M) | no disponible | inglés | no disponible | formato FUTO |
| Variante conservadora RO | 36,35 M | 2048 | rumano | CC BY-SA 4.0 | GGUF |

No se dispone de datos de benchmarks comparativos con otros modelos de teclado en la información proporcionada.

## Limitaciones y advertencias

- No soporta escritura por deslizamiento (swipe); la aplicación sigue usando su diccionario para esa función.
- Nunca sugiere puntuación ni emojis; la aplicación los filtra de las sugerencias de cualquier modelo.
- Trabaja palabra a palabra; no es un corrector gramatical.
- Las palabras cuya forma sin diacríticas también es una palabra real (`sa`, `ca`, `apa`, `fata`) dependen del contexto y del diccionario de la aplicación.
- El lenguaje informal de chat está poco representado en el corpus, porque se descartó la mayor parte del texto rumano escrito sin diacríticas.
- La aplicación mezcla teclas vecinas cuando una pulsación cae entre ellas; el entrenamiento no simula ese comportamiento.
- FUTO ha anunciado que está rediseñando su sistema de predicción y que los modelos personalizados podrían dejar de funcionar.
- Con más de un idioma activo, la aplicación reduce el peso del modelo y su diccionario puede conservar palabras válidas como `ca` en lugar de sustituirlas por `că`; se recomienda desactivar la escritura multilingüe para rumano.
- La licencia CC BY-SA 4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial de adaptaciones.
- Riesgo de alucinación: no se han publicado evaluaciones específicas sobre generación libre; el modelo está diseñado para sugerencias cortas, no para texto abierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitanmarcel/futo-keyboard-lm-ro
- FUTO Keyboard: https://keyboard.futo.org
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de evaluación de diacríticas: https://huggingface.co/datasets/klusai/diacritics-ro
