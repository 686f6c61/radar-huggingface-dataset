# robadugna/rtts2-selective85

## Resumen

`robadugna/rtts2-selective85` es un modelo de síntesis de voz (text-to-speech) derivado de `IndexTeam/IndexTTS-2`, desarrollado por el usuario robadugna y publicado en Hugging Face. Se trata de un ajuste o variante de afinación selectiva (el sufijo "selective85" sugiere un ajuste parcial de parámetros al 85 %) del modelo base de IndexTeam, orientado a la generación de audio hablado de alta calidad y con soporte multilingüe.

El modelo es relevante porque IndexTTS-2 es una de las referencias abiertas en TTS de última generación con soporte de clonación de voz y control emocional, y esta variante amplía el soporte de idiomas a amárico (`am`), inglés (`en`), oromo (`om`) y tigriña (`ti`), un conjunto poco habitual en modelos TTS públicos. La licencia es la original del modelo base (`indextts2-license`), lo que condiciona el uso comercial.

La información pública disponible es limitada: la model card apenas contiene la cabecera de licencia, por lo que muchas especificaciones se indican como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de IndexTeam/IndexTTS-2) |
| Parámetros totales | No disponible (repositorio de 20.0 GB en safetensors) |
| Parámetros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors, precisión no especificada) |
| Idiomas soportados | Amárico (am), inglés (en), oromo (om), tigriña (ti) |
| Licencia | indextts2-license |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de esta variante en la model card. El modelo base declarado es `IndexTeam/IndexTTS-2`, un sistema de síntesis de voz basado en modelos generativos modernos, pero no se dispone de detalles públicos en la información proporcionada sobre su estructura concreta (transformer, difusión, etc.).

El nombre del repositorio (`selective85`) apunta a un proceso de ajuste selectivo de parámetros, pero no hay documentación que confirme el método de entrenamiento, el volumen de datos, la composición del dataset ni si se emplearon técnicas de RLHF/DPO. Toda esta información debe considerarse no disponible.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto, tarea declarada en el pipeline del modelo.
- Soporte multilingüe limitado a cuatro idiomas: amárico, inglés, oromo y tigriña.
- Hereda las capacidades del modelo base IndexTTS-2 en cuanto a calidad de voz y posible clonación, aunque no se detallan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio de entrada): no disponible.

## Casos de uso

- **Síntesis de voz en inglés para contenido digital**: generación de narraciones, audiolibros o locuciones a partir de texto en inglés, aprovechando el soporte nativo del idioma.
- **Accesibilidad para comunidades de lenguas etíopes**: conversión de texto a voz en amárico, oromo y tigriña, útil para aplicaciones de lectura asistida y acceso a información para personas con discapacidad visual.
- **Locución para medios locales**: producción de audio en amárico u oromo para radios locales, boletines y contenidos educativos donde hay escasez de voces sintéticas de calidad.
- **Prototipado de asistentes de voz**: integración del modelo en pipelines de generación de audio para asistentes conversacionales en fase de prototipo, dados los 20 GB de pesos en safetensors.
- **Generación de audio para e-learning**: creación de materiales educativos narrados en inglés y en lenguas regionales etíopes, reduciendo costes de grabación.
- **Investigación en TTS multilingüe**: estudio comparativo de variantes afinadas de IndexTTS-2 para evaluar el impacto del ajuste selectivo en la calidad de la voz en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 20.0 GB en safetensors sugiere que la carga completa en FP16 requiere del orden de 20 GB o más de VRAM, aunque la precisión real no se especifica.
- GPU recomendadas: no disponible (no hay documentación del autor sobre GPUs validadas).
- Encaje en GPU de consumo: no disponible; si los pesos estuvieran en FP16, sería necesario cuantizar para caber en GPU de 24 GB.
- Opciones de despliegue: no disponibles en la información proporcionada; la librería declarada es PyTorch, por lo que se requiere un entorno Python con PyTorch y los scripts del modelo base IndexTTS-2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robadugna/rtts2-selective85 | No disponible (~20 GB en safetensors) | No disponible | am, en, om, ti | indextts2-license | Hugging Face (154 descargas) |
| IndexTeam/IndexTTS-2 (modelo base) | No disponible | No disponible | No disponible | indextts2-license | Hugging Face |
| Otros TTS multilingües | No disponible | No disponible | No disponible | Variable | No disponible |

No se dispone de datos suficientes para comparativas cuantitativas. El único punto de comparación directo es el modelo base `IndexTeam/IndexTTS-2`, del que esta variante deriva y con el que comparte licencia.

## Limitaciones y advertencias

- La model card es prácticamente vacía: no hay información verificable sobre arquitectura, entrenamiento, calidad ni uso recomendado.
- Sesgos conocidos: no documentados; los modelos TTS heredan sesgos de los datos de entrenamiento (acentos, género, calidad de grabación de las voces de referencia).
- Riesgo de alucinación: en TTS se traduce en artefactos de audio, pronunciación incorrecta o saltos en la lectura del texto; no hay evaluación publicada.
- Limitaciones de idioma: el soporte se limita a amárico, inglés, oromo y tigriña; no se documenta cobertura de otros idiomas.
- Restricciones de licencia: la licencia `indextts2-license` debe revisarse antes de cualquier uso comercial; no se incluyen aquí sus términos.
- Uso en producción: dado el escaso número de descargas (154) y la ausencia de documentación, no es recomendable como dependencia crítica en producción sin validación interna.
- El tamaño del repositorio (20.0 GB) implica un coste significativo de almacenamiento y descarga.

## Enlaces

- Hugging Face: https://huggingface.co/robadugna/rtts2-selective85
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2
- Licencia: https://huggingface.co/IndexTeam/IndexTTS-2/blob/main/LICENSE.txt
