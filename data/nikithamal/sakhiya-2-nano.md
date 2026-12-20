# NikitHamal/sakhiya-2-nano

## Resumen

Sakhiya 2 Nano es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal. Se trata de un modelo neuronal extremadamente compacto, con 152.000 parámetros (152K), diseñado específicamente para entornos con recursos muy limitados y conexiones de baja velocidad. Su arquitectura es un grafo único de extremo a extremo para TTS, con una frecuencia de muestreo de 24.000 Hz en mono.

El modelo se distribuye en tres formatos de peso: ONNX en FP16 (725 KB) para servidores o GPU, ONNX en INT8 (242 KB) para CPU y navegador, y GGUF en cuantización Q8_0 (229 KB) para C++ nativo y WebAssembly con SIMD. Esta variedad de formatos lo hace adecuado tanto para despliegue en servidor como para ejecución en el navegador o en dispositivos embebidos.

Su relevancia radica en que permite generar voz en nepalí con un consumo de recursos mínimo: un factor de tiempo real (RTF) de 0,008x en CPU con ONNX, lo que significa que puede sintetizar audio aproximadamente 125 veces más rápido que el tiempo real. Está pensado para aplicaciones de accesibilidad, lectura de texto y asistentes de voz en contextos donde no hay acceso a infraestructura de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo único de extremo a extremo para TTS neuronal |
| Parametros totales | 152K (151.990 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | FP16 (ONNX), INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (ne) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (FP16, INT8), GGUF (Q8_0), config.json |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de grafo único de extremo a extremo para síntesis de voz neuronal. No se dispone de información detallada sobre la composición interna del grafo (tipo de capas, mecanismos de atención, codificador de fonemas o decodificador de audio) en la información proporcionada.

Tampoco se han publicado datos sobre el conjunto de entrenamiento, el número de tokens o horas de audio utilizadas, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. La model card menciona un benchmark de 32 prompts en nepalí con un WER (tasa de error de palabras) de 15,56% y un CER (tasa de error de caracteres) de 4,73% en modo de bucle cerrado, lo que indica que el modelo fue evaluado con reconocimiento automático de voz sobre sus propias salidas. No se detalla la innovación técnica concreta más allá de la compacidad extrema del modelo.

## Capacidades

- Síntesis de voz en nepalí a partir de texto, con salida de audio mono a 24.000 Hz.
- Ejecución en navegador mediante ONNX Runtime Web y SDK JavaScript (`sakhiya.js`).
- Ejecución en servidor con ONNX Runtime (Python/C++) en FP16 o INT8.
- Ejecución nativa en C++ y WebAssembly con SIMD mediante el artefacto GGUF Q8_0.
- Configuración de símbolos fonémicos, hablante y parámetros de audio mediante `config.json`.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio de entrada).
- Capacidad multilingüe limitada al nepalí (ne).

## Casos de uso

- Lectura de texto en nepalí para accesibilidad: el modelo puede convertir texto en voz para personas con discapacidad visual o dificultades de lectura, ejecutándose en el navegador con el artefacto INT8 de 242 KB sin necesidad de servidor.
- Asistentes de voz en dispositivos embebidos: gracias a su tamaño de 152K parámetros y al factor de tiempo real de 0,008x en CPU, puede integrarse en dispositivos con recursos mínimos para generar respuestas habladas en nepalí.
- Aplicaciones web de bajo ancho de banda: el artefacto GGUF Q8_0 de 229 KB permite descargar el modelo en conexiones lentas y ejecutarlo en WebAssembly con SIMD, ideal para zonas con conectividad limitada.
- Sistemas de anuncios y avisos automatizados: puede sintetizar mensajes pregrabados dinámicamente en nepalí para transporte público, comercios o servicios públicos, con despliegue en servidor usando FP16 ONNX.
- Integración en pipelines de accesibilidad para aplicaciones móviles o web: el SDK JavaScript permite cargar el modelo y reproducir texto en nepalí con una API sencilla (`Sakhiya.load` y `voice.play`).
- Prototipado e investigación en TTS de bajos recursos: el modelo sirve como base para experimentos de síntesis de voz en nepalí con requisitos de cómputo mínimos, aunque la licencia restringe el entrenamiento de otros modelos de voz con sus salidas o pesos.
- Educación y aprendizaje de nepalí: puede utilizarse para generar pronunciaciones de texto en nepalí en aplicaciones educativas, con atribución obligatoria según la licencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER en bucle cerrado (32 prompts en nepalí) | 15,56% |
| CER en bucle cerrado (32 prompts en nepalí) | 4,73% |
| Factor de tiempo real en CPU (ONNX) | 0,008x |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (725 KB en FP16, 242 KB en INT8, 229 KB en Q8_0), más el overhead del runtime de ONNX o del intérprete GGUF.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU y navegador, aunque el artefacto FP16 ONNX puede ejecutarse en GPU mediante ONNX Runtime.
- Cabe en cualquier GPU consumer, así como en CPU y en navegador; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python/C++), ONNX Runtime Web (Node.js/navegador), SDK JavaScript `sakhiya.js`, C++ nativo y WebAssembly SIMD con el artefacto GGUF.
- Latencia y throughput: factor de tiempo real de 0,008x en CPU con ONNX, lo que equivale a sintetizar audio aproximadamente 125 veces más rápido que el tiempo real. No se proporcionan cifras de latencia absoluta ni throughput en otros entornos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No se han identificado alternativas de TTS en nepalí con parámetros, contexto, rendimiento o licencia comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, pero al ser un modelo entrenado únicamente en nepalí, su cobertura dialectal y de registros puede ser limitada.
- Riesgo de alucinación: en TTS, el riesgo se traduce en errores de pronunciación o prosodia; el WER del 15,56% en el benchmark de 32 prompts indica que aproximadamente una de cada seis palabras puede contener errores en condiciones de evaluación en bucle cerrado.
- Limitaciones de contexto o idioma: el modelo solo soporta nepalí (`ne`); no se menciona soporte para otros idiomas ni para mezcla de idiomas.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" más enlace a https://github.com/NikitHamal/Sakhiya). Prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con las salidas o pesos, y la suplantación de identidad.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que es un lanzamiento reciente o poco adoptado; no se dispone de datos de robustez en producción ni de evaluación con voces o acentos diversos. La licencia "preview" implica que los términos pueden cambiar en versiones futuras.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-nano
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
- Licencia de modelos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
