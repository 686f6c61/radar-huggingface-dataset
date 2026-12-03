# Suarify/kucing-tts-seri-0.2

## Resumen

Seri es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, un proyecto independiente. Se trata de un modelo extremadamente compacto: 3,65 millones de parámetros (unos 4M) y un fichero ONNX cuantizado de 8,06 MB, lo que lo sitúa en la categoría de TTS embebible y desplegable en navegador o dispositivos con recursos muy limitados. El objetivo declarado es ofrecer una voz femenina concreta (la voz "Eleanor" de Kitten TTS 2) clonada al malayo mediante conversión de voz con Chatterbox.

El modelo resuelve el problema de la síntesis de voz en malayo de bajo coste computacional. La arquitectura combina un front-end de texto a fonemas (G2P) propio del proyecto con un decodificador source-filter de tipo Paradee entrenado sobre objetivos de voz clonados. No incorpora pesos, código ni vectores de voz de Kitten TTS: solo se usó audio de referencia sintetizado a partir de un vector de voz Apache-2.0 como objetivo de entrenamiento, según aclara el autor.

La relevancia actual radica en su tamaño (menos de 9 MB en total con G2P, configuración y código de inferencia) y en su velocidad: aproximadamente 24 veces tiempo real en un solo hilo de CPU con ONNX Runtime y 4,4 veces en navegador vía WASM. La versión 0.2 corrige el grafo para ser compatible con WebGPU (sin operaciones en float64, límites de slice int64 acotados), manteniendo los pesos de la 0.1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter Paradee con front-end G2P propio (text-to-speech) |
| Parámetros totales | 3,65M (≈4M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, entrada por frase) |
| Tipos de cuantización | int8 (pesos) con constantes fp16 en `onnx/model_quantized.onnx` |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamaño del fichero ONNX | 8,06 MB |
| Tamaño total del repo | ≈8,7 MB (incluye G2P, config y código) |
| Descargas (Hugging Face) | 43 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas. El front-end de texto convierte la entrada en malayo a una representación fonética mediante un G2P desarrollado dentro del propio proyecto. Sobre esa representación actúa un decodificador source-filter de tipo Paradee, que genera la señal de audio a 24 kHz. La voz objetivo se obtuvo clonando la voz "Eleanor" de Kitten TTS 2 (vector `voices_en.npz["eleanor"][64]`) al malayo mediante conversión de voz con Chatterbox; el decodificador se entrenó sobre ese audio profesor clonado.

El autor subraya que no se redistribuyen pesos, código ni vectores de voz de Kitten TTS, y que el único elemento tomado de ese proyecto es el audio de referencia sintetizado a partir de un vector de voz Apache-2.0, usado como objetivo de entrenamiento. No se especifican en la información disponible el número de tokens de audio, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o ajuste preferencial (no aplicable habitualmente en TTS). La innovación técnica destacable es la compacidad extrema y la compatibilidad con WebGPU en la versión 0.2, junto con la velocidad de inferencia en CPU y WASM.

## Capacidades

- Síntesis de voz en malayo a partir de texto, con salida float32 a 24 kHz.
- Clonación de una voz femenina concreta (Eleanor de Kitten TTS 2) transferida al malayo.
- Front-end G2P propio para malayo, integrado en el paquete.
- Inferencia en CPU con ONNX Runtime (~24x tiempo real en un hilo).
- Inferencia en navegador mediante WASM (~4,4x tiempo real).
- Grafo compatible con WebGPU (sin operaciones float64, límites de slice int64 acotados).
- API Python sencilla (`Seri("onnx/model_quantized.onnx")` o `Seri.from_pretrained(...)`) y script `infer.py`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de contenido en malayo en aplicaciones móviles: el modelo cabe en 8,06 MB y funciona en CPU, por lo que puede empaquetarse dentro de una app sin depender de servicios en la nube.
- Síntesis de voz en el navegador: la inferencia WASM a ~4,4x tiempo real permite generar audio en cliente para lectores de artículos, accesibilidad o asistentes web sin enviar texto a un servidor.
- Sistemas de accesibilidad para hablantes de malayo: conversión de texto a voz para lectores de pantalla y interfaces de usuario con requisitos mínimos de hardware.
- Respuestas de voz en asistentes conversacionales de bajo consumo: integración como módulo TTS en pipelines donde el ASR y el LLM ya consumen los recursos principales.
- Generación de audiolibros o boletines en malayo por lotes: el rendimiento de ~24x tiempo real en un solo hilo de CPU permite procesar grandes volúmenes de texto con hardware modesto.
- Pruebas de concepto y demos interactivas: el Gradio Space y el tamaño reducido facilitan prototipado rápido de interfaces de voz en malayo.
- Investigación en TTS de bajos recursos: sirve como referencia reproducible de un pipeline G2P + decodificador source-filter entrenado con conversión de voz.

## Benchmarks y rendimiento

Evaluación con Whisper large-v3 sobre 40 frases en malayo reservadas (no usadas en entrenamiento), métrica CER:

| Modelo | CER medio | CER mediana |
|---|---|---|
| Seri 0.2 (estudiante) | 8,43% | 4,0% |
| Profesor (referencia Chatterbox) | 11,64% | 4,85% |

Velocidad declarada por el autor:

| Entorno | Velocidad |
|---|---|
| CPU, un hilo, ONNX Runtime | ~24x tiempo real |
| Navegador, WASM | ~4,4x tiempo real |

El autor advierte que se trata de CER (no WER) y que la transcripción con Whisper es un proxy imperfecto de la percepción humana. No se han publicado resultados de benchmarks adicionales (MOS, similitud de hablante, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 8,06 MB, por lo que la huella de memoria es mínima y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y navegador. Cualquier GPU compatible con ONNX Runtime serviría, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; también en navegador vía WASM/WebGPU.
- Opciones de despliegue: ONNX Runtime (CPU), WASM en navegador, WebGPU (versión 0.2), API Python del paquete `kucing`, script `infer.py` y Gradio Space.
- Latencia y throughput: ~24x tiempo real en un hilo de CPU y ~4,4x en WASM; no se proporcionan cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Seri 0.2 (Suarify) | 3,65M | malayo | ONNX int8 | Apache-2.0 | ~8,06 MB, CPU/WASM, CER 8,43% |
| Kitten TTS 2 (Eleanor) | no disponible | inglés (pico-en) | no disponible | Apache-2.0 | Fuente del vector de voz de referencia; no redistribuido |
| Chatterbox (profesor) | no disponible | multilingüe | no disponible | no disponible | Usado para clonación de voz; CER profesor 11,64% |

No se dispone de datos suficientes sobre otros modelos TTS en malayo para establecer una comparativa cuantitativa fiable; los datos de Kitten TTS 2 y Chatterbox se limitan a su papel en el pipeline de entrenamiento descrito por el autor.

## Limitaciones y advertencias

- Modelo monolingüe: solo malayo (ms); no se documenta soporte de otros idiomas.
- Voz única: reproduce una sola voz femenina clonada; no hay control de hablante ni de emoción documentado.
- Evaluación limitada: solo 40 frases de test y métrica CER con Whisper large-v3; no hay MOS ni evaluación perceptual humana.
- Riesgo de errores de pronunciación en palabras fuera del dominio del G2P (nombres propios, siglas, préstamos no asimilados).
- El autor aclara que no es un producto oficial de Kitten TTS ni está afiliado a sus autores; "Kitten TTS" y los nombres de voz se usan solo como atribución factual.
- Licencia Apache-2.0: permite uso comercial con atribución, pero no concede derechos sobre marcas de terceros.
- La versión 0.2 mantiene los pesos de la 0.1 y solo modifica el grafo para WebGPU; conviene fijar la versión en producción.
- Repositorio con muy poca tracción (43 descargas, 0 likes) y creado recientemente; madurez y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-0.2
- Demo Gradio Space: https://huggingface.co/spaces/Suarify/kucing-tts-seri-0.2
