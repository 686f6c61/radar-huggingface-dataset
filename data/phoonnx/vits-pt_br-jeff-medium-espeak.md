# Phoonnx/vits-pt_br-jeff-medium-espeak

## Resumen

vits-pt_br-jeff-medium-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx a partir de la voz original de Rhasspy para el proyecto Piper. Concretamente, deriva de `rhasspy/piper-voices/pt/pt_BR/jeff/medium`, una voz masculina en portugues de Brasil de calidad media. El modelo toma fonemas en formato IPA generados mediante espeak-ng y produce audio WAV directamente, lo que lo hace adecuado para integracion en asistentes de voz y sistemas de lectura en tiempo real.

El modelo se distribuye en formato ONNX dentro de la libreria phoonnx, lo que permite su ejecucion en Python y en el ecosistema OVOS (Open Voice OS), asi como en navegador a traves de phoonnx.js. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para hardware modesto.

Es importante senalar que este repositorio ha sido sustituido por una version retrenada sobre los modelos base de Piper 1.5, publicada como `Phoonnx/vits-pt_br-jeff-medium-espeak-v2`. La version aqui descrita corresponde a la iteracion anterior y se mantiene por compatibilidad. La licencia declarada es MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | portugues de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. El modelo genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder externo, lo que simplifica el pipeline de inferencia.

La voz original fue entrenada por Rhasspy dentro del proyecto Piper y publicada en el repositorio `rhasspy/piper-voices`. La model card indica que la version retrenada sobre Piper 1.5 sustituye a esta, pero no se detallan el numero de tokens de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El front-end de texto utiliza `scriptconv` con el fonemizador `EspeakPhonemizer` para convertir texto normalizado a fonemas IPA, que es la entrada real del modelo.

## Capacidades

- Sintesis de voz a partir de texto en portugues de Brasil, con salida en formato WAV.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciacion.
- Integracion con la libreria phoonnx para Python y con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js (con entrada espeak o unicode).
- Normalizacion y conversion de texto mediante scriptconv antes de la fonemizacion.
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en portugues de Brasil: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente en tiempo real, gracias a su tamano reducido y su inferencia ligera en ONNX.
- Lectura de contenido web o documentos: se puede usar para convertir articulos o notificaciones en audio, con la ventaja de que el front-end scriptconv normaliza numeros, abreviaturas y simbolos antes de la sintesis.
- Sistemas de accesibilidad: narracion de texto en pantalla para usuarios con discapacidad visual en entornos de habla portuguesa, con latencia baja al ejecutarse en CPU.
- Generacion de avisos y locuciones automatizadas: anuncios en transporte publico, sistemas de megafonia o mensajes de estado que requieran una voz sintetica consistente en pt-BR.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz rapida y ligera para probar flujos de dialogo antes de invertir en voces de mayor calidad.
- Aplicaciones embebidas o de borde: al ser un modelo ONNX de ~0,1 GB, puede desplegarse en dispositivos con recursos limitados, como Raspberry Pi, para tareas de sintesis local sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo ONNX de ~0,1 GB, es probable que funcione en CPU sin GPU dedicada, aunque no se documentan cifras concretas.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna deberia ser suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos cientos de MB de memoria, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-pt_br-jeff-medium-espeak (este) | VITS | pt-BR | MIT | ONNX | Version sustituida por v2 |
| vits-pt_br-jeff-medium-espeak-v2 | VITS | pt-BR | MIT (presumible) | ONNX | Retrenado sobre Piper 1.5, reemplaza a este |
| Otras voces Piper pt_BR (p. ej. edresson, cadu) | VITS | pt-BR | MIT (segun repositorio Piper) | ONNX | Disponibles en rhasspy/piper-voices |

No se dispone de datos de rendimiento comparativo entre estas voces en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sustituido: la model card indica explicitamente que la version v2 reemplaza a este repositorio, por lo que se recomienda usar la version retrenada.
- Dependencia de espeak-ng: la fonemizacion requiere espeak-ng instalado; si se usa el port espyak, algunos fonemas difieren y pueden producir pronunciaciones incorrectas.
- Cobertura limitada a pt-BR: no soporta otros idiomas ni variantes del portugues.
- Calidad media: la voz esta etiquetada como "medium", lo que implica una calidad inferior a voces de mayor tamano o modelos neuronales mas recientes.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero puede producir pronunciaciones erroneas en palabras fuera del vocabulario o con grafias atipicas.
- Sesgos: no se documentan sesgos especificos, pero al ser una voz entrenada con datos de Rhasspy, puede reflejar las caracteristicas del corpus original.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; no obstante, conviene verificar la licencia upstream en el repositorio de Piper.
- Para produccion: al estar reemplazado, no se recomienda su despliegue en nuevos proyectos; usar la version v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-pt_br-jeff-medium-espeak
- Version v2 que lo sustituye: https://huggingface.co/Phoonnx/vits-pt_br-jeff-medium-espeak-v2
- Repositorio upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/pt/pt_BR/jeff/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
