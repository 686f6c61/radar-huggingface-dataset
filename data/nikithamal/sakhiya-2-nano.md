# NikitHamal/sakhiya-2-nano

## Resumen

Sakhiya 2 Nano es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, diseñado para funcionar en dispositivos con recursos muy limitados y conexiones lentas. Con unos 178K parámetros y un peso de 237 KB en ONNX INT8 (o 211 KB en GGUF Q8_0), es probablemente uno de los modelos TTS de menor tamaño publicados para un idioma concreto, lo que lo hace viable incluso en navegadores web y microcontroladores.

La arquitectura combina un codificador-decodificador neuronal ligero con el sintetizador acústico de filtro-fuente LayaSF, generando audio mono a 24 kHz directamente en CPU con un factor de tiempo real de 0,100x. El modelo reporta un WER de 10,22% y un CER de 2,44% en un benchmark de 32 prompts en nepalí.

Su relevancia radica en la combinación de tamaño extremo, licencia permisiva para uso comercial con atribución y disponibilidad en formatos de despliegue universal (ONNX y GGUF), lo que permite integrar TTS en nepalí en aplicaciones web, móviles o sistemas embebidos sin infraestructura de GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acústico de filtro-fuente (LayaSF) |
| Parámetros totales | 178K (180.854 según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (es un modelo TTS, no maneja contexto textual extendido) |
| Tipos de cuantización | INT8 (ONNX), Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 |
| Formato de pesos | ONNX (INT8) y GGUF (Q8_0) |
| Frecuencia de muestreo | 24.000 Hz, mono |
| Tamaño de peso ONNX (INT8) | 237 KB |
| Tamaño de peso GGUF (Q8_0) | 211 KB |
| Factor de tiempo real en CPU (ONNX) | 0,100x |

## Arquitectura y entrenamiento

Sakhiya 2 Nano se compone de un codificador de fonemas y prosodia (`laya_enc.int8.onnx`, 86 KB) y un decodificador de parámetros acústicos (`laya_dec.int8.onnx`, 151 KB), ambos cuantizados a INT8. Estos módulos producen parámetros acústicos que alimentan el sintetizador de filtro-fuente LayaSF, una implementación DSP de referencia disponible en `docs/laya_sf.js` dentro del repositorio del autor. El resultado es una señal de audio mono a 24 kHz.

El modelo está pensado para ejecutarse en CPU con un factor de tiempo real de 0,100x (es decir, genera 10 veces más rápido que tiempo real en CPU según el autor). No se han proporcionado detalles sobre la composición del dataset de entrenamiento, el número de tokens o la duración del audio usado, ni si hubo fases de RLHF, DPO o ajuste fino preferencial. El repositorio incluye un archivo `config.json` con la tabla de símbolos fonéticos y los parámetros DSP del sintetizador de filtro-fuente.

## Capacidades

- Generación de voz en nepalí a partir de texto con calidad de inteligibilidad moderada (WER 10,22%, CER 2,44% en un benchmark de 32 prompts).
- Síntesis de audio mono a 24 kHz mediante filtro-fuente DSP.
- Ejecución en navegador mediante un SDK JavaScript (`sakhiya.js`) y en servidor mediante ONNX Runtime.
- Cuantización nativa a INT8 (ONNX) y Q8_0 (GGUF), lo que reduce el peso a 200-240 KB.
- Ligero: cabe en entornos con menos de 1 MB de memoria para pesos.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; no es un modelo de lenguaje general.
- Idioma único: nepalí (`ne`).

## Casos de uso

- Interfaces web accesibles en nepalí: cargar `sakhiya.js` y el modelo ONNX directamente en el navegador sin servidor de backend, permitiendo TTS en páginas estáticas y aplicaciones PWA para usuarios con conexión lenta.
- Dispositivos embebidos y IoT: ejecución en CPU de microcontroladores o Raspberry Pi con 211 KB de pesos GGUF para anuncios, avisos locutorales y lectura de texto en dispositivos sin GPU.
- Aplicaciones móviles sin conexión: TTS local en apps de lectores de texto, diccionarios o asistentes en nepalí, reduciendo la dependencia de APIs en la nube en zonas con conectividad intermitente.
- Sistemas de accesibilidad: lectura de contenido web o notificaciones para personas con discapacidad visual en nepalí con un coste computacional mínimo.
- Prototipado de asistentes conversacionales o IVR en nepalí: integrar el modelo como módulo de salida de voz en pipelines ligeros o en centros de atención telefónica de bajo presupuesto.
- Educación y aprendizaje de idiomas: generar pronunciaciones de ejemplo para aplicaciones de aprendizaje del nepalí en contextos offline o en material didáctico empaquetado.
- Integración en entornos de CI/CD de bajo coste: generar locuciones pregrabadas de demostración en pruebas automatizadas o pipelines de documentación hablada sin infraestructura GPU.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| WER (closed-loop) | 10,22% | Benchmark de 32 prompts en nepalí |
| CER (closed-loop) | 2,44% | Benchmark de 32 prompts en nepalí |
| Factor de tiempo real (CPU, ONNX) | 0,100x | Según el autor, genera ~10x más rápido que tiempo real |

No se han publicado resultados comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para inferencia en CPU. Los pesos ocupan 211-237 KB, y el pico de memoria del runtime de ONNX Runtime típicamente estará en el rango de decenas de MB.
- GPU recomendadas: no requiere GPU. Puede ejecutarse en cualquier CPU moderna; no hay GPU recomendada porque el diseño es CPU-first.
- Cabe en cualquier dispositivo consumer: sí, desde navegadores web hasta microcontroladores con unos pocos cientos de KB de memoria libre.
- Opciones de despliegue: ONNX Runtime (servidor o navegador vía WebAssembly/WebGPU según el SDK proporcionado), GGUF con el runtime correspondiente, y el SDK JavaScript oficial (`sakhiya.js`).
- Latencia y throughput: factor de tiempo real de 0,100x en CPU según el autor para el modelo ONNX, lo que implica una latencia muy baja para textos cortos. No se han publicado cifras de latencia por segundo de audio en la información disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. Los modelos TTS ligeros conocidos (como Piper, VITS o Coqui) suelen tener entre 1 y 20 millones de parámetros y no están disponibles en nepalí en tantos formatos ultracomprimidos, pero no hay datos de comparación directos en la documentación facilitada.

| Modelo | Parámetros | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sakhiya 2 Nano | 178K | Nepalí | Sakhiya Preview v1.0 | ONNX, GGUF, SDK JS |
| Alternativas TTS ligeras en nepalí | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: al ser un modelo entrenado con datos probablemente limitados, puede presentar sesgos de pronunciación en dialectos o variantes regionales del nepalí no representadas en el corpus. No se han documentado explícitamente.
- Riesgo de alucinación: en TTS, el equivalente sería la mala pronunciación o la generación de audio ininteligible; el WER de 10,22% indica errores apreciables en la inteligibilidad de ciertos prompts.
- Limitaciones de idioma: solo nepalí (`ne`); no es multilingüe y no debe usarse con otros idiomas.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria ("Voice by Sakhiya" + enlace a https://github.com/NikitHamal/Sakhiya). Prohíbe la redistribución de pesos modificados, el entrenamiento de otros modelos de voz con sus salidas o pesos, y la suplantación de identidad.
- Caveats de producción: el benchmark de evaluación es de solo 32 prompts, lo que aporta una muestra pequeña; conviene realizar una evaluación propia antes de desplegar en producción. La hora de creación (2026-12-20) y actualización (2026-12-26) indican que es un modelo muy reciente con poca validación externa.
- No es un modelo de lenguaje: no soporta compresión de contexto, tool calling, agentes ni tareas no relacionadas con TTS.

## Enlaces

- Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-nano
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia del modelo: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Instrucciones de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
