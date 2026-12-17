# WhynotGPT/MiroHand

## Resumen

MiroHand 1.0 es un modelo de reconstruccion 3D de manos en primera persona (egocentrico) desarrollado por Miro Dynamics junto con la Universidad de Hong Kong y el ETH Zurich. A partir de video RGB egocentrico, con calibracion de camara opcional y profundidad alineada cuando esta disponible, predice mallas MANO y 21 articulaciones por mano. Es un modelo multimodal de vision a 3D, no un modelo de lenguaje, y su relevancia actual radica en aplicaciones de captura de movimiento de manos para realidad aumentada, robotica y analisis de interaccion humana.

El modelo utiliza un backbone Wan2.2 (arquitectura de difusion de video) y se distribuye en formato ONNX con un encoder y unos heads (decoder) separados. El repositorio pesa 16,3 GB e incluye pesos y datos externos. Esta publicado bajo licencia PolyForm Small Business 1.0.0, que restringe el uso comercial a pequenas empresas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Wan2.2 (difusion de video) con encoder y decoder ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | PolyForm Small Business 1.0.0 |
| Formato de pesos | ONNX (encoder y heads/decoder, con datos externos) |

## Arquitectura y entrenamiento

MiroHand 1.0 se construye sobre el backbone Wan2.2, un modelo de difusion de video, adaptado a la tarea de reconstruccion de manos egocentricas. La inferencia se divide en un encoder ONNX (que incluye el tensor de condicionamiento fijo de Wan) y un decoder o heads ONNX que produce las mallas MANO y las 21 articulaciones por mano. El modelo acepta RGB y, opcionalmente, calibracion de camara y profundidad alineada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision a 3D). Existe una version previa del encoder y decoder con la misma interfaz de inferencia. Esta anunciada una variante con estimacion de pose de camara integrada y una futura salida SOMA hand reconstruction, ambas marcadas como "Coming Soon".

## Capacidades

- Reconstruccion de manos 3D en primera persona a partir de video RGB egocentrico.
- Prediccion de mallas MANO y 21 articulaciones por mano (izquierda y derecha).
- Acepta calibracion de camara opcional y profundidad alineada cuando esta disponible.
- Salida en espacio de camara (camera-space hand reconstruction).
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades linguisticas.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no aplicable (modelo de vision).

## Casos de uso

- Captura de movimiento de manos para animacion 3D: el modelo reconstruye mallas MANO y articulaciones desde video egocentrico, lo que permite retargeting a avatares sin sensores dedicados.
- Realidad aumentada y mixta: superposicion de manos virtuales o interfaces gestuales en gafas inteligentes que graban video egocentrico, usando la salida en espacio de camara.
- Robotica de manipulacion: estimacion de la pose de las manos del operador para teleoperacion o aprendizaje por imitacion, con 21 articulaciones por mano.
- Analisis de interaccion humana: estudio de gestos y manipulacion de objetos en datasets de video en primera persona para investigacion en ciencias del comportamiento.
- Rehabilitacion y seguimiento clinico: monitorizacion cuantitativa de la movilidad de las manos a partir de grabaciones egocentricas, aprovechando la profundidad alineada opcional.
- Generacion de datos sinteticos para entrenamiento: uso de las mallas reconstruidas como pseudoetiquetas para entrenar otros modelos de vision de manos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 16,3 GB en ONNX, lo que da una referencia del orden de magnitud de memoria necesaria para cargar los pesos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia via ONNX Runtime, segun el codigo de inferencia del repositorio EgoNet (rama mirohand-official-release-1.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas de reconstruccion de manos egocentrica.

## Limitaciones y advertencias

- Licencia PolyForm Small Business 1.0.0: el uso comercial esta restringido a pequenas empresas; es necesario revisar los terminos antes de un despliegue comercial.
- Los componentes de terceros (incluido el backbone Wan2.2 y los assets MANO) conservan sus propias licencias; los assets MANO deben descargarse por separado desde mano.is.tue.mpg.de.
- Modelo de vision a 3D: no tiene capacidades linguisticas, de razonamiento ni de tool calling.
- Riesgo de alucinacion en el sentido de reconstrucciones imprecisas en oclusiones, manos fuera de cuadro o condiciones de iluminacion adversas; no se documentan tasas de error.
- La estimacion de pose de camara integrada y la salida SOMA estan anunciadas pero no disponibles en esta version.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplicables).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WhynotGPT/MiroHand
- Repositorio oficial: https://huggingface.co/miro-dynamics/MiroHand
- Pagina del proyecto y demos: https://mirod.ai/en/blog/mirohand-1-0
- Codigo de inferencia: https://github.com/mirrorbloom/EgoNet/tree/mirohand-official-release-1.0
- Pesos: https://huggingface.co/miro-dynamics/MiroHand/tree/main/weights
- Licencia: https://huggingface.co/miro-dynamics/MiroHand/blob/main/LICENSE
- Descarga de assets MANO: https://mano.is.tue.mpg.de/download.php
