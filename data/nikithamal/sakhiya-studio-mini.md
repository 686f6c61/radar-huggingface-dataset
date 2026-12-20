# NikitHamal/sakhiya-studio-mini

## Resumen

Sakhiya Studio Mini es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal. Con 7,9 millones de parámetros y un total de 13,41 MB en formato ONNX, está diseñado para generar audio mono a 24 kHz en CPU o GPU mediante ONNX Runtime. Combina un backbone de texto y prosodia con un decodificador acústico de Flow Matching condicional de 4 pasos y un vocoder neuronal compacto.

El modelo resuelve la necesidad de TTS ligero para nepalí, un idioma con pocos recursos en el ecosistema de voz sintética. Su reducido tamaño lo hace apto para despliegue en navegador (Web SDK) y en entornos con recursos limitados, con un factor de tiempo real de 0,055x en CPU. Es relevante por su enfoque de arquitectura compacta basada en flow matching y por su licencia permisiva para uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto-prosodia + Flow Matching condicional de 4 pasos + vocoder neuronal compacto |
| Parametros totales | 7,9M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (backbone), FP16 (decodificador acústico y vocoder) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (`mini_backbone.int8.onnx`, `mini_cfm_4step.fp16.onnx`, `mini_vocos.fp16.onnx`) |

## Arquitectura y entrenamiento

El modelo se compone de tres grafos ONNX independientes: un backbone de texto y prosodia cuantizado a INT8 (3,40 MB), un decodificador acústico de Flow Matching condicional de 4 pasos en FP16 (5,12 MB) y un vocoder neuronal en FP16 (4,89 MB) que convierte mel de 100 bins a audio de 24 kHz. La generación utiliza 4 pasos por defecto, temperatura de 0,5, velocidad de 1,04 y un filtro high-shelf de -3,0 dB a 7500 Hz, según la configuración incluida en `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es el uso de Flow Matching condicional en solo 4 pasos, lo que reduce el coste de inferencia frente a modelos de difusión con más pasos.

## Capacidades

- Síntesis de voz (text-to-speech) en nepalí a 24 kHz mono.
- Generación de audio en CPU o GPU mediante ONNX Runtime.
- Ejecución en navegador mediante el SDK web de Sakhiya (`sakhiya.js`).
- Control de velocidad de habla (`default_speed: 1.04`).
- Control de temperatura de muestreo (`default_temp: 0.5`).
- Procesamiento de texto a fonemas (G2P) en el frontend, según la guía de integración.
- No se dispone de información sobre tool calling, agentes, razonamiento multilingüe ni capacidades de visión o audio de entrada.

## Casos de uso

- Lectura de contenido en nepalí en aplicaciones web: el modelo puede integrarse mediante el SDK de navegador para narrar artículos o noticias en nepalí sin servidor dedicado, gracias a su tamaño de 13,41 MB y ejecución en CPU.
- Asistentes de voz embebidos: su factor de tiempo real de 0,055x en CPU permite generar respuestas habladas en tiempo real en dispositivos con recursos limitados.
- Accesibilidad para personas con discapacidad visual: síntesis de texto a voz en nepalí para lectores de pantalla o aplicaciones de accesibilidad.
- Sistemas de anuncios y avisos automatizados: generación de mensajes de voz para transporte, comercio o servicios públicos en nepalí.
- Prototipado de aplicaciones de voz en investigación: modelo ligero para experimentar con flow matching y TTS de bajo coste sin necesidad de GPU.
- Educación y aprendizaje de idiomas: generación de audio de referencia en nepalí para materiales didácticos.
- Integración en pipelines de ONNX Runtime en Python, Node.js o C++: despliegue en servidores ligeros o edge computing con los tres grafos ONNX.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER (cerrado) | 13,78% (benchmark de 32 prompts en nepalí) |
| CER (cerrado) | 2,88% (benchmark de 32 prompts en nepalí) |
| Factor de tiempo real en CPU (ONNX) | 0,055x |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa 13,41 MB en total y puede ejecutarse en CPU.
- GPU recomendadas: no disponible; el modelo está optimizado para CPU mediante ONNX Runtime, aunque puede ejecutarse en GPU.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales.
- Opciones de despliegue: ONNX Runtime (Python, Node.js, C++, Web) y el SDK web de Sakhiya (`sakhiya.js`).
- Latencia y throughput: factor de tiempo real de 0,055x en CPU, lo que implica que genera audio más rápido que tiempo real en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- Solo soporta nepalí (`ne`); no hay información sobre otros idiomas.
- La licencia Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" y enlace a https://github.com/NikitHamal/Sakhiya).
- Prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con las salidas o pesos, y la suplantación de identidad.
- El WER de 13,78% en el benchmark de 32 prompts indica un margen de error no despreciable en la transcripción cerrada.
- No se dispone de información sobre sesgos, riesgo de alucinación en audio o limitaciones de contexto.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creación indicada es 2026-12-20, dato que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-studio-mini
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
