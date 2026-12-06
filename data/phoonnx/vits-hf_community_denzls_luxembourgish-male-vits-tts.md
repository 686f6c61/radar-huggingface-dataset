# Phoonnx/vits-hf_community_denZLS_luxembourgish-male-vits-tts

## Resumen

vits-lb_lu-male-graphemes es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por denZLS y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo genera voz masculina en luxemburgues (codigo de idioma `lb-LU`) a partir de texto de entrada, empleando un front-end basado en grafemas en lugar de fonemas, lo que simplifica el preprocesado al no requerir un diccionario fonetico especifico del idioma.

El modelo resuelve la necesidad de sintesis de voz para una lengua de bajos recursos como el luxemburgues, para la que existen pocas alternativas TTS de calidad. Su empaquetado en formato ONNX a traves de phoonnx facilita el despliegue en entornos Python y en el ecosistema de asistentes de voz OVOS, sin depender de frameworks de entrenamiento pesados.

Con un tamano de repositorio de 0,1 GB, se trata de un modelo compacto orientado a inferencia en CPU o GPU modesta. Su licencia CC-BY-NC-4.0 restringe el uso comercial, lo que condiciona su aplicacion a proyectos de investigacion, prototipado o uso personal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con normalizing flows y discriminador adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, sin ventana de contexto definida) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; el repo ocupa 0,1 GB) |
| Idiomas soportados | luxemburgues (`lb-LU`) |
| Licencia | CC-BY-NC-4.0 |
| Formato de pesos | ONNX |
| Front-end de texto | grafemas (`GraphemePhonemizer` de scriptconv) |
| Libreria de inferencia | phoonnx |
| Autor original | denZLS |
| Empaquetado por | Phoonnx |

## Arquitectura y entrenamiento

VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) es una arquitectura de sintesis neuronal end-to-end que combina un encoder de texto, un prior variacional, normalizing flows, un decoder basado en HiFi-GAN y un discriminador adversarial multi-periodo. Este diseno permite generar audio de forma directa desde texto sin etapas intermedias de alineamiento explicito, usando alineamiento monotono por busqueda (MAS) durante el entrenamiento.

El modelo emplea un front-end basado en grafemas: el texto se normaliza mediante scriptconv y se convierte directamente en caracteres de entrada, sin transcripcion fonetica. Esta decision reduce la dependencia de recursos lexicos especificos del luxemburgues, pero puede limitar la precision en palabras con ortografia irregular o prestamos. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de RLHF o ajuste fino posteriores.

## Capacidades

- Sintesis de voz masculina en luxemburgues (`lb-LU`) a partir de texto plano.
- Generacion de audio en formato WAV mediante la API de phoonnx (`synthesize_wav`).
- Entrada basada en grafemas, sin necesidad de fonemizacion previa.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Inferencia en formato ONNX, apta para despliegue ligero.
- No soporta tool calling, agentes, vision ni audio de entrada.
- No dispone de modo de razonamiento ni capacidades multimodales.
- Cobertura multilingue limitada exclusivamente al luxemburgues.

## Casos de uso

- Asistentes de voz en luxemburgues: integracion en OVOS como modulo TTS para responder al usuario en su idioma, aprovechando el plugin oficial y la configuracion via `mycroft.conf`.
- Accesibilidad para hablantes de luxemburgues: lectura de textos, noticias o documentos en voz alta para personas con discapacidad visual, usando la API de sintesis por frase.
- Audiolibros y contenido divulgativo en lengua luxemburguesa: generacion de narracion masculina para proyectos culturales o educativos de bajos recursos, donde apenas existen voces comerciales.
- Prototipado de interfaces conversacionales: pruebas rapidas de UX de voz en luxemburgues sin coste de licencia comercial, dado el caracter no comercial del modelo.
- Investigacion en TTS de bajos recursos: uso como linea base para comparar tecnicas de sintesis en lenguas minoritarias, gracias a su formato ONNX reproducible.
- Localizacion de contenidos: doblaje o locucion automatizada de material formativo en luxemburgues para entornos sin presupuesto de estudio de grabacion.
- Sistemas embebidos y edge computing: al tratarse de un modelo compacto (0,1 GB), puede ejecutarse en dispositivos con recursos limitados mediante ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repo (0,1 GB) se estima un consumo bajo, inferior a 1 GB en la mayoria de configuraciones.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 en adelante) deberia ser suficiente.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-lb_lu-male-graphemes (este modelo) | VITS / ONNX | Luxemburgues | no aplica | CC-BY-NC-4.0 | Hugging Face (Phoonnx) |
| denZLS/luxembourgish-male-vits-tts | VITS | Luxemburgues | no aplica | CC-BY-NC-4.0 | Hugging Face (upstream) |
| Otros modelos VITS de la coleccion Phoonnx | VITS / ONNX | Multiples idiomas | no aplica | variable | Hugging Face (coleccion VITS) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa del titular.
- Cobertura limitada a un unico idioma (luxemburgues) y a una unica voz masculina.
- El front-end basado en grafemas puede producir pronunciaciones incorrectas en palabras con ortografia irregular o prestamos linguisticos.
- Riesgo de artefactos y prosodia poco natural en frases largas o con puntuacion atipica, comun en modelos VITS entrenados con corpus limitados.
- No se dispone de informacion sobre sesgos de genero, edad o dialecto mas alla de la voz masculina declarada.
- Alucinacion en TTS se manifiesta como inserciones, omisiones o repeticiones de audio; no hay datos publicados sobre su frecuencia en este modelo.
- Sin garantias de calidad en produccion: el modelo tiene 80 descargas y 0 likes, lo que sugiere validacion externa escasa.
- No apto para clonacion de voz ni para imitar hablantes reales; genera una voz sintetica fija.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_denZLS_luxembourgish-male-vits-tts
- Modelo upstream: https://huggingface.co/denZLS/luxembourgish-male-vits-tts
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
