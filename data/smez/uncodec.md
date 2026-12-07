# Smez/UnCodec

## Resumen

UnCodec es una herramienta de restauración de audio basada en aprendizaje profundo desarrollada por el usuario Smez, publicada en Hugging Face bajo el identificador Smez/UnCodec. Su objetivo es reconstruir audio comprimido con pérdida —concretamente Opus de YouTube (formato 251), AAC de YouTube (formato 140) y MP3 CBR entre 64 y 192 kbps— y devolverlo como WAV estéreo de 48 kHz y 24 bits. El modelo no sigue el enfoque clásico de realce con ecualización o excitadores, sino que opera en el dominio tiempo-frecuencia complejo 2D para regenerar frecuencias altas perdidas, imagen estéreo y nitidez de transitorios.

La pieza central es una U-Net residual 2D sobre representación compleja de 14 canales, con atención axial en el cuello de botella y una arquitectura de separación Mid/Side que refleja cómo los códecs perceptivos distribuyen bits entre canales. El modelo tiene aproximadamente 5,3 millones de parámetros, lo que lo sitúa en la categoría de modelos ligeros especializados, no en la de grandes modelos generativos de propósito general. Los checkpoints publicados se entrenaron sobre más de 500 pistas musicales contemporáneas verdaderamente sin pérdida.

La relevancia actual de UnCodec reside en que aborda un problema práctico y muy extendido: grandes volúmenes de audio almacenado o distribuido en plataformas de vídeo ya ha sufrido compresión con pérdida irreversible. Un modelo que reconstruya de forma plausible esas bandas eliminadas tiene aplicaciones directas en archivo musical, remasterización y pipelines de producción. El repositorio ocupa 0,3 GB e incluye tres checkpoints en formato `.pt` junto con scripts `.bat` para Windows.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net residual 2D sobre STFT compleja con atención axial tiempo-frecuencia y cabeza dual tonal/estocástica |
| Parametros totales | ~5,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (procesa audio por fragmentos con ventana Hann al 50 % de solapamiento) |
| Tipos de cuantizacion | no disponible (checkpoints en `.pt`, sin versiones GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch) |
| Frecuencia de muestreo de salida | 48 kHz, 24 bits, estéreo |
| STFT | 2048 puntos, hop de 512 |
| Canales de entrada | 14 (M/S real-imaginario, sub-armónicos y coordenada de frecuencia) |
| Checkpoints incluidos | `ytopus251-e100.pt`, `ytaac140-e100.pt`, `mp3-e100.pt` |

## Arquitectura y entrenamiento

UnCodec convierte el audio estéreo a representación Mid/Side (M = (L+R)/2, S = (L−R)/2), calcula una STFT de 2048 puntos con hop de 512 y aplica una compresión compleja de ley de potencia con exponente 0,3 para que los armónicos agudos de baja amplitud sean visibles junto a las frecuencias graves dominantes. Sobre esa representación construye una pila de 14 canales que incluye partes real e imaginaria de M y S, componentes sub-armónicos (f/2 a f/8 para Mid y f/2 a f/4 para Side) y una coordenada de frecuencia normalizada. El plegado sub-armónico permite que las convoluciones 2D consulten directamente los peines armónicos intactos de baja frecuencia cuando reconstruyen bandas altas borradas.

El núcleo es una U-Net residual de cuatro niveles con GroupNorm, activación SiLU, atención de canal Squeeze-and-Excitation y upsampling bilineal. En el cuello de botella aplica autoatención axial primero en el eje de frecuencia y luego en el de tiempo, de modo que las bandas altas pueden referenciar globalmente los fundamentales bajos y el contexto temporal. La salida se divide en una rama tonal (residual complejo coherente para sintetizadores, voces y sobretonos acústicos) y una rama estocástica que predice una compuerta de tonalidad, amplitud de ruido y correlación de ruido Mid-Side (rho entre −1 y 1), inyectando ruido unitario consistente con la STFT mediante z_S = rho·z_M + sqrt(1−rho²)·z_perp. Esto restaura platillos, respiración y aire sin filtrar ruido fantasma al canal opuesto en fuentes con paneo duro.

El entrenamiento combina supervisión simultánea en M/S y L/R para evitar cancelación de fase y costuras en los bordes, con pérdidas L1 sobre STFT compleja comprimida, STFT multirresolución (FFT de 512 a 8192) más gradientes espectrales 2D, coherencia de frecuencia instantánea ponderada por tonalidad objetivo y planitud espectral por bandas. Tras una fase de calentamiento se activa un GAN de espectrograma multirresolución con dos discriminadores 2D de cuatro escalas (uno en M/S, otro en L/R) usando Hinge y Feature Matching. Los checkpoints se entrenaron sobre más de 500 pistas musicales contemporáneas verdaderamente sin pérdida, con detección automática de fuentes transcodificadas (corte por debajo de 18 kHz) y estiramiento de velocidad variable para CDs con corte a 20 kHz antes de la degradación por códec. La alineación entre pares degradado/sin pérdida usa correlación cruzada FFT con filtro paso banda de 400 Hz a 12 kHz y verificación posterior de retardo cero.

## Capacidades

- Restauración de audio Opus 251 de YouTube (128 kbps VBR, 48 kHz) a WAV de 48 kHz y 24 bits.
- Restauración de audio AAC 140 de YouTube (128 kbps AAC-LC, 44,1 kHz, corte a ~15,85 kHz).
- Restauración de MP3 CBR entre 64 y 192 kbps generado con libmp3lame, tanto en Joint Stereo como en L/R Stereo.
- Reconstrucción de bandas de alta frecuencia eliminadas por el códec mediante condicionamiento sub-armónico.
- Regeneración de imagen estéreo y correlación Mid-Side para evitar colapso o ensanchamiento artificial.
- Restauración de nitidez de transitorios y microtextura de alta frecuencia mediante la rama estocástica.
- Inferencia sobre pistas completas de duración arbitraria con chunks solapados al 50 % con ventana Hann y uso constante de VRAM/RAM, sin clics en las uniones.
- Detección automática de fuentes "falso sin pérdida" (transcodificadas) durante la preparación del dataset.
- Entrenamiento y ajuste fino sobre nuevos códecs o dominios (clásica, EDM, acústica, jazz, voz) mediante los scripts incluidos.

## Casos de uso

- Remasterización de archivos musicales comprimidos: restaurar una biblioteca de MP3 a 128 kbps a un WAV de 48 kHz y 24 bits para edición posterior, aprovechando que el modelo reconstruye las bandas altas que el códec eliminó en lugar de aplicar un simple realce de agudos.
- Recuperación de audio descargado de YouTube: convertir pistas en Opus 251 a WAV de alta resolución para su uso en proyectos de vídeo o montaje musical, con el checkpoint `ytopus251-e100.pt` como opción por defecto.
- Archivo y preservación digital: procesar lotes de grabaciones históricas comprimidas con MP3 CBR para generar versiones de mayor fidelidad perceptual antes de almacenarlas a largo plazo.
- Producción musical y sampling: limpiar samples o loops extraídos de fuentes comprimidas antes de reutilizarlos en un DAW, recuperando el aire y la nitidez de transitorios que el modelo reconstruye en la rama estocástica.
- Pipeline de restauración por lotes en Windows: usar los scripts `.bat` con arrastrar y soltar (`3.1_restore-opus.bat`, `3.2_restore-aac.bat`, `3.3_restore-mp3.bat`) para procesar carpetas enteras sin escribir código.
- Investigación en restauración de audio: servir como base para experimentar con nuevos códecs (Ogg Vorbis, otros bitrates) preparando datasets alineados a nivel de muestra con `1_prepare_dataset.bat` y reentrenando con `2_train.bat`.
- Ajuste fino por dominio: especializar los checkpoints en clásica, jazz o voz cuando el material objetivo difiere del pop, electrónica y rock contemporáneos usados en el entrenamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~5,3 millones de parámetros y procesamiento por chunks de duración fija, el consumo es moderado y el autor indica uso constante de VRAM/RAM durante pistas largas.
- GPU recomendadas: no disponible. Por tamaño del modelo, cualquier GPU consumer con suficiente VRAM para el chunk configurado debería ser suficiente.
- Cabe en GPU consumer: probablemente sí, dado el reducido número de parámetros, aunque no se especifican requisitos mínimos.
- Opciones de despliegue: scripts `.bat` para Windows incluidos en el repositorio (`1_prepare_dataset.bat`, `2_train.bat`, `3.0_restore-train.bat`, `3.1_restore-opus.bat`, `3.2_restore-aac.bat`, `3.3_restore-mp3.bat`); requiere PyTorch para cargar los checkpoints `.pt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de restauración de audio en la información recibida.

## Limitaciones y advertencias

- Los checkpoints publicados están entrenados sobre música contemporánea (pop, electrónica, rock, mezclas con voz predominante); el rendimiento en clásica, EDM, acústica, jazz o voz puede ser inferior sin ajuste fino.
- El modelo está diseñado específicamente para Opus 251, AAC 140 y MP3 CBR de 64 a 192 kbps; otros códecs u otros bitrates requieren preparar datasets y reentrenar.
- La restauración es plausible, no recuperación real de la información perdida: el modelo genera contenido de alta frecuencia verosímil, no la señal original.
- No se especifica licencia, por lo que el uso comercial queda sin garantías legales hasta que el autor la declare.
- No se documentan sesgos, idiomas ni evaluación de alucinaciones auditivas (artefactos, ruido fantasma o sobretonos inventados) más allá de las salvaguardas de diseño de la rama estocástica.
- Los scripts de despliegue incluidos son `.bat` para Windows; usuarios de Linux o macOS deben adaptar el flujo manualmente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.
- La fecha de creación del repositorio (2026-12-07) y el tamaño (0,3 GB) deben interpretarse con cautela; no hay información adicional sobre mantenimiento o versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Smez/UnCodec
- Repositorio GitHub: https://github.com/SmezMorePrakezz/UnCodec
