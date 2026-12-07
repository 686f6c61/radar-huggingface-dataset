# zhiyi-ime/zhiyi-zhen-feather-E25M

## Resumen

Zhiyi Feather-E25M (también conocido como zhen-feather-1206) es un modelo compacto especializado en motores de entrada (IME) para chino, inglés y cantonés, desarrollado por el proyecto Zhiyi IME. No es un modelo de propósito general: su tarea es resolver tres problemas concretos de un teclado predictivo: elección de palabra entre candidatos, composición de frases completas a partir de sílabas tecleadas (pinyin, zhuyin, jyutping, cangjie) y predicción de la siguiente palabra. Está disponible en un único archivo ONNX de 37,5 MB, lo que lo hace viable en dispositivos de gama baja.

La arquitectura combina un encoder de 8 capas ModernBERT de anchura 256 que lee 128 tokens de contexto, un decodificador de 4 capas de anchura 384 y una tabla de memoria n-gram con hash compartida de 1.000.003 filas por 64 valores (16 MB en cuantización de producto). El modelo base es jhu-clsp/mmBERT-small, afinado con un vocabulario de 32.000 tokens y entrenado conjuntamente para las tres tareas.

Su relevancia actual reside en que demuestra que un modelo de ~25 M de parámetros efectivos (89 M contando la tabla de memoria) puede superar a su predecesor de forma sustancial en composición de frases (del 39,4% al 57,3% en texto web neutro) manteniendo un tamaño de despliegue inferior a 40 MB y licencia Apache 2.0, lo que lo hace adecuado para integración en aplicaciones de escritorio y móviles sin dependencia de la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 256) + decodificador (4 capas, anchura 384) + tabla de memoria n-gram con hash compartida |
| Parámetros totales | 32.967.361 (safetensors); ~25 M efectivos en cómputo, ~89 M contando la tabla n-gram |
| Parámetros activos | No aplica (no es MoE; el término "E25M" se refiere a parámetros efectivos, no a mezcla de expertos) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantización | 4-bit (ggml Q4_0) para tabla de tokens, tabla de unidades y decodificador; F16 para matrices del encoder y cabecera (cuantizadas a Q8_0 al cargar); PQ16 para la tabla n-gram; F32 para el resto |
| Idiomas soportados | Chino (simplificado y tradicional), inglés, cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue una estructura híbrida encoder-decoder con memoria externa. El encoder son 8 capas ModernBERT de anchura 256 con atención de tipo ModernBERT (se menciona `encoder.layer_types` en la configuración, lo que sugiere capas con atención local/global alternada), que procesan 128 tokens de contexto. La cabecera de elección de palabra puntúa cada candidato. El decodificador de 4 capas y anchura 384 genera texto token a token sobre un vocabulario de 32.000 entradas y se usa tanto para composición de frases como para predicción de siguiente palabra. La tabla n-gram con hash (1.000.003 filas × 64 valores, almacenada como códigos PQ16) se consulta por las filas correspondientes a los tokens de contexto y candidatos, con un coste computacional mínimo.

El decodificador fue preentrenado como modelo de lenguaje con una pasada sobre 46.800 millones de tokens y conservó esa capacidad durante el entrenamiento conjunto mediante *replay* de modelo de lenguaje. Esto permite que, tras generar 8 frases candidatas con beam search, el mismo decodificador las repuntúe como modelo de lenguaje y las reordene según `log p(composición) + w · log P(lenguaje)`, con w=0,5 para simplificado y w=0,3 para tradicional. A diferencia del modelo anterior (1127), la composición ya no se lee un carácter por sílaba desde la cabecera de elección, sino que el decodificador escribe la frase completa restringiendo en cada paso los caracteres permitidos por la sílaba correspondiente. Las claves de la tabla n-gram ya no incluyen las sílabas tecleadas; se leen por tokens de contexto y candidatos.

## Capacidades

- Elección de palabra: asigna una puntuación a cada candidato en chino simplificado, inglés y chino tradicional con pinyin, zhuyin, jyutping, cangjie y Quick.
- Composición de frases completas a partir de sílabas tecleadas: pinyin completo o iniciales (`w m` → `我们`), pinyin tradicional, zhuyin con tonos y jyutping (`nei hou maa` → `你好嗎`).
- Repuntuación de frases generadas mediante el propio decodificador como modelo de lenguaje (beam 8).
- Predicción de siguiente palabra tras confirmar una palabra, en chino simplificado o inglés según el modo.
- Predicción de caracteres individuales sueltos (`是`, `我`, `的`).
- Completado de palabras chinas cuando ya se han tecleado los primeros caracteres.
- Relleno de huecos en medio del texto: con el cursor dentro de una frase, lee también el texto posterior al cursor (`你的作业｜了吗`).
- Soporte multilingüe en chino, inglés y cantonés.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Teclados predictivos en escritorio y móvil: el modelo cabe en 37,5 MB y se ejecuta vía ONNX Runtime, por lo que puede integrarse en aplicaciones nativas sin conexión a la nube, con latencia baja en CPU.
- Composición asistida de frases en pinyin: un usuario que teclea iniciales (`w m ming tian jian`) obtiene la frase completa `我们明天见`, lo que acelera la escritura en dispositivos móviles donde teclear sílabas completas es lento.
- Entrada de chino tradicional mediante zhuyin o jyutping: adecuado para usuarios de Taiwán (zhuyin, 75,8% de acierto en primera frase) y de Hong Kong (jyutping, 47,4%), con soporte específico de repuntuación con w=0,3.
- Predicción de siguiente palabra en editores de texto: tras confirmar una palabra, el decodificador propone las siguientes (13,6% de acierto en primera posición, 25,8% en top-5 en chino), útil para acelerar la redacción.
- Completado de palabras a medio teclear: si el usuario ha escrito los primeros caracteres de una palabra china, el modelo completa el resto (53,3% de acierto en primera posición, 75,4% en top-5).
- Relleno de huecos en edición de texto: al situar el cursor en medio de una frase, el modelo lee el contexto posterior y propone el texto que falta, útil en correctores o asistentes de escritura integrados.
- Sustitución de motores IME propietarios en distribuciones Linux o aplicaciones de código abierto: la licencia Apache 2.0 permite redistribución y modificación sin restricciones de uso comercial.

## Benchmarks y rendimiento

Datos publicados en la model card, comparando con zhen-feather-1127:

| Tarea | zhen-feather-1127 | zhen-feather-1206 |
|---|---|---|
| Composición, texto web neutro (2.000 filas, cuatro estilos), primera frase correcta | 39,4% | 57,3% (53,4% antes de repuntuar) |
| Composición, chat neutro (LCCC, 1.800 filas) | 34,7% | 46,8% (44,4%) |
| Composición, pinyin tradicional | 41,5% | 50,8% (49,0%) |
| Composición, zhuyin | 71,9% | 75,8% (74,6%) |
| Composición, jyutping | 37,2% | 47,4% (45,1%) |
| Elección de palabra, neutro v2 | 93,61% | 94,38% |
| Elección de palabra, neutro v3 | 93,99% | 94,31% |
| Elección de palabra, neutro v4 | 92,22% | 92,56% |
| Elección de palabra, neutro v5 | 72,36% | 72,49% |
| Siguiente palabra, chino, primera / top-5 | 14,6% / 26,5% | 13,6% / 25,8% |
| Siguiente palabra, inglés, primera / top-5 | 22,5% / 41,4% | 21,9% / 41,3% |
| Completado chino, primera / top-5 | 55,7% / 78,3% | 53,3% / 75,4% |
| Tamaño del archivo ONNX | 39,8 MB | 37,5 MB |

Coste computacional: aproximadamente 4.200 millones de multiplicaciones-suma por fila de texto web neutro (frente a 1.200 millones en 1127), debido al beam del decodificador y a la segunda pasada de repuntuación.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; el archivo ONNX ocupa 37,5 MB y los pesos en memoria rondan los 40-90 MB según se cargue la tabla n-gram completa.
- GPU recomendadas: no requiere GPU; está diseñado para ejecución en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, etc.) puede ejecutarlo, pero no es necesario.
- Cabe en cualquier GPU consumer y en dispositivos móviles y de bajo consumo.
- Opciones de despliegue: ONNX Runtime (formato nativo del modelo); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El coste de ~4.200 millones de MAC por fila de texto sugiere latencias de decenas de milisegundos en CPU moderna, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi Feather-E25M (1206) | ~25 M efectivos / 89 M totales | 128 tokens | IME (composición, elección, predicción) | Apache 2.0 | Hugging Face, ONNX |
| Zhiyi Feather-1127 (predecesor) | Similar | 128 tokens | IME | Apache 2.0 | Historial del repo, PyTorch |
| Zhiyi Zhen-Mini-E15M (1203) | ~15 M efectivos | No disponible | IME | Apache 2.0 | Hugging Face |
| Modelos IME comerciales (p. ej. motores de teclados propietarios) | No disponible | No disponible | IME | Propietaria | No disponible |

No se dispone de datos de benchmarks de modelos IME de código abierto comparables fuera de la familia Zhiyi en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tareas de IME; no es un modelo de propósito general y no debe usarse para generación de texto libre, razonamiento o código.
- Ventana de contexto muy limitada (128 tokens), insuficiente para documentos largos o conversaciones multi-turno.
- La predicción de siguiente palabra y el completado empeoran ligeramente respecto a 1127 (aproximadamente un punto porcentual en varias métricas).
- Algunos conjuntos de elección de palabra en chino tradicional (zhuyin, jyutping) bajan hasta medio punto porcentual.
- El coste computacional de composición es aproximadamente 3,5 veces mayor que en 1127, lo que puede afectar a dispositivos muy limitados.
- La API de entrada y salida cambió respecto a 1127: un llamador escrito para 1127 no funciona directamente con 1206. Zhiyi IME sigue distribuyendo 1127 desde un commit fijo.
- No se han publicado análisis de sesgos; al estar entrenado sobre corpus web y de chat (LCCC), puede heredar sesgos de esos datos.
- Riesgo de alucinación en las frases generadas por el decodificador, mitigado parcialmente por la restricción de caracteres por sílaba y la repuntuación con modelo de lenguaje.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero no se ofrece garantía alguna.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-feather-E25M
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de zhen-feather-preview-1121: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-zhen-feather-preview-1121
- Modelo predecesor Zhen-Mini-E15M: https://huggingface.co/zhiyi-ime/zhiyi-zhen-mini-E15M
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
