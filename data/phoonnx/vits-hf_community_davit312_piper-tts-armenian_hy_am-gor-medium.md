# Phoonnx/vits-hf_community_davit312_piper-TTS-Armenian_hy_AM-gor-medium

## Resumen

El modelo `vits-hf_community_davit312_piper-TTS-Armenian_hy_AM-gor-medium` es un sistema de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario davit312 a partir de su proyecto `davit312/piper-TTS-Armenian/v3` y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo convierte texto en armenio (`hy-AM`) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA.

La relevancia de este modelo radica en su carácter especializado: cubre una lengua de bajos recursos como el armenio oriental, un idioma con escasa representación en el ecosistema TTS open source. Al estar empaquetado en formato ONNX y distribuido a través de la librería phoonnx, se integra tanto en aplicaciones Python como en el asistente de voz OVOS, lo que facilita su despliegue en entornos de producción con requisitos moderados de cómputo.

El repositorio ocupa tan solo 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia en CPU o GPU de gama baja. La licencia GPL-2.0 condiciona su uso comercial, un aspecto crítico para cualquier integración en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | armenio (`hy`, variante `hy-AM`) |
| Licencia | GPL-2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado con pérdidas de reconstrucción y adversariales. Este enfoque produce audio de forma directa desde fonemas sin necesidad de un vocoder externo, lo que simplifica el despliegue. El modelo concreto deriva del proyecto piper-TTS-Armenian de davit312, aunque no se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento ni si se aplicaron técnicas de ajuste fino adicionales.

La innovación práctica de este empaquetado reside en la integración del front-end de texto: phoonnx delega en la librería scriptconv la normalización y conversión a fonemas mediante `EspeakPhonemizer`, que requiere espeak-ng instalado en el sistema. La model card advierte de que el port espyak puede generar fonemas distintos a los de espeak-ng y producir errores de pronunciación en algunas palabras, por lo que se recomienda usar espeak-ng nativo en producción.

## Capacidades

- Síntesis de voz en armenio oriental (`hy-AM`) a partir de texto escrito.
- Conversión texto a fonemas IPA mediante espeak-ng o espyak.
- Generación de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integración como plugin de TTS en el asistente de voz OVOS (`ovos-tts-plugin-phoonnx`).
- Ejecución en navegador a través de phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje, al ser un modelo puramente acústico.
- Capacidad multilingüe limitada al armenio; no se documentan otros idiomas.

## Casos de uso

- **Lectura de contenido en armenio**: convertir artículos, noticias o documentación a audio para usuarios con discapacidad visual o para consumo en movilidad, aprovechando la naturaleza end-to-end de VITS que genera audio directamente desde fonemas.
- **Asistentes de voz domésticos con OVOS**: integrar la voz `piper_community/davit312/hy-AM_gor` mediante el plugin `ovos-tts-plugin-phoonnx` para dotar de respuesta hablada en armenio a un asistente local, sin depender de servicios en la nube.
- **Accesibilidad en aplicaciones armenias**: añadir narración por voz a interfaces, formularios o sistemas de navegación dirigidos a hablantes de armenio oriental, con un modelo de 0,1 GB que cabe en dispositivos modestos.
- **Audiolibros y pódcast automatizados**: generar versiones en audio de textos largos en armenio, troceando el texto en frases y sintetizando cada una con `synthesize_wav` para ensamblar el resultado final.
- **Prototipado de interfaces conversacionales**: validar flujos de voz en armenio durante el desarrollo de productos antes de invertir en voces comerciales, gracias a la licencia GPL-2.0 y a la disponibilidad gratuita del modelo.
- **Investigación en TTS de bajos recursos**: usar el modelo como línea base para experimentos de adaptación a otras lenguas o variedades del armenio, comparando con otras voces VITS de la colección de Phoonnx.
- **Síntesis en navegador**: desplegar la voz en una aplicación web mediante phoonnx.js para generar audio en el cliente sin enviar texto a servidores externos, útil en contextos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible con precisión; por el tamaño del repositorio (0,1 GB) se estima un consumo inferior a 1 GB en inferencia, aunque no se documenta oficialmente.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de memoria debería ser suficiente; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- **Consumer GPU**: previsiblemente cabe en GPU de gama baja e incluso en CPU, dado el reducido tamaño del modelo, aunque no hay cifras oficiales de latencia.
- **Opciones de despliegue**: phoonnx (Python), `ovos-tts-plugin-phoonnx` (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-hf_community_davit312_piper-TTS-Armenian_hy_AM-gor-medium | VITS | hy-AM | 0,1 GB (repo) | GPL-2.0 | ONNX |
| Otras voces de la colección VITS de Phoonnx | VITS | variables | no disponible | variable | ONNX |
| Piper TTS (rhasspy) | VITS | múltiples | variable | MIT (mayoría) | ONNX |

La comparación detallada con alternativas concretas de la misma categoría (otras voces VITS para armenio) no está disponible en la información proporcionada. La colección VITS de Phoonnx agrupa modelos equivalentes empaquetados de la misma forma, lo que facilita la sustitución entre voces.

## Limitaciones y advertencias

- **Licencia GPL-2.0**: cualquier uso comercial o distribución derivada debe cumplir las obligaciones de copyleft de la GPL, lo que puede ser incompatible con productos propietarios.
- **Dependencia de espeak-ng**: el front-end requiere espeak-ng instalado; el port espyak puede producir fonemas distintos y errores de pronunciación en algunas palabras.
- **Idioma único**: solo cubre armenio oriental (`hy-AM`); no se documentan otras lenguas ni variantes.
- **Riesgo de alucinación acústica**: como todo modelo TTS, puede generar pronunciaciones incorrectas ante texto con abreviaturas, números, nombres propios o signos de puntuación no normalizados correctamente por scriptconv.
- **Ausencia de benchmarks**: no hay métricas publicadas de calidad (MOS, WER) que permitan evaluar su rendimiento frente a alternativas.
- **Escasa adopción**: 94 descargas y 0 likes en el momento de la consulta, lo que implica poca validación por parte de la comunidad.
- **Sin información de entrenamiento**: se desconoce el dataset, el número de horas de audio y las técnicas de ajuste, lo que dificulta evaluar sesgos o cobertura lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_davit312_piper-TTS-Armenian_hy_AM-gor-medium
- Modelo upstream: https://huggingface.co/davit312/piper-TTS-Armenian/tree/main/v3
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
