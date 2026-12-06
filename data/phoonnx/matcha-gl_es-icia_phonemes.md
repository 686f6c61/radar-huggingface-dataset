# Phoonnx/matcha-gl_es-icia_phonemes

## Resumen

matcha-gl_es-icia_phonemes es un modelo de sintesis de voz (text-to-speech) en gallego, empaquetado en formato ONNX por Phoonnx a partir del modelo original de Proxecto Nós. Se trata de una adaptacion del modelo upstream `proxectonos/Nos_TTS-icia-matcha-phonemes`, que emplea la arquitectura Matcha-TTS, un modelo de sintesis neuronal basado en flujos de matching y difusion condicionada, orientado a la generacion de audio de alta calidad con un coste computacional moderado.

El modelo no es un modelo de lenguaje, sino un sistema TTS completo que recibe fonemas en el alfabeto Cotovia (el estandar de fonemizacion del gallego) y produce audio sintetizado. Su relevancia radica en que ofrece una via practica para integrar sintesis de voz en gallego en aplicaciones Python y en el ecosistema OVOS (Open Voice OS), con un empaquetado ligero (0,1 GB) y licencia Apache 2.0, lo que facilita su uso comercial y su despliegue en entornos con recursos limitados.

La ficha se centra en el paquete publicado por Phoonnx, que incluye el modelo convertido a ONNX, la integracion con la libreria `phoonnx` y el front-end de texto `scriptconv` con el fonemizador Cotovia para gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (sintesis neuronal TTS, flujo de matching condicionado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se detallan variantes) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz que combina un encoder de texto basado en transformer con un decoder de flujo de matching (flow matching) condicionado, entrenado con objetivos de difusion. Este diseno permite generar mel-espectrogramas de forma mas rapida que los modelos de difusion puros, manteniendo calidad de audio competitiva. El modelo upstream fue entrenado por Proxecto Nós, aunque la informacion disponible no detalla el numero de horas de audio, la composicion del corpus ni si se aplicaron tecnicas de RLHF o fine-tuning especifico.

El paquete de Phoonnx no reentrena el modelo: convierte los pesos a ONNX para su ejecucion con la libreria `phoonnx` y anade un front-end de texto basado en `scriptconv`, que normaliza el texto y lo convierte a fonemas Cotovia mediante `CotoviaPhonemizer` (instalado con el extra `scriptconv[gl]`). La entrada del modelo son, por tanto, fonemas en el alfabeto Cotovia, no texto crudo.

## Capacidades

- Sintesis de voz a partir de texto en gallego (gl-ES), con salida en audio WAV.
- Fonemizacion integrada mediante `scriptconv` y el fonemizador Cotovia para gallego.
- Integracion en Python a traves de `phoonnx.model_manager.TTSModelManager`.
- Integracion en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en formato ONNX, lo que permite despliegue sin dependencias de frameworks de deep learning pesados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al gallego.

## Casos de uso

- Lectura de contenido web en gallego: el modelo puede convertir articulos o noticias en audio para aplicaciones de accesibilidad, usando el fonemizador Cotovia para una pronunciacion correcta del gallego.
- Asistentes de voz en OVOS: se integra como plugin TTS en `mycroft.conf`, permitiendo que un asistente domestico responda en gallego con voces neuronales.
- Audiolibros y narracion automatica: sintesis de textos largos en gallego con salida WAV, adecuada para generar contenido narrado sin intervencion manual.
- Sistemas de anuncios publicos o transporte: generacion de mensajes hablados en gallego para estaciones, aeropuertos o paneles informativos.
- Aplicaciones educativas de aprendizaje de gallego: el modelo puede servir para practicar pronunciacion y comprension auditiva, al producir audio con fonemizacion estandarizada.
- Prototipado rapido de interfaces de voz: gracias al empaquetado ligero (0,1 GB) y a la licencia Apache 2.0, se puede desplegar en entornos de desarrollo y pruebas sin coste de licencia.
- Investigacion en TTS para lenguas minoritarias: sirve como base reproducible para comparar arquitecturas Matcha-TTS en gallego frente a otros sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,1 GB, lo que sugiere un modelo ligero que probablemente cabe en GPU consumer, pero no se confirma en la informacion.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano del paquete, pero no confirmado.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; ejecucion via ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Phoonnx/matcha-gl_es-icia_phonemes | Matcha-TTS | gallego | no aplica | Apache 2.0 | ONNX |
| proxectonos/Nos_TTS-icia-matcha-phonemes | Matcha-TTS | gallego | no aplica | Apache 2.0 | no disponible |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | varios | no aplica | variable | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta gallego (gl-ES); no es multilingue.
- Requiere entrada en fonemas Cotovia; el texto crudo debe pasar por `scriptconv` con el extra `scriptconv[gl]`.
- No es un modelo de lenguaje: no genera texto, no razona ni soporta tool calling.
- No se han publicado datos sobre sesgos, calidad de audio objetiva ni tasas de alucinacion (no aplica en TTS, pero si posibles artefactos de sintesis).
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la procedencia y condiciones del modelo upstream de Proxecto Nós.
- El rendimiento en produccion depende de la calidad del fonemizador Cotovia y de la normalizacion de texto de `scriptconv`.
- El modelo se publico en 2026 y tiene pocas descargas (106) y cero likes, lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/matcha-gl_es-icia_phonemes
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-icia-matcha-phonemes
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
