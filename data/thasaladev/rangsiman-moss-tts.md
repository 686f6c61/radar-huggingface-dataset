# thasaladev/rangsiman-moss-tts

## Resumen

Rangsiman MOSS TTS es un proyecto de síntesis de voz (text-to-speech) ligero, desarrollado por el usuario thasaladev, cuyo objetivo es ofrecer TTS para tailandés como idioma principal, con soporte secundario de inglés y árabe, incluyendo frases tailandesas que incorporan palabras en inglés o árabe (code-switching). El modelo se distribuye como un único grafo ONNX (opset 17) que se ejecuta sobre ONNX Runtime en CPU nativa, navegador web (WASM y WebGPU), Android, iOS y escritorio. Es un proyecto hermano de Rangsiman TTS y no está afiliado a OpenMOSS.

El modelo se construye mediante destilación desde un modelo profesor, MOSS-TTS-Local-Transformer-v1.5 (Apache-2.0), hacia un estudiante no autorregresivo de la familia VITS con seis voces predefinidas. En el momento de redactar esta ficha, el autor indica explícitamente que el modelo está en desarrollo y que no hay pesos publicados: las cifras marcadas como objetivo son metas de diseño, no mediciones sobre un modelo entrenado.

La relevancia del proyecto radica en su enfoque de despliegue: un único grafo ONNX de tamaño reducido (del orden de 24 a 47 MB según el build) pensado para inferencia en el navegador y en dispositivos móviles, con un frontend específico para segmentación y verbalización del tailandés. No obstante, al no existir pesos liberados ni evaluación publicada, su utilidad práctica es todavía prospectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante no autorregresivo de la familia VITS (codificador de texto con embedding de idioma por token, predictor de duración, flujo normalizador, decodificador HiFi-GAN + iSTFT); exportado como grafo ONNX opset 17 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; entrada de texto token a token, sin ventana declarada) |
| Tipos de cuantizacion | int8 (CPU nativa), int8 con cómputo en float (WASM), fp16 (WebGPU/GPU) |
| Idiomas soportados | tailandés (principal), inglés, árabe; admite code-switching th/en/ar |
| Licencia | no disponible (pendiente de auditoría de dependencias según el autor) |
| Formato de pesos | ONNX (`model.int8.onnx`, `model.w8.onnx`, `model.fp16.onnx`) |

## Arquitectura y entrenamiento

El estudiante es un modelo TTS no autorregresivo de la familia VITS. El codificador de texto incorpora un embedding de idioma por token, seguido de un predictor de duración, un flujo normalizador y un decodificador HiFi-GAN combinado con iSTFT. Dispone de una tabla de hablantes de seis entradas seleccionables mediante `speaker_id`, sin capacidad de clonación de voz (no acepta audio de referencia). La salida es audio mono a 24 kHz.

El entrenamiento se plantea por destilación desde MOSS-TTS-Local-Transformer-v1.5 como profesor. Los datos proceden de la colección de frases CC0 de Common Voice y de plantillas escritas por el proyecto para números, fechas y code-switching, leídas por el profesor en las seis voces. Cada clip se transcribe con Whisper y se conserva solo si coincide con el texto. El frontend incluye segmentación de palabras en tailandés (PyThaiNLP newmm), verbalización de números, fechas, divisas y abreviaturas para th/en/ar, y asignación de identificadores de idioma por token. No se documentan detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en tailandés, inglés y árabe, con salida mono a 24 kHz.
- Manejo de code-switching: frases en tailandés que contienen palabras o segmentos en inglés o árabe, con identificador de idioma por token.
- Verbalización de números, fechas, divisas y abreviaturas en los tres idiomas mediante el frontend.
- Segmentación de palabras en tailandés con PyThaiNLP newmm.
- Seis voces predefinidas (tres femeninas y tres masculinas) seleccionables por `speaker_id`.
- Control de velocidad mediante `length_scale` (velocidad = 1 / length_scale) y de ruido mediante `noise_scale`.
- Ejecución multiplataforma sobre ONNX Runtime: CPU nativa, navegador (WASM/WebGPU), Android, iOS y escritorio.
- No dispone de clonación de voz ni de entrada de audio de referencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Lectura de contenido web en tailandés: el build WASM permite ejecutar el modelo íntegramente en el navegador para leer artículos o interfaces sin enviar texto a un servidor, lo que resulta adecuado por su tamaño reducido y su funcionamiento en ONNX Runtime Web.
- Aplicaciones móviles de accesibilidad: integración del build int8 en Android o iOS para convertir texto en voz en dispositivos con recursos limitados, aprovechando el tamaño objetivo de unos 29 MB.
- Asistentes de voz con mezcla de idiomas: el embedding de idioma por token y la verbalización multilingüe permiten leer frases tailandesas con términos técnicos en inglés o nombres en árabe sin cambiar de voz.
- Lectura de noticias y boletines: la voz `phupha` (masculina, grave, estilo locutor de noticias) y la verbalización de fechas y números encajan con la locución de titulares y datos.
- Sistemas de anuncios y avisos automatizados: verbalización de números, divisas y abreviaturas para generar avisos hablados en tailandés en entornos como transporte o comercio.
- Prototipado de interfaces de voz sin GPU: al ejecutarse en CPU y en WASM, permite iterar en el diseño de experiencias de voz en entornos de desarrollo sin aceleradores dedicados.
- Aplicaciones offline de lectura de documentos: el grafo ONNX único facilita el despliegue en escritorio sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la evaluación está pendiente del entrenamiento y que se reportarán CER con Whisper por idioma y voz, notas de escucha tipo MOS, RTF y RAM máxima en CPU, WASM y móvil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU, por lo que no requiere VRAM en los builds int8 y WASM.
- GPU recomendadas: no se especifican; el build fp16 está pensado para WebGPU y GPU en general, sin modelos concretos indicados.
- Cabe en GPU de consumo: previsiblemente sí en cualquier GPU con soporte WebGPU para el build fp16 (unos 47 MB objetivo), aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime en CPU nativa (Python, Android, iOS, escritorio), ONNX Runtime Web con WASM o WebGPU en navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el autor los incluirá (RTF y RAM máxima) tras el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Rangsiman MOSS TTS | no disponible | no disponible | th, en, ar | no disponible (pendiente de auditoría) | ONNX | En desarrollo, sin pesos publicados |
| MOSS-TTS-Local-Transformer-v1.5 (profesor) | no disponible en la informacion | no disponible | 31 idiomas, incl. tailandés | Apache-2.0 | no disponible | Publicado |
| Rangsiman TTS (proyecto hermano) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible | Proyecto relacionado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Estado en desarrollo: no hay pesos publicados; las cifras de tamaño y comportamiento son objetivos de diseño, no mediciones.
- Licencia sin decidir: el autor condiciona la licencia a una auditoría de dependencias y advierte explícitamente de no afirmar uso comercial sin restricciones antes de verificarla. No debe asumirse uso comercial permitido.
- Sin clonación de voz: el modelo no acepta audio de referencia; solo ofrece seis voces predefinidas.
- Voces sintéticas: las seis voces se diseñaron a partir de descripciones de texto con MOSS-VoiceGenerator; no se grabó ni clonó la voz de ninguna persona real.
- Pronunciación: los nombres propios tailandeses largos o poco frecuentes pueden pronunciarse mal.
- Uso previsto: no debe emplearse para suplantar a personas reales ni para engañar.
- Idiomas: el soporte de inglés y árabe es secundario y está orientado al code-switching dentro de frases tailandesas; no se documenta su calidad como idiomas principales.
- Sin evaluación publicada: no hay CER, MOS ni RTF medidos, por lo que no es posible valorar la calidad real en producción.
- Proyecto comunitario no afiliado a OpenMOSS.

## Enlaces

- Hugging Face: https://huggingface.co/thasaladev/rangsiman-moss-tts
- Proyecto hermano Rangsiman TTS: https://thasala-dev.github.io/rangsiman-tts/
- Modelo profesor MOSS-TTS-Local-Transformer-v1.5: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5
- Generador de voces MOSS-VoiceGenerator: https://huggingface.co/OpenMOSS-Team/MOSS-VoiceGenerator
