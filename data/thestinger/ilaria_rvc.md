# TheStinger/Ilaria_RVC

## Resumen
Ilaria RVC es una interfaz web de escritorio para conversión de voz (voice conversion) y entrenamiento de modelos de voz, construida sobre Mainline RVC (Retrieval-based Voice Conversion WebUI). La desarrolla el usuario TheStinger y se distribuye a través del repositorio de Hugging Face `TheStinger/Ilaria_RVC`, que actúa como canal de publicación de los instaladores y actualizaciones, no como un checkpoint de pesos único.

El proyecto resuelve tres tareas en una misma aplicación: convertir grabaciones de audio con un modelo de voz existente, entrenar un modelo propio a partir de un dataset de audio e integrar síntesis de texto a voz (TTS) con conversión RVC opcional sobre la salida generada. Incluye además utilidades de gestión de modelos, análisis de audio y un flujo de entrenamiento con checkpoints reanudables y TensorBoard integrado.

Su relevancia actual radica en que empaqueta un stack completo de RVC (runtime de PyTorch, embedders como ContentVec y RMVPE, generadores y discriminadores preentrenados) en un instalador de Windows de unos 5,03 GB, eliminando la configuración manual del entorno. El repositorio ocupa 80,8 GB al alojar el historial completo de releases y binarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en RVC (Retrieval-based Voice Conversion) sobre representaciones de HuBERT/ContentVec, con generadores y discriminadores tipo HiFi-GAN y MRF HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles declarado en los tags; soporte de embedder HuBERT Base de portugues como opcion |
| Licencia | MIT |
| Formato de pesos | Checkpoints `.pth` acompanados de `.index`; distribucion mediante ZIP de instalacion y modelos de voz exportables en ZIP |

## Arquitectura y entrenamiento
Ilaria RVC no es un modelo generativo de lenguaje, sino una suite de inferencia y entrenamiento construida sobre Mainline RVC. El pipeline de conversión extrae características de contenido mediante embedders (ContentVec incluido por defecto, con embedders opcionales descargables y HuBERT Base en portugues como opción), estima el tono mediante RMVPE —con controles nuevos en 2.3.0 para notas altas de canto, modos de pitch y límites de detección— y reconstruye el audio con generadores HiFi-GAN o MRF HiFi-GAN. El repositorio incluye 15 pares de generador/discriminador preentrenados, con tasas de muestreo de 32, 40 y 48 kHz, destinados a entrenamiento e inferencia.

El entrenamiento se realiza sobre datasets de audio aportados por el usuario: la interfaz incluye importación y comprobación de datasets, cola de entrenamiento, previsualización de audio, checkpoints reanudables, progreso en vivo con ETA y TensorBoard embebido. El repositorio no publica datos sobre número de tokens, composición del dataset original ni uso de técnicas de ajuste como RLHF o DPO, ya que el proyecto no se basa en un LLM.

## Capacidades
- Conversión de voz de audio a audio, en modo individual y por lotes, con arrastrar y soltar archivos.
- Coincidencia automática de índices de recuperación (`.index`) para modelos de voz.
- Controles de tono y efectos de audio en la inferencia.
- Síntesis de texto a voz dentro de la misma interfaz, con conversión RVC opcional sobre el resultado; en 2.3.0 se integra el proveedor ElevenLabs mediante clave de API y selección de voz.
- Entrenamiento de modelos de voz RVC v2 desde datasets propios, con checkpoints reanudables y TensorBoard.
- Carga de embedders personalizados HuBERT directamente desde la sección de entrenamiento y exportación del embedder junto al modelo de voz.
- Gestión de modelos: descarga e importación de modelos ZIP, `.pth` y `.index`, descarga de pares preentrenados y embedders, inspección de modelos e índices, fusión de modelos de voz compatibles y exportación en ZIP.
- Herramientas de análisis de audio: formas de onda, espectrogramas, tono, niveles y silencios.
- Ejecución en Windows con runtime PyTorch 2.10.0 + CUDA 12.8 (y descarga automática del runtime CUDA 12.6 para GPUs Maxwell, Pascal o Volta) y en Kaggle mediante cuaderno específico.

## Casos de uso
- Doblaje y localización de contenido: el flujo de conversión por lotes permite procesar archivos de audio completos con un modelo de voz entrenado, manteniendo la prosodia de la locución original.
- Producción musical y canto: los controles RMVPE High Register, los modos de pitch y los generadores de 40 y 48 kHz están orientados a notas altas de canto, útiles para transformar grabaciones vocales de demostración en la voz objetivo.
- Creación de voces personalizadas: el entrenamiento RVC v2 con importación de datasets, checkpoints reanudables y TensorBoard permite construir un modelo de voz propio a partir de un corpus de audio controlado.
- Prototipado de asistentes con TTS: la integración de síntesis de texto a voz (incluida ElevenLabs) y la conversión RVC posterior permiten generar locuciones con una identidad de voz coherente sin montar un pipeline manual.
- Investigación en conversión de voz: el acceso a embedders configurables (ContentVec, HuBERT Base en portugues, HuBERT personalizado) y a pares generador/discriminador preentrenados facilita experimentos comparativos de representación y vocoder.
- Analista de audio en producción: el Audio Analyzer aporta inspección de forma de onda, espectrograma, tono, niveles y silencios para validar la calidad de las grabaciones antes de entrenar o convertir.
- Integración en entornos sin GPU local: el cuaderno de Kaggle instala el entorno Linux con PyTorch 2.10.0 y CUDA 12.8 y expone la interfaz web desde la sesión de Kaggle con acelerador NVIDIA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas de calidad de conversión, MOS, latencia ni comparaciones medidas frente a otros sistemas de conversión de voz.

## Requisitos de hardware
- GPU NVIDIA obligatoria en el instalador de Windows: Maxwell, Pascal, Volta, GTX 16, RTX 20, 30, 40 y 50 series. Las RTX 50 usan el runtime incluido de PyTorch 2.10.0 + CUDA 12.8; las Maxwell, Pascal y Volta descargan el runtime CUDA 12.6 en el primer arranque.
- VRAM estimada: no disponible en la información proporcionada. Depende del modelo de voz, del embedder y de la tasa de muestreo del generador (32/40/48 kHz).
- Espacio en disco: el paquete completo de Windows 2.3.0 ocupa aproximadamente 5,03 GB; el repositorio de Hugging Face acumula 80,8 GB por el historial de releases.
- Opciones de despliegue: aplicación de escritorio en Windows mediante los lanzadores `ILARIA_RVC.bat` e `ILARIA_RVC_LOGS.bat`, y entorno Linux en Kaggle con acceso a la interfaz web.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Licencia | Distribución | Contexto / Modo | Notas |
|---|---|---|---|---|---|
| Ilaria RVC | Suite de voice conversion y entrenamiento sobre RVC | MIT | Windows ZIP, Kaggle, repositorio HF | Audio a audio; sin ventana de texto | Incluye TTS, gestor de modelos y herramientas de análisis |
| Mainline RVC (RVC-Project) | Base técnica de conversión de voz | MIT | Repositorio GitHub | Audio a audio | Proyecto del que deriva Ilaria RVC; sin empaquetado de escritorio |
| ElevenLabs TTS | Síntesis de texto a voz en la nube | Propietaria | API | Texto a audio | Integrado como proveedor TTS opcional dentro de Ilaria RVC |
| HiFi-GAN / MRF HiFi-GAN | Vocoders generadores | No disponible en la ficha | Pesos preentrenados incluidos | Componente de inferencia | Se usan como generadores dentro del pipeline RVC |

## Limitaciones y advertencias
- No es un modelo de lenguaje: no admite prompts de texto, tool calling, agentes ni razonamiento multi-paso; las etiquetas y métricas asociadas a LLMs no aplican.
- La información proporcionada no incluye datos sobre sesgos de la voz, calidad percibida, MOS ni comportamiento acústico en idiomas distintos del inglés y del portugués (este último solo como embedder opcional).
- Riesgo de artefactos y alucinaciones acústicas propio de los modelos de conversión de voz: la fidelidad depende del modelo de voz, del embedder y de la calidad del audio de entrada.
- La licencia MIT del paquete no exime de responsabilidades sobre el uso de voces de terceros: el entrenamiento y la conversión con voces de personas reales requieren consentimiento y pueden estar sujetos a normativa sobre derechos de imagen y voz.
- Requiere GPU NVIDIA para el instalador de Windows; no se documenta soporte para AMD, Apple Silicon ni inferencia en CPU.
- El idioma declarado en los tags es únicamente inglés; no hay garantía de comportamiento en castellano.
- El repositorio de Hugging Face se usa como canal de distribución de binarios, no como modelo descargable con pesos estándar en safetensors o GGUF.
- Para el entrenamiento, la calidad del dataset (duración mínima, ruido, cobertura de tono) condiciona el resultado; la interfaz aporta comprobaciones, pero no especifica umbrales en la información disponible.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/TheStinger/Ilaria_RVC
- Instalador completo Windows 2.3.0: https://huggingface.co/TheStinger/Ilaria_RVC/resolve/main/releases/2.3.0/ILARIA_RVC-2.3.0.zip?download=true
- Parche manual 2.3.0: https://huggingface.co/TheStinger/Ilaria_RVC/resolve/main/releases/2.3.0/ILARIA_RVC-2.3.0-manual.zip?download=true
- Actualización de escritorio 3.1.1: https://huggingface.co/TheStinger/Ilaria_RVC/resolve/main/releases/3.1.1/ILARIA_RVC-3.1.1-update.zip?download=true
- Archivo de releases: https://huggingface.co/TheStinger/Ilaria_RVC/tree/main/releases
- Changelog: https://huggingface.co/TheStinger/Ilaria_RVC/blob/main/CHANGELOG.md
- Código fuente: https://github.com/TheStingerX/Ilaria-RVC
- Cuaderno de Kaggle: https://github.com/TheStingerX/Ilaria-RVC/blob/main/Ilaria-RVC-Kaggle.ipynb
- Documentación: https://docs.ilariarvc.shop/
- Sitio web del proyecto: https://ilariarvc.shop/
- Proyecto base Mainline RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Créditos y licencias del proyecto: https://github.com/TheStingerX/Ilaria-RVC#credits-and-license
- Ko-fi del autor: https://ko-fi.com/ilariaowo
