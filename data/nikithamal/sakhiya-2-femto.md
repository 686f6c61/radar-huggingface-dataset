# NikitHamal/sakhiya-2-femto

## Resumen

Sakhiya 2 Femto es el modelo de síntesis de voz (text-to-speech) en nepalí más pequeno de la familia Sakhiya, desarrollado por Nikit Hamal. Se trata de un sistema extremadamente compacto: 36 000 parámetros (37 478 según los metadatos del Hub), con pesos de 57 KB en ONNX INT8 y 55 KB en GGUF Q8_0, pensado para ejecutarse en CPU a 24 kHz mono.

El modelo combina un encoder-decoder neuronal mínimo con el sintetizador acústico source-filter propio del proyecto, denominado LayaSF. Resuelve el problema de disponer de TTS en nepalí con una huella de memoria prácticamente despreciable, lo que permite integrarlo en navegador (Web SDK) o en servidores modestos sin GPU.

Su relevancia actual radica en que demuestra que un TTS funcional para una lengua de bajos recursos puede caber en decenas de kilobytes, con un factor de tiempo real de 0,098x en CPU (es decir, unas diez veces más rápido que tiempo real) y un WER/CER cerrado del 21,33 % / 5,24 % sobre un benchmark de 32 prompts en nepalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder neuronal + sintetizador acústico source-filter (LayaSF) |
| Parametros totales | 36 000 (37 478 según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | INT8 (ONNX) y Q8_0 (GGUF) |
| Idiomas soportados | Nepalí (`ne`) |
| Licencia | Sakhiya Preview Model License v1.0 (uso comercial permitido con atribución) |
| Formato de pesos | ONNX (INT8) y GGUF (Q8_0) |
| Frecuencia de muestreo | 24 000 Hz, mono |
| Tamaño de pesos | 57 KB (ONNX INT8) / 55 KB (GGUF Q8_0) |
| Librería | ONNX |

## Arquitectura y entrenamiento

La arquitectura consta de dos componentes ONNX: `laya_enc.int8.onnx` (21 KB), un encoder de fonemas y prosodia, y `laya_dec.int8.onnx` (35 KB), un decoder de parámetros acústicos. La salida del decoder alimenta el sintetizador LayaSF (source-filter), una implementación DSP de referencia en `docs/laya_sf.js` del repositorio del proyecto. El fichero `config.json` recoge la tabla de símbolos de fonemas y los parámetros DSP del filtro fuente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineamiento como RLHF o DPO. El dato de calidad reportado por el autor es un WER del 21,33 % y un CER del 5,24 % en un benchmark cerrado de 32 prompts en nepalí.

## Capacidades

- Síntesis de voz en nepalí a partir de texto con símbolos de fonemas definidos en `config.json`.
- Salida de audio a 24 kHz mono.
- Ejecución en CPU con un factor de tiempo real de 0,098x en ONNX (aproximadamente 10x más rápido que tiempo real).
- Integración en navegador mediante el Web SDK `sakhiya.js` con la etiqueta `Sakhiya.load({ model: "sakhiya-2-femto" })` y el método `play()`.
- Inferencia en servidor mediante ONNX Runtime cargando los dos ficheros ONNX y el sintetizador source-filter de referencia.
- Soporte de empaquetado nativo GGUF Q8_0 (`model.q8_0.gguf`).
- No se dispone de información sobre soporte de tool calling, agentes, multilingüismo distinto del nepalí ni otras modalidades.

## Casos de uso

- Integración web de voz en nepalí: el modelo se carga en el navegador a través de `sakhiya.js` y reproduce texto en nepalí sin backend; su tamaño de 57 KB (ONNX) o 55 KB (GGUF) permite descargarlo incluso en conexiones lentas.
- Lectura de contenido en aplicaciones de accesibilidad: la baja huella permite incrustar el TTS en clientes ligeros para leer menús, avisos o artículos en nepalí sin depender de servicios en la nube.
- Sistemas embebidos o de bajo consumo: el factor de tiempo real de 0,098x en CPU y los 55 KB en GGUF lo hacen adecuado para dispositivos sin GPU donde el consumo de memoria es crítico.
- Avisos y notificaciones locales en nepalí: en aplicaciones de transporte, banca o administración, la generación de locuciones breves a 24 kHz puede hacerse en el propio cliente.
- Servicios de servidor a pequeña escala: mediante ONNX Runtime y el sintetizador `laya_sf.js` (o su porte equivalente en servidor), se pueden atender peticiones en CPU en un contenedor mínimo.
- Prototipado e investigación en lenguas de bajos recursos: el modelo sirve como línea base reproducible para evaluar arquitecturas compactas y técnicas source-filter en nepalí, con benchmark publicado de 32 prompts.
- Demos educativas de síntesis de voz: el ejemplo HTML de la model card permite montar una demo interactiva con un botón y la etiqueta de carga del SDK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos reportados por el autor son específicos de TTS:

| Metrica | Valor |
|---|---|
| WER cerrado (benchmark de 32 prompts en nepalí) | 21,33 % |
| CER cerrado (benchmark de 32 prompts en nepalí) | 5,24 % |
| Factor de tiempo real en CPU (ONNX) | 0,098x |

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el modelo puede ejecutarse en CPU (57 KB en ONNX INT8 y 55 KB en GGUF Q8_0, más el coste del sintetizador DSP).
- GPU recomendadas: no son necesarias. No se han especificado requisitos de GPU en la información disponible.
- Consumer GPU: cabe en cualquier GPU y, de hecho, está pensado para CPU.
- Opciones de despliegue: ONNX Runtime cargando `laya_enc.int8.onnx` y `laya_dec.int8.onnx`; paquete GGUF Q8_0 con `model.q8_0.gguf`; SDK web `sakhiya.js` en el navegador. Instrucciones de despliegue en `INTEGRATION.md` del repositorio.
- Latencia y throughput: factor de tiempo real de 0,098x en CPU para la inferencia ONNX; no se proporcionan latencias absolutas ni valores de throughput para GGUF.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables de TTS en nepalí ni sobre otros modelos de la misma familia Sakhiya en la documentación disponible.

| Modelo | Parametros | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sakhiya 2 Femto | 36 000 | 57 KB (ONNX INT8) / 55 KB (GGUF Q8_0) | No aplica (TTS) | WER 21,33 % / CER 5,24 % (32 prompts, nepalí); RTF 0,098x en CPU | Sakhiya Preview Model License v1.0 | Hub de Hugging Face y GitHub |
| Alternativas de TTS en nepalí | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en nepalí (`ne`); no se ha documentado soporte para otras lenguas.
- El WER del 21,33 % en el benchmark de 32 prompts es relativamente alto, si bien el CER es del 5,24 %; la calidad debe validarse en el dominio concreto de uso.
- No se han documentado sesgos específicos, pero, como todo TTS entrenado con datos limitados, puede presentar sesgos de prosodia o acento no medidos.
- Riesgo de artefactos de síntesis al salir de la distribución de los prompts de entrenamiento; el tamaño reducido (36 000 parámetros) limita la expresividad.
- Restricciones de licencia: la Sakhiya Preview Model License v1.0 permite uso personal, educativo, de investigación y comercial con atribución obligatoria (`Voice by Sakhiya` y enlace a https://github.com/NikitHamal/Sakhiya). Se prohíbe redistribuir pesos modificados, entrenar otros modelos de voz con las salidas o los pesos, y la suplantación de identidad.
- La salida es mono a 24 kHz; no se documentan formatos de audio adicionales ni control de voces múltiples.
- No se dispone de información sobre el proceso de entrenamiento, lo que dificulta evaluar la robustez del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NikitHamal/sakhiya-2-femto
- Repositorio GitHub: https://github.com/NikitHamal/Sakhiya
- Demo en vivo: https://nikithamal.github.io/Sakhiya/
- Licencia de pesos: https://github.com/NikitHamal/Sakhiya/blob/main/LICENSE-MODELS.md
- Instrucciones de integración: https://github.com/NikitHamal/Sakhiya/blob/main/INTEGRATION.md
