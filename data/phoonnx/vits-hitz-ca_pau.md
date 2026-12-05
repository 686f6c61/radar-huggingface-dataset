# Phoonnx/vits-hitz-ca_pau

## Resumen

vits-hitz-ca_pau es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, desarrollado originalmente por el HiTZ Center (Universidad del Pais Vasco/Euskal Herriko Unibertsitatea) a partir de su modelo HiTZ/TTS-ca_pau, y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en catalan (variedad ca-ES) en audio inteligible, tomando como entrada fonemas en alfabeto IPA generados mediante espeak-ng.

El modelo resuelve el problema de la sintesis de voz en catalan dentro de ecosistemas de asistentes de voz open source, en particular OVOS/Mycroft, donde phoonnx actua como motor TTS. Su empaquetado en ONNX reduce la friccion de despliegue: no requiere PyTorch en tiempo de inferencia y puede ejecutarse en Python o en el navegador mediante phoonnx.js. El repositorio ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para entornos con recursos limitados.

La relevancia actual radica en la escasez de voces TTS de calidad para lenguas minorizadas como el catalan con licencia permisiva (Apache 2.0) y en un formato portable. El modelo esta pensado como una voz concreta (ca_pau) dentro de la coleccion de voces VITS de Phoonnx, no como un sistema TTS general multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | catalan (ca-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un predictor de duracion, un flujo normalizador y un decodificador generativo entrenado con aprendizaje adversario (GAN) junto con una perdida de reconstruccion espectral. La entrada del modelo no es texto crudo sino fonemas en alfabeto IPA, que phoonnx obtiene mediante espeak-ng (o su port espyak a traves del extra `phoonnx[espeak]`).

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de horas de audio, la composicion de hablantes ni si se aplicaron tecnicas de ajuste fino adicionales. El modelo upstream es HiTZ/TTS-ca_pau; este repositorio es un empaquetado ONNX para phoonnx, no un reentrenamiento. El front-end de texto lo aporta scriptconv, que normaliza el texto y lo convierte a la representacion fonetica esperada por el modelo.

## Capacidades

- Sintesis de voz a partir de texto en catalan (ca-ES) con salida en formato WAV.
- Conversion de texto a fonemas IPA mediante espeak-ng o espyak (con posibles divergencias foneticas en espyak).
- Integracion como plugin TTS en OVOS (`ovos-tts-plugin-phoonnx`) y en asistentes Mycroft.
- Ejecucion en Python via phoonnx y en navegador via phoonnx.js (entrada espeak o unicode).
- Normalizacion y conversion de texto mediante scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en catalan con OVOS/Mycroft: seleccionando la voz `hitz/ca_pau-vits` en `mycroft.conf`, el asistente sintetiza respuestas habladas en catalan sin depender de servicios en la nube.
- Lectura de contenido en aplicaciones catalanas: integracion en un pipeline Python que normaliza texto con scriptconv y genera WAV para lectores de noticias o articulos.
- Accesibilidad web: uso de phoonnx.js en el navegador para leer contenido en catalan a usuarios con discapacidad visual, sin envio de texto a servidores externos.
- Sistemas de anuncios y avisos automatizados: generacion de locuciones en catalan para transporte publico, comercios o edificios con hardware modesto (repositorio de 0,1 GB, ONNX).
- Prototipado de interfaces conversacionales: voz de bajo coste para pruebas de usabilidad en catalan antes de invertir en voces comerciales.
- Educacion y aprendizaje de lengua: sintesis de frases en catalan para materiales didacticos y ejercicios de pronunciacion.
- Investigacion en TTS para lenguas minorizadas: base reproducible con licencia Apache 2.0 para comparativas y experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; dado el tamano del repositorio (0,1 GB), el modelo cabe holgadamente en cualquier GPU consumer moderna e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime es suficiente. Para despliegues de alta concurrencia, GPU de datacenter (A100, H100) no son necesarias para una sola voz VITS.
- Cabe en GPU consumer: si, en cualquier RTX o equivalente; tambien en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), ONNX Runtime, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-hitz-ca_pau | VITS | ca-ES | Apache 2.0 | ONNX | Hugging Face (phoonnx) |
| HiTZ/TTS-ca_pau | VITS | ca-ES | Apache 2.0 | no disponible en la informacion | Hugging Face (upstream) |
| Otras voces VITS de la coleccion Phoonnx | VITS | segun voz | Apache 2.0 (segun coleccion) | ONNX | Hugging Face (coleccion VITS) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura limitada a un unico idioma (catalan, ca-ES); no es multilingue.
- La calidad depende de la fonemizacion con espeak-ng; con espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin ellos el front-end no funciona correctamente.
- Riesgo de alucinacion acustica: como todo TTS generativo, puede producir artefactos, prosodia incorrecta o pronunciaciones anomalas en textos fuera de dominio.
- No se documentan sesgos de hablante, genero o variedad dialectal del catalan; el modelo corresponde a una voz concreta (ca_pau).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia de los datos de entrenamiento del modelo upstream.
- No apto para tareas de comprension, razonamiento, codigo ni vision.
- No se documentan limites de longitud de entrada; textos muy largos deberan dividirse en fragmentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hitz-ca_pau
- Modelo upstream: https://huggingface.co/HiTZ/TTS-ca_pau
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
