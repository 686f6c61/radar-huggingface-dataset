# soundetch/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversión comunitaria, realizada por SoundEtch, del checkpoint Apache-2.0 CohereLabs/cohere-transcribe-2.0-nano de Cohere Labs. Se trata de un modelo de reconocimiento automático del habla (ASR) exportado a ONNX y cuantizado a INT8 para ejecutarse en ONNX Runtime Web (WASM), pensado para transcripción en navegador o en entornos sin GPU.

La exportación separa el pipeline en tres grafos: `encoder.onnx` (frontend convolucional y extracción de características log-mel), `decoder.onnx` (decodificación autorregresiva greedy token a token) y `alignment.onnx` (alineamiento CTC tipo Viterbi para marcas temporales a nivel de palabra). El repositorio completo ocupa 0,5 GB y soporta 14 idiomas, incluido el castellano.

Es relevante ahora porque permite ejecutar ASR multilingüe con marcas temporales de palabra completamente en cliente, sin depender de APIs ni de aceleradores hardware dedicados, a coste de menor precisión por la cuantización INT8 y la decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer con frontend convolucional y alineamiento CTC (exportación ONNX del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantización por frame de activaciones en proyecciones densas; pesos compartidos cuantizados en embedding y proyección de salida) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, alignment.onnx) + model.json |

Tamaños de fichero: encoder.onnx 372.317.359 bytes, decoder.onnx 75.853.982 bytes, alignment.onnx 19.380.866 bytes, model.json 419.964 bytes. Tamaño total del repo: 0,5 GB.

## Arquitectura y entrenamiento

El modelo base es CohereLabs/cohere-transcribe-2.0-nano, un sistema ASR encoder-decoder. La conversión de SoundEtch mantiene el encoder con frontend convolucional que transforma audio PCM mono a 16 kHz en características log-mel, añadiendo estados intermedios de timing y boundary y las claves/valores de cross-attention del decoder. El decoder funciona de forma autorregresiva: se alimenta un prompt (incluye modos verbatim y clean con detección automática de idioma) y se generan tokens greedy uno a uno hasta EOS o el límite de longitud. El módulo de alineamiento proyecta columnas CTC seleccionadas y aplica alineamiento Viterbi refinado con puntuaciones de boundary a 10 ms para obtener marcas temporales por palabra.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF/DPO en el modelo base. La cuantización INT8 por frame de activaciones y el uso compartido de pesos cuantizados entre embedding y proyección de salida son las optimizaciones destacadas de esta exportación.

## Capacidades

- Reconocimiento automático del habla multilingüe en 14 idiomas (castellano incluido).
- Generación de marcas temporales a nivel de palabra mediante alineamiento CTC/Viterbi con refinamiento a 10 ms.
- Modos de prompt verbatim y clean, con detección automática del idioma.
- Ejecución en navegador vía ONNX Runtime Web (WASM), sin GPU.
- Decodificación greedy integrada en el grafo del decoder.
- Entrada de audio preenfatizada en mono a 16 kHz float32.

## Casos de uso

- Transcripción en aplicaciones web sin backend: integrar los tres grafos ONNX en el cliente mediante ONNX Runtime Web para convertir audio en texto y marcas temporales sin enviar datos a servidores, adecuado por la cuantización INT8 y el formato WASM.
- Subtitulado o edición de audio en navegador: usar alignment.onnx para obtener inicios y fines por palabra refinados a 10 ms y generar pistas SRT o resaltado sincronizado.
- Búsqueda y anotación de archivos de audio en local: transcribir grabaciones con el modelo y almacenar texto más timestamps para indexación posterior sin salida a red.
- Accesibilidad en herramientas educativas: transcripción en tiempo diferido de clases o entrevistas en varios idiomas con detección automática del idioma mediante el prompt correspondiente.
- Procesado por lotes en entornos CPU: al ser una exportación ONNX compacta (0,5 GB) puede desplegarse en servidores sin GPU usando ONNX Runtime.
- Verificación de transcripciones en flujos de cumplimiento: generar borradores con marcas temporales por palabra para revisión humana antes de la edición final del audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: aproximadamente 0,5 GB para los tres grafos ONNX y model.json.
- VRAM/RAM: no disponible de forma explícita; los grafos INT8 suman unos 448 MB de pesos, por lo que la inferencia cabe en memoria de CPU con varios cientos de MB adicionales para activaciones.
- GPU recomendadas: no requerida; el destino declarado es ONNX Runtime Web (WASM).
- Cabe en consumer GPU: sí, cualquier GPU con más de ~1 GB de VRAM podría ejecutar los grafos, aunque no es el objetivo del paquete.
- Opciones de despliegue: ONNX Runtime Web (WASM) en navegador y ONNX Runtime en CPU/GPU; no es un pipeline directo de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Marcas temporales | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-onnx (esta ficha) | no disponible | no disponible | Sí (palabra, CTC + Viterbi) | Apache-2.0 | ONNX INT8 |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | Apache-2.0 | Transformers/safetensors (no confirmado) |
| Otras alternativas de ASR del mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de información detallada de esta exportación y de su modelo base; no hay datos públicos en la información proporcionada para comparar con otros sistemas ASR de referencia.

## Limitaciones y advertencias

- La cuantización INT8 y la decodificación greedy pueden alterar la transcripción respecto al modelo base.
- Las fronteras entre palabras son estimaciones; se recomienda revisar antes de editar audio.
- No es una publicación oficial de Cohere ni un pipeline drop-in de Transformers; requiere integración manual de los tres grafos.
- El decoder consume tokens uno a uno de forma greedy, sin decodificación por haz, lo que puede reducir la precisión frente a decodificadores más elaborados.
- Los sesgos del modelo base no están documentados en la información disponible.
- Riesgo de alucinación no cuantificado en esta ficha; el modelo base remite a su model card para usos previstos y limitaciones.
- Licencia Apache-2.0 permisiva, compatible con uso comercial, pero sin garantías ni soporte del autor original ni del conversor.
- Cobertura lingüística limitada a los 14 idiomas listados; el rendimiento por idioma no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/soundetch/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Checkpoint base referenciado: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
