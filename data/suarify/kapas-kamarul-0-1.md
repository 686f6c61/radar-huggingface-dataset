# Suarify/kapas-kamarul-0.1

## Resumen

Kapas Kamarul 0.1 es un modelo de síntesis de voz (text-to-speech) en bahasa malasio (ms) desarrollado por Suarify, publicado en Hugging Face bajo el identificador `Suarify/kapas-kamarul-0.1`. Se trata de una voz masculina de la familia Kapas, derivada del modelo base `csukuangfj/vits-piper-id_ID-news_tts-medium` y ejecutada mediante la librería `sanotts`. El modelo recibe secuencias de identificadores de fonemas generadas por el frontend externo `phonemizer-ng -v ms` y produce directamente audio en forma de onda a 22050 Hz.

Con apenas 513 131 parámetros y un repositorio de 0,1 GB, el modelo está diseñado como una solución extremadamente ligera para inferencia en entornos con recursos muy limitados (dispositivos embebidos, navegador, CPU). El autor advierte explícitamente de que Kamarul no es un modelo entrenado de forma independiente: es la misma voz que Katijah con un desplazamiento de tono de 4 semitonos hacia abajo aplicado en tiempo de ejecución, manteniendo los pesos idénticos.

Su relevancia actual reside en ser un ejemplo de TTS de código abierto con licencia MIT, empaquetado en formato propio (`roota.raw-mixed.v1`) con cuantización híbrida (fp16 para duración e int8 por tensor para acústica y decodificador), lo que reduce los pesos a 550 383 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS tipo VITS, derivado de `csukuangfj/vits-piper-id_ID-news_tts-medium`; detalles de capas no publicados) |
| Parametros totales | 513 131 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica dividir texto largo en frases) |
| Tipos de cuantizacion | Hibrida: duracion en fp16, acustica y decodificador en int8 por tensor (descuantizacion `float32 = int8 * scale`) |
| Idiomas soportados | Bahasa Malasia (ms) |
| Licencia | MIT (pesos); runtime sanoTTS MIT; herramientas segun su propia licencia |
| Formato de pesos | `roota.raw-mixed.v1` (con `manifest.json` de offsets, shapes, dtypes y escalas); tag de libreria `onnx` |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de indicar que se deriva del modelo `csukuangfj/vits-piper-id_ID-news_tts-medium` y que sigue el esquema de la familia Piper (VITS): entrada de identificadores de fonemas generados por `phonemizer-ng -v ms` y salida de forma de onda a 22050 Hz. El modelo emplea un empaquetado propio denominado `roota.raw-mixed.v1`, descrito mediante el archivo `manifest.json` que contiene los `offset_bytes`, `shape` y `dtype` de cada tensor, con tensores int8 descuantizados segun la formula `float32 = int8 * scale`.

No hay informacion disponible sobre el numero de tokens, la composicion del dataset de entrenamiento, si se aplico RLHF o DPO, ni sobre innovaciones tecnicas de decodificacion. Lo unico que se documenta como tecnica destacable es la cuantizacion hibrida (fp16 + int8 por tensor) y el postprocesado de tono en tiempo de ejecucion que diferencia a Kamarul de Katijah (mismos pesos, 4 semitonos mas grave).

## Capacidades

- Sintesis de voz (TTS) monotono a partir de texto malasio convertido previamente a fonemas por `phonemizer-ng -v ms`.
- Salida de audio a 22050 Hz en forma de onda.
- Voz única, masculina (Kamarul), derivada por desplazamiento de tono de la voz Katijah.
- Cobertura lingüística limitada exclusivamente al bahasa malasio (`ms`).
- No tiene soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un modelo exclusivamente generativo de audio.
- No procesa texto directamente: requiere el frontend fonemizador externo.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones malasias: el modelo convierte frases cortas en audio a 22,05 kHz con un footprint de menos de 1 MB de pesos, por lo que puede ejecutarse en CPU o en dispositivos con RAM limitada sin GPU.
- Audiolibros o resúmenes de noticias en bahasa malasio: el autor recomienda dividir el texto largo en frases, por lo que se usaría un pipeline que segmenta párrafos y encadena las síntesis de cada frase.
- Sistemas de accesibilidad para personas con discapacidad visual: generación de locuciones en tiempo real al leer interfaces o documentos en malasio, aprovechando la baja latencia ligada al reducido tamaño del modelo.
- Prototipado rápido de interfaces de voz en idioma local: al estar bajo licencia MIT y con pesos de 550 KB, es adecuado para experimentar en entornos de desarrollo sin infraestructura de GPU.
- Generación de avisos pregrabados de sistemas de megafonía o kioskos: frases estandarizadas (números y abreviaturas escritas como palabras) sintetizadas offline en el propio dispositivo.
- Integración en pipelines de CI/CD o pruebas automatizadas de apps de voz: la licencia MIT y el formato de pesos compacto permiten empaquetarlo como fixture en tests de audio de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra concreta; los pesos ocupan 550 383 bytes (unos 0,55 MB), por lo que la inferencia es viable en CPU y en dispositivos con muy poca memoria.
- GPU recomendadas: no disponible; por tamaño, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con cualquier GPU convencional (incluso integradas), así como en CPU. No se dispone de medidas específicas para RTX 4090, A100 o H100.
- Opciones de despliegue: runtime sanoTTS con el frontend `phonemizer-ng -v ms`, con pesos en formato `roota.raw-mixed.v1` y manifiesto de offsets/scales; los tags indican también `onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para modelos equivalentes en bahasa malasio. Como referencia del propio autor, el modelo base `csukuangfj/vits-piper-id_ID-news_tts-medium` (indonesio, familia Piper) es la fuente de la arquitectura y del entrenamiento; la diferencia es el idioma y el tamaño de pesos. El resto de detalles comparativos no disponible.

| Modelo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kapas Kamarul 0.1 (Suarify) | ms | 513 131 | no disponible | MIT | Hugging Face |
| csukuangfj/vits-piper-id_ID-news_tts-medium | id | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos TTS en malasio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Voz única y solo bahasa malasio; no soporta otros idiomas.
- Los números y abreviaturas deben escribirse como palabras antes de la síntesis.
- El texto largo debe dividirse en frases; no se especifica tolerancia a entradas largas.
- La calidad está limitada por el presupuesto de 513 131 parámetros; el propio autor señala que no alcanza naturalidad humana.
- Kamarul es una variante con desplazamiento de tono (-4 semitonos) de los pesos entrenados de Katijah, no un modelo reentrenado por separado.
- No hay garantía ni responsabilidad del proveedor sobre el modelo o sus salidas (se entrega "AS IS").
- Los pesos son MIT, pero las herramientas y el runtime tienen sus propias licencias, que deben revisarse para uso comercial.
- No se ha publicado información sobre sesgos fonéticos, prosodia o alucinaciones en la síntesis.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kapas-kamarul-0.1
- Modelo base: https://huggingface.co/csukuangfj/vits-piper-id_ID-news_tts-medium
- Librería: sanoTTS (sin enlace directo en la información disponible)
- Frontend de fonemas: `phonemizer-ng` (sin enlace directo en la información disponible)
