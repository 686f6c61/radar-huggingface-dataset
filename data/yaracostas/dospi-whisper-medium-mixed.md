# yaracostas/DOSPI-Whisper-Medium-Mixed

## Resumen

DOSPI-Whisper-Medium-Mixed (denominado M3 en la documentación del proyecto) es un modelo experimental de reconocimiento automático del habla (ASR) para castellano y gallego, desarrollado en el marco del proyecto académico DOSPI por el autor yaracostas. Se trata de un fine-tuning completo de `openai/whisper-medium`, orientado específicamente al dictado de contenido médico. El modelo parte de los 763,8 millones de parámetros del Whisper Medium original y conserva su arquitectura encoder-decoder transformer con soporte de audio de hasta 30 segundos por segmento.

El problema que aborda es la degradación del rendimiento de los modelos ASR generalistas ante terminología médica especializada y contextos bilingües castellano-gallego. Según la model card, el fine-tuning reduce el WER del 16,87 % al 5,03 % y el CER del 5,97 % al 1,30 % sobre un test humano independiente de 150 grabaciones (75 por idioma) de lectura de frases médicas, en comparación con el Whisper Medium base.

Es relevante ahora como ejemplo de adaptación de dominio de bajo coste sobre un modelo abierto consolidado, con una metodología reproducible publicada (scripts, corpus sintético y particiones documentadas). No obstante, se trata de un modelo de investigación con un test de evaluación reducido y habla leída, sin validación clínica ni licencia de redistribución confirmada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium), ASR secuencia-a-secuencia |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana nativa de Whisper); contexto textual no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | es (castellano), gl (gallego) |
| Licencia | no disponible (la model card indica que los permisos de redistribución deben confirmarse) |
| Formato de pesos | safetensors (repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura de Whisper Medium: un encoder que procesa espectrogramas log-Mel de audio (ventanas de 30 segundos, muestreo de 16 kHz) y un decoder autorregresivo que genera tokens de transcripción con tokens especiales de idioma y tarea. No se introducen modificaciones arquitectónicas; el trabajo se centra en el ajuste fino supervisado sobre dominio médico bilingüe.

El entrenamiento consistió en un fine-tuning completo durante tres épocas, con tasa de aprendizaje 1e-5, semilla 42, batch por dispositivo 4 y acumulación de gradientes 4 (batch efectivo 16), seleccionando el checkpoint por pérdida de validación. Se ejecutó en una GPU A100 del CESGA. Los datos combinan un corpus sintético y grabaciones reales: 13.927 audios de entrenamiento y 1.515 de validación, con una duración conjunta aproximada de 18,90 horas. El corpus sintético se separó por grupos de frase original con comprobación de coincidencias de texto normalizado, y en los datos reales se separaron los hablantes entre entrenamiento y validación; el test humano se mantuvo independiente. No se documenta uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz a texto en castellano y gallego, con selección explícita de idioma mediante el parámetro `language` en `generate`.
- Reconocimiento de terminología médica en dictado (fármacos, negaciones, cifras), dominio para el que fue ajustado.
- Procesamiento de audio mono a 16 kHz en segmentos de hasta 30 segundos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible (modelo ASR puro).
- Capacidades multilingües limitadas a los dos idiomas indicados.
- Capacidades especiales (modo thinking, visión, audio adicional): no disponible.

## Casos de uso

- Dictado médico asistido: transcripción de notas clínicas dictadas por personal sanitario en castellano o gallego, aprovechando el ajuste específico sobre frases médicas y la reducción de WER documentada frente al modelo base.
- Documentación clínica bilingüe: entornos sanitarios de Galicia donde el profesional alterna castellano y gallego, con selección de idioma por llamada al modelo.
- Generación de borradores de informes: transcripción de lecturas de informes o resultados para su posterior revisión y edición por un especialista.
- Investigación en ASR médico: base reproducible para experimentos de adaptación de dominio, dado que el proyecto publica scripts, particiones y corpus sintético.
- Evaluación comparativa de pipelines ASR: uso como referencia ajustada frente a Whisper Medium base en pruebas de dominio médico.
- Prototipos de transcripción en aplicaciones de salud: integración vía `transformers` en servicios de transcripción con revisión humana obligatoria.
- Educación y formación sanitaria: transcripción de material docente o simulaciones clínicas en los dos idiomas soportados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un test independiente de 150 grabaciones humanas (75 por idioma) de lectura de frases médicas. Métricas en porcentaje; menor es mejor.

| Modelo | WER original | CER original | WER postprocesado | CER postprocesado |
|---|---:|---:|---:|---:|
| Whisper Medium base (M0) | 16,87 % | 5,97 % | 14,29 % | 3,84 % |
| DOSPI-Whisper-Medium-Mixed (M3) | 5,03 % | 1,30 % | 5,03 % | 1,30 % |

El postprocesamiento de números se aplicó únicamente en la evaluación y no está incorporado al modelo. Los autores advierten que los resultados corresponden a ese test concreto y no demuestran eficacia clínica ni significación estadística. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, Common Voice, FLEURS) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp32 para los 763,8 M de parámetros, más overhead de activaciones; en fp16 en torno a 2 GB de pesos.
- GPU recomendadas: A100 o H100 para lotes grandes y throughput alto; cualquier GPU con 4-6 GB de VRAM para inferencia unitaria.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM.
- Opciones de despliegue: `transformers` con PyTorch (documentado en la model card); compatibilidad con endpoints; otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DOSPI-Whisper-Medium-Mixed | 763,8 M | 30 s | es, gl | no disponible | Hugging Face (repo público) |
| openai/whisper-medium | 769 M | 30 s | multilingüe (99 idiomas) | MIT (según el modelo original) | Hugging Face |
| openai/whisper-small | 244 M | 30 s | multilingüe | MIT (según el modelo original) | Hugging Face |

Frente a Whisper Medium base, el modelo DOSPI mejora el WER de 16,87 % a 5,03 % en el test médico específico, pero restringe los idiomas a castellano y gallego y no aclara la licencia de redistribución. Whisper Small ofrece menor coste computacional pero menor precisión general. No se dispone de comparaciones con otros modelos ASR médicos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación no validado para decisiones clínicas; no debe usarse como única fuente en contextos sanitarios.
- Puede cometer errores en términos médicos, números, negaciones y nombres de medicamentos, con riesgo relevante en dictado clínico.
- El test de evaluación es reducido (150 grabaciones) y de habla leída; no representa todos los acentos, entornos acústicos ni situaciones clínicas reales.
- Las grabaciones humanas del test no se distribuyen, lo que limita la reproducibilidad de la evaluación.
- Licencia no disponible: los permisos de redistribución de pesos y las condiciones de los datos de entrenamiento deben confirmarse antes de un uso comercial o de abrir el acceso.
- Idiomas limitados a castellano y gallego; el rendimiento fuera de estos idiomas no está garantizado.
- El postprocesamiento de números usado en la evaluación no está integrado en el modelo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El ejemplo de uso con `transformers` está pendiente de prueba según la propia model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yaracostas/DOSPI-Whisper-Medium-Mixed
- Modelo base: https://huggingface.co/openai/whisper-medium
- Código, metodología y métricas: https://github.com/yaracostas/piia2-26/tree/main/entregas/cu-13-sintese-voz/dataset_sintetico
- Corpus sintético DOSPI ES-GL: https://huggingface.co/datasets/yaracostas/DOSPI-Synthetic-Medical-Speech-ES-GL
