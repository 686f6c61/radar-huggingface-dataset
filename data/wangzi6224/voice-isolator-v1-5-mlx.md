# wangzi6224/voice-isolator-v1.5-mlx

## Resumen

Voice Isolator v1.5 en formato MLX es una conversión no oficial del modelo de separación de voz de Inworld AI, empaquetada para cargarse con MLX en Apple Silicon. El modelo original resuelve un problema concreto de audio: aislar la voz humana (hablante principal, todos los hablantes o voces cantadas y habladas) a partir de una mezcla estéreo a 48 kHz, devolviendo el audio procesado mediante un pipeline `audio-to-audio`.

Esta conversión contiene únicamente los pesos (1154 tensores en float32, sin cuantizar ni reentrenar) y un `config.json` con la configuración de red y el diseño de bandas. Se han eliminado los 278 tensores del decodificador de acompañamiento (`accompaniment_decoder.*`), que solo se usan con la política `vocals` para estimar el acompañamiento. El resultado pesa unos 0,5 GB y mantiene la licencia Apache-2.0 del modelo original.

Es relevante porque permite ejecutar localmente y sin conexión un separador de voz de calidad de producción en hardware Apple, con una fidelidad numérica verificada frente a la implementación oficial en PyTorch (diferencias de unos 65 dB por debajo de la señal con los valores por defecto de MLX y de unos 125 dB con `MLX_ENABLE_TF32=0`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de separación de fuentes de audio (denoiser); arquitectura interna no detallada en la información disponible |
| Parametros totales | 116.658.700 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio; trabaja sobre clips de audio) |
| Tipos de cuantizacion | Ninguno: pesos en float32 sin cuantizar |
| Idiomas soportados | No disponible (modelo agnóstico al idioma; procesa señal de voz) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), layout PyTorch |
| Libreria | mlx |
| Pipeline | audio-to-audio |
| Frecuencia de muestreo | 48 kHz, estéreo |
| Tamano del repositorio | 0,5 GB |
| Modelo base | inworld/voice-isolator-v1.5 (revisión `14391577db79d697cd9128bf04d0cb8ce511c2b9`) |

## Arquitectura y entrenamiento

El modelo es una red de separación de fuentes de audio (denoiser) que opera sobre audio estéreo a 48 kHz. La conversión conserva 1154 tensores en float32 con los mismos nombres, formas y valores que el archivo `denoiser.safetensors` del modelo original, sin cuantización, reentrenamiento ni fusión. Los tensores mantienen el layout de PyTorch, por lo que los pesos de convolución deben transponerse al cargarlos en capas de MLX. Se han excluido los 278 tensores de `accompaniment_decoder.*`, que solo intervienen en la política `vocals` para estimar el acompañamiento.

No se dispone de detalles sobre el número de tokens o horas de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El aviso legal (`NOTICE`) indica que parte de los datos de entrenamiento son propios de Inworld o se compraron a proveedores bajo términos privados. La conversión añade un `config.json` con la configuración de red extraída de los metadatos del archivo fuente y el diseño de bandas. El script `convert_voice_isolator.py` (solo biblioteca estándar) verifica el hash de origen, escribe los archivos en orden fijo y compara cada tensor con la fuente, garantizando reproducibilidad byte a byte.

## Capacidades

- Aislamiento de voz a partir de mezclas de audio estéreo a 48 kHz.
- Tres políticas de salida: `foreground` (hablante principal), `both` (todos los hablantes) y `vocals` (voces cantadas y habladas, estéreo).
- Obtención del fondo por resta: el acompañamiento se calcula restando la voz extraída de la señal original.
- Procesamiento de audio offline, sin dependencia de servicios en la nube.
- Inferencia en Apple Silicon mediante MLX.
- No incluye código de inferencia: requiere una implementación MLX de la red (la referencia es el código PyTorch oficial).
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Limpieza de grabaciones de podcast: aplicar la política `foreground` para aislar la voz del locutor principal y reducir ruido de fondo o música antes de publicar el episodio.
- Producción musical y karaoke: usar la política `vocals` para extraer la pista vocal estéreo y restar para obtener la pista instrumental, todo localmente en un Mac.
- Postproducción de vídeo: separar diálogos de música y efectos en material grabado en exteriores, mejorando la inteligibilidad antes de la mezcla final.
- Transcripción previa a ASR: pasar el audio por el modelo antes de enviarlo a un sistema de reconocimiento de voz para reducir errores en entornos ruidosos.
- Reuniones y videollamadas: aislar las voces de los participantes (`both`) para generar actas o resúmenes con audio más limpio.
- Restauración de archivos históricos: recuperar voz hablada de grabaciones antiguas con ruido de fondo, aprovechando el procesamiento offline y la ventana de 48 kHz.
- Integración en pipelines de edición por lotes: automatizar la separación de voz en cientos de archivos mediante un script que cargue los pesos en MLX y aplique la política deseada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la fidelidad numérica frente a la implementación oficial en PyTorch sobre cuatro clips de prueba del repositorio oficial:

| Prueba | Diferencia respecto a PyTorch | Entorno |
|---|---|---|
| Valores por defecto de MLX | ~65 dB por debajo de la señal | Apple M5 Pro |
| Con `MLX_ENABLE_TF32=0` | ~125 dB por debajo de la señal | Apple M5 Pro |

## Requisitos de hardware

- VRAM/tamaño en memoria: aproximadamente 0,5 GB para los pesos en float32 (116,7 M de parámetros); el consumo real de memoria depende de la implementación MLX y de la longitud del clip.
- GPU recomendadas: Apple Silicon (la conversión está pensada para MLX; se reportan pruebas en Apple M5 Pro).
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada; no está orientado a GPU NVIDIA/AMD, donde debería usarse la versión oficial en PyTorch.
- Opciones de despliegue: MLX (con una implementación propia de la red) o el paquete oficial de Inworld en PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; solo se conoce el entorno de verificación (Apple M5 Pro) sin cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wangzi6224/voice-isolator-v1.5-mlx (este) | 116.658.700 | No aplica (audio) | Apache-2.0 | Hugging Face, solo pesos | Conversión MLX no oficial; sin código de inferencia |
| inworld/voice-isolator-v1.5 | No disponible | No aplica (audio) | Apache-2.0 | Hugging Face + repo oficial PyTorch | Modelo original; incluye `accompaniment_decoder` y código de referencia |
| Otras alternativas de separación de voz | No disponible | No aplica (audio) | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Solo contiene pesos: no hay código de inferencia en el repositorio; es necesario implementar la red en MLX o usar el paquete oficial.
- Conversión no oficial: no está hecha ni respaldada por Inworld AI; cualquier problema de soporte debe dirigirse al autor de la conversión o al proyecto original.
- Se ha eliminado `accompaniment_decoder.*`: la política `vocals` solo devuelve la voz; el acompañamiento debe obtenerse por resta, con la pérdida de precisión que ello implique.
- Los tensores mantienen el layout de PyTorch; cargarlos en MLX requiere transponer los pesos de convolución, lo que introduce riesgo de errores de implementación.
- La fidelidad numérica depende de la configuración: con los valores por defecto de MLX la diferencia es de ~65 dB, y solo con `MLX_ENABLE_TF32=0` se alcanza ~125 dB.
- Licencia Apache-2.0 con aviso (`NOTICE`) que indica que parte de los datos de entrenamiento son propios de Inworld o comprados bajo términos privados; conviene revisar el NOTICE antes de un uso comercial.
- No se especifican sesgos, idiomas ni límites de duración de audio en la información disponible.
- Riesgo de artefactos o alucinaciones de audio en mezclas muy complejas no está documentado; no hay benchmarks de calidad subjetiva publicados.

## Enlaces

- Hugging Face: https://huggingface.co/wangzi6224/voice-isolator-v1.5-mlx
- Modelo base: https://huggingface.co/inworld/voice-isolator-v1.5
- Implementación de referencia en PyTorch: https://github.com/inworld-ai/voice-isolator
- MLX: https://github.com/ml-explore/mlx
