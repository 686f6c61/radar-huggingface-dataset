# NikitHamal/sakhiya-2-femto

## Resumen

Sakhiya 2 Femto es un modelo de síntesis de voz (text-to-speech) en nepalí desarrollado por Nikit Hamal, distribuido en formato ONNX con pesos cuantizados a INT8 y con un tamaño total de 57 KB. Se trata de la variante más pequeña de la familia Sakhiya, con 36 000 parámetros (37 478 según los metadatos del Hub), y está diseñado para ejecutarse en CPU y en navegador a 24 kHz en mono.

El modelo combina un codificador-decodificador neuronal mínimo con el sintetizador de filtro de fuente `LayaSF`, lo que permite generar audio inteligible sin depender de GPU. Su relevancia radica en que cubre un hueco poco atendido: TTS de bajo consumo para nepalí, un idioma con escasa oferta de modelos abiertos y prácticamente inexistente en despliegues ligeros.

El repositorio ocupa 0.0 GB, se publicó el 20 de diciembre de 2026 y acumula 133 descargas. La licencia es propietaria (Sakhiya Preview Model License v1.0) y permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador-decodificador neuronal + sintetizador acústico de filtro de fuente (`LayaSF`) |
| Parámetros totales | 36K (37 478 en metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (ONNX) |
| Idiomas soportados | nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 (`license: other`) |
| Formato de pesos | ONNX (`laya_enc.int8.onnx`, `laya_dec.int8.onnx`), etiquetado también como GGUF en los tags del Hub |
| Frecuencia de muestreo | 24 000 Hz, mono |
| Tamaño total de pesos | 57 KB (21 KB encoder + 35 KB decoder) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un codificador de fonemas y prosodia (`laya_enc.int8.onnx`, 21 KB) que convierte la entrada textual o fonémica en representaciones, y un decodificador de parámetros acústicos (`laya_dec.int8.onnx`, 35 KB) que alimenta el sintetizador de filtro de fuente `LayaSF`. Este último es un componente DSP (implementado en JavaScript de referencia en `docs/laya_sf.js`) que reconstruye la señal a partir de parámetros de fuente y filtro, lo que explica que el modelo completo ocupe apenas 57 KB.

El archivo `config.json` contiene la tabla de símbolos fonémicos y los parámetros DSP del filtro de fuente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Síntesis de voz en nepalí (`ne`) a 24 kHz en mono.
- Conversión de texto (o fonemas) a audio mediante el codificador de fonemas y prosodia.
- Ejecución en CPU con un factor de tiempo real de 0,098x según la model card, es decir, aproximadamente diez veces más rápido que tiempo real en CPU.
- Funcionamiento en navegador mediante el SDK `sakhiya.js`.
- Inferencia autoalojada con ONNX Runtime usando los dos ficheros ONNX y `config.json`.
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de avisos en nepalí en aplicaciones web: integrar `sakhiya.js` en páginas que muestren texto en nepalí y reproducir la locución mediante el SDK, aprovechando que el modelo cabe en 57 KB y no requiere GPU.
- Interfaces de accesibilidad para hablantes de nepalí: convertir en voz mensajes de navegación, formularios o alertas en dispositivos de bajo recursos, donde un RTF de 0,098x permite respuesta prácticamente instantánea.
- Sistemas embebidos y dispositivos IoT: desplegar inferencia con ONNX Runtime en placas sin acelerador, dado el tamaño reducido y la ejecución en CPU.
- Aplicaciones offline empaquetadas (PWA o escritorio): incluir los dos ficheros ONNX en el paquete sin aumentar de forma apreciable el tamaño de la distribución.
- Generación de audiolibros o boletines en nepalí para uso educativo o comunitario, con la atribución exigida por la licencia.
- Prototipado e investigación en TTS de bajos recursos: usar el modelo como línea base para experimentos con arquitecturas de filtro de fuente en nepalí, respetando la prohibición de entrenar otros modelos de voz con sus salidas o pesos.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| WER en bucle cerrado (benchmark de 32 prompts en nepalí) | 18,67 % |
| CER en bucle cerrado (benchmark de 32 prompts en nepalí) | 5,02 % |
| Factor de tiempo real en CPU (ONNX) | 0,098x |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los 57 KB de pesos INT8 permiten inferencia en CPU.
- GPU recomendadas: no aplica; no se documentan requisitos de GPU.
- Cabe en cualquier GPU de consumo por el tamaño mínimo del modelo, aunque no es necesario usarla.
- Opciones de despliegue: ONNX Runtime (servidor o cliente), SDK web `sakhiya.js` en navegador.
- Latencia y rendimiento: RTF de 0,098x en CPU con ONNX, según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos TTS comparables en nepalí con los que establecer una comparación en parámetros, contexto, rendimiento, licencia y disponibilidad. Los datos disponibles no permiten construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos.
- Riesgo de alucinación: no aplica en el sentido habitual de texto generativo, pero la calidad de la locución puede degradarse en entradas fuera de la distribución del benchmark de 32 prompts.
- Limitaciones de idioma: solo nepalí (`ne`); no se documenta soporte para otros idiomas.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución (`Voice by Sakhiya` y enlace al repositorio), pero prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con sus salidas o pesos, y suplantar identidad.
- El benchmark de evaluación es reducido (32 prompts), por lo que las cifras de WER y CER no deben extrapolarse sin validación adicional.
- No se documentan datos de entrenamiento ni técnicas de ajuste, lo que limita la reproducibilidad y la evaluación de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-femto
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Guía de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
