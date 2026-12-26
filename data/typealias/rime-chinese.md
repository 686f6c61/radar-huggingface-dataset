# typealias/rime-chinese

## Resumen

`typealias/rime-chinese` no es un modelo de lenguaje neuronal, sino un paquete de datos compilados para el motor de métodos de entrada RIME (librime 1.19.0). Contiene esquemas y diccionarios en chino mandarín y cantonés, empaquetados en un único Apple Archive (`rime.aar`, compresión LZMA) de aproximadamente 0,1 GB, orientado a la implementación del teclado Bolo.

El paquete cubre pinyin (QWERTY y teclado de 10 teclas), shuangpin (Xiaohe, Microsoft y Ziranma), Wubi 86, Cangjie 5, Sucheng, Zhuyin, trazos y cantonés con Jyutping. Incluye el diccionario mandarín `bolo_zh` y el modelo estadístico de frases `wanxiang.gram`, adaptados de rime-wanxiang y McBopomofo, con datos adicionales de lecturas y palabras de Taiwán.

Es relevante porque permite desplegar un sistema de entrada chino completo y coherente en aplicaciones móviles y de escritorio usando RIME, con mejoras medibles de precisión en la conversión de frases completas respecto a los paquetes Luna/Terra Pinyin de referencia (por ejemplo, del 56,8 % al 65,2 % en pinyin simplificado). No hay parámetros, contexto ni inferencia neuronal que evaluar: la "arquitectura" es un conjunto de datos y reglas RIME consumidas por librime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de esquemas y diccionarios para el motor RIME/librime; no es una red neuronal) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (los esquemas RIME no manejan contexto de tokens) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Chino mandarín (zh) y cantonés (yue) |
| Licencia | Mixta, véase el README: CC BY 4.0, MIT, LGPL-3.0, ODbL 1.0 y Apache-2.0 según el componente |
| Formato de pesos | No aplica; Apple Archive (`rime.aar`, LZMA) con diccionarios y archivos `.gram` de librime-octagram |
| Tamano del repositorio | 0,1 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creacion | 2026-12-23 |
| Fecha de actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo: compila esquemas y diccionarios mediante `rime_deployer` de librime 1.19.0. Los esquemas incluidos son `luna_pinyin_simp`, `luna_pinyin`, `bolo_t9`, `bolo_sp_flypy`, `bolo_sp_mspy`, `bolo_sp_zrm`, `wubi86`, `cangjie5`, `quick5`, `bopomofo`, `stroke` y `jyut6ping3`. Los diccionarios de mandarín `bolo_zh` y `bolo_zh_tone` derivan de las listas de rime-wanxiang (commit aa1a335), con las listas fusionadas, las lecturas reescritas en forma ASCII de RIME y 13 339 lecturas y 33 295 palabras de Taiwán añadidas desde McBopomofo (commit be42b29).

El componente estadístico `wanxiang.gram` es una versión recortada de `wanxiang-lts-zh-hans.gram` de rime-wanxiang-data, limitada a frases de hasta tres caracteres y reducida de 384 MB a 23,5 MB; la consume el complemento librime-octagram. Otros componentes compartidos son rime-prelude, rime-essay y los datos de conversión de OpenCC. Los commits origen están fijados en el README (prelude f841557, essay 231c194, luna-pinyin f37b542, cangjie 09f8650, quick b398117, bopomofo 03edcf1, stroke f82e1d8, terra-pinyin 9883eb4, cantonese 259f0e4 y wubi 3c3ae84).

## Capacidades

- Conversión de pinyin a caracteres chinos en simplificado y tradicional, tanto en teclado QWERTY como en teclado de 10 teclas (`bolo_t9`).
- Shuangpin con las variantes Xiaohe, Microsoft y Ziranma.
- Entrada por formas de caractér con Wubi 86, Cangjie 5 y Sucheng.
- Entrada por Zhuyin (bopomofo) y por secuencia de trazos.
- Entrada de cantonés mediante Jyutping (`jyut6ping3`).
- Segmentación y selección de candidatos basada en estadísticas de frases de hasta tres caracteres (`wanxiang.gram`).
- Lecturas con tono y sin tono (`bolo_zh_tone` y `bolo_zh`).
- Conversión entre conjuntos de caracteres mediante datos de OpenCC.
- Diseñado para integrarse en el teclado Bolo y en cualquier motor compatible con RIME/librime.

No ofrece generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo thinking, porque no es un modelo de lenguaje.

## Casos de uso

- Teclado móvil chino con pinyin simplificado: se integra en el teclado Bolo o en cualquier cliente RIME para Android/iOS y usa `luna_pinyin_simp` con el diccionario `bolo_zh` para ofrecer candidatos precisos.
- Entrada de pinyin en formato T9 con dos o tres pulsaciones por letra: el esquema `bolo_t9` cubre la entrada en teclados numéricos de móviles tradicionales.
- Escritura en chino tradicional para usuarios de Taiwán: `luna_pinyin` y `bolo_zh` incorporan las lecturas y palabras taiwanesas añadidas desde McBopomofo.
- Escritura en Zhuyin para usuarios familiarizados con bopomofo: el esquema `bopomofo` con `bolo_zh_tone` logra un 71,3 % de acierto en conversión de frases completas, superior al 60,1 % del paquete de referencia.
- Canon打字 por formas en sistemas de escritorio: los esquemas `wubi86`, `cangjie5` y `quick5` atienden a usuarios que escriben chino por estructura de carácter sin usar pinyin.
- Escritura en cantonés con Jyutping: el esquema `jyut6ping3` permite entrada cantonesa en aplicaciones de mensajería y edición.
- Despliegue autoalojado en un servidor de entrada o en un entorno de escritorio Linux/Windows con fcitx-rime o ibus-rime: el paquete se descomprime y se carga en el directorio de usuario de RIME sin dependencias de GPU.
- Investigación sobre métodos de entrada: el paquete permite reproducir y comparar tasas de acierto de conversión de frases frente a Luna/Terra Pinyin en un conjunto controlado.

## Benchmarks y rendimiento

El README muestra conversión exacta de frases completas con el primer candidato y sin aprendizaje, sobre 1 500 frases de Tatoeba (CC BY 2.0):

| Metodo | Luna / Terra Pinyin | Este paquete |
|---|---|---|
| Pinyin, simplificado | 56,8 % | 65,2 % |
| Pinyin con 10 teclas, simplificado | 35,0 % | 41,4 % |
| Pinyin, tradicional (Taiwán) | 50,3 % | 58,1 % |
| Zhuyin | 60,1 % | 71,3 % |

Nota del README: las cifras de 10 teclas proceden del conjunto con el que se recortaron las estadísticas; el resto son conjuntos reservados aparte. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica, no hay pesos neuronales ni inferencia en GPU.
- GPU: no aplica; el paquete es un conjunto de datos para CPU.
- Almacenamiento: el repositorio ocupa aproximadamente 0,1 GB y el archivo `rime.aar` se descomprime en disco, con un modelo estadístico `wanxiang.gram` de 23,5 MB y diccionarios `bolo_zh`.
- Memoria RAM: depende de librime y del cliente; el README no publica cifras.
- Opciones de despliegue: cualquier implementación de librime 1.19.0 o compatible, incluyendo el teclado Bolo, fcitx-rime, ibus-rime, Squirrel en macOS, Weasel en Windows y Trime/Rime for Android. No es aplicable vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Paquete | Idiomas | Esquemas incluidos | Licencia | Resultado en frase completa (pinyin simplificado) |
|---|---|---|---|---|
| typealias/rime-chinese | zh, yue | Pinyin, 10 teclas, Shuangpin, Wubi, Cangjie, Sucheng, Zhuyin, trazos, Jyutping | Mixta (CC BY 4.0, MIT, LGPL-3.0, ODbL 1.0, Apache-2.0) | 65,2 % |
| Luna / Terra Pinyin (referencia del README) | zh | Pinyin simplificado y tradicional | LGPL-3.0 | 56,8 % |
| rime-wanxiang (fuente de los diccionarios) | zh | Pinyin y variantes | CC BY 4.0 | No disponible |
| rime-cantonese (fuente para Jyutping) | yue | Cantonés | CC BY 4.0 (ODbL 1.0 para `jyut6ping3.maps`) | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no se puede evaluar en benchmarks típicos de LLM. Cualquier ficha que lo compare con modelos de lenguaje sería engañosa.
- La licencia es mixta y restrictiva en su conjunto; antes de uso comercial o redistribución hay que revisar los archivos de `licenses/` dentro del archivo y cumplir la LGPL-3.0 de los datos RIME y la ODbL 1.0 de los mapas de cantonés.
- Dependencia de librime 1.19.0 y del módulo librime-octagram; versiones distintas del motor pueden requerir recompilación.
- Consideraciones de sesgo y alucinación no aplicables, pero la cobertura léxica depende de las listas fuente (rime-wanxiang y McBopomofo) y puede faltar terminología muy reciente o especializada.
- Solo cubre chino (simplificado y tradicional) y cantonés; no hay otros idiomas ni alfabetos.
- Las métricas del README tienen sesgo de selección en el caso de 10 teclas, que se midió sobre el conjunto con el que se recortaron las estadísticas.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia pública de uso o mantenimiento continuado más allá de la actualización del 23 de diciembre de 2026.
- El paquete no incluye datos de entrenamiento de un modelo; las cifras de mejora provienen exclusivamente de los conjuntos de prueba indicados.

## Enlaces

- Hugging Face: https://huggingface.co/typealias/rime-chinese
- librime: https://github.com/rime/librime
- rime-luna-pinyin: https://github.com/rime/rime-luna-pinyin
- rime-wubi: https://github.com/rime/rime-wubi
- rime-cangjie: https://github.com/rime/rime-cangjie
- rime-quick: https://github.com/rime/rime-quick
- rime-bopomofo: https://github.com/rime/rime-bopomofo
- rime-stroke: https://github.com/rime/rime-stroke
- rime-cantonese: https://github.com/rime/rime-cantonese
- rime-wanxiang: https://github.com/amzxyz/rime-wanxiang
- rime-wanxiang-data: https://github.com/amzxyz/rime-wanxiang-data
- McBopomofo: https://github.com/openvanilla/McBopomofo
- librime-octagram: https://github.com/lotem/librime-octagram
- rime-prelude: https://github.com/rime/rime-prelude
- rime-essay: https://github.com/rime/rime-essay
- OpenCC: https://github.com/BYVoid/OpenCC
