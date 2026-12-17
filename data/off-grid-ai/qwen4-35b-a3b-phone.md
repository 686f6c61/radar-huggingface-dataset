# off-grid-ai/qwen4-35b-a3b-phone

## Resumen

Qwen4-35B-A3B-Phone es una cuantización extrema de Qwen4-35B-A3B (modelo base de Qwen, arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token) publicada por off-grid-ai para ejecutar inferencia completa en un teléfono Android de gama media. El pack ocupa 24,5 GB e incluye el tronco en GGUF (atención, expertos compartidos, normas y embeddings), los 40 × 256 expertos enrutados a unos 2 bits en formato propietario `.nvq`, pesos de router y densos en formatos optimizados para ARM, y un módulo de visión a Q8_0 de 614 MB.

La propuesta es relevante porque demuestra que un MoE de 35B puede correr íntegramente en dispositivo con 12 GB de RAM, sin nube ni suscripción, manteniendo un 87,4 % de coincidencia con el token top del modelo completo en texto no visto. Combina tres técnicas: expertos a ~2 bits ajustados contra el modelo full, caché de expertos "calientes" en RAM con el resto leído de flash, y decodificación especulativa mediante una cabeza de multi-token prediction (MTP) reentrenada para 4 expertos por token, que borra hasta 10 tokens y verifica en una pasada, rindiendo 3-4 tokens por pasada en código.

En un OnePlus Nord AC2001 (Snapdragon 765G, 12 GB) reporta 11,9 tok/s en código, 9-12 tok/s en chat y 7,9 GB de RAM usados. La licencia es Apache 2.0 y los pesos se distribuyen como un conjunto heterogéneo de ficheros GGUF, `.nvq` y binarios auxiliares, no como un único safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Qwen4-35B-A3B), transformer con 40 capas de expertos enrutados y 256 expertos por capa; incluye torre de visión y cabeza MTP para decodificación especulativa |
| Parametros totales | 35.000 millones (según nombre del modelo base; recuento no verificado) |
| Parametros activos | 3.000 millones por token (4 expertos enrutados por token en esta cuantización, frente a 8 en el modelo original) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a ~2 bits (`.nvq`); tronco en GGUF; router y densos en formatos propietarios (iq4, q2r, h4s300); torre de visión a Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF + `.nvq` (expertos) + `.bin` (ranking de expertos y vocabulario draft); repo de 24,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, del que esta ficha solo describe la cuantización. El pack separa el tronco (`trunk-slim.gguf`: atención, expertos compartidos, normas y embeddings) de los expertos enrutados (`qwen4-experts-nvq2-v3hi.nvq`, 40 × 256 expertos a ~2 bits), ajustados para que sus salidas se mantengan próximas a las del modelo completo. Un fichero `nvq-rank-chat.bin` ordena los expertos por frecuencia de activación para mantener los más usados residentes en RAM y leer el resto de almacenamiento flash cuando se invocan.

La aceleración clave es la decodificación especulativa con la cabeza MTP de Qwen4, reentrenada para enrutar 4 expertos por token (`nord-mtp-h4s300.gguf`, `mtp2-exp-q2r.gguf`, `nord-draft-vocab.bin`). El "guesser" borra hasta 10 tokens y el modelo los verifica en una sola pasada, produciendo 3-4 tokens por pasada en código. No se dispone de datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y chat multi-turno en local, con 9-12 tok/s en el dispositivo de referencia.
- Generación de código con decodificación especulativa activa (11,9 tok/s en Snapdragon 765G).
- Razonamiento con multi-token prediction: la cabeza MTP propone hasta 10 tokens y el modelo verifica en una pasada.
- Visión: entrada de imagen estilo OpenAI (`image_url` con JPEG o PNG en base64), procesada por la torre de visión a Q8_0 (614 MB) en unos 17 s por foto a 144 tokens; respuesta completa en ~33 s.
- Enrutamiento Mixture-of-Experts con 4 expertos activos por token (frente a 8 en el original), con caché de expertos calientes en RAM.
- Capacidad multilingüe: no disponible (los idiomas no se listan en la model card).
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistente de código sin conexión: el modelo puede integrarse en un servidor de chat local arrancado en el teléfono y consumido desde otros dispositivos de la red, generando código a ~12 tok/s sin salida a internet ni coste por token; adecuado para desarrolladores que trabajan en entornos aislados o con datos sensibles.
- Chat privado en dispositivo: conversaciones multi-turno íntegramente en el teléfono (7,9 GB de RAM en el caso de referencia), sin suscripción ni nube; apropiado para usuarios con requisitos de privacidad estrictos.
- Preguntas sobre imágenes en local: enviar una foto como `image_url` en base64 y obtener una descripción o respuesta en ~33 s; útil para accesibilidad, lectura de documentos o inspección visual sin enviar imágenes a terceros.
- Despliegue en hardware obsoleto: reutilizar teléfonos Android de 2019 en adelante con ARMv8.2 dot-product y ~30 GB libres como nodos de inferencia domésticos, reduciendo residuos electrónicos.
- Prototipado de agentes en el borde: usar el modelo como backend de un servidor local accesible desde otros dispositivos para experimentar con pipelines de agentes en un entorno controlado y sin coste de API.
- Investigación en cuantización MoE: el pack sirve como referencia reproducible de cuantización a 2 bits con ajuste contra el modelo full, decodificación especulativa con MTP y gestión de expertos entre RAM y flash.
- Evaluación de calidad de cuantización: la métrica de coincidencia del token top con el modelo completo (87,4 % en texto no visto) permite comparar configuraciones de cuantización y enrutamiento en el propio dispositivo.

## Benchmarks y rendimiento

La model card solo publica métricas de velocidad y fidelidad en el dispositivo de referencia (OnePlus Nord AC2001, Snapdragon 765G, 12 GB). No hay resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | Valor |
|---|---|
| Velocidad en código | 11,9 tok/s |
| Velocidad en chat | 9-12 tok/s |
| Coincidencia con el token top del modelo completo (texto no visto) | 87,4 % |
| RAM usada | 7,9 GB |
| Visión: lectura de foto (144 tokens) | ~17 s |
| Visión: respuesta completa | ~33 s |

## Requisitos de hardware

- RAM: 12 GB recomendados para las cifras publicadas; con menos RAM el motor mantiene menos expertos en memoria y lee el resto de almacenamiento, con mayor latencia.
- Almacenamiento: ~30 GB libres para el pack de 24,5 GB y el espacio de trabajo.
- CPU: Android rooteado desde ~2019, con soporte ARMv8.2 dot-product.
- GPU: no se especifican GPU de escritorio; la inferencia es sobre CPU ARM del teléfono (el helper de visión usa los dos núcleos grandes).
- Despliegue: motor y scripts del kit en `github.com/off-grid-ai/qwen4-phone`; el pack se descarga con `pack/fetch.sh` verificando cada fichero contra `pack/manifest.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (11,9 tok/s en código, 9-12 tok/s en chat, ~33 s por respuesta con imagen).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada para construir una comparativa con parámetros, contexto, rendimiento y licencia verificables. El único punto de referencia es el modelo base Qwen4-35B-A3B, del que esta cuantización conserva el 87,4 % de coincidencia en el token top a cambio de ejecutarse en 7,9 GB de RAM y ~24,5 GB de almacenamiento.

## Limitaciones y advertencias

- La cuantización a ~2 bits de los expertos y el enrutamiento a 4 expertos por token (frente a 8 en el original) degradan la calidad: solo el 87,4 % de coincidencia con el token top del modelo completo en texto no visto.
- El pack no es un único fichero estándar: requiere el motor y los scripts del kit, un Android rooteado y ARMv8.2 dot-product; no funciona con runtimes genéricos como llama.cpp, vLLM u Ollama.
- El rendimiento publicado corresponde a un único dispositivo (OnePlus Nord AC2001, Snapdragon 765G, 12 GB); en teléfonos con menos RAM la lectura de expertos desde flash aumenta la latencia.
- La torre de visión tarda ~17 s por imagen y ~33 s por respuesta completa, lo que limita su uso interactivo.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- No hay información sobre tool calling, function calling ni comportamiento en agentes multi-paso.
- Riesgo de alucinación inherente a un modelo de lenguaje; no se documentan mitigaciones específicas en la model card.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B y los componentes del kit deben verificarse por separado.
- El recuento de parámetros del repo no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/off-grid-ai/qwen4-35b-a3b-phone
- Repositorio del kit: https://github.com/off-grid-ai/qwen4-phone
- Motor de visión: https://github.com/off-grid-ai/qwen4-phone/tree/main/engine/vision
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
