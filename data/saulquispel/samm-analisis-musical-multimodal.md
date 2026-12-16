# SaulQuispeL/samm-analisis-musical-multimodal

## Resumen

SAMM (Sistema de Análisis Musical Multimodal) es un proyecto de código abierto desarrollado por SaulQuispeL que integra cuatro pipelines de aprendizaje profundo en un único flujo de inferencia para el análisis de música. Combina visión por computador sobre espectrogramas Mel, modelos de audio y voz (DistilHuBERT, Demucs y Whisper Large-v3-Turbo), procesamiento de lenguaje natural con BETO y pronóstico de series temporales con LSTM. El objetivo es clasificar género musical, transcribir letras bilingües (español/inglés), analizar el sentimiento de la lírica y predecir tendencias semanales en el ranking Spotify Perú Top 200.

El repositorio se presenta como una fase 7 de MLOps e incluye un núcleo desacoplado (`samm_core.py`), un servicio híbrido FastAPI con endpoints REST (`/predict`, `/health`) y una interfaz Gradio (`/ui`), junto con Dockerfile y `requirements.txt` para despliegue reproducible en GPU o CPU. El tamaño del repositorio es de 0,5 GB y la librería principal declarada es Keras, aunque el stack combina PyTorch, FastAPI y Gradio. La licencia es MIT y los idiomas soportados son español e inglés.

Es relevante ahora porque propone un caso práctico de sistema multimodal de extremo a extremo orientado a la industria musical y al análisis de tendencias, con una arquitectura de despliegue lista para producción y un enfoque reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Sistema multimodal híbrido: CNN sobre Mel-espectrogramas, DistilHuBERT, Demucs (htdemucs), Whisper Large-v3-Turbo, BETO y LSTM |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors, Keras; el repositorio incluye código Python y artefactos de despliegue |

## Arquitectura y entrenamiento

SAMM no es un modelo único, sino una arquitectura integrada que orquesta cuatro modalidades analíticas. La rama de visión emplea una CNN sobre Mel-espectrogramas para extraer patrones espectrales y clasificar género musical. La rama de audio y voz combina DistilHuBERT para representaciones acústicas auto-supervisadas, Demucs (`htdemucs`) para separación de pistas vocales y Whisper Large-v3-Turbo para transcripción bilingüe con Silero VAD adaptativo. La rama de PLN utiliza BETO para clasificación semántica de género y análisis de sentimiento sobre la lírica transcrita. Finalmente, una LSTM realiza pronóstico semanal de tendencias de géneros en el ranking Spotify Perú Top 200.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal. El proyecto se describe como una fase 7 de MLOps, con énfasis en el despliegue reproducible (FastAPI, Gradio, Docker) más que en el detalle de entrenamiento.

## Capacidades

- Clasificación de género musical a partir de Mel-espectrogramas mediante CNN.
- Representaciones acústicas auto-supervisadas con DistilHuBERT.
- Separación de pistas vocales con Demucs (htdemucs).
- Reconocimiento automático de voz bilingüe (español/inglés) con Whisper Large-v3-Turbo y detección de actividad de voz (Silero VAD adaptativo).
- Clasificación semántica de género y análisis de sentimiento sobre la lírica transcrita con BETO.
- Pronóstico de series temporales semanales con LSTM sobre tendencias del ranking Spotify Perú Top 200.
- Servicio REST mediante FastAPI con endpoints `/predict` y `/health`.
- Interfaz de usuario web mediante Gradio en `/ui`.
- Despliegue contenerizado con Dockerfile y `requirements.txt` para entornos GPU/CPU.

## Casos de uso

- Clasificación automática de género musical en catálogos: la CNN sobre Mel-espectrogramas permite etiquetar pistas de forma masiva sin intervención humana, útil para plataformas de streaming y sellos discográficos que necesitan organizar bibliotecas extensas.
- Análisis de sentimiento de letras para estudios de mercado: la combinación de Whisper Large-v3-Turbo (transcripción) y BETO (análisis semántico) permite medir la polaridad emocional de las canciones más escuchadas y detectar tendencias temáticas.
- Separación de voz y acompañamiento para karaoke o remezclas: Demucs (htdemucs) aísla la pista vocal, lo que facilita la generación de versiones instrumentales o el procesamiento posterior de la voz.
- Pronóstico de tendencias musicales para A&R y marketing: la LSTM proyecta la evolución semanal de géneros en el ranking Spotify Perú Top 200, ayudando a anticipar qué estilos ganarán cuota.
- Integración en pipelines de MLOps: el servicio FastAPI con `/predict` y `/health` permite conectar el sistema a orquestadores (Airflow, Kubernetes) y monitorizar su disponibilidad en producción.
- Demostración interactiva para investigación: la interfaz Gradio en `/ui` facilita que investigadores y desarrolladores prueben el flujo multimodal completo sin escribir código.
- Análisis bilingüe de contenido musical: el soporte de español e inglés en Whisper y BETO permite analizar repertorios mixtos, relevante para mercados latinoamericanos con presencia de ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El sistema integra Whisper Large-v3-Turbo, Demucs y DistilHuBERT, lo que previsiblemente requiere una GPU con memoria suficiente para cargar varios modelos simultáneamente, pero no se especifican cifras.
- GPU recomendadas: no disponible. El autor indica que el despliegue es compatible con entornos GPU/CPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: FastAPI (endpoints REST `/predict` y `/health`), Gradio (`/ui`), Dockerfile y `requirements.txt` para contenerización reproducible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (sistemas multimodales de análisis musical con separación vocal, transcripción y pronóstico de tendencias).

## Limitaciones y advertencias

- No se documentan sesgos conocidos del sistema ni de sus componentes (DistilHuBERT, Whisper, BETO, Demucs).
- Riesgo de alucinación: no evaluado en la información disponible; es relevante en la transcripción con Whisper y en el análisis semántico con BETO.
- Limitaciones de contexto o idioma: el sistema declara soporte solo para español e inglés; no se especifica el comportamiento con otros idiomas.
- Restricciones de licencia: la licencia MIT es permisiva y permite uso comercial, pero cada componente subyacente (Whisper, Demucs, DistilHuBERT, BETO) puede tener su propia licencia que debe verificarse por separado.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere un proyecto reciente o poco validado por la comunidad. No se han publicado benchmarks ni métricas de rendimiento que permitan evaluar su calidad en producción.
- El tamaño del repositorio (0,5 GB) y la dependencia de múltiples modelos preentrenados implican un coste de carga y mantenimiento considerable.

## Enlaces

- Hugging Face: https://huggingface.co/SaulQuispeL/samm-analisis-musical-multimodal
