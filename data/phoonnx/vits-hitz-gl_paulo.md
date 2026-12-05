# Phoonnx/vits-hitz-gl_paulo

## Resumen

vits-hitz-gl_paulo es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del Pais Vasco) y empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo convierte texto en gallego (gl-ES) a audio inteligible, tomando como entrada texto normalizado y convertido a fonemas mediante el fonemizador Cotovia.

El modelo resuelve el problema de la sintesis de voz en gallego, un idioma con recursos TTS limitados en comparacion con lenguas mayoritarias. Su empaquetado en formato ONNX y su integracion con phoonnx y scriptconv lo hacen directamente desplegable en Python y en el ecosistema OVOS (Open Voice OS) sin necesidad de infraestructura de entrenamiento.

El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto y ligero, adecuado para inferencia en CPU o GPU de gama baja. La licencia Apache 2.0 facilita su uso comercial, aunque la informacion disponible sobre parametros, contexto y datos de entrenamiento es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el tamano del repo de 0,1 GB sugiere precision reducida, pero no se especifica) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas Cotovia, alfabeto Cotovia |
| Tamano del repositorio | 0,1 GB |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para entrenamiento. Genera audio directamente desde fonemas sin necesidad de un vocoder separado, lo que simplifica el pipeline de inferencia. El modelo original fue entrenado por el HiTZ Center y publicado en HiTZ/TTS-gl_paulo; Phoonnx lo ha convertido a ONNX y lo ha empaquetado para su consumo mediante su libreria.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. El front-end de texto utiliza el fonemizador Cotovia (CotoviaPhonemizer del paquete scriptconv_copyleft.phonemizers.gl), que normaliza el texto y lo convierte al alfabeto de fonemas Cotovia que espera el modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en gallego (gl-ES) a partir de texto plano.
- Conversion de texto a fonemas mediante el fonemizador Cotovia, integrado en el pipeline de phoonnx.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Carga y gestion de voces mediante `TTSModelManager` con soporte de merge de voces por defecto.
- Inferencia en formato ONNX, lo que permite ejecucion en CPU y GPU sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo TTS puro).

## Casos de uso

- Asistentes de voz en gallego: el modelo puede integrarse en OVOS como modulo TTS para responder oralmente a consultas de usuario, seleccionandolo en `mycroft.conf` mediante el plugin `ovos-tts-plugin-phoonnx`.
- Lectura de contenido web o documentos: convertir articulos, noticias o textos administrativos en gallego a audio para accesibilidad o consumo en movilidad, usando la API de sintesis WAV.
- Sistemas de navegacion y avisos hablados: generar mensajes cortos y dinamicos en gallego para aplicaciones de transporte o industria, aprovechando la ligereza del modelo ONNX.
- Audiolibros y contenido educativo: sintetizar narraciones en gallego para materiales didacticos o libros hablados, dado el soporte del idioma y la licencia Apache 2.0 para uso comercial.
- Integracion en aplicaciones de accesibilidad: proporcionar lectura por voz a personas con discapacidad visual en entornos de habla gallega, con despliegue local sin dependencia de servicios en la nube.
- Prototipado de interfaces conversacionales: usar el modelo como componente TTS en pipelines de investigacion sobre interaccion oral en lenguas minoritarias, gracias a su empaquetado ONNX y su instalacion via pip.
- Generacion de avisos automatizados en administracion publica: producir mensajes de voz en gallego para sistemas de megafonia o telefonia, con la ventaja de la licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el tamano del repositorio (0,1 GB) sugiere que el modelo cabe holgadamente en menos de 1 GB de memoria, tanto en CPU como en GPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requiere una GPU de datacenter. Funciona en CPU sin GPU dedicada.
- Cabe en GPU de consumo: si, practicamente cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| vits-hitz-gl_paulo (este modelo) | VITS | Gallego (gl-ES) | Apache 2.0 | ONNX | Hugging Face, phoonnx |
| HiTZ/TTS-gl_paulo (upstream) | VITS | Gallego (gl-ES) | Apache 2.0 | no disponible en la informacion | Hugging Face |
| Otros modelos VITS de la coleccion Phoonnx | VITS | Varios | Apache 2.0 (segun coleccion) | ONNX | Hugging Face, phoonnx |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en sintesis de voz en gallego; no soporta otros idiomas ni tareas de lenguaje natural.
- No se dispone de informacion sobre sesgos acusticos, variedad de hablantes ni calidad percibida del audio generado.
- Riesgo de errores de pronunciacion ante texto no normalizado o fuera del dominio de entrenamiento; el fonemizador Cotovia es un componente critico del pipeline.
- La informacion sobre datos de entrenamiento es inexistente, lo que impide evaluar posibles sesgos de genero, edad o dialecto.
- Aunque la licencia es Apache 2.0, se recomienda verificar la procedencia de los datos de entrenamiento del modelo upstream (HiTZ/TTS-gl_paulo) antes de un uso comercial a gran escala.
- El modelo esta empaquetado para phoonnx; su uso fuera de esa libreria requiere gestionar manualmente la conversion de texto a fonemas Cotovia y la inferencia ONNX.
- No apto para clonacion de voz ni control de estilo o emocion, segun la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-gl_paulo
- Modelo upstream: https://huggingface.co/HiTZ/TTS-gl_paulo
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
