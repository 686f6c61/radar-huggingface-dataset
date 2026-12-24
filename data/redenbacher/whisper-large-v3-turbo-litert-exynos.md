# redenbacher/whisper-large-v3-turbo-litert-exynos

## Resumen

`redenbacher/whisper-large-v3-turbo-litert-exynos` es una conversión del modelo de reconocimiento automático del habla Whisper Large-v3 Turbo de OpenAI, cuantizado a 8 bits y compilado de forma anticipada para las NPU de los Samsung Exynos 2500 y Exynos 2600. Lo publica el usuario redenbacher como derivado del repositorio de la comunidad LiteRT `litert-community/whisper-large-v3-turbo`, y su propósito es llevar la inferencia de ASR al acelerador neuronal del teléfono en lugar de a la CPU o la GPU.

El formato de distribución es LiteRT (TFLite) con todos los operadores asignados a la NPU, lo que lo convierte en una pieza poco habitual: no es un checkpoint entrenable, sino un artefacto compilado para un compilador concreto (LiteRT 2.4.1 con el plugin de Samsung y Exynos AI LiteCore 1.3.0) y un runtime concreto (`libenn_public_api_cpp.so`). El repositorio pesa 3,9 GB y contiene cuatro ficheros: codificador y decodificador para cada uno de los dos SoCs.

Su relevancia actual es limitada pero instructiva: es un caso práctico de cómo se adapta un modelo grande (Whisper en variante turbo, 128 bins mel, vocabulario de 51.866 tokens) a las restricciones de una NPU móvil, dividiendo el grafo, separando firmas y troceando la salida de logits para respetar el límite de 16.383 canales. El propio autor advierte de que ninguno de los ficheros se ha ejecutado todavía en un teléfono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, Attention Is All You Need) en variante large-v3 turbo; artefacto LiteRT/TFLite con todos los operadores en NPU |
| Parametros totales | no disponible (modelo base: openai/whisper-large-v3-turbo; pesos cuantizados a 8 bits en el repo de 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por inferencia (128 bins mel); contexto de texto no disponible |
| Tipos de cuantizacion | Int8 (pesos de 8 bits); las dos convoluciones del codificador se almacenan en float32 por rechazo del compilador |
| Idiomas soportados | no disponible (heredados del modelo base; la model card no enumera lista) |
| Licencia | MIT (hereda la licencia MIT de OpenAI Whisper) |
| Formato de pesos | TFLite (.tflite) para LiteRT; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Large-v3 Turbo de OpenAI, un transformer encoder-decoder para reconocimiento de voz que consume espectrogramas log-mel de 128 bins y genera texto autoregresivamente con un vocabulario de 51.866 tokens. Este repositorio no entrena ni afina el modelo: parte de `whisper_large_v3_turbo_30s_i8.tflite` del proyecto litert-community (revisión `4e3af6a1597a54b6e47d2899cf4f6c39932b0b7e`, pesos de 8 bits) y lo reescribe para que el compilador de Samsung lo acepte. No hay información sobre datos de entrenamiento, número de tokens ni etapas de RLHF o DPO; todo ello corresponde al modelo original de OpenAI.

Las modificaciones aplicadas son tres. Primero, las dos convoluciones del codificador tenían pesos de 8 bits sobre entradas float, lo que el compilador de Samsung rechaza con el error "Cannot synthesize implicit per-channel bias QuantParam"; se almacenan como float32, con lo que el codificador se aleja del original (coseno 0,986 sobre entrada pseudoaleatoria respecto al fichero fuente) pero se acerca al modelo sin cuantizar. Segundo, la puntuación de palabras (51.866 salidas) se trocea en cuatro piezas que se unen después, porque la NPU admite como máximo 16.383 canales; en el Exynos 2500 la unión se hace con forma `[1, 128, 51866, 1]` y en el 2600 se mantiene la forma estándar. Tercero, codificador y decodificador se separan en dos ficheros: compilados juntos el trabajo superaba los 15 GB y el compilador fallaba en el decodificador con un "Internal compiler error"; el codificador se parte en 4 bloques de NPU de unos 370 operaciones (`SAMSUNG_OPS_PER_PARTITION`) y el decodificador queda en uno solo.

El resultado son cuatro artefactos: `whisper_large_v3_turbo_30s_i8_encode_Samsung_E9955.tflite` y `..._decode_Samsung_E9955.tflite` para el Exynos 2500, y los equivalentes `Samsung_E9965` para el Exynos 2600. Se ejecutan con la clase `CompiledModel` de LiteRT sobre la NPU mediante la librería de despacho de Samsung, que a su vez invoca el runtime nativo `libenn_public_api_cpp.so` del dispositivo.

## Capacidades

- Reconocimiento automático del habla en fragmentos de 30 segundos, con 128 bins mel de entrada y vocabulario de 51.866 tokens.
- Transcripción con la calidad de Whisper Large-v3 Turbo (hereda las capacidades del modelo base, no verificadas en este artefacto).
- Ejecución íntegra en la NPU del SoC: todos los operadores están asignados a la NPU, sin reparto a CPU.
- Soporte multi-idioma y de tareas de Whisper (transcripción y traducción) en la medida en que el decodificador y los tokens especiales del base se conserven, aunque no se documenta explícitamente.
- No se documenta soporte de tool calling, agentes, visión ni audio de entrada distinto del espectrograma mel esperado.

## Casos de uso

- Transcripción en el dispositivo: ejecutar Whisper Large-v3 Turbo sobre la NPU del Exynos 2500 o 2600 permite transcribir notas de voz, reuniones o dictado sin enviar audio a la nube, siempre que el teléfono exponga LiteRT con el plugin de Samsung.
- Subtitulado offline de grabaciones cortas: la ventana de 30 segundos por inferencia encaja con la generación de subtítulos por segmentos en una app de edición de vídeo móvil.
- Accesibilidad en tiempo real: dictado y transcripción para usuarios con discapacidad auditiva en aplicaciones de conversación, aprovechando que el modelo no consume CPU ni GPU del terminal.
- Investigación sobre compilación para NPU: el repositorio documenta el proceso completo (troceo de logits, separación encode/decode, límites de 16.383 canales, fallos de compilador), por lo que sirve como referencia reproducible para portar otros modelos a Exynos.
- Validación de corrección numérica: comparar las salidas de estos ficheros con el `whisper_large_v3_turbo_30s_i8.tflite` original es la prueba mínima antes de integrarlos, tal como indica el autor.
- Prototipado de asistentes de voz embebidos: pipelines de captura de audio, preprocesado mel y llamada al decodificador en un único dispositivo, sin dependencias de red.
- Evaluación comparativa NPU frente a CPU: medir latencia y consumo de estos artefactos frente a ejecuciones en CPU permite decidir la estrategia de despliegue de ASR en una línea de dispositivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato numérico de rendimiento que aparece es una medida de fidelidad: el codificador, tras cambiar sus convoluciones, alcanza un coseno de 0,986 respecto al fichero fuente sobre entrada pseudoaleatoria, valor que según el autor se acerca más al modelo sin cuantizar que al propio TFLite original. No hay cifras de WER, latencia ni throughput.

## Requisitos de hardware

- Exclusivo para NPU de Samsung Exynos 2500 (`Samsung_E9955`) y Exynos 2600 (`Samsung_E9965`); no es previsible que funcione en otras NPU ni en CPU sin recompilación.
- Requiere LiteRT 2.4.1 con el plugin compilador de Samsung (con las modificaciones del autor), Samsung Exynos AI LiteCore 1.3.0 y el runtime nativo `libenn_public_api_cpp.so` presente en el dispositivo.
- La librería de despacho de LiteRT para Samsung es la encargada de ejecutar el modelo en la NPU; sin ella, los `.tflite` no se ejecutan en acelerador.
- Tamaño del repositorio: 3,9 GB en total para los cuatro ficheros. La compilación conjunta de codificador y decodificador requería más de 15 GB de memoria en el equipo de compilación, por lo que se separaron.
- VRAM estimada para inferencia: no disponible; el destino es memoria unificada de móvil y el modelo está cuantizado a 8 bits con mayormente int8.
- Compatibilidad con GPU de sobremesa (A100, H100, RTX 4090): no aplica, los ficheros están compilados para NPU Exynos y el autor recomienda validar numéricamente contra el TFLite de origen.
- Latencia y throughput: no disponibles. Ninguno de los cuatro ficheros se ha ejecutado todavía en un teléfono.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no aplican a este formato; para Whisper Large-v3 Turbo en servidor conviene usar el modelo original en safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dispositivo objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/whisper-large-v3-turbo-litert-exynos | no disponible (base Whisper large-v3 turbo, 8 bits) | 30 s de audio por ventana | NPU Exynos 2500 / 2600 | MIT | 4 ficheros `.tflite`, sin probar en dispositivo, 0 descargas |
| litert-community/whisper-large-v3-turbo | no disponible (mismo base, 8 bits) | 30 s de audio | LiteRT genérico (firmas encode y decode juntas) | MIT (heredada de OpenAI) | Repositorio fuente de esta conversión |
| openai/whisper-large-v3-turbo | 809 M (variante turbo de Whisper large-v3) | 30 s de audio por ventana | CPU/GPU con PyTorch o CTranslate2 | MIT | Modelo de referencia en Hugging Face |

La diferencia fundamental entre las tres filas no está en la calidad del ASR, sino en el formato y el destino: el modelo de OpenAI es la referencia entrenada, el de litert-community es su versión TFLite con dos firmas en un mismo grafo y este repositorio es una recompilación específica para dos SoCs Samsung con limitaciones de canales y de tamaño de grafo. No hay datos de benchmarks propios que permitan comparar WER entre ellos.

## Limitaciones y advertencias

- No validado en hardware: la model card indica explícitamente que ninguno de los ficheros se ha ejecutado en un teléfono. El compilador de Samsung puede producir resultados erróneos sin emitir ningún error, por lo que hay que comparar las salidas con las del fichero TFLite de origen antes de confiar en ellos.
- Dependencia de versión: el artefacto está atado a LiteRT 2.4.1 con el plugin de Samsung (con cambios) y a Exynos AI LiteCore 1.3.0, además del runtime del fabricante; una actualización de firmware puede invalidarlo.
- Divergencia numérica conocida: el codificador cambia sus convoluciones a float32 y se aleja del TFLite original (coseno 0,986), aunque el autor sostiene que queda más cerca del modelo sin cuantizar. No hay medida de impacto sobre WER.
- Restricciones de forma: la salida de logits en el Exynos 2500 tiene forma `[1, 128, 51866, 1]`, distinta de la del 2600 y de la fuente; el código cliente debe contemplar ambas.
- Licencia MIT en el artefacto, con la licencia MIT de OpenAI Whisper como origen; el autor no documenta condiciones adicionales, pero conviene revisar los términos de uso de los SDK de Samsung necesarios para ejecutar el modelo.
- Idiomas: no disponibles en la model card; aunque Whisper large-v3 turbo es multilingüe, la cuantización y las modificaciones no han sido evaluadas por idioma en este repositorio.
- Sesgos y alucinación: no hay evaluación específica de este artefacto; se heredan los riesgos conocidos de Whisper (alucinaciones en silencios o ruido, sesgos de idioma y acento).
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta, sin issues ni validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/redenbacher/whisper-large-v3-turbo-litert-exynos
- Repositorio fuente LiteRT: https://huggingface.co/litert-community/whisper-large-v3-turbo
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Código y licencia de Whisper: https://github.com/openai/whisper
- Licencia MIT de Whisper: https://github.com/openai/whisper/blob/main/LICENSE
