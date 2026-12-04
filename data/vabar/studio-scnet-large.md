# vabar/studio-scnet-large

## Resumen

SCNet-large es un modelo de separacion de fuentes musicales (music source separation) que divide una mezcla de audio en cuatro pistas o stems: bateria, bajo, voz y "otros" (drums, bass, vocals, other), a una frecuencia de muestreo de 44,1 kHz. El modelo original fue desarrollado por Weinan Tong et al. (usuario starrytong) y presentado en el paper "SCNet: Sparse Compression Network for Music Source Separation" (arXiv:2401.13276). Esta publicacion concreta, vabar/studio-scnet-large, no es el checkpoint original, sino una version convertida de los pesos de SCNet-large para su ejecucion en un motor WebGPU que corre directamente en el navegador.

El repositorio contiene unicamente los pesos convertidos (fichero `weights.bin` de 81.209.856 bytes, unos 81 MB, con 300 tensores en float16 little-endian), no el codigo del motor ni los metadatos de arquitectura: los nombres, formas y offsets de los tensores viajan con el motor, no con este fichero. La conversion reorganiza las LSTM bidireccionales (union de pesos de entrada y recurrentes por direccion, gates adyacentes, biases sumados) y las capas de fusion del decodificador, manteniendo equivalencia numerica con el modelo nativo.

Es relevante porque permite ejecutar un modelo de separacion de fuentes de calidad estado del arte de forma local en el navegador mediante WebGPU, sin servidor ni GPU dedicada en la nube, bajo licencia MIT. El autor declara que en 16 pistas de test de MUSDB18-HQ los stems generados coinciden con SCNet-large nativo dentro de 0,2 dB de SDR en cada pista y stem.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SCNet (Sparse Compression Network) con LSTM bidireccionales y decodificador con capas de fusion; pesos convertidos para motor WebGPU |
| Parametros totales | no disponible (pesos en float16 de 81.209.856 bytes, ~81 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | float16 en disco; computo en float32 en el motor |
| Idiomas soportados | no aplica (audio); 44,1 kHz |
| Licencia | MIT |
| Formato de pesos | `weights.bin` (300 tensores float16 little-endian, offsets alineados a 256 bytes); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

SCNet (Sparse Compression Network) es una red para separacion de fuentes musicales que combina compresion dispersa del espectrograma con modelado temporal mediante LSTM bidireccionales. La version large es la variante de mayor capacidad de la familia SCNet. El modelo opera sobre audio a 44,1 kHz y produce cuatro stems: bateria, bajo, voz y otros.

En esta publicacion los pesos han sido transformados respecto al checkpoint original `SCNet-large.th`: en cada LSTM bidireccional se unen los pesos de entrada y recurrentes por direccion, se colocan adyacentes las cuatro puertas de cada unidad y se suman sus dos biases; en cada capa de fusion del decodificador, cuya entrada es su propia entrada repetida, se suman las dos mitades de los pesos de la convolucion. El motor WebGPU ejecuta los calculos en float32. No se dispone de informacion sobre el dataset de entrenamiento, numero de horas de audio, ni sobre el uso de tecnicas de aumento de datos o ajuste fino en la informacion proporcionada.

## Capacidades

- Separacion de fuentes musicales en cuatro stems: drums, bass, vocals y other.
- Procesamiento de audio a 44,1 kHz.
- Inferencia en navegador mediante WebGPU, sin backend remoto.
- Equivalencia numerica con SCNet-large nativo (desviacion inferior a 0,2 dB SDR en las 16 pistas de test de MUSDB18-HQ declaradas por el autor).
- No soporta generacion de texto, codigo, vision, tool calling ni razonamiento multi-paso: es un modelo puramente de audio.
- No dispone de capacidades multilingues (no aplica).

## Casos de uso

- Edicion musical en el navegador: un editor web puede cargar el modelo via WebGPU y separar una cancion en stems para que el usuario ajuste niveles o mute pistas sin subir el audio a un servidor.
- Karaoke y remixes: extraccion de la pista de voz para generar versiones instrumentales o para remezclar voces sobre nuevas bases, con procesamiento local que evita problemas de privacidad del audio.
- Practica de instrumentos: aislamiento de la pista de bajo o bateria para que musicos practiquen sobre el resto de la mezcla, ejecutandose en el propio navegador del estudiante.
- Herramientas de DJ y produccion: separacion en tiempo de carga de pistas para transiciones o ediciones creativas dentro de aplicaciones web de DJ.
- Investigacion y docencia en separacion de fuentes: al ser MIT y ejecutable en navegador, sirve para demostraciones interactivas de tecnicas de separacion sin infraestructura de GPU.
- Prototipado rapido de pipelines de audio: integracion en aplicaciones web (JavaScript/TypeScript) que necesiten separacion de stems sin dependencias de Python ni servidores dedicados.
- Archivado y restauracion de audio: separacion de stems para tareas de limpieza o remasterizacion en herramientas de escritorio basadas en web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente declara una equivalencia con SCNet-large nativo de menos de 0,2 dB SDR en 16 pistas de test de MUSDB18-HQ, sin cifras absolutas de SDR por stem.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; los pesos ocupan unos 81 MB en float16 y el motor computa en float32, por lo que el uso de memoria es moderado y adecuado para GPUs integradas.
- GPU recomendadas: cualquier GPU con soporte WebGPU (navegadores Chromium recientes); no requiere A100, H100 ni RTX 4090.
- Cabe en GPU de consumo e integradas: si, al ser un modelo de ~81 MB de pesos y ejecutarse en navegador.
- Opciones de despliegue: motor WebGPU propietario del autor (no incluido en este repositorio); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SCNet-large (vabar/studio-scnet-large) | no disponible (~81 MB en float16) | no aplica | Separacion de fuentes, 4 stems, 44,1 kHz | MIT | Pesos convertidos para WebGPU |
| SCNet-large original (starrytong) | no disponible | no aplica | Separacion de fuentes, 4 stems, 44,1 kHz | MIT | Checkpoint PyTorch `SCNet-large.th` |
| Demucs (Meta) | no disponible en la informacion | no aplica | Separacion de fuentes | MIT | Pesos PyTorch |
| Spleeter (Deezer) | no disponible en la informacion | no aplica | Separacion de fuentes | MIT | Pesos TensorFlow |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo contiene los pesos convertidos; sin el motor WebGPU del autor no es posible ejecutar el modelo.
- Los metadatos de arquitectura (nombres, formas y offsets de tensores) no acompanan al fichero de pesos, lo que dificulta su reutilizacion fuera del motor previsto.
- No se documentan sesgos especificos, pero al ser un modelo entrenado sobre musica (presumiblemente MUSDB18) puede rendir peor en generos o instrumentaciones poco representados.
- Riesgo de artefactos o filtracion entre stems en mezclas complejas; no se aportan metricas absolutas de calidad.
- Licencia MIT permite uso comercial y redistribucion con atribucion a SCNet (Weinan Tong et al.) y al autor de la conversion.
- No apto para tareas de texto, codigo, vision o agentes; cualquier uso fuera de separacion de audio no esta soportado.
- La fecha de creacion del repositorio (2026-12-03) es posterior a la actual; conviene verificar la vigencia y el estado real de la publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vabar/studio-scnet-large
- Paper SCNet: https://arxiv.org/abs/2401.13276
- Codigo SCNet: https://github.com/starrytong/SCNet
- Comentario del autor sobre licencia y redistribucion: https://github.com/starrytong/SCNet/issues/35#issuecomment-4999873539
