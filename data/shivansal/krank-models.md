# shivansal/krank-models

## Resumen

KRANK models es un repositorio de modelos de separación de fuentes musicales (stem separation) empaquetados en formato ONNX para su ejecución íntegra en el navegador mediante onnxruntime-web y WebGPU. Lo mantiene el usuario shivansal como espejo de dependencias del proyecto KRANK, una herramienta de producción musical por beats que funciona en el navegador. El objetivo no es entrenar modelos nuevos, sino garantizar que la aplicación no dependa de repositorios de terceros que puedan desaparecer.

El repositorio contiene dos artefactos. El primero es una réplica sin modificar de htdemucs de Meta AI, exportado como una cadena ONNX de 21 piezas con precisión mixta para WebGPU, que separa una mezcla en batería, bajo, vocales y otros. El segundo es un modelo derivado de drumsep (Hybrid Demucs) para separar la batería en bombo, caja, platillos y toms, con dos modificaciones técnicas: la sustitución de nodos EyeLike booleanos por equivalentes en coma flotante y el almacenamiento de pesos en float16 para reducir el tamaño del archivo a 168 MB.

Es relevante para desarrolladores que necesiten separación de fuentes de audio en el cliente sin enviar audio a servidores, con licencia MIT y sin dependencias de infraestructura. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño total de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Demucs (htdemucs y drumsep), exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio); entrada de 40 s a 44,1 kHz estereo |
| Tipos de cuantizacion | float16 en pesos con conversion a float32 al cargar la sesion; export float32 de referencia |
| Idiomas soportados | no disponible (modelo de audio, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (cadena de 21 piezas para htdemucs; archivo unico para drumsep) |

## Arquitectura y entrenamiento

Los modelos son implementaciones de Hybrid Demucs, la arquitectura de separación de fuentes de Meta AI que combina un codificador/decodificador en dominio temporal con otro en dominio espectral (STFT) y conexiones cruzadas entre ambos. htdemucs se distribuye como una cadena de 21 piezas ONNX en precisión mixta pensada para WebGPU; drumsep_w16.onnx es un modelo Hybrid Demucs específico para separar la batería en cuatro componentes. No se proporcionan datos sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO), ya que el repositorio es un espejo de artefactos ya entrenados.

Las innovaciones técnicas documentadas son de ingeniería de exportación, no de entrenamiento. En drumsep se reescribieron cuatro nodos EyeLike que construían máscaras de atención booleanas para generarlas en coma flotante y convertirlas a bool, porque onnxruntime no tiene kernel EyeLike booleano; la salida es idéntica. Además, los tensores de pesos grandes se almacenan en float16 y se convierten a float32 al cargar la sesión, lo que produce salidas bit a bit idénticas al export float32 de 335 MB con un archivo de 168 MB. La entrada de drumsep es `waveform` [1, 2, 1764000] (40 s, 44,1 kHz estéreo) y `magnitude` [1, 4, 2048, 1723] (STFT normalizada, n_fft 4096, hop 1024, real/imaginario por canal); las salidas son `freq_output` y `time_output`, combinadas con el postprocesado iSTFT estándar de Demucs.

## Capacidades

- Separación de fuentes musicales en cuatro stems (batería, bajo, otros, vocales) con htdemucs.
- Separación de la batería en cuatro componentes (bombo, caja, platillos, toms) con drumsep.
- Ejecución íntegra en el navegador con onnxruntime-web y WebGPU, sin que el audio abandone el dispositivo.
- Procesamiento de ventanas de 40 s a 44,1 kHz en estéreo por inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento (thinking mode).

## Casos de uso

- Herramienta de producción musical en el navegador: KRANK usa htdemucs para separar una mezcla en stems y permitir al usuario manipular batería, bajo, voces y otros sin subir audio a un servidor, lo que preserva la privacidad y elimina costes de backend.
- Remezcla y edición de stems en el cliente: un editor web puede cargar el modelo ONNX vía onnxruntime-web y aplicar mute, solo o efectos por stem sobre la salida del modelo.
- Extracción de pistas de batería para sampleo: drumsep permite aislar bombo, caja, platillos y toms de una grabación, útil para productores que quieran reutilizar patrones rítmicos.
- Karaoke y eliminación de voces: el stem de vocales de htdemucs permite generar versiones instrumentales de canciones directamente en el navegador.
- Aplicaciones educativas de análisis musical: separar una mezcla en sus componentes facilita explicar arreglos y mezcla en entornos docentes sin infraestructura de servidor.
- Herramientas de DJ y mashup: la separación en tiempo de carga de pista permite mezclar stems de distintas canciones con control independiente de cada componente.
- Prototipado offline-first: el formato ONNX y la licencia MIT permiten integrar los modelos en aplicaciones de escritorio o web sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio pesa 0,3 GB y el archivo drumsep_w16.onnx ocupa 168 MB, por lo que la huella de pesos es reducida, pero no se documenta el consumo en ejecución.
- GPU recomendadas: no disponible. El diseño apunta a WebGPU en el navegador, por lo que se beneficia de GPUs integradas y dedicadas compatibles con WebGPU.
- Cabe en GPU de consumo: sí, a tenor del tamaño de los artefactos (168 MB para drumsep y cadena de 21 piezas para htdemucs), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: onnxruntime-web con WebGPU (diseño principal); al ser ONNX, también podría ejecutarse con onnxruntime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| KRANK models (htdemucs) | Hybrid Demucs | 40 s, 44,1 kHz estéreo | MIT | ONNX (21 piezas, mixto) | Hugging Face |
| htdemucs original (Meta AI) | Hybrid Demucs | variable | MIT | PyTorch | GitHub / pip |
| drumsep (inagoy) | Hybrid Demucs | 40 s, 44,1 kHz estéreo | MIT | PyTorch | GitHub |
| splitzo/drumsep | Hybrid Demucs | 40 s, 44,1 kHz estéreo | MIT | ONNX | Hugging Face |

La diferencia principal frente a los originales es el empaquetado para navegador (ONNX + WebGPU) y, en drumsep, la reducción a float16 con salidas idénticas. No se dispone de datos de calidad (SDR, SI-SNR) para comparar rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni razonamiento; cualquier uso en esos ámbitos es inaplicable.
- No se documentan sesgos, pero al ser modelos de separación de audio, pueden degradarse con géneros, instrumentaciones o calidades de grabación alejadas de los datos de entrenamiento originales.
- Riesgo de artefactos y alucinación auditiva: la separación puede introducir ruido o bleeding entre stems, especialmente en mezclas densas.
- Limitación de entrada: drumsep procesa ventanas de 40 s; no se documenta el comportamiento con audio más largo.
- No se especifican requisitos mínimos de WebGPU ni navegadores compatibles; la ejecución depende del soporte del cliente.
- Licencia MIT permite uso comercial, pero se deben conservar los avisos de copyright de Meta Platforms y de inagoy.
- El repositorio es un espejo: la calidad y el mantenimiento dependen de los proyectos upstream, no del autor del espejo.
- Sin descargas ni validación comunitaria en el momento de la consulta; no hay evidencia pública de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shivansal/krank-models
- htdemucs-web-onnx (espejo upstream): https://huggingface.co/monteslu/htdemucs-web-onnx
- Demucs (Meta AI): https://github.com/facebookresearch/demucs
- drumsep (inagoy): https://github.com/inagoy/drumsep
- splitzo/drumsep (export ONNX): https://huggingface.co/splitzo/drumsep
