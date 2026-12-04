# rostrumstudios/scnet

## Resumen

SCNet (Sparse Compression Network) es un modelo de separación de fuentes musicales que divide una canción en cuatro pistas (batería, bajo, otros y voces) a 44,1 kHz en estéreo. Lo desarrollan Weinan Tong, Jiaxu Zhu, Jun Chen, Shiyin Kang, Tao Jiang, Yang Li, Zhiyong Wu y Helen Meng, y fue presentado en ICASSP 2024. El repositorio `rostrumstudios/scnet` no contiene los pesos originales en PyTorch, sino una exportación a ONNX realizada por Rostrum a partir del checkpoint base publicado por el autor, pensada para su integración en aplicaciones de escritorio y móviles.

La relevancia de esta ficha es práctica: se trata de una distribución fijada a un commit concreto, con verificación SHA-256, que permite usar el modelo en producción sin depender de la cadena de herramientas de PyTorch. El grafo ONNX es autónomo en cuanto a longitud de entrada (las FFT del eje temporal se expresan como productos con una base DFT construida a partir del número de frames), por lo que funciona con cualquier proveedor de ONNX Runtime.

El modelo es pequeño (unos 42,8 MB en el fichero ONNX) y está pensado exclusivamente para análisis, no para generación: separa lo que ya está en la grabación sin sintetizar sonido nuevo. La licencia MIT, confirmada por escrito por el autor para los pesos, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (Sparse Compression Network), red de separación de fuentes con capas dual-path y compresión dispersa |
| Parametros totales | no disponible (el fichero ONNX ocupa 42.769.577 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa ventanas de audio de longitud arbitraria |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de audio, independiente del idioma) |
| Licencia | MIT (código y pesos, confirmado por el autor en el issue #35) |
| Formato de pesos | ONNX (opset 17) |
| Frecuencia de muestreo | 44,1 kHz, estéreo |
| Pistas de salida | drums, bass, other, vocals |
| Entrada del grafo | espectrograma de la mezcla (partes real e imaginaria de ambos canales, 4 canales) |
| Salida del grafo | espectrogramas de las cuatro pistas |
| STFT | fuera del grafo (como en las exportaciones UVR / MDX) |

## Arquitectura y entrenamiento

SCNet es una red de separación de fuentes musicales basada en el esquema Sparse Compression Network, con capas dual-path que modelan dependencias locales y globales sobre el espectrograma. La innovación destacable de esta exportación es que las FFT del eje temporal entre las capas dual-path se escriben como productos con una base DFT que el propio grafo construye a partir del número de frames, lo que elimina la necesidad de fijar una longitud de entrada y permite ejecutar cualquier duración de audio en cualquier proveedor de ONNX Runtime.

Según la model card, el checkpoint base fue entrenado con el dataset MUSDB18-HQ. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de refinamiento posteriores. Los pesos son los del autor, sin modificar; Rostrum solo realizó la conversión a ONNX mediante su script `export_cleanup_models.py scnet-export` y validó el resultado contra el modelo PyTorch original, obteniendo el mismo SDR por pista y una diferencia máxima de muestra de 2,0e-3.

## Capacidades

- Separación de una mezcla musical estéreo en cuatro pistas: batería, bajo, otros y voces.
- Procesamiento a 44,1 kHz en estéreo, adecuado para material musical de calidad.
- Entrada de longitud arbitraria: el grafo construye la base DFT a partir del número de frames, por lo que no requiere recortes ni padding a una duración fija.
- Ejecución sobre cualquier proveedor de ONNX Runtime (CPU, CUDA, CoreML, DirectML, etc.).
- Uso como paso de limpieza: reducción de "sangrado" (bleed) de otros instrumentos en una señal de micrófono.
- Uso como primer paso en aislamiento de diálogo (Fast dialogue isolation en las apps de Rostrum).
- No realiza generación: no crea notas, voces ni sonidos nuevos, solo separa lo presente en la grabación.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo puramente de audio a audio.

## Casos de uso

- Producción musical y remezclas: extraer las pistas de voces y batería de una mezcla para remezclar, samplear o construir versiones instrumentales y a capela con un pipeline automatizado.
- Karaoke y versiones instrumentales: generar la pista de voces separada y restarla de la mezcla original para obtener una base instrumental sin necesidad de intervención manual.
- Limpieza de grabaciones de estudio: usar la separación para reducir el sangrado de otros instrumentos captado por un micrófono, mejorando la inteligibilidad antes de la mezcla final.
- Aislamiento de diálogo en vídeo: emplear el modelo como primer paso para separar voces del fondo musical en contenido audiovisual, antes de un post-procesado de voz.
- Herramientas de escritorio y móviles: al ser un ONNX de 42,8 MB, puede integrarse en aplicaciones locales con ONNX Runtime sin depender de PyTorch ni de servicios en la nube.
- Investigación en separación de fuentes: servir como referencia reproducible y ligera para comparar resultados de SDR frente a otros modelos sobre MUSDB18-HQ.
- Automatización de catalogación musical: analizar lotes de canciones para extraer características por pista (energía de batería, presencia de voces) en pipelines de procesamiento por lotes.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks estándar (SDR, SIR, SAR) sobre MUSDB18-HQ. Solo se incluyen comprobaciones de equivalencia entre la exportación ONNX y el modelo PyTorch original, con los siguientes valores de SDR por pista:

| Material de prueba | SDR batería | SDR bajo | SDR otros | SDR voces |
|---|---:|---:|---:|---:|
| Cue | 1,6 dB | 3,1 dB | no disponible | 1,8 dB |
| Pop | 5,3 dB | 8,7 dB | no disponible | 11,6 dB |

La diferencia máxima de muestra entre la salida ONNX y la de PyTorch es de 2,0e-3, lo que confirma la fidelidad de la conversión. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX pesa 42,8 MB, por lo que cabe holgadamente en cualquier GPU consumer con al menos 1-2 GB libres, dependiendo de la longitud de audio procesada.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML, CoreML). Para lotes grandes, una RTX 3060 o superior ofrece margen suficiente; para producción a gran escala, A100 o H100 no son necesarias por el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada e incluso en iGPU mediante DirectML o CoreML.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, DirectML), integración en aplicaciones de escritorio y móviles; no se distribuye en formato GGUF ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Dependen de la longitud del audio, del proveedor de ONNX Runtime y del hardware; el modelo es lo bastante pequeño como para esperar tiempos de procesado inferiores al tiempo real en GPU modernas, aunque no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Tipo | Pistas | Frecuencia | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SCNet (esta ficha) | Separación de fuentes | 4 (drums, bass, other, vocals) | 44,1 kHz estéreo | MIT | ONNX | Hugging Face, GitHub |
| Demucs (htdemucs) | Separación de fuentes | 4 | 44,1 kHz estéreo | MIT | PyTorch | GitHub, Hugging Face |
| Open-Unmix (UMX) | Separación de fuentes | 4 | 44,1 kHz | MIT | PyTorch | GitHub |
| MDX-Net (exportaciones UVR) | Separación de fuentes | 2-4 según modelo | 44,1 kHz | varía según checkpoint | ONNX | UVR, Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer una comparación cuantitativa de SDR entre estos modelos.

## Limitaciones y advertencias

- Modelo exclusivamente de análisis: no genera audio nuevo; cualquier expectativa de síntesis o generación queda fuera de su alcance.
- No se documentan sesgos específicos, pero al estar entrenado con MUSDB18-HQ puede rendir peor en géneros poco representados en ese dataset (por ejemplo, música clásica, tradicional o grabaciones de campo).
- Riesgo de artefactos en la separación: los valores de SDR reportados en material de prueba (1,6 dB en batería para "cue", 3,1 dB en bajo) indican que la calidad varía mucho según la mezcla; en pasajes densos pueden aparecer fugas entre pistas.
- El STFT queda fuera del grafo, por lo que la implementación debe encargarse de la transformada y su inversa con parámetros compatibles con el modelo; un desajuste en la ventana o el salto produce resultados incorrectos.
- La licencia MIT permite uso comercial, pero exige mantener la atribución correspondiente al autor original y a los autores del artículo.
- El repositorio está fijado a un commit concreto y verificado por SHA-256; conviene respetar esa fijación en producción para garantizar reproducibilidad.
- No se especifican limitaciones de idioma porque el modelo opera sobre audio, no sobre texto.
- No hay información sobre cuantizaciones oficiales; convertir el ONNX a FP16 o INT8 puede degradar la calidad de separación y no está validado por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rostrumstudios/scnet
- Organización Rostrum en Hugging Face: https://huggingface.co/rostrumstudios
- Código y modelo original: https://github.com/starrytong/SCNet
- Confirmación de licencia de los pesos: https://github.com/starrytong/SCNet/issues/35
- Artículo (ICASSP 2024): Tong, W., Zhu, J., Chen, J., Kang, S., Jiang, T., Li, Y., Wu, Z., Meng, H. "SCNet: Sparse Compression Network for Music Source Separation"
