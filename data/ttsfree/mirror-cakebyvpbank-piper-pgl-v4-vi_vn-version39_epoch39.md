# ttsfree/mirror-cakebyvpbank-piper-pgl-v4-vi_vn-version39_epoch39

## Resumen

`ttsfree/mirror-cakebyvpbank-piper-pgl-v4-vi_vn-version39_epoch39` es un espejo no modificado de los ficheros de inferencia del modelo de síntesis de voz `CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39`, un TTS multihablante en vietnamita construido sobre Piper (VITS) y exportado a ONNX. El espejo lo mantiene el proyecto TTSFree4U para garantizar que las voces sigan funcionando si el repositorio original se mueve o desaparece; no añade licencia nueva ni cambia los pesos.

El modelo original ofrece cinco voces vietnamitas (cuatro femeninas y una masculina), con una frecuencia de muestreo de 22 050 Hz y un backend de fonemas basado en eSpeak-NG (`vi`). Está pensado para ejecutarse en CPU y dispositivos de borde, con una huella de aproximadamente 77 millones de parámetros y un ONNX de unos 77 MB (el repositorio espejo ocupa 0,1 GB).

Su relevancia actual es acotada pero práctica: es un modelo de TTS ligero, multihablante y con licencia MIT, verificado por SHA-256 contra el origen (revisión `8ea50134bea762f6a1faac671e1a33c41871289c`), lo que permite auditar integridad y trazabilidad antes de integrarlo en un pipeline de voz en producción. No es un modelo de lenguaje: no genera texto, razonamiento ni código, y no dispone de ventana de contexto ni de cuantizaciones alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (~77 M parámetros) sobre Piper, con Pre-LayerNorm en el `TextEncoder` y activación Snake en los ResBlocks del generador |
| Parametros totales | ~77 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto a voz; no gestiona contexto conversacional) |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen en ONNX de precisión estándar; no se documentan variantes cuantizadas) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | MIT (pesos); el fonemizador eSpeak-NG es GPL-3.0-or-later |
| Formato de pesos | ONNX (`vi_VN-csa-voice-piper-v3-medium.onnx`, 77 100 991 bytes) más configuración `vi_VN-csa-voice-piper-v3-medium.onnx.json` (4917 bytes) |
| Hablantes | 5 (4 femeninas, 1 masculina) |
| Frecuencia de muestreo | 22 050 Hz |
| Backend de fonemas | eSpeak-NG (`vi`) |
| Configuración de Piper | v1.3.0 |
| Runtime objetivo | CPU / dispositivos de borde con `piper-tts` u `onnxruntime` |
| Repositorio | 0,1 GB; descargas 0; likes 0 (a fecha de consulta) |

## Arquitectura y entrenamiento

El modelo se basa en VITS con dos modificaciones respecto a la versión estándar de Piper: Pre-LayerNorm en el `TextEncoder`, para reducir la inestabilidad de gradientes frente a post-norm, y activación Snake `x + (1/α)·sin²(αx)` en los ResBlocks del generador, que introduce un sesgo armónico aprendible para voz periódica y tonal. Ambas modificaciones están integradas en el grafo ONNX exportado, de modo que los clientes estándar de `piper-tts` y `onnxruntime` infieren sin compilaciones personalizadas. Reentrenar requiere el fork `OHF-Voice/piper1-gpl`.

Según la model card del origen, el entrenamiento empleó 260 189 enunciados sintéticos verificados por ASR, equivalentes a 257 horas, distribuidos entre cinco hablantes. Cada clip se destila de un profesor de clonación de voz y se verifica mediante una pasada de ida y vuelta de ASR antes de entrar en el conjunto de entrenamiento. La tabla de embeddings de hablante `emb_g` se amplió de `(4, 512)` a `(5, 512)`: las filas existentes se conservaron y la nueva se inicializó cerca de la media de las filas entrenadas en lugar de con `N(0,1)`. No se documenta el uso de RLHF, DPO ni técnicas de alineación, que no aplican a este tipo de modelo.

## Capacidades

- Síntesis de voz en vietnamita con cinco voces: `femalenorth-01` (Ngọc Lan, por defecto), `femalenorth-02` (Minh Anh), `malenorth-01` (Quang Huy), `femalenorth-03` (Thu Hà) y `femalesouth-01` (Yến Nhi).
- Salida de audio a 22 050 Hz, adecuada para voz hablada y locución.
- Inferencia en CPU y dispositivos de borde mediante ONNX, sin necesidad de GPU.
- Conversión de texto a fonemas en vietnamita con eSpeak-NG (`vi`).
- Registros diferenciados por voz: general, cobros (registro firme), soporte al cliente y marketing.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling ni ejecución de agentes.
- No dispone de modo de razonamiento ni de capacidades de audio de entrada (no es ASR).
- No es multilingüe: el único idioma documentado es el vietnamita.

## Casos de uso

- Atención al cliente automatizada en vietnamita: la voz `femalenorth-03` (Thu Hà) está etiquetada para soporte, de modo que un IVR o chatbot puede convertir respuestas de texto en audio con un timbre adecuado al canal y una latencia baja al ejecutarse en CPU.
- Avisos y notificaciones de cobro: la voz `femalenorth-02` (Minh Anh) está pensada para un registro firme, útil en recordatorios de pago y comunicaciones transaccionales donde se requiere una entonación neutra y consistente.
- Locución de marketing y contenidos: la voz `femalesouth-01` (Yến Nhi), añadida en la versión 3, cubre el acento del sur y permite generar cuñas, vídeos cortos o mensajes promocionales sin contratar grabación.
- Lectura de textos largos y accesibilidad: el modelo puede narrar artículos, documentación o avisos para usuarios con discapacidad visual, con la ventaja de ejecutarse localmente y sin coste por carácter.
- Integración en dispositivos de borde: al ser un ONNX de unos 77 MB ejecutable con `onnxruntime`, encaja en altavoces inteligentes, quioscos o terminales de punto de venta sin conexión a la nube, reduciendo la exposición de datos.
- Evaluación y sustitución de proveedores de TTS: el espejo verificado por SHA-256 permite auditar la integridad de los pesos frente al origen y montar un piloto de TTS propio con licencia MIT antes de comprometerse con un servicio gestionado.
- Generación de material de formación en vietnamita: convertir guiones de cursos o procedimientos internos en audio multihablante para plataformas de e-learning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas objetivas como MOS, CMOS, WER de inteligibilidad ni comparativas numéricas con otros sistemas TTS.

## Requisitos de hardware

- VRAM: no aplica en el caso base; el modelo está orientado a ejecución en CPU.
- Memoria en CPU: aproximadamente 0,1 GB de pesos en disco (77 MB para el ONNX) más el overhead del runtime y de eSpeak-NG; el consumo en RAM esperado está en el orden de unos cientos de MB, aunque no se documenta cifra exacta.
- GPU: no se recomienda ninguna en concreto; el modelo no está pensado para aceleración GPU y la model card no publica requisitos ni configuraciones de referencia.
- GPU de consumo: el modelo cabe sobradamente en cualquier GPU de consumo, pero el caso de uso declarado es CPU y dispositivos de borde, por lo que no se justifica su uso.
- Opciones de despliegue: `piper-tts` y `onnxruntime` son los clientes documentados. No se mencionan vLLM, Text Generation Inference, Ollama ni llama.cpp, que no son aplicables a un modelo de TTS en ONNX.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (Piper v3, CakeByVPBank) | TTS VITS multihablante (5 voces) | ~77 M | Vietnamita | ONNX | MIT | Hugging Face (espejo) |
| `CakeByVPBank/piper-v2-vietnamese-4speakers` | TTS VITS multihablante (4 voces) | ~77 M (no documentado) | Vietnamita | ONNX | no disponible | Hugging Face |
| Kokoro-Vietnamese-Lite | TTS | no disponible | Vietnamita | no disponible | Apache-2.0 | Referenciado en las notas de licencia del espejo |
| ViPocket-TTS v2.1 | TTS | no disponible | Vietnamita | no disponible | CC BY-NC 4.0 | Referenciado en las notas de licencia del espejo |

La comparativa se limita a los modelos citados en la información disponible; no se han publicado datos de rendimiento para ninguno de ellos en este material, por lo que no es posible ordenarlos por calidad subjetiva.

## Limitaciones y advertencias

- Sesgos: las voces son en su mayoría del norte de Vietnam (cuatro de cinco); solo una representa el sur, lo que puede sesgar la percepción regional de la voz. No se documenta la diversidad de edad ni de estilos.
- Alucinación: en TTS el riesgo se manifiesta como pronunciación incorrecta o prosodia atípica ante texto fuera de dominio, abreviaturas, números, siglas o préstamos no vietnamitas; no se documenta ningún mecanismo de mitigación.
- Entrenamiento sobre datos sintéticos: los 260 189 enunciados son sintéticos y destilados de un profesor de clonación de voz; los derechos sobre la procedencia del profesor no están documentados, lo que introduce un riesgo de trazabilidad en un uso comercial amplio.
- Dependencia de eSpeak-NG: el fonemizador es GPL-3.0-or-later, por lo que un contexto en el que se distribuya el modelo junto con eSpeak-NG debe revisarse por cumplimiento de la GPL, aunque los pesos sean MIT.
- Licencia MIT en los pesos: permite uso comercial sin restricciones en los pesos, pero el espejo recuerda que los derechos permanecen en los autores originales y que el espejo no añade licencia nueva.
- Ambigüedad del nombre del repositorio: el ID del espejo dice `pgl-v4` y `version39_epoch39`, mientras que el README del origen se titula "Piper v3"; conviene verificar la versión real antes de fijar una dependencia.
- Repositorio sin adopción: 0 descargas y 0 likes en el momento de la consulta; la comunidad de usuarios es nula y no hay un historial de mantenimiento del espejo.
- Versión fijada: el espejo apunta a una revisión concreta del origen (`8ea50134bea762f6a1faac671e1a33c41871289c`); no incorporará correcciones futuras del repositorio original.
- Mantenimiento: el proyecto de origen presume de ser "production-grade", pero no se publican métricas, tests ni reportes de errores que respalden esa afirmación.

## Enlaces

- Hugging Face (espejo): https://huggingface.co/ttsfree/mirror-cakebyvpbank-piper-pgl-v4-vi_vn-version39_epoch39
- Origen: https://huggingface.co/CakeByVPBank/piper-pgl-v4-vi_VN-version39_epoch39
- Modelo predecesor: https://huggingface.co/CakeByVPBank/piper-v2-vietnamese-4speakers
- Fork de entrenamiento: https://github.com/OHF-Voice/piper1-gpl
- Base de voces Piper: https://huggingface.co/rhasspy/piper-voices
- Servicio que consume el espejo: https://ttsfree4u.vercel.app
