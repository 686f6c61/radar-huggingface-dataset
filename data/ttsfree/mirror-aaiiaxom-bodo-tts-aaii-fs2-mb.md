# ttsfree/mirror-aaiiaxom-bodo-tts-aaii-fs2-mb

## Resumen

`ttsfree/mirror-aaiiaxom-bodo-tts-aaii-fs2-mb` es un espejo no modificado del repositorio de origen `aaiiaxom/bodo-tts-aaii-fs2-mb`, un sistema de síntesis de voz neuronal (TTS) para el idioma bodo (`brx`), desarrollado por AAII/Xobdo. El espejo lo mantiene el proyecto TTSFree4U para garantizar que las voces sigan funcionando si el repositorio original cambia de ubicación o desaparece. El repositorio de origen está licenciado bajo Apache-2.0 y las conversiones a grafos int8 las ha realizado el propio proyecto TTSFree4U.

El modelo resuelve un problema concreto de accesibilidad y tecnología lingüística: genera voz neurálgica en bodo, una lengua de la India con recursos abiertos muy limitados. Está entrenado sobre el subconjunto de voz femenina del corpus AI4Bharat Rasa y sigue la arquitectura de dos etapas FastSpeech2 + Multi-band MelGAN implementada en ESPnet. La entrada es texto en devanagari bodo y la salida es una forma de onda de audio.

Es relevante ahora por dos motivos. Primero, el formato publicado en este espejo es un grafo ONNX cuantizado a int8 (`vocoder.onnx`, 10.164.577 bytes, SHA-256 `224a36a869d48b7c7dbe4353d31fec20b153a8806b992f11ec0b56a8035f2db8`), lo que habilita la inferencia dentro del navegador mediante WebAssembly/WebGPU sin llamadas a API de servidor, con caché local y funcionamiento offline tras la primera carga. Segundo, el tamaño reducido del repo (0,0 GB) y del grafo permiten desplegar TTS bodo en dispositivos sin GPU dedicada, algo inusual en modelos de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastSpeech2 (modelo acústico, no autorregresivo) + Multi-band MelGAN (vocoder) sobre ESPnet |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplicable (TTS; el límite real lo marca la longitud máxima de la secuencia de texto de entrada del acústico, no disponible) |
| Tipos de cuantizacion | int8 (conversiones de grafo realizadas por TTSFree4U); el repositorio de origen publica pesos en su formato nativo de ESPnet, no disponible en detalle |
| Idiomas soportados | bodo (`brx`), único idioma; entrada en devanagari bodo |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafo int8) en este espejo; en el origen, pesos ESPnet/PyTorch (no disponible en detalle) |

## Arquitectura y entrenamiento

El sistema sigue un pipeline TTS de dos componentes. El modelo acústico es **FastSpeech2**, un transformer no autorregresivo que predice características mel a partir de la secuencia de fonemas/grafemas, con predicción explícita de duración, tono (pitch) y energía. El vocoder es **Multi-band MelGAN**, un generador convolucional que convierte la representación mel en la forma de onda final y que opera por subbandas, lo que reduce sobradamente el coste computacional respecto a vocoders de mayor resolución. Todo el pipeline se implementa con el **toolkit ESPnet**.

El entrenamiento se realizó sobre el **subconjunto de voz femenina** del dataset **AI4Bharat Rasa Bodo TTS** (licencia CC BY 4.0), accesible en `huggingface.co/datasets/ai4bharat/Rasa`. No se dispone de número de tokens, horas de audio, composición detallada del dataset ni de si se aplicó RLHF/DPO (en TTS no es habitual; no disponible). La innovación destacable no es algorítmica sino de despliegue: la conversión a grafos ONNX int8 realizada por TTSFree4U permite ejecutar el modelo en navegador con WebAssembly/WebGPU y sin servidor de síntesis.

## Capacidades

- Síntesis de voz (texto a audio) a partir de texto en devanagari bodo.
- Voz femenina única (entrenada sobre el subconjunto femenino de Rasa).
- Inferencia en navegador mediante WebAssembly/WebGPU, con caché del modelo tras la primera carga.
- Funcionamiento offline una vez cargado el modelo en el navegador.
- Integración en herramientas web de lectura: lectura de text seleccionado, entrada por URL de página, texto pegado y extracción de texto desde fotos o PDF mediante OCR en dispositivo.
- No soporta tool calling ni function calling (no aplicable a un modelo TTS).
- No soporta capacidades de agente ni razonamiento multi-paso (no aplicable).
- No es multilingüe: solo bodo.
- No incluye modo de razonamiento, visión ni audio de entrada.

## Casos de uso

- **Accesibilidad para hablantes de bodo**: herramientas de lectura en pantalla que convierten texto en devanagari bodo a audio en el propio navegador, permitiendo uso por personas con dificultades de lectura o visión reducida sin depender de conectividad.
- **Lectura de contenido web bodo**: una aplicación que, introduciendo una URL, extrae el texto bodo de la página y lo lee en voz alta, aprovechando la inferencia local (WebAssembly/WebGPU) y la caché del modelo para evitar latencia de red.
- **Extracción y lectura de documentos**: usuarios que suben una fotografía o un PDF y el sistema aplica OCR en dispositivo, selecciona el texto bodo y lo sintetiza, útil para digitalizar materiales impresos de comunidades bodo.
- **Apoyo educativo**: generación de audio para materiales didácticos en bodo sin necesidad de grabación de locutor y sin costes variables de inferencia en la nube.
- **Publicación y distribución de contenido digital bodo**: creadores y medios en bodo pueden añadir audio a artículos o notas con coste cero de servidor, ya que la síntesis se ejecuta en el cliente.
- **Prototipado de tecnología lingüística**: desarrolladores que trabajan en el ecosistema bodo pueden usar el modelo como base ligera (grafo ONNX de 10,1 MB) para experimentar con TTS antes de optar por modelos más grandes.
- **Aplicaciones offline en contextos de baja conectividad**: después de la primera carga, el modelo funciona sin conexión, apto para comunidades rurales donde la conectividad es intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas (MOS, WER de transcripción, RTF) ni comparativas con otros sistemas TTS.

## Requisitos de hardware

- **Inferencia en navegador**: WebAssembly/WebGPU; tamaño del grafo ONNX de 10.164.577 bytes (~10 MB), lo que lo hace viable en dispositivos de gama baja y móviles, aunque no se han publicado requisitos mínimos ni latencias.
- **VRAM estimada**: no disponible. Por el tamaño del artefacto, la inferencia en CPU es factible sin GPU; no se dispone de cifras medidas.
- **GPU recomendadas**: no disponible. No se prescribe hardware; para WebGPU podría beneficiarse de cualquier GPU con soporte WebGPU, pero no hay datos de rendimiento.
- **¿Cabe en consumer GPU?**: sí, por el tamaño del artefacto (10 MB), aunque no se han publicado pruebas concretas en GPUs de consumo.
- **Opciones de despliegue**: navegador vía WebAssembly/WebGPU (flujo documentado por el autor); ONNX Runtime para escritorio o servidor; el repo de origen usa ESPnet (PyTorch), aunque no se documenta el procedimiento en este espejo.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se dispone de información comparativa detallada en la documentación proporcionada. La siguiente tabla resume las diferencias que sí constan frente a alternativas de TTS multilingüe de uso común; los datos no disponibles se marcan como tales.

| Sistema | Arquitectura | Idiomas | Formato | Licencia | ¿Datos de benchmarks aquí? |
|---|---|---|---|---|---|
| bodo-tts-aaii-fs2-mb (este modelo) | FastSpeech2 + Multi-band MelGAN (ESPnet) | bodo (`brx`) | ONNX int8 (espejo) | Apache-2.0 | no disponible |
| MMS-TTS (Meta AI) | VITS | más de 1.100 idiomas (incluye lenguas minoritarias) | PyTorch / ONNX en varios formatos comunitarios | CC-BY-NC 4.0 (usos no comerciales, según la documentación habitual del proyecto) | no disponible |
| Coqui XTTS v2 | Transformer + decoder de voz, clonación | 17 idiomas (no incluye bodo) | PyTorch, ONNX en conversiones comunitarias | Coqui Public Model License (restricciones comerciales) | no disponible |
| Piper (VITS/ONNX) | VITS / variantes | múltiples voces locales por idioma | ONNX int8/float | MIT en el código; licencias por voz | no disponible |

Las cifras concretas de parámetros, contexto y benchmarks de las alternativas no se han recogido en la información disponible en esta búsqueda; se recomienda verificar las fichas oficiales de cada sistema antes de una decisión en producción.

## Limitaciones y advertencias

- **Versión temprana**: la propia model card advierte de que se trata de una primera versión; la pronunciación, la prosodia y la expresividad pueden mejorar con más datos y futuras actualizaciones.
- **Un solo idioma y una sola voz**: solo bodo (`brx`) y voz femenina. No permite clonación de voz ni cambio de hablante.
- **Entrada restringida a devanagari bodo**: texto en otro sistema de escritura o en otro idioma no está soportado; no se garantiza comportamiento fuera de esa distribución.
- **Alucinación y artefactos de audio**: no se han documentado tasas de error; como en cualquier TTS neuronal con entrenamiento limitado, pueden aparecer artefactos prosódicos, errores de pronunciación en palabras poco representadas y fallos en frases largas.
- **Sesgos**: el entrenamiento con un único subconjunto femenino de un corpus concreto puede sesgar acento, estilo y rango de edades.
- **Licencia**: el código/artefacto del modelo usa Apache-2.0, pero el dataset de origen (AI4Bharat Rasa) está bajo CC BY 4.0, lo que exige atribución. La model card del espejo indica que este añade "no nueva licencia" y que todos los derechos permanecen en los autores originales. El revisor debe comprobar los términos aplicables a su uso comercial y la atribución requerida.
- **Derechos del espejo**: el repositorio es un mirror no modificado; el autor del espejo (ttsfree) no amplía derechos ni ofrece garantías.
- **Estado del repositorio**: 0 descargas, 0 likes, creado y actualizado el 2026-12-30; sin modelo card propia más allá del texto del origen y de las notas del espejo. No se dispone de evaluación independiente.
- **Despliegue en navegador**: la dependencia de WebGPU no está disponible en todos los navegadores; el soporte fallback WebAssembly no tiene rendimiento publicado.
- **No aplicabilidad de contexto**: carece de ventana de contexto de LLM; el límite efectivo es la longitud máxima de secuencia del modelo acústico para el que no se han publicado cifras.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-aaiiaxom-bodo-tts-aaii-fs2-mb
- Repositorio de origen: https://huggingface.co/aaiiaxom/bodo-tts-aaii-fs2-mb
- Dataset AI4Bharat Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- AI4Bharat (institución): https://ai4bharat.iitm.ac.in/
- Proyecto TTSFree4U (aplicación web que consume el modelo): https://ttsfree4u.vercel.app
- TTSFree (sitio comercial relacionado, resultados de búsqueda): https://ttsfree.com/ , https://ttsfree.net/en , https://ttsfree.in/
