# xxy998/tiny-voca-nl

## Resumen

tiny-voca-nl es un modelo experimental de síntesis de voz (text-to-speech) para neerlandés, desarrollado por el usuario xxy998 y publicado en Hugging Face bajo licencia Apache 2.0. Se basa en el proyecto tiny-voca de n4ze3m y está diseñado para generar audio monofónico a 24 kHz con un único hablante, funcionando de forma totalmente offline sobre CPU. El checkpoint en PyTorch contiene 4,54 millones de parámetros y ocupa 18,2 MB, lo que lo convierte en un modelo extremadamente ligero orientado a despliegues locales y entornos con recursos limitados.

El modelo se entrenó desde cero durante 30.000 pasos sobre 9,39 horas de voz sintética en neerlandés, generada con la voz Alex de Piper Voices, que también proporcionó los tiempos de fonemas. Un front end de texto en neerlandés normaliza fechas, cantidades y comas decimales antes de que eSpeak convierta el texto en fonemas. El modelo se distribuye en dos formatos: PyTorch y ONNX, e incluye una corrección posterior de 4.053 parámetros que equilibra pulsos tonales y ruido conformado en tres bandas de frecuencia para reducir el característico sonido zumbante del modelo original.

Su relevancia radica en la combinación de tamaño mínimo, ejecución offline en CPU y disponibilidad en ONNX, lo que facilita la integración en aplicaciones de escritorio, dispositivos embebidos o navegador sin dependencia de servicios en la nube. No obstante, se trata de un modelo experimental con un único hablante y calidad de voz potencialmente mecánica en algunas palabras y finales de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (basada en tiny-voca; síntesis TTS neuronal) |
| Parametros totales | 4,54 millones (checkpoint PyTorch); corrección adicional de 4.053 parámetros |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye en PyTorch y ONNX sin cuantización declarada) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`tiny-voca-nl.pt`, `config.json`) y ONNX (`model.onnx`, `model.json`) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card más allá de indicar que deriva de tiny-voca, un proyecto de TTS neuronal ligero. El modelo genera audio monofónico a 24 kHz con un único hablante y está pensado para inferencia en CPU. El entrenamiento se realizó desde cero durante 30.000 pasos sobre 9,39 horas de voz sintética en neerlandés, empleando la voz Alex de Piper Voices para generar el audio y los tiempos de fonemas. El pipeline incluye un front end de texto en neerlandés que normaliza fechas, cantidades y comas decimales, seguido de eSpeak para la conversión a fonemas.

Una innovación destacable es el paso de ajuste posterior: se añadieron 4.053 parámetros sin modificar los pesos base, con el objetivo de corregir el sonido zumbante que producía el modelo original. Esta corrección ajusta el balance entre pulsos tonales y ruido conformado en tres bandas de frecuencia durante la síntesis, y está incluida en ambos formatos distribuidos. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Síntesis de voz en neerlandés a partir de texto, con salida de audio monofónico a 24 kHz.
- Ejecución totalmente offline sobre CPU, sin dependencia de servicios externos.
- Normalización de texto en neerlandés: fechas, cantidades y comas decimales antes de la fonemización.
- Conversión de texto a fonemas mediante eSpeak NG con datos de idioma neerlandés.
- Inferencia en PyTorch (texto a audio) y en ONNX (entrada de IDs de fonemas y valores de estrés, no texto crudo).
- Demo ejecutable en el navegador a través de un Space de Hugging Face.
- Un único hablante (voz Alex de Piper); no soporta cambio de voz ni multihablante.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión ni audio de entrada.

## Casos de uso

- Lectura de notificaciones y alertas en aplicaciones de escritorio: el modelo puede sintetizar mensajes cortos en neerlandés en CPU sin conexión, integrándose en un servicio local que reciba texto y devuelva un WAV de 24 kHz.
- Asistentes de voz embebidos en dispositivos con recursos limitados: sus 4,54 millones de parámetros y 18,2 MB permiten desplegarlo en hardware de baja potencia donde otros modelos TTS no caben.
- Accesibilidad para usuarios neerlandófonos: conversión de texto a voz para lectores de pantalla o interfaces de accesibilidad que requieran funcionamiento offline y baja latencia.
- Automatización de avisos en kioscos o terminales de información: generación de anuncios pregrabados o dinámicos (por ejemplo, horarios de trenes) con el front end de normalización de fechas y cantidades.
- Pruebas y prototipado de pipelines TTS: al ser un modelo pequeño y con formatos PyTorch y ONNX, sirve como banco de pruebas para validar integraciones de síntesis antes de migrar a modelos mayores.
- Aplicaciones web sin backend de inferencia: la variante ONNX y el Space de demostración permiten ejecutar la síntesis en el navegador o en un servidor ligero sin GPU.
- Generación de audio para contenidos educativos o de divulgación en neerlandés: locuciones de texto largo con un único hablante, aceptando la calidad mecánica en algunas palabras y finales de frase.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. El checkpoint PyTorch ocupa 18,2 MB y el ONNX un tamaño no especificado (el repositorio completo figura como 0,0 GB).
- GPU recomendadas: no se requieren; no se documenta soporte ni optimización para GPU.
- Cabe en cualquier GPU consumer, pero el caso de uso previsto es CPU.
- Opciones de despliegue: inferencia PyTorch mediante la CLI `tiny-voca-nl-speak` (Python 3.12, `uv`, eSpeak NG 1.52.0 con datos de neerlandés) y runtime ONNX que acepta IDs de fonemas y valores de estrés.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| tiny-voca-nl | 4,54 M (+4.053 de corrección) | no disponible | neerlandés | Apache 2.0 | PyTorch, ONNX | Hugging Face, demo en navegador |
| Piper (voces nl_NL) | no disponible | no disponible | múltiples, incl. neerlandés | no disponible en la información | ONNX | Hugging Face (rhasspy/piper-voices) |
| tiny-voca (base) | no disponible | no disponible | no disponible | no disponible en la información | no disponible | GitHub (n4ze3m/tiny-voca) |

La comparación se limita a los proyectos citados en la model card; no se dispone de datos de rendimiento ni de especificaciones completas de las alternativas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo califica como tal, sin garantías de calidad en producción.
- Calidad de voz limitada: algunas palabras y finales de frase pueden sonar mecánicos pese a la corrección del sonido zumbante.
- Un único hablante: no permite seleccionar voces ni estilos.
- Entrenado exclusivamente con voz sintética (9,39 horas generadas con Piper), lo que puede introducir artefactos propios del generador y limitar la naturalidad.
- Solo neerlandés: no se documenta soporte de otros idiomas.
- La variante ONNX no acepta texto crudo, sino IDs de fonemas y valores de estrés, lo que exige un front end externo.
- Dependencia de eSpeak NG 1.52.0 con datos de neerlandés para la inferencia PyTorch desde texto.
- Riesgo de alucinación no aplica en el sentido habitual de generación de texto, pero sí puede producir pronunciaciones incorrectas o audio defectuoso en entradas no cubiertas por el front end.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de tiny-voca conviene verificar la licencia del proyecto base y de las voces Piper empleadas en el entrenamiento.
- Sin datos publicados de benchmarks, latencia ni throughput, lo que dificulta evaluar su idoneidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xxy998/tiny-voca-nl
- Demo en navegador (Space): https://huggingface.co/spaces/xxy998/tiny-voca-nl
- Repositorio fuente (front end neerlandés, demo y entrenamiento): https://github.com/tetsuo/tiny-voca-nl
- Proyecto tiny-voca base: https://github.com/n4ze3m/tiny-voca
- Voces Piper (voz Alex nl_NL): https://huggingface.co/rhasspy/piper-voices/tree/e929968c3761f1c281875787685a745863db838d/nl/nl_NL/alex/medium
- Checkpoint PyTorch: https://huggingface.co/xxy998/tiny-voca-nl/resolve/main/tiny-voca-nl.pt
- Modelo ONNX: https://huggingface.co/xxy998/tiny-voca-nl/resolve/main/onnx/model.onnx
- Metadatos ONNX: https://huggingface.co/xxy998/tiny-voca-nl/resolve/main/onnx/model.json
- Muestra de audio: https://huggingface.co/xxy998/tiny-voca-nl/resolve/main/sample.wav
