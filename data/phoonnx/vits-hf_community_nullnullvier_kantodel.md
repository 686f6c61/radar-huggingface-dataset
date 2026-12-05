# Phoonnx/vits-hf_community_nullnullvier_kantodel

## Resumen

El modelo `vits-hf_community_nullnullvier_kantodel` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario nullnullvier bajo el nombre `kantodel` y empaquetado por Phoonnx para su librería de inferencia ONNX. Convierte texto en alemán (`de-DE`) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. El repositorio ocupa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a despliegue ligero.

La relevancia de esta ficha radica en su carácter de voz empaquetada para un ecosistema concreto: phoonnx, la librería de TTS en ONNX mantenida por TigreGotico, que también da soporte al stack de asistentes de voz OVOS. No se trata de un modelo fundacional ni de un LLM, sino de un componente de síntesis de voz de un solo idioma, pensado para integrarse en pipelines de asistencia por voz y aplicaciones de lectura en alemán.

La información disponible es limitada: la model card no publica detalles sobre el dataset de entrenamiento, el número de parámetros ni resultados de benchmarks. Todos los datos que se ofrecen a continuación provienen de la model card y de los metadatos del repositorio de Hugging Face; cualquier aspecto no documentado se indica explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada limitada por el texto a sintetizar, no documentada) |
| Tipos de cuantizacion | no disponible (pesos en formato ONNX) |
| Idiomas soportados | aleman (`de-DE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico, un decodificador generativo adversario y un discriminador de múltiples periodos y escalas. El modelo recibe fonemas en alfabeto IPA producidos por espeak-ng y genera forma de onda directamente, sin etapa vocoder separada. El empaquetado para phoonnx convierte los pesos al formato ONNX para su ejecución con la librería homónima.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el hablante o hablantes utilizados, ni sobre si se aplicaron técnicas de ajuste como RLHF (no aplicable en TTS) o fine-tuning específico. La model card únicamente indica el modelo upstream (`nullnullvier/kantodel`) y el idioma de destino. El front-end de texto se delega en `scriptconv`, que normaliza el texto y aplica el fonemizador `EspeakPhonemizer`; la model card advierte que el uso del port espyak en lugar de espeak-ng puede provocar pronunciaciones incorrectas en algunas palabras.

## Capacidades

- Síntesis de voz a partir de texto en alemán (`de-DE`), con salida en fichero WAV mediante `voice.synthesize_wav`.
- Entrada fonémica en alfabeto IPA generada por espeak-ng, lo que permite control fino de la pronunciación si se proporcionan fonemas directamente.
- Integración como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`), seleccionable mediante configuración `mycroft.conf`.
- Ejecución en Python a través de `phoonnx.model_manager.TTSModelManager` y carga de voces por identificador (`piper_community/nullnullvier/de-DE_kantodel`).
- Ejecución en navegador mediante `phoonnx.js`, que soporta voces VITS con entrada espeak o Unicode.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en alemán sobre OVOS: el modelo se instala como plugin `ovos-tts-plugin-phoonnx` y se selecciona en `mycroft.conf`, permitiendo respuestas habladas en un asistente doméstico sin depender de servicios en la nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ser un modelo ONNX compacto (repo de 0,1 GB), puede empaquetarse dentro de una aplicación de escritorio y sintetizar mensajes cortos en local con baja latencia.
- Accesibilidad para usuarios germanoparlantes: conversión de texto seleccionado en pantalla a voz para lectores de pantalla o herramientas de apoyo, con la ventaja de funcionar sin conexión.
- Síntesis en el navegador con phoonnx.js: integración en aplicaciones web que necesiten reproducir texto en alemán sin enviar datos a un servidor, usando el demo de TigreGotico como referencia.
- Generación de avisos pregrabados en sistemas de megafonía o IVR: el modelo permite generar dinámicamente mensajes en alemán para centralitas telefónicas o sistemas de anuncios, sustituyendo grabaciones estáticas.
- Pruebas de pronunciación y fonética: al aceptar fonemas IPA directamente, puede emplearse para validar transcripciones fonémicas o comparar la salida de espeak-ng frente a espyak en palabras concretas.
- Prototipado de pipelines TTS multilingües: combinado con otras voces VITS del catálogo de Phoonnx, sirve para construir un sistema que seleccione la voz según el idioma detectado, añadiendo el alemán a un stack ya existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la naturaleza de VITS, se espera un consumo muy bajo, del orden de cientos de MB, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles; el modelo está empaquetado en ONNX y puede ejecutarse en CPU, por lo que no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño del artefacto.
- Opciones de despliegue: `phoonnx` (Python), `phoonnx.js` (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hf_community_nullnullvier_kantodel | VITS | de-DE | no aplica | MIT | ONNX | Hugging Face, via phoonnx |
| Otras voces VITS del catálogo Phoonnx | VITS | varios | no aplica | variable (segun upstream) | ONNX | Colección VITS de Phoonnx |
| Modelos TTS de gran escala (p. ej. familia XTTS) | no disponible en esta ficha | multilingüe | no disponible | no disponible | no disponible | no disponible |

La comparación con alternativas de gran escala no puede completarse con los datos disponibles; la model card solo remite a la colección de voces VITS empaquetadas por Phoonnx como familia directa de comparación.

## Limitaciones y advertencias

- Modelo monolingüe: solo soporta alemán (`de-DE`); no se documenta cobertura de otras lenguas ni variantes regionales.
- Dependencia de espeak-ng: la calidad de pronunciación depende del fonemizador; con el port espyak algunas palabras pueden pronunciarse incorrectamente, según advierte la propia model card.
- Sin datos de entrenamiento publicados: se desconoce el hablante, el dataset y el proceso de ajuste, lo que dificulta evaluar sesgos de voz (género, acento, edad) o cobertura léxica.
- Riesgo de alucinación acústica: como todo modelo generativo de voz, puede producir artefactos, ruidos o entonaciones anómalas en textos fuera de distribución o con caracteres especiales.
- Licencia MIT: permite uso comercial y modificación, pero la model card remite a la licencia declarada por el upstream (`nullnullvier/kantodel`); conviene verificar que el modelo original mantiene efectivamente MIT.
- Ecosistema específico: el uso está atado a phoonnx y scriptconv; fuera de ese stack requiere conversión o adaptación manual de los pesos ONNX.
- Sin benchmarks publicados: no hay métricas objetivas de calidad (MOS, WER, latencia) que permitan comparar con otras voces.
- Popularidad baja (111 descargas, 0 likes en el momento de la consulta): escasa validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_nullnullvier_kantodel
- Modelo upstream: https://huggingface.co/nullnullvier/kantodel
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección de modelos VITS empaquetados: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
