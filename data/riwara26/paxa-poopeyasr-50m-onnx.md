# Riwara26/paxa-poopeyasr-50m-onnx

## Resumen

Paxa PoopeyASR-50M — ONNX (int8 / int4) es una conversión no oficial al formato ONNX del modelo de reconocimiento automático del habla Paxa PoopeyASR-50M, desarrollado por Paxa Labs. El modelo original es un reconocedor de voz a nivel de sílaba diseñado específicamente para tailandés e inglés, y esta versión lo empaqueta en dos grafos ONNX optimizados para ejecutarse en el navegador mediante onnxruntime-web y WebAssembly, así como en Node.js a través del paquete npm `asr-thai-js`.

La relevancia de esta ficha radica en que demuestra un patrón de despliegue de ASR en el borde (edge computing y navegador) con un modelo de solo 50 millones de parámetros, cuantizado a int8 e int4, lo que permite inferencia local sin GPU y sin enviar audio a servidores externos. El repositorio ocupa aproximadamente 0,1 GB y separa el procesamiento en dos etapas: extracción de características mel y codificador de tramas en `paxa.frames.onnx`, y codificador de sílabas con decodificador CTC en `paxa.read.onnx`.

La conversión no implica reentrenamiento ni ajuste fino; se limita a exportar los pesos del modelo original y aplicar cuantización. La licencia es CC BY-SA 4.0, heredada del modelo base, y el autor de la conversión declara no estar afiliado a Paxa Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR con codificador de tramas y codificador de silabas, decodificacion CTC (basada en el modelo original Paxa PoopeyASR-50M) |
| Parametros totales | 50M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en tramas de 400 muestras a 16 kHz) |
| Tipos de cuantizacion | int8 (recomendada) e int4 (pesos MatMulNBits, block size 32, simetrica) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (dos grafos: `paxa.frames.onnx` y `paxa.read.onnx`, mas `paxa.json` con tabla de caracteres y constantes de decodificacion) |

## Arquitectura y entrenamiento

El modelo original es un reconocedor de voz a nivel de sílaba. La conversión ONNX divide el pipeline en dos grafos: `paxa.frames.onnx` contiene la extracción de características mel, el codificador de tramas y la cabeza de frontera de sílabas (denominada "cut"); `paxa.read.onnx` contiene el codificador de sílabas y el decodificador CTC de caracteres. El pooling de sílabas, la construcción de slots e índices y la decodificación CTC voraz se realizan fuera de los grafos, en la librería `asr-thai-js`.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Lo que sí se especifica es que la conversión no incluye reentrenamiento ni ajuste fino: se exportó el modelo PyTorch a ONNX y se aplicó cuantización. Para int8 se conservaron los pesos int8 por canal del modelo original con `DequantizeLinear` en los pesos de MatMul; para int4 se usó cuantización weight-only `MatMulNBits` con block size 32 y simetría, partiendo de la exportación fp32.

## Capacidades

- Reconocimiento automático del habla (ASR) para tailandés e inglés.
- Procesamiento a nivel de sílaba, con una cabeza dedicada a detectar fronteras de sílaba.
- Decodificación CTC de caracteres a texto.
- Ejecución en navegador mediante onnxruntime-web y WebAssembly.
- Ejecución en Node.js mediante onnxruntime-node y el paquete `asr-thai-js`.
- Inferencia local sin GPU, apta para entornos con recursos limitados.
- Entrada de audio en crudo: muestras mono a 16 kHz cortadas en tramas de 400 muestras.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de voz en el navegador: integración de `asr-thai-js` con onnxruntime-web permite dictado o subtitulado en tiempo real sin enviar audio a un servidor, adecuado para aplicaciones de privacidad estricta.
- Asistentes de voz para tailandés en aplicaciones web: el modelo reconoce tailandés e inglés, lo que sirve para interfaces de búsqueda por voz o comandos en sitios dirigidos a usuarios tailandeses.
- Subtitulado de reuniones o clases en Node.js: un servicio backend ligero puede procesar audio con onnxruntime-node y generar transcripciones sin depender de APIs externas.
- Prototipado rápido de pipelines ASR: el tamaño reducido (21,6 MB + 36,1 MB en int8) facilita incluir el modelo en repositorios, contenedores o extensiones de navegador.
- Aplicaciones de accesibilidad: dictado por voz en herramientas web para usuarios con dificultades de tecleo, con inferencia local que reduce la latencia.
- Filtrado y enrutamiento por voz en el borde: transcripción ligera para clasificar comandos o intenciones en dispositivos con poca memoria, usando la variante int4 cuando el espacio es crítico.
- Investigación en ASR de bajos recursos: base para experimentos con modelos de 50M en tailandés, comparando precisiones int8 frente a int4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta una comparación de precisión frente al modelo PyTorch int8 original sobre 60 clips:

| Variante | Coincidencia de texto exacta (60 clips) |
|---|---|
| ONNX int8 | 58 / 60 |
| ONNX int4 | 49 / 60 |

La model card señala que int4 pierde precisión en nombres propios, como nombres de productos y fondos.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecución en CPU; el modelo está pensado para inferencia en CPU y navegador. En GPU, el peso int8 ocupa aproximadamente 58 MB y el int4 unos 39 MB, por lo que la VRAM necesaria es mínima.
- GPU recomendadas: no se especifican; el despliegue objetivo es CPU mediante onnxruntime-web (WebAssembly) y onnxruntime-node.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU, dado el tamaño reducido del repositorio (0,1 GB).
- Opciones de despliegue: onnxruntime-web, onnxruntime-node, paquete npm `asr-thai-js`, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia de categoría, el modelo compite con otros ASR ligeros multilingües (por ejemplo, variantes pequeñas de Whisper), pero no se aportan cifras que permitan una comparación rigurosa de parámetros, contexto, rendimiento o licencia.

| Modelo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| Paxa PoopeyASR-50M ONNX (este) | 50M | th, en | CC BY-SA 4.0 | ONNX int8/int4 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Paxa Labs; la responsabilidad del uso recae en el usuario.
- Solo cubre tailandés e inglés; no se documenta soporte para otros idiomas.
- La cuantización int4 reduce la precisión en nombres propios (productos, fondos) según la comparación sobre 60 clips.
- No se han publicado métricas de error (WER/CER) ni benchmarks estandar, por lo que el rendimiento real en producción es incierto.
- Riesgo de alucinación y errores de transcripción inherente a los modelos CTC, especialmente en audio ruidoso o con acentos no vistos.
- La licencia CC BY-SA 4.0 exige compartir las obras derivadas bajo la misma licencia y atribuir al autor original; conviene revisar las implicaciones para uso comercial.
- El preprocesamiento y postprocesamiento exactos dependen de `asr-thai-js`; la model card remite a su código fuente para los detalles.
- No se documentan sesgos específicos, pero al ser un modelo entrenado principalmente para tailandés e inglés, puede tener un rendimiento desigual entre variedades dialectales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riwara26/paxa-poopeyasr-50m-onnx
- Modelo base: https://huggingface.co/paxalabs/paxa-poopeyasr-50m
- Paxa Labs: https://paxalabs.com/
- Paper (arXiv): https://arxiv.org/abs/2612.05198
- Paquete npm: https://www.npmjs.com/package/asr-thai-js
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
