# tiny-random/cohere-transcribe-2.0

## Resumen

`tiny-random/cohere-transcribe-2.0` es un checkpoint diminuto de inicialización aleatoria derivado de `CohereLabs/cohere-transcribe-2.0`, un modelo de reconocimiento automático del habla (ASR) de Cohere Labs. No es un modelo funcional: su propósito es servir de banco de pruebas para pipelines de transformers, depuración de código de carga e inferencia y validación de integraciones de despliegue sin necesidad de descargar los 4,29 GB del checkpoint original.

La arquitectura replica la estructura del modelo fuente: un codificador de tipo Conformer seguido de un decodificador con atención cruzada y una cabeza de alineamiento para marcas de frontera de palabra. Sin embargo, todas las dimensiones están reducidas en varios órdenes de magnitud: el codificador pasa de 48 capas y anchura 1.280 a 2 capas y anchura 64, y el decodificador de 8 capas y anchura 1.024 a 2 capas y anchura 32. El total de parámetros es de 1.805.095 (aproximadamente 1,81 millones), frente a los 2,15 mil millones del modelo base.

Su relevancia es puramente práctica para desarrolladores: permite verificar que el procesador, el tokenizador de alineamiento y la configuración de generación se cargan correctamente con `AutoProcessor` y `AutoModelForSpeechSeq2Seq`, y probar rutas de código como `apply_transcription_request` con audio sintético en entornos de CI sin coste de almacenamiento ni de cómputo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador Conformer + decodificador transformer con atención cruzada + cabeza de alineamiento |
| Parametros totales | 1.805.095 (1,81 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos serializados en BF16 |
| Idiomas soportados | No disponibles (el procesador acepta un parámetro `language`, el ejemplo usa `en`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors, 3,6 MB) |

## Arquitectura y entrenamiento

El modelo reproduce la topología del checkpoint fuente con dimensiones reducidas. El codificador es un Conformer de 2 capas, anchura 64 y 4 cabezas de atención, con MLP de 128 canales y subsampling de 32 canales. El decodificador tiene 2 capas, anchura 32, MLP de 64, 4 cabezas de consulta y 4 cabezas de clave/valor con dimensión de cabeza 8. La cabeza de alineamiento tiene anchura 32 y una capa de frontera de palabra. El vocabulario y el tokenizador (SentencePiece más tokens de alineamiento) se conservan idénticos al modelo base, con 16.384 entradas.

No ha habido entrenamiento: los pesos son de inicialización aleatoria, generados por un script (`.meta/create_model.py`) con un entorno documentado. Se preservan el procesador, el tokenizador de alineamiento, la configuración de generación, los nombres de tensor del original (`encoder.*`, `transf_decoder._decoder.*`) y los buffers serializados del banco de filtros mel y la ventana de Hann bajo `preprocessor.*`. El flag `use_kernels=False` fuerza la ruta de referencia en PyTorch, evitando dependencias del paquete opcional `kernels` del Hub.

## Capacidades

- Carga y ejecución del pipeline `automatic-speech-recognition` con `transformers`.
- Verificación de la API `apply_transcription_request` del procesador con audio de entrada.
- Generación de secuencias de tokens mediante `model.generate` (sin valor semántico, al ser pesos aleatorios).
- Prueba de la ruta de decodificación con `skip_special_tokens=True`.
- Validación de integración con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Comprobación de compatibilidad con endpoints del Hub (`endpoints_compatible`).
- No soporta tool calling, agentes, visión ni audio real con calidad: las salidas son ruido estadístico.

## Casos de uso

- Pruebas de integración en CI/CD: cargar el modelo y el procesador en un runner para verificar que el código de ASR no rompe ante cambios de API de `transformers`, sin descargar 4,29 GB.
- Depuración de pipelines de audio: validar el preprocesado (banco mel, ventana de Hann, subsampling) con audio sintético generado en memoria, como el seno de 440 Hz del ejemplo.
- Desarrollo de wrappers y servidores de inferencia: probar el contrato de entrada/salida (forma del tensor de salida, decodificación) antes de conectar el checkpoint real.
- Verificación de despliegue en endpoints: comprobar que la configuración de generación y el tokenizador se serializan y recuperan correctamente en un endpoint compatible del Hub.
- Test de regresión de forma de tensores: el ejemplo valida `outputs.shape[0] == 1` y `outputs.shape[1] >= 8`, útil como aserción en suites de pruebas.
- Formación y demos: ilustrar la estructura interna de un ASR Conformer con decodificador y cabeza de alineamiento sin exponer pesos con licencia restringida.
- Pruebas de compatibilidad de kernels: comparar la ruta de referencia PyTorch (`use_kernels=False`) con la ruta optimizada en el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo de inicialización aleatoria, cualquier métrica de calidad ASR (WER, CER) sería meaningless y no se reporta.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB; los pesos ocupan 3,6 MB en BF16 y el grafo de activaciones es mínimo.
- GPU recomendadas: cualquier GPU con soporte BF16; el ejemplo usa `cuda` pero funciona en CPU.
- Cabe en cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU sin problemas de latencia significativos.
- Opciones de despliegue: `transformers` con `AutoModelForSpeechSeq2Seq`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; al ser un modelo de prueba, no se han caracterizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/cohere-transcribe-2.0 | 1,81 M | No disponible | Pruebas y depuracion | No disponible | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 | 2,15 B | No disponible | ASR en produccion | No disponible | Hugging Face |
| Whisper large-v3 (referencia) | 1,55 B | 30 s de audio | ASR multilingue | MIT | Abierto |
| Wav2Vec2-base (referencia) | 95 M | No disponible | ASR y representaciones | Apache 2.0 | Abierto |

La comparativa con Whisper y Wav2Vec2 es orientativa: este checkpoint no es comparable en calidad porque no ha sido entrenado. Frente al modelo base de Cohere, la diferencia es de tres órdenes de magnitud en parámetros y de cuatro en tamaño de fichero.

## Limitaciones y advertencias

- Los pesos son de inicialización aleatoria: las transcripciones generadas no tienen ningún valor semántico.
- No debe usarse en producción ni para evaluar calidad ASR; cualquier métrica obtenida será ruido.
- La licencia no está declarada en el repositorio; verificar la del modelo base antes de cualquier uso derivado.
- No se declaran idiomas soportados; el procesador acepta `language` pero el modelo no ha aprendido ninguna lengua.
- El checkpoint conserva nombres de tensor y buffers del original, por lo que cambios en la arquitectura del modelo base pueden romper la carga.
- El repositorio indica que fue generado por un modelo (GPT-6.1-Sol); revisar el script de creación antes de confiar en la reproducibilidad.
- No hay información sobre sesgos, alucinación o limitaciones de contexto porque el modelo no ha sido entrenado ni evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/tiny-random/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Script de creación: `.meta/create_model.py` (referenciado en el repositorio)
- Log de estructura: `.meta/model.log` (referenciado en el repositorio)
- Entorno: `.meta/env.json` (referenciado en el repositorio)
