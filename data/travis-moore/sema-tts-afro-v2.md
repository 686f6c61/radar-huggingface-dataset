# travis-moore/sema-tts-afro-v2

## Resumen

Sema Afro TTS v2 es un modelo de síntesis de voz (text-to-speech) multilingüe y expresivo que cubre 23 variedades de lenguas africanas y el inglés, con clonación de voz zero-shot. Lo desarrolla Travis Moore (bajo el proyecto Sema, con Angelo Asante como autor) como capa de voz de una suite de voz-a-voz para lenguas africanas. Se construye como un adaptador LoRA sobre el modelo base openbmb/VoxCPM2, un modelo difusión-autorregresivo de 2B parámetros sin tokenizador que acepta audio de entrada a 16 kHz y genera salida a 48 kHz.

La propuesta diferencial es la clonación de voz entre idiomas: basta una referencia corta y limpia (5-10 segundos) de cualquier voz, incluso si no habla la lengua objetivo, para que el modelo sintetice texto nuevo en esa voz y en la lengua destino, transfiriendo además la emoción de la referencia. El modelo incorpora expresión nativa mediante etiquetas de estilo en texto libre y pausas/risas guiadas por contexto.

Es relevante porque la cobertura de TTS de calidad para lenguas africanas es muy escasa, y este modelo agrupa 23 variedades (twi, yoruba, hausa, amárico, suajili, igbo, zulú, xhosa, afrikáans, lingala, luganda, shona, somalí, oromo y otras) bajo licencia Apache 2.0, con un tamaño de repositorio de 0,1 GB y despliegue mediante la librería voxcpm.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión-autorregresiva sin tokenizador (VoxCPM2: LM + módulo de difusión DiT + AudioVAE + front-end CNN), con adaptador LoRA (rank 64) |
| Parametros totales | 2B (modelo base VoxCPM2); el adaptador LoRA se distribuye como pesos adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 23 variedades: twi (tw), inglés (en), suajili (sw), hausa (ha), yoruba (yo), igbo (ig), amárico (am), zulú (zu), xhosa (xh), afrikáans (af), lingala (ln), luganda (lg), shona (sn), somalí (so), oromo (om), nyanja/chewa (ny), sotho septentrional (nso), wolof (wo), fula (ff), luo, kamba (kam), umbundu (umb), caboverdiano (kea) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB; adaptador LoRA para VoxCPM2) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 aplicado sobre los módulos LM y de difusión (DiT) de VoxCPM2, dejando intactos el AudioVAE y el front-end CNN. VoxCPM2 es un modelo difusión-autorregresivo sin tokenizador de 2B parámetros que procesa audio de entrada a 16 kHz y produce salida a 48 kHz. No es una continuación de los pesos de la versión v1 basada en F5: comparte la receta de datos y los objetivos, pero cambia la arquitectura.

El entrenamiento usó aproximadamente 294 horas y 100.241 clips en mono a 16 kHz: 21 lenguas africanas de FLEURS más inglés (unas 230 h, CC-BY-4.0) combinadas con un conjunto de 63,5 h de twi (KasaSpeech code-switch de KNUST, GhanaNLP/Common Voice multihablante y grabaciones internas). Se entrenó en una única A100-80GB. El modelo alcanza meseta hacia el paso 6.000 y el checkpoint publicado es el paso 18.000 (estado convergido); la pérdida de flow-matching resultó plana y poco informativa, por lo que la calidad se evaluó con ASR en el bucle.

## Capacidades

- Síntesis de voz multilingüe en 23 variedades lingüísticas, con el twi y el code-switch twi-inglés de Ghana procedentes de datos dedicados.
- Clonación de voz zero-shot a partir de una referencia limpia de 5-10 segundos, sin necesidad de que la referencia hable la lengua objetivo.
- Transferencia de emoción entre idiomas: la emoción de la referencia (feliz, triste, enfadada) se traslada a la salida.
- Expresión nativa mediante etiquetas de estilo en texto libre al inicio del texto, y risas y pausas guiadas por contexto.
- Salida de audio a 48 kHz.
- Parámetros de control de inferencia: `cfg_value`, `inference_timesteps` y `retry_badcase_ratio_threshold` para limitar la sobre-generación.
- Soporte de carga del adaptador LoRA sobre el modelo base con `lora_weights_path` y activación mediante `set_lora_enabled(True)`.

## Casos de uso

- Atención al cliente en lenguas africanas: el modelo puede generar respuestas habladas en suajili, hausa o twi usando una voz de marca clonada de una referencia corta, lo que permite desplegar un asistente de voz coherente en mercados donde faltan voces comerciales.
- Audiolibros y contenido educativo: síntesis de texto en lenguas locales con control de emoción mediante etiquetas de estilo, útil para material didáctico en idiomas con poca oferta de TTS.
- Doblaje y localización de vídeo: clonación de la voz de un hablante a partir de una referencia en inglés para generar la misma voz hablando la lengua destino, reduciendo el coste de contratar voces por idioma.
- Accesibilidad y lectura de pantalla: generación de voz para personas con discapacidad visual en lenguas africanas, con la posibilidad de clonar la voz del propio usuario.
- Sistemas de voz-a-voz y agentes conversacionales: integración como capa de síntesis en una suite de voz-a-voz, con control de estilo y pausas para conversaciones multi-turno.
- Generación de audios para publicidad y redes sociales: producción rápida de locuciones expresivas (feliz, triste, enfadada) en múltiples lenguas a partir de una única referencia de voz.
- Prototipado de interfaces de voz: pruebas de concepto con la librería voxcpm en Python, cargando el adaptador sobre VoxCPM2 sin reentrenar.

## Benchmarks y rendimiento

Evaluación con ASR en el bucle: el modelo lee una frase retenida en la lengua objetivo (clonada desde una referencia limpia) y la salida se transcribe con Whisper large-v3; se reporta el error de caracteres (CER) frente al texto objetivo. Son sondas de una sola frase, indicativas y no estudios MOS. Mejor toma por lengua, clonando desde una referencia limpia fuera de la lengua:

| Idioma | CER |
|---|---:|
| Inglés | 0,02 |
| Suajili | 0,03 |
| Hausa | 0,14 |
| Zulú | 0,15 |
| Twi | 0,18 |
| Yoruba | 0,55 |
| Amárico | 0,87 |

Hallazgo destacado: una referencia limpia supera a una referencia en la propia lengua. El suajili obtuvo 0,03-0,04 clonando desde un clip limpio en inglés, mejor que clonando desde su propia referencia en suajili (0,07-0,18). Las lenguas más débiles (yoruba, amárico) se atribuyen a un problema de datos/calidad, no de longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base VoxCPM2 tiene 2B parámetros y el adaptador LoRA ocupa 0,1 GB, por lo que se espera un requisito en el rango de una GPU de gama alta, pero no se han publicado cifras concretas.
- GPU recomendadas: el entrenamiento se realizó en una A100-80GB; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible (no se indica).
- Opciones de despliegue: librería `voxcpm` (Python), cargando el adaptador LoRA sobre `openbmb/VoxCPM2` con `lora_weights_path` y `load_denoiser=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. El propio autor indica que v2 no es una continuación de los pesos de v1 (basada en F5) sino una reconstrucción sobre VoxCPM2, por lo que la comparación directa con v1 no es de arquitectura equivalente.

## Limitaciones y advertencias

- Lenguas débiles: yoruba (CER 0,55) y amárico (CER 0,87) presentan un rendimiento bajo, atribuido a la calidad y cantidad de datos, no a la longitud de las frases.
- Las evaluaciones son sondas de una sola frase con CER vía Whisper large-v3; no son estudios MOS ni evaluaciones exhaustivas.
- Riesgo de sobre-generación: la model card menciona que VoxCPM2 puede sobre-generar y recomienda ajustar `retry_badcase_ratio_threshold` (por ejemplo, 5.0).
- La clonación depende de la claridad de la referencia: una referencia limpia y calmada funciona mejor que una referencia en la propia lengua; referencias ruidosas o de baja calidad degradan el resultado.
- La emoción se transfiere desde la referencia o mediante etiquetas de estilo en texto libre; no hay control fino garantizado por emoción en todas las lenguas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los datos de entrenamiento (FLEURS es CC-BY-4.0 y requiere atribución).
- El modelo es un adaptador LoRA: requiere cargar el modelo base openbmb/VoxCPM2, con los requisitos de hardware y licencia de este.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de producción no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/travis-moore/sema-tts-afro-v2
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Versión v1 (basada en F5): https://huggingface.co/travis-moore/sema-tts-afro
- Proyecto Sema: https://semaink.com
- Autor: https://angeloasante.com
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Whisper large-v3 (evaluación ASR): https://huggingface.co/openai/whisper-large-v3
