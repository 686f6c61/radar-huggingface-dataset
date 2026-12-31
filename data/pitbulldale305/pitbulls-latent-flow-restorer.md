# pitbulldale305/pitbulls-latent-flow-restorer

## Resumen

Pitbull's Two-Stage Latent Flow Restorer es un adaptador LoRA sobre ACE-Step 1.5 base (ACE-Music/acestep-v15-base) desarrollado por el usuario pitbulldale305 que restaura grabaciones musicales de baja calidad tipicas de telefono de finales de los anos 2000, cuyo espectro se corta en torno a 5,5 kHz, generando una salida mono a 48 kHz. El sistema es de dos etapas: la primera reescribe la grabacion como una cancion limpia con agudos y graves nuevos mediante un LoRA de rango 32 entrenado 12.000 pasos sobre el modelo base de flow matching; la segunda recurre al modelo Apollo original, sin afinado, para eliminar artefactos del codec de audio de ACE-Step.

El repositorio ocupa 0,1 GB (solo contiene el LoRA y codigo, no los pesos base) y la primera ejecucion descarga aproximadamente 5 GB del modelo base. Requiere GPU NVIDIA con unos 6 GB de memoria libre, Python 3.10 o superior, ffmpeg y PyTorch con CUDA. El interes practico esta en que demuestra un pipeline de extension de banda y restauracion musical reproducible sobre un modelo open source de generacion musical, con script de inferencia listo para usar y notebook de entrenamiento.

Es un proyecto de autor individual con 0 descargas y 0 likes en el momento de la consulta, orientado a un caso de uso muy concreto (transfer casero de musica de la era pre-smartphone) y no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre ACE-Step 1.5 base, que emplea flow matching con codec de audio; etapa 2 basada en Apollo (red neuronal de restauracion de audio) |
| Parametros totales | no disponible (el repositorio contiene solo pesos del adaptador, 0,1 GB; los pesos del modelo base no estan incluidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no textual) |
| Licencia | MIT, salvo `apollo_net.py` y los pesos de Apollo, que son CC BY-SA 4.0 |
| Formato de pesos | `.pth` (PyTorch) para el LoRA de etapa 1: `weights/lfr2_stage1_acestep15_lora_r32.pth`; pesos de Apollo descargados de su repositorio original |

## Arquitectura y entrenamiento

El sistema combina dos etapas independientes. La etapa 1 es un LoRA de rango 32 montado sobre ACE-Step 1.5 base, un modelo de generacion musical por flow matching con codec latente, entrenado durante 12.000 pasos sobre canciones limpias proporcionadas por el usuario. El LoRA reescribe la grabacion de entrada como una cancion completa, sintetizando el contenido por encima de 5,5 kHz y por debajo de 60 Hz. La etapa 2 aplica Apollo en su version original, sin afinado, para limpiar los artefactos introducidos por el codec de audio de ACE-Step.

El script `restore.py` encadena ambas etapas y ofrece mezcla de la senal original con la generada: `song_blend.wav` conserva la grabacion original entre aproximadamente 60 Hz y 2,5 kHz y pasa el resultado por la etapa 2, mientras que `song_full.wav` es completamente generado. Opciones como `--keep_below 15000` o `--keep_sub` permiten conservar bandas originales si la grabacion tiene agudos o subgraves utiles. El entrenamiento de la etapa 1 se puede reproducir con el notebook `notebooks/stage1_train_acestep_lora.ipynb` en Google Colab sobre L4 o A100; la etapa 2 no requiere entrenamiento.

## Capacidades

- Restauracion de audio musical mono a 48 kHz a partir de grabaciones con corte de banda en torno a 5,5 kHz.
- Extension de banda: generacion de agudos por encima del corte y de graves por debajo de unos 60 Hz.
- Modo hibrido de mezcla que preserva el rango 60 Hz–2,5 kHz original (opcion `--keep_below` para conservar hasta 15 kHz y `--keep_sub` para graves).
- Limpieza de artefactos de codec mediante la etapa 2, con control de intensidad (`--stage2_amount`, entre 0 y 1).
- Procesado por lotes de carpetas de canciones y control de reproducibilidad con `--seed`.
- Ajuste de memoria GPU con `--batch`.
- No es un modelo de texto, codigo, vision ni de tool calling: su unica modalidad es audio-to-audio.

## Casos de uso

- Restauracion de archivos personales: recuperar grabaciones caseras de canciones de los anos 2000 tomadas con telefono (MP3 de baja tasa, volumen alto) usando `song_blend.wav` para conservar la interpretacion original en el rango medio.
- Digitalizacion de colecciones antiguas: procesar por lotes una carpeta completa de canciones con `python restore.py carpeta/` para generar versiones a 48 kHz.
- Preliminar de remasterizacion: obtener una version con agudos y graves generados que sirva como referencia o base antes de un trabajo manual de mezcla.
- Investigacion en extension de banda: comparar el modo `song_full` (completamente generado) con el modo `song_blend` para evaluar cuanto contenido es reconstruido frente a preservado.
- Ajuste fino de modelos de flow matching musical: usar el notebook de entrenamiento en Colab (L4 o A100) con canciones propias para adaptar el LoRA a un catalogo concreto.
- Limpieza de artefactos de codec en pipelines de audio generado: reutilizar la etapa 2 con `--stage2_amount` como postprocesado de salidas de ACE-Step u otros generadores con codec latente.
- Demostracion academica de restauracion musical asistida por generacion: el repositorio incluye todo el codigo y los pesos del adaptador, lo que permite reproducir el pipeline en una GPU de 6 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6 GB libres de GPU segun la model card; `--batch 1` reduce el consumo.
- GPU recomendadas: no se especifican modelos concretos; se indica una GPU NVIDIA con CUDA. Para el entrenamiento del LoRA se mencionan Google Colab con L4 o A100.
- GPU de consumo: cabe en tarjetas con al menos 6 GB de VRAM (por ejemplo, gama RTX 3060 de 6 GB o superior), segun el requisito declarado por el autor.
- Espacio en disco: 0,1 GB del repositorio mas aproximadamente 5 GB de modelo base descargados en la primera ejecucion.
- Software: Python 3.10 o superior, ffmpeg y PyTorch con compilacion CUDA; las dependencias se instalan con `requirements.txt`.
- Opciones de despliegue: script propio `restore.py`; el LoRA solo carga en ese script y otros frameworks (vLLM, llama.cpp, Ollama, TGI) no son aplicables ni estan soportados, y requeririan convertir los pesos primero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pitbull's Latent Flow Restorer (este) | LoRA sobre ACE-Step 1.5 + Apollo | no disponible (adaptador de 0,1 GB sobre base de 5 GB) | no disponible (audio) | MIT + CC BY-SA 4.0 en Apollo | Hugging Face, 0 descargas |
| ACE-Step 1.5 base | Generacion musical por flow matching | no disponible | no disponible (audio) | MIT | Hugging Face / GitHub |
| Apollo | Restauracion de audio | no disponible | no disponible (audio) | CC BY-SA 4.0 | Hugging Face / GitHub |

Los tres modelos no son directamente comparables en tarea: ACE-Step 1.5 genera musica desde cero, Apollo restaura audio y este proyecto encadena ambos para extension de banda sobre grabaciones de baja fidelidad. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Los agudos por encima del corte y los graves por debajo de unos 60 Hz son generados, por lo que elementos como los hi-hats pueden no coincidir con la cancion original; la etapa 2 no corrige esto.
- Los silencios entre golpes de bateria pueden quedar con demasiado contenido en agudos.
- Las grabaciones que ya tienen agudos por encima del corte pueden sonar peor tras la restauracion.
- La etapa 2 reduce el nivel por encima de 8 kHz entre 2 y 5 dB y puede anadir un zumbido tenue de 100 Hz en los agudos; se recomienda `--stage2_amount 0` si aparece.
- El LoRA de etapa 1 solo carga en `restore.py`; otras herramientas requieren convertirlo antes.
- El modo `song_full` genera la cancion completa, por lo que notas y voces pueden cambiar respecto al original.
- Restricciones de licencia: el codigo y los pesos del LoRA son MIT, pero `apollo_net.py` y los pesos de Apollo son CC BY-SA 4.0, lo que impone obligaciones de atribucion y compartir igual si se redistribuye el conjunto; revisar `THIRD_PARTY_LICENSES.md`.
- No hay datos de sesgos, calidad subjetiva ni evaluaciones cuantitativas publicadas; con 0 descargas no existe validacion comunitaria.
- Al ser un modelo de audio, no soporta texto, codigo, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/pitbulldale305/pitbulls-latent-flow-restorer
- Modelo base ACE-Step 1.5: https://huggingface.co/ACE-Step/acestep-v15-base
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
- Modelo Apollo: https://huggingface.co/JusperLee/Apollo
- Repositorio Apollo: https://github.com/JusperLee/Apollo
- Descarga de ffmpeg: https://ffmpeg.org/download.html
- Instalacion de PyTorch: https://pytorch.org/get-started/locally/
- Licencia MIT del proyecto: https://huggingface.co/pitbulldale305/pitbulls-latent-flow-restorer/blob/main/LICENSE
- Licencias de terceros: https://huggingface.co/pitbulldale305/pitbulls-latent-flow-restorer/blob/main/THIRD_PARTY_LICENSES.md
