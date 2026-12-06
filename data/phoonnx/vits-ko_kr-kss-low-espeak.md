# Phoonnx/vits-ko_kr-kss-low-espeak

## Resumen

vits-ko_kr-kss-low-espeak es un modelo de síntesis de voz (text-to-speech) de la familia VITS, desarrollado originalmente por Mycroft AI para su sistema de voces Mimic 3 y empaquetado posteriormente por Phoonnx en formato ONNX para su librería de TTS. El modelo convierte texto en coreano (ko-KR) en audio, tomando como entrada fonemas IPA generados por espeak-ng. Es un modelo de voz de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB), lo que lo hace adecuado para despliegues ligeros en entornos con recursos limitados.

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un enfoque end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos y un discriminador adversarial para generar formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. La variante "low" del nombre indica una configuracion de menor capacidad, orientada a inferencia rapida y bajo consumo de recursos.

Su relevancia actual radica en que permite integrar síntesis de voz coreana en asistentes de voz open source como OVOS (Open Voice OS), del que Phoonnx forma parte del ecosistema, sin dependencias de servicios en la nube. El modelo se distribuye bajo licencia CC-BY-SA-4.0 y esta pensado para su uso a traves de la librería phoonnx, que gestiona la carga del modelo y la fonemizacion del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con prior variacional, flujos y decodificador adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | coreano (ko-KR) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX (empaquetado para la librería phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que integra en un solo modelo el codificador de texto, el modelado de duracion y prosodia mediante un prior variacional condicionado, un decodificador normalizador de flujos y un generador de forma de onda basado en GAN. Esta combinacion permite generar audio de forma directa desde fonemas sin un vocoder externo, lo que reduce la latencia y simplifica el despliegue. La variante "low" corresponde a una configuracion de menor capacidad dentro del catalogo de voces Mimic 3 de Mycroft AI.

El modelo toma como entrada fonemas en alfabeto IPA generados por espeak-ng, no texto crudo. El front-end de texto lo proporciona la librería scriptconv, que normaliza el texto y lo convierte a fonemas mediante el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que el modelo proviene del repositorio mimic3-voices y que la voz se denomina "kss_low".

## Capacidades

- Sintesis de voz a partir de texto en coreano (ko-KR), con salida en formato WAV.
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite un control preciso de la pronunciacion.
- Integracion con la librería phoonnx para Python y con el plugin `ovos-tts-plugin-phoonnx` para OVOS.
- Ejecucion en navegador mediante phoonnx.js, con entrada por espeak o unicode.
- Modelo ligero (repositorio de ~0,1 GB), apto para entornos con recursos limitados.
- No soporta tool calling, agentes, vision ni audio de entrada; es exclusivamente un modelo TTS.
- No dispone de modo de razonamiento ni capacidades multilingues mas alla del coreano.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS (`ovos-tts-plugin-phoonnx`) para que un asistente domestico responda en coreano con sintesis local, sin depender de APIs en la nube.
- Lectura de notificaciones y alertas en coreano: dado su bajo consumo de recursos, puede generar avisos hablados en dispositivos embebidos o Raspberry Pi que ejecuten OVOS.
- Síntesis de voz en aplicaciones de escritorio: mediante la librería phoonnx en Python, se puede generar audio para interfaces de accesibilidad o lectores de pantalla en coreano.
- Demos y prototipos web: con phoonnx.js y el demo en tigregotico.pt/demo, se puede probar la voz en el navegador sin instalacion, util para validar la calidad antes de integrarla.
- Generacion de audio para contenido educativo: frases y ejercicios en coreano sintetizados localmente, sin coste por caracter ni limites de cuota.
- Pruebas de pipelines TTS multilingues: al ser un modelo pequeno y con formato ONNX, sirve como pieza de un sistema mayor que seleccione la voz segun el idioma detectado.
- Investigacion en TTS de bajo recursos: su naturaleza ligera y su licencia abierta permiten usarlo como linea base en experimentos de sintesis en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (~0,1 GB) se espera un consumo muy bajo, apto para CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU y en entornos embebidos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el reducido tamano de los pesos ONNX.
- Opciones de despliegue: librería phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y phoonnx.js para navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-ko_kr-kss-low-espeak | VITS | ko-KR | ~0,1 GB (repo) | CC-BY-SA-4.0 | ONNX |
| Otras voces Mimic 3 (mismo catalogo) | VITS | varios | variable | CC-BY-SA-4.0 | ONNX |
| Modelos TTS neuronales de gran tamano (p. ej. familia XTTS) | no disponible en la informacion | multilingue | varios GB | variable | safetensors/otros |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano (ko-KR); no es multilingue.
- Requiere espeak-ng instalado para la fonemizacion; sin el, la alternativa espyak puede producir pronunciaciones incorrectas en algunas palabras, segun advierte la model card.
- Al ser un modelo "low", la calidad de voz y la naturalidad seran inferiores a las de modelos de mayor capacidad; no se documentan metricas objetivas.
- Riesgo de errores de pronunciacion en palabras extranjeras, neologismos o dominios especializados, derivado del uso de un fonemizador generico.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- No se documentan sesgos especificos ni riesgos de alucinacion en el sentido de generacion de texto; el riesgo principal es la sintesis incorrecta de la entrada.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar la cobertura de acentos o registros.
- Para produccion, conviene validar la calidad de audio y la latencia en el hardware objetivo antes de desplegar.

## Enlaces

- [Hugging Face: Phoonnx/vits-ko_kr-kss-low-espeak](https://huggingface.co/Phoonnx/vits-ko_kr-kss-low-espeak)
- [Repositorio upstream en GitHub (mimic3-voices, voz ko_KO/kss_low)](https://github.com/MycroftAI/mimic3-voices/tree/master/voices/ko_KO/kss_low)
- [Librería phoonnx](https://github.com/TigreGotico/phoonnx)
- [Librería scriptconv](https://github.com/TigreGotico/scriptconv)
- [phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo](https://tigregotico.pt/demo)
- [Coleccion de modelos VITS empaquetados para phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
