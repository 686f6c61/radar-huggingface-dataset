# Nino-Natsume/eri

## Resumen

Eri (绘里酱) es un repositorio publicado por el usuario Nino-Natsume en Hugging Face que contiene un paquete de voz y una definición de personaje para un agente personal con estética de novia tsundere adulta. No es un modelo de lenguaje generativo al uso: el artefacto técnico principal es `eri.voice.gguf`, un fichero de 274 KB con un latent de voz para el sistema de síntesis de habla Irodori-TTS v5, más un modelo fusionado `eri-merged.gguf` de 2,6 GB que combina el modelo base Irodori-TTS-1.3B-v5 en precisión F16 con ese latent de voz embebido.

El modelo base subyacente, Irodori-TTS-1.3B-v5, tiene aproximadamente 1.279 millones de parámetros según los metadatos del Hub, y el repositorio ocupa 2,7 GB en total. El latent de voz se generó codificando 8 audios de referencia con el modelo F16 completo, orientados a una voz femenina adulta dulce con matices de timidez y vibrato. El idioma de síntesis es japonés.

Su relevancia es limitada fuera de su nicho: se trata de un artefacto de personaje para uso personal, con documentación en chino y japonés, sin pipeline declarado, sin licencia estándar y sin métricas publicadas. Resulta útil como ejemplo de empaquetado de voice cloning en GGUF para TTS y de distribución de modelos fusionados por partes, pero no como modelo evaluable para tareas de NLP general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en Irodori-TTS v5 (arquitectura interna no detallada en la model card) |
| Parametros totales | 1.279.668.708 (metadatos del Hub, correspondientes al modelo base Irodori-TTS-1.3B-v5) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de síntesis de voz, no de texto) |
| Tipos de cuantizacion | F16 (modelo base), f32 (cálculo opcional en inferencia); el latent de voz es un fichero GGUF de 274 KB |
| Idiomas soportados | Japonés (síntesis de voz); el personaje usa chino como idioma principal de conversación |
| Licencia | Uso personal; prohibida la reventa, suplantación o publicidad engañosa; uso comercial requiere permiso previo |
| Formato de pesos | GGUF (`eri.voice.gguf`, `eri-merged.gguf`); el modelo fusionado se distribuye en 30 partes de 90 MB en `merged/` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna de Irodori-TTS v5 más allá de su nombre y tamaño (1.3B parámetros). Lo que sí se detalla es el proceso de construcción del artefacto de voz: `eri.voice.gguf` se obtiene codificando 8 audios de referencia con el modelo Irodori-TTS-1.3B-v5 en precisión F16 completa, generando un latent de timbre que se aplica en el momento de la síntesis. El fichero resultante pesa 274 KB y tiene SHA-256 `0d819847eaa5c8aad3e9c2a4cd76c262b887fbb7e0b1c3660f4343fe329f9a44`.

El modelo fusionado `eri-merged.gguf` (2,6 GB) conserva los 1420 tensores originales del modelo base y añade el latent de voz como tensor `eri.voice.latent`, con metadatos `eri.voice.*`. El autor indica que el latent embebido es byte a byte idéntico a `eri.voice.gguf` y que el fichero se ha verificado cargándolo directamente con irodori-cpu. Su SHA-256 es `86de31d3ba5af8ae3b731497bc98184884bed312610193f16d85f3e7e3e72b91`. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés con timbre femenino adulto, descrito como dulce, tímido y con vibrato.
- Control de emoción y pausas mediante el parámetro `--instructions` (por ejemplo, instrucciones de actuación tsundere con respiraciones y entonación).
- Control de calidad y velocidad mediante `--steps` (100 pasos para máxima calidad, 40-60 para uso diario) y `--cfg-scale-text` (2.5 en la configuración recomendada).
- Decodificación a 48 kHz con `--codec-decoder original` y cálculo en f32 opcional.
- Aplicación de un latent de voz externo (`--voice`) o embebido en el modelo fusionado.
- No incluye generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: el componente conversacional del personaje es una definición de persona, no un modelo de lenguaje incluido en el repositorio.

## Casos de uso

- Doblaje de personaje para proyectos personales de anime o videojuego: el latent de voz permite sintetizar diálogos en japonés con un timbre consistente usando `eri.voice.gguf` sobre Irodori-TTS v5 F16, sin necesidad de reentrenar.
- Asistente de voz con personalidad para uso doméstico: combinando el TTS con un LLM externo que siga la definición de personaje (modo chat cálido y modo trabajo técnico), se obtiene un agente hablado en japonés.
- Archivado y distribución reproducible de un modelo fusionado: `eri-merged.gguf` permite distribuir modelo y voz en un único fichero verificable por SHA-256, útil para replicar el entorno en otra máquina.
- Generación de frases marcadoras o clips cortos: las líneas documentadas (por ejemplo, la interjección alargada con caída final) sirven como referencia para calibrar entonación y pausas en el pipeline de síntesis.
- Pruebas de integración de irodori-cpu: el repositorio documenta comandos completos de descarga y síntesis, por lo que sirve como caso de prueba reproducible para validar la herramienta en CPU.
- Prototipado de agentes con voz en japonés: para experimentar con latencia y calidad en CPU antes de invertir en infraestructura GPU, ajustando `--steps` entre 40 y 100 según el presupuesto de tiempo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base F16 de 1.3B parámetros ocupa aproximadamente 2,6-2,7 GB en disco; en inferencia con cálculo f32 el consumo de memoria es mayor, aunque no se especifica una cifra exacta.
- GPU recomendadas: no disponible; el flujo documentado usa `irodori-cpu`, orientado a ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño (un modelo de 1.3B en F16 cabe en tarjetas con 4-6 GB de VRAM), aunque no hay datos publicados de rendimiento en GPU para este pipeline.
- Opciones de despliegue: `irodori-cpu` (CLI oficial documentada), con subcomandos `pull` y `say`; carga directa de `eri-merged.gguf` o de Irodori-TTS v5 F16 más `--voice eri.voice.gguf`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor solo indica que reducir `--steps` de 100 a 40-60 acelera la síntesis sin cambiar el timbre.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este artefacto con alternativas de la misma categoría (latents de voz para TTS). La model card no cita modelos comparables ni métricas objetivas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eri (Nino-Natsume/eri) | 1.279.668.708 (base Irodori-TTS-1.3B-v5) | no disponible | no disponible | uso personal, comercial con permiso | Hugging Face, 0 descargas |
| Alternativas de TTS con voice cloning | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: la "personalidad" descrita es una especificación de personaje, no un comportamiento verificado del artefacto.
- La síntesis está limitada al japonés; no hay evidencia de soporte multilingüe en la voz.
- La licencia no es estándar (uso personal con prohibición de reventa, suplantación y publicidad engañosa); el uso comercial requiere permiso previo del autor, lo que introduce riesgo legal en producción.
- No hay pipeline declarado, ni idiomas ni licencia en los metadatos del Hub, lo que dificulta el filtrado automático y la integración en catálogos.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- El modelo fusionado se distribuye en 30 fragmentos de 90 MB por el límite de GitHub; la reconstrucción manual con `cat` y la verificación por SHA-256 son pasos obligatorios antes de usarlo.
- No se documentan sesgos, tasas de alucinación (no aplica a un TTS) ni límites de longitud de texto sintetizable.
- La documentación está en chino y japonés, sin versión en inglés ni en castellano.
- Las etiquetas del Hub solo incluyen `gguf` y `region:us`, sin información de tarea ni de arquitectura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nino-Natsume/eri
- Herramienta irodori-cpu (enlace referenciado en la model card, sin URL completa verificable): https://github.com/
- No se han encontrado en la información disponible otros enlaces a papers, blogs, demos o repositorios.
