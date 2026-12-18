# Suarify/kecil-tts-1m-firdaus

## Resumen

kecil-tts-1m-firdaus es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) con voz masculina, desarrollado por Suarify. Se trata de un estudiante destilado de la voz Firdaus: combina un modelo acústico transformer diminuto de arquitectura tipo Chotu con un vocoder fuente-filtro armónico, todo empaquetado en un único grafo ONNX cuantizado a int8 de menos de 1 MB (983.073 bytes). El modelo tiene 690.342 parámetros (495.684 acústicos y 194.658 del vocoder) y genera audio mono a 24 kHz.

Su relevancia radica en el tamaño extremo: puede ejecutarse en un solo hilo de CPU mediante onnxruntime en Python o en el navegador vía transformers.js, sin que ningún dato salga del dispositivo. Está pensado para escenarios con recursos muy limitados (dispositivos embebidos, web, edge) donde el coste de cómputo y de memoria es crítico. La licencia es CC BY 4.0 y el autor advierte explícitamente de que es una voz experimental priorizada por tamaño, no un sustituto de naturalidad del modelo profesor de tamaño completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer acústico diminuto (tipo Chotu) + vocoder fuente-filtro armónico, exportado como grafo ONNX único |
| Parámetros totales | 690.342 (495.684 acústicos + 194.658 vocoder) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (pesos cuantizados en el grafo ONNX) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras comunes en inglés usadas en el habla malasia |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 983.073 bytes, SHA256 `476C021337BECA89DA7767A7AD18009B4DC6C425BF03E9CFEF0FB82DE43A7ADD`) |

Datos adicionales: salida de audio a 24 kHz mono; entradas `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`); interfaz compatible con los loaders Python/JS de Kecil-TTS.

## Arquitectura y entrenamiento

El modelo se compone de dos módulos: un modelo acústico transformer diminuto de arquitectura tipo Chotu y un vocoder fuente-filtro armónico, ambos fusionados en un único grafo ONNX. El modelo acústico se afinó por completo (full fine-tune) con condicionamiento de prosodia predicha durante 4.000 pasos, enviándose el snapshot 4000. El vocoder se afinó espectralmente a partir del vocoder de Yati sobre características de la voz Firdaus durante 6.000 pasos.

El entrenamiento parte de los pesos de d1teacher2000 (linaje kecil-tts-1m-yati) y se realiza sobre 1.201 filas alineadas del profesor Firdaus (renders del profesor sobre el corpus de 1.261 textos, forzados a alineación con ms_rows, con 60 filas estratificadas reservadas para evaluación), usando estadísticas de características de la voz Firdaus. La exportación emplea la misma receta de cuantización int8 conv-DFT que los estudiantes Yati/Michael. El front-end es Kecil Malay G2P (Apache-2.0).

## Capacidades

- Síntesis de voz a partir de texto en bahasa melayu (malasio), con voz masculina.
- Control de velocidad mediante la entrada `speed` (float32).
- Generación de audio mono a 24 kHz.
- Ejecución en CPU con un solo hilo mediante onnxruntime, o en navegador vía transformers.js.
- Inferencia completamente local (ningún dato abandona el dispositivo).
- Compatibilidad directa con los loaders Python/JS de Kecil-TTS (`KecilTTS.from_pretrained`).
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento extendido: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: el modelo cabe en menos de 1 MB y corre en un hilo de CPU, por lo que puede integrarse en microcontroladores o dispositivos con memoria muy limitada para leer avisos y respuestas cortas en malasio.
- Aplicaciones web offline: mediante transformers.js y ONNX, la síntesis puede ejecutarse íntegramente en el navegador sin enviar texto a un servidor, útil para privacidad y para funcionar sin conexión.
- Atención al cliente en malasio con enrutado local: para mensajes cortos y repetitivos (saludos, confirmaciones, instrucciones), el modelo evita el coste de un TTS en la nube; la calidad en frases largas es limitada según el propio autor.
- Accesibilidad y lectura de texto en pantalla para usuarios malasios: lectura de notificaciones, correos breves o mensajes de interfaz en un entorno de escritorio o móvil con recursos reducidos.
- Prototipado de voces sintéticas en investigación: por su tamaño y licencia permisiva, sirve como base para experimentos de destilación, cuantización o fine-tuning de voces en malasio.
- Sistemas de megafonía o kioscos con hardware barato: generación de avisos pregrabados dinámicamente (horarios, turnos, alertas) donde el coste de cómputo debe ser mínimo.
- Integración en pipelines de CI/CD para pruebas de audio: generación rápida de clips de prueba en malasio sin depender de servicios externos.

## Benchmarks y rendimiento

| Conjunto | Métrica | Profesor Firdaus (v0.1) | kecil-tts-1m-firdaus (ONNX) |
|---|---|---|---|
| Conversacional no visto, 50 frases (nunca entrenadas) | CER mediano (Tiny Malaysian STT) | 0,0509 | 0,2241 |

El tono mediano de las filas del profesor es de aproximadamente 120,1 Hz (rango masculino). El autor reconoce que el modelo queda claramente por detrás del profesor Firdaus de tamaño completo en puntuaciones de reconocimiento y que suena algo robótico en frases largas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto; el grafo ONNX ocupa 983.073 bytes y se ejecuta en CPU. El consumo de memoria en tiempo de ejecución es mínimo (del orden de decenas de MB por el runtime de onnxruntime y los buffers de audio).
- GPU recomendadas: no requiere GPU; está diseñado para CPU de un solo hilo.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (CPU, navegador, embebidos).
- Opciones de despliegue: onnxruntime en Python, transformers.js en JavaScript/navegador, y los loaders Kecil-TTS (`KecilTTS.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecil-tts-1m-firdaus | 690.342 | No disponible | CER mediano 0,2241 en conversacional no visto | CC BY 4.0 | Hugging Face (transformers.js/ONNX) |
| Profesor Firdaus (v0.1, tamaño completo) | No disponible | No disponible | CER mediano 0,0509 en el mismo conjunto | No disponible | Referenciado en la model card |
| kecil-tts-1m-yati | No disponible (linaje base) | No disponible | No disponible | No disponible | Hugging Face (Suarify) |
| kecil-tts-1m-michael | No disponible (mismo linaje) | No disponible | No disponible | No disponible | Hugging Face (Suarify) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo el profesor Firdaus.

## Limitaciones y advertencias

- Calidad de reconocimiento muy inferior al profesor Firdaus de tamaño completo (CER 0,2241 frente a 0,0509 en el conjunto de evaluación).
- Suena algo robótico en frases largas, según el propio autor; es una voz experimental priorizada por tamaño.
- Solo soporta bahasa melayu (Malasia) con palabras comunes en inglés; no es multilingüe.
- Riesgo de alucinación y errores de pronunciación en texto fuera de dominio o con nombres propios no vistos.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio acreditar al autor y mantener la licencia.
- Voz sintética: el autor solicita divulgar explícitamente que el habla es sintética cuando se use.
- El front-end Kecil Malay G2P tiene licencia Apache-2.0; consultar NOTICE para procedencia y divulgación de habla sintética.
- No se han publicado datos de contexto, latencia ni throughput; conviene medirlos antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-firdaus
- Repositorio base del linaje (Yati): https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Paquete JS/TS Kecil-TTS: `@suarify/kecil-tts` (referenciado en la búsqueda web)
- Búsqueda web: Kecil TTS — lightweight Malay text-to-speech (enlace devuelto por la búsqueda, sin URL canónica legible)
