# readmeout/Kokoro-82M-ExecuTorch

## Resumen

Kokoro-82M-ExecuTorch es una exportación cuantizada en int8 del modelo de síntesis de voz Kokoro-82M de hexgrad, preparada por el usuario readmeout para su uso en la aplicación móvil Read Me Out mediante la librería react-native-executorch (versión 0.11). El modelo se distribuye como dos programas ExecuTorch (`.pte`) que la librería carga de forma conjunta: un predictor de duración y un sintetizador, ambos con método `forward` y esquema embebido (`get_model_schema`).

La propuesta resuelve la inferencia de texto a voz en dispositivos móviles con recursos limitados: al compilar el modelo con ExecuTorch 1.4.1 y el backend XNNPACK en cuantización dinámica int8, se reduce el peso a unos 148,5 MB en total (37,8 MB + 110,7 MB) y se alcanza un factor de tiempo real de 0,47-0,51 en un Galaxy S21 (Exynos 2100), frente a aproximadamente 1,25 del export en fp32. Es relevante porque demuestra que un TTS de calidad aceptable puede ejecutarse íntegramente en el dispositivo sin depender de la nube.

El modelo base Kokoro-82M tiene 82 millones de parámetros y está orientado exclusivamente al inglés (`en`). La exportación mantiene la licencia Apache-2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: duration predictor + synthesizer (vocoder), exportado a ExecuTorch |
| Parametros totales | 82 M (modelo base Kokoro-82M); pesos exportados int8: 37,8 MB + 110,7 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de síntesis, no de contexto textual) |
| Tipos de cuantizacion | int8 dinámico (XNNPACK qd8) en pesos lineales y convolucionales, round to nearest; `conv_post` y predictor F0/energía en fp32 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (dos programas: `duration_predictor.pte` y `synthesizer.pte`) |

## Arquitectura y entrenamiento

La exportación parte de Kokoro-82M (revisión `f3ff3571791e39611d31c381e3a41a3af07b4987` de hexgrad) y se estructura en dos programas ExecuTorch: un `duration_predictor` de 37,8 MB y un `synthesizer` de 110,7 MB, ambos con método `forward` y `get_model_schema` embebido. La cuantización aplicada es int8 dinámica (XNNPACK qd8) sobre pesos de capas lineales y convolucionales, con redondeo al más cercano. El predictor de F0/energía y la capa final `conv_post` del vocoder se mantienen en fp32 (aproximadamente el 1,5 % de las multiplicaciones-acumulaciones), porque `conv_post` alimenta una función exponencial donde el redondeo int8 producía siseo audible.

La exportación se realizó con `tools/model-export` del repositorio Read Me Out, construido sobre la exportación Apache-2.0 de FUTO (`lee-futo/Kokoro-82M-executorch`). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Predictor de duración de fonemas integrado como programa separado.
- Vocoder con ruido determinista: el ruido del vocoder es un buffer fijo de un segundo, por lo que la salida es determinista.
- Integración con react-native-executorch 0.11 mediante la configuración Kokoro de la librería, sustituyendo `modelPaths`; el fonemizador y las voces son los propios de la librería (`models.textToSpeech.KOKORO.EN_US`).
- Ejecución en dispositivo con backend XNNPACK (ExecuTorch 1.4.1).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo específico de TTS.

## Casos de uso

- Lectura en voz alta en aplicaciones móviles: el modelo se integra en react-native-executorch y permite narrar texto en el dispositivo con un factor de tiempo real de 0,47-0,51 en un Galaxy S21, sin conexión a red.
- Asistentes de accesibilidad: conversión de texto a voz para usuarios con discapacidad visual en apps React Native, con latencia de primer audio de aproximadamente 1,2 s cuando el primer fragmento es una cláusula corta.
- Audiolibros y contenido largo en local: el bajo consumo de memoria (unos 1,1 GB de pico) y la naturaleza determinista de la salida facilitan la generación reproducible de narraciones por capítulos.
- Notificaciones y avisos por voz: el tamaño reducido (148,5 MB en total) permite empaquetar el modelo en la app y sintetizar mensajes cortos sin coste de servidor.
- Prototipado de interfaces conversacionales: útil para equipos que quieren evaluar TTS en React Native antes de pasar a un servicio en la nube.
- Generación de voz en entornos sin conectividad: aplicaciones de campo, transporte o zonas con red intermitente donde la síntesis local evita depender de APIs externas.
- Pruebas de regresión de audio: la salida determinista y la fidelidad medida frente a fp32 (distancias de duración de 0,02 frames y 0,97 dB de log-mel) permiten usar el modelo como referencia en pipelines de test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de fidelidad y rendimiento de la exportación, que se resumen a continuación:

| Metrica | Valor |
|---|---|
| Diferencia de duración frente a fp32 | 0,02 frames de media |
| Distancia log-mel del sintetizador frente a fp32 | 0,97 dB (fp32 contra sí mismo con otro ruido: 0,43 dB) |
| Test de escucha a ciegas | sin ruido audible |
| Factor de tiempo real (Galaxy S21, Exynos 2100) | 0,47-0,51 (export fp32: ~1,25) |
| Latencia de primer audio | ~1,2 s con cláusula corta como primer fragmento |
| Memoria pico | ~1,1 GB |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,1 GB de memoria pico en el dispositivo probado (Galaxy S21).
- GPU recomendadas: no se especifican GPU de escritorio; el backend es XNNPACK sobre CPU de móvil. El dispositivo de referencia es un Galaxy S21 con Exynos 2100.
- Cabe en hardware móvil de gama alta de 2021 en adelante; no hay datos sobre gamas medias o bajas.
- Opciones de despliegue: ExecuTorch 1.4.1 con backend XNNPACK, integrado mediante react-native-executorch 0.11. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato).
- Latencia y throughput: factor de tiempo real de 0,47-0,51 y primer audio en ~1,2 s en el dispositivo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M-ExecuTorch (int8) | 82 M (base) | no disponible | RTF 0,47-0,51 en Galaxy S21; log-mel 0,97 dB vs fp32 | Apache-2.0 | Hugging Face (readmeout) |
| hexgrad/Kokoro-82M | 82 M | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (hexgrad) |
| lee-futo/Kokoro-82M-executorch | 82 M (base) | no disponible | no disponible en la información proporcionada | Apache-2.0 | Hugging Face (lee-futo) |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks frente a otros sistemas TTS.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no hay soporte multilingüe.
- La cuantización int8 introduce una distancia log-mel de 0,97 dB frente a fp32; aunque el test de escucha a ciegas no detectó ruido audible, existe una degradación medible.
- El predictor de F0/energía y `conv_post` deben permanecer en fp32; recuantizarlos provocó siseo audible, por lo que no conviene modificar esa configuración sin validación auditiva.
- La salida es determinista gracias al buffer de ruido fijo de un segundo; si se necesita variabilidad en la voz, habría que modificar el pipeline.
- El modelo está pensado para react-native-executorch 0.11 y su configuración Kokoro; el fonemizador y las voces provienen de la librería, no del repositorio.
- No se han publicado datos sobre sesgos, tasas de alucinación (no aplica en TTS) ni comportamiento en otros dispositivos distintos del Galaxy S21.
- Aunque la licencia Apache-2.0 permite uso comercial, deben revisarse los archivos `LICENSE` y `NOTICE` del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/readmeout/Kokoro-82M-ExecuTorch
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Exportación de referencia de FUTO: https://huggingface.co/lee-futo/Kokoro-82M-executorch
- Librería react-native-executorch: https://www.npmjs.com/package/react-native-executorch
