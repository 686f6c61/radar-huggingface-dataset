# semfence/pingo-ptbr

## Resumen

pingo-ptbr es un sistema completo de texto a voz (TTS) para portugués de Brasil desarrollado por SemFence (autor: Gustavo Toledo). Su propuesta es radical: todo el sistema —modelo acústico más vocoder— cabe en un único archivo de 0,87 MB y suma 1.086.678 parámetros en total. Se compone de un modelo acústico propio de 270.081 parámetros, entrenado desde cero, y un vocoder FARGAN de 816.597 parámetros congelado procedente de PiVo. El resultado es audio mono a 16 kHz con dos voces sintéticas: F_s4 (femenina) y M_sm4 (masculina).

El modelo está pensado para ejecutarse en CPU, tanto con MLX sobre Apple Silicon (aproximadamente 24 veces el tiempo real en un M4) como en el navegador mediante ONNX Runtime Web. En inferencia no requiere PyTorch, modelo profesor, codificador de voz ni conexión de red, lo que lo hace adecuado para escenarios de privacidad estricta y despliegue en dispositivos con recursos mínimos.

Se trata de un modelo de investigación, no de producción: las palabras se entienden con claridad, pero el vocoder de 16 kHz confiere a la voz una textura metálica y un timbre de "llamada telefónica". Es uno de tres experimentos de SemFence en voz pequeña para portugués de Brasil, junto a pivo-ptbr y tiny-voca-ptbr, cada uno con un enfoque distinto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico propio (ancho 64) + vocoder FARGAN congelado (PiVo) |
| Parametros totales | 1.086.678 (270.081 acustico + 816.597 vocoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos de 5 a 8 bits (mas bits en capas sensibles); variante w96 con mayor ancho |
| Idiomas soportados | Portugues de Brasil (pt-BR) unicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.bin` propietario (MLX), ONNX para navegador |

## Arquitectura y entrenamiento

El sistema separa dos componentes: un modelo acústico de 270.081 parámetros, entrenado desde cero por SemFence, que predice las características de la voz, y un vocoder FARGAN de 816.597 parámetros que las convierte en audio. El modelo acústico emplea un ancho de 64, más estrecho que el del pivo-ptbr (ancho 96), y cada peso se almacena con 5 a 8 bits en lugar de 32, asignando más bits a las capas más sensibles. El vocoder se mantiene congelado y proviene de PiVo.

El entrenamiento se apoyó en los conjuntos de datos semfence/ptbr-synthetic-speech y semfence/ptbr-sentences. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en TTS). La innovación principal es la compresión extrema del sistema completo en un único archivo de 0,87 MB sin sacrificar inteligibilidad, con inferencia sin PyTorch ni conexión de red.

## Capacidades

- Síntesis de voz (texto a voz) en portugués de Brasil con dos voces: F_s4 (femenina) y M_sm4 (masculina).
- Generación de audio mono a 16 kHz con vocoder incluido.
- Control de velocidad de habla mediante el parámetro `--speed`.
- Síntesis desde texto directo o desde archivo de texto (`--text-file`).
- Ejecución en CPU con MLX en Apple Silicon y en navegador con ONNX Runtime Web.
- Procesamiento local sin conexión de red ni envío de datos a servidores.
- Pronunciación de números, fechas y valores monetarios en formato brasileño (por ejemplo, 15h30, 14/03/2026, R$ 1.250,50).
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Lectura por voz en aplicaciones de accesibilidad: el modelo puede convertir texto en audio localmente en el dispositivo, sin enviar contenido a la nube, lo que resulta adecuado para usuarios con requisitos de privacidad.
- Asistentes de voz embebidos en el navegador: gracias a ONNX Runtime Web, se puede integrar en una página web para leer notificaciones o contenido sin backend adicional.
- Prototipado rápido de interfaces de voz en portugués de Brasil: su tamaño de 0,87 MB permite incluirlo en repositorios y demos sin infraestructura pesada.
- Aplicaciones de IoT y dispositivos con recursos limitados: al ejecutarse en CPU y ocupar menos de un megabyte, cabe en hardware modesto para avisos hablados.
- Generación de audiolibros o contenido narrado de bajo coste: útil para pruebas de concepto y contenido no crítico donde la calidad telefónica sea aceptable.
- Educación y aprendizaje de idiomas: lectura de frases y vocabulario en portugués de Brasil con dos timbres distintos para practicar comprensión auditiva.
- Investigación en TTS de bajo consumo: sirve como base reproducible para experimentos de compresión y cuantización en síntesis de voz.

## Benchmarks y rendimiento

| Metrica | pingo-ptbr | pingo-ptbr-w96 | pivo-ptbr (float32) |
|---|---:|---:|---:|
| Archivo de pesos | 0,87 MB | 1,09 MB | 5,6 MB |
| Parametros (acustico + vocoder) | 270.081 + 816.597 | 584.897 + 816.597 | 584.897 + 816.597 |
| WER en MiniMax `pt`, F_s4 / M_sm4 | 0,86% / 0,81% | 0,81% / 1,00% | 0,95% / 0,95% |

No se han publicado otros resultados de benchmarks (MOS, similitud de hablante, latencia detallada) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y ocupa 0,87 MB en disco.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier GPU consumer, aunque no es su objetivo; también en Apple Silicon (MLX) y en navegador (ONNX Runtime Web).
- Opciones de despliegue: MLX en macOS con Apple Silicon (script `inference.py`), ONNX Runtime Web para navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 24 veces el tiempo real en un Apple M4 según el autor; no se proporcionan cifras de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (MiniMax pt) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pingo-ptbr | 1.086.678 | no disponible | 0,86% / 0,81% | CC-BY-4.0 | Hugging Face |
| pingo-ptbr-w96 | 1.401.494 | no disponible | 0,81% / 1,00% | CC-BY-4.0 | Hugging Face |
| pivo-ptbr | 1.401.494 | no disponible | 0,95% / 0,95% | no disponible | Hugging Face |
| tiny-voca-ptbr | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo portugués de Brasil: no lee portugués europeo ni otras lenguas.
- Modelo de investigación: el vocoder de 16 kHz produce un timbre metálico y de "llamada telefónica"; no está pensado para producción de alta calidad.
- Riesgo de pronunciación incorrecta en palabras fuera del dominio de entrenamiento o con grafías poco frecuentes.
- No se han medido ni publicado métricas de calidad perceptual (MOS) ni de similitud de hablante.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del vocoder FARGAN heredado de PiVo.
- No soporta tool calling, agentes, visión ni audio de entrada.
- La inferencia principal está orientada a Apple Silicon (MLX) y navegador (ONNX); el soporte en otras plataformas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semfence/pingo-ptbr
- Demo en navegador: https://huggingface.co/spaces/semfence/pingo-ptbr-demo
- Modelo pivo-ptbr: https://huggingface.co/semfence/pivo-ptbr
- Modelo tiny-voca-ptbr: https://huggingface.co/semfence/tiny-voca-ptbr
- Vocoder PiVo de origen: https://huggingface.co/empero-ai/PiVo-1.4M
- Dataset semfence/ptbr-synthetic-speech: https://huggingface.co/datasets/semfence/ptbr-synthetic-speech
- Dataset semfence/ptbr-sentences: https://huggingface.co/datasets/semfence/ptbr-sentences
- Sitio del autor: https://semfence.com
