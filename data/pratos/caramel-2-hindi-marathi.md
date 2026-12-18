# pratos/caramel-2-hindi-marathi

## Resumen

Caramel-2 Hindi + Marathi es un ajuste fino (fine-tune) del modelo de texto a voz Caramel-2, desarrollado por Cloudy y destilado a partir de VoxCPM2 de OpenBMB. Lo publica el usuario pratos como un piloto para dotar a las dos voces del modelo base (`caramel-2-female` y `caramel-2-male`) de capacidad de sintetizar hindi y marati, manteniendo el ingles. El modelo tiene 1.100.845.632 parametros (aproximadamente 1,1B) y se distribuye en formato safetensors con soporte para la libreria MLX de Apple.

El problema que resuelve es la ausencia de cobertura de lenguas indoarias en el modelo base: segun la model card, el Caramel-2 original obtenia un CER del 89,4 % en hindi y del 95,6 % en marati, mientras que este ajuste fino reduce esas cifras al 3,0 % y al 6,0 % respectivamente, medido con ASR (MMS-1B) sobre 40 frases retenidas de FLEURS por idioma y voz. Es relevante ahora porque demuestra que un fine-tune completo de apenas 30 minutos en una sola A100-80GB puede adaptar un TTS de 1,1B a nuevos idiomas con calidad util, y porque los ficheros son un reemplazo directo de la carpeta `weights/` del repositorio original sin cambios en el codigo `caramel.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS (text-to-speech) basada en el modelo base Caramel-2, destilado de VoxCPM2; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.100.845.632 (~1,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 2,4 GB) |
| Idiomas soportados | hindi (hi), marati (mr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card; se indica que el modelo base Caramel-2 es un TTS de 1,1B de Cloudy, destilado de VoxCPM2 de OpenBMB, y que este fine-tune mantiene la misma estructura de pesos, ya que los ficheros sustituyen directamente la carpeta `weights/` y el `caramel.py` original los carga sin modificaciones. El modelo ofrece dos voces: `caramel-2-female` y `caramel-2-male`.

El entrenamiento consistio en un fine-tune completo (full fine-tune) de 3.704 pasos, aproximadamente 30 minutos en una unica A100-80GB, con unos 9,4 horas de audio en hindi y 9,5 horas en marati, mas un 15 % de auto-replay en ingles para preservar la capacidad en esa lengua. Los datos de entrenamiento provienen de AI4Bharat (licencia CC-BY-4.0): los conjuntos Rasa (Varadhan et al., Interspeech 2024) e IndicVoices-R (Sankar et al., NeurIPS 2024 Datasets and Benchmarks). Las frases de evaluacion son de Google FLEURS (CC-BY-4.0). No se menciona el uso de RLHF ni DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en hindi, marati e ingles con dos voces diferenciadas (femenina y masculina).
- Generacion de audio a partir de texto en escritura devanagari para hindi y marati, y en alfabeto latino para ingles.
- Conservacion del ingles del modelo base, con WER de 3,0 % en Whisper large-v3-turbo (frente al 4,9 % del original) y UTMOS de 4,31 (femenina) y 4,22 (masculina), frente a 3,80 y 3,81 del original.
- Terminacion limpia de las frases en los tres idiomas (1,0 en hi, mr y en, frente a 0,15 / 0,16 / 1,0 del modelo original).
- Compatibilidad directa con el codigo `caramel.py` del repositorio de Caramel-2 mediante descarga de los pesos en la carpeta `weights/`.
- Soporte de ejecucion en MLX (Apple Silicon), aunque la generacion completa en MLX no se ha probado aun; solo se verifico el forward pass contra PyTorch con coseno >= 0,998 y carga estricta.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Sintesis de voz para atencion al cliente en hindi y marati: el modelo permite generar respuestas habladas en devanagari con dos voces, util para IVR y asistentes telefonicos dirigidos a hablantes de esas lenguas en India.
- Locucion de contenido educativo y noticias en hindi y marati: con CER de 3,0 % y 6,0 % en MMS-1B, la intelligibilidad es suficiente para narrar articulos, cursos o boletines sin revision humana exhaustiva.
- Audiolibros y accesibilidad: el modelo convierte texto en voz natural con dos timbres, aplicable a la lectura de documentos para personas con discapacidad visual en comunidades hindi y marati.
- Prototipado rapido de TTS multilingue en Apple Silicon: al distribuirse en formato MLX y safetensors, permite experimentar en un Mac con el codigo `caramel.py` y cambiar de idioma sin reentrenar.
- Preservacion del ingles en productos ya basados en Caramel-2: al mantener el WER en 3,0 % y mejorar el UTMOS respecto al original, se puede sustituir la carpeta `weights/` en un pipeline existente sin tocar el codigo.
- Generacion de voces para doblaje y video en marati e hindi: las dos voces permiten asignar interlocutores distintos en dialogos y escenas, con terminacion limpia de frases (1,0) que facilita el montaje.
- Evaluacion e investigacion en TTS de lenguas indoarias: el ajuste sirve como linea base reproducible (30 minutos en A100-80GB, datos AI4Bharat) para comparar tecnicas de adaptacion de idioma en modelos TTS de ~1,1B.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 40 frases retenidas de FLEURS por idioma y voz (semilla 697, best-of-1):

| Metrica | Caramel-2 original | Este fine-tune |
|---|---:|---:|
| CER en hindi (MMS-1B) | 89,4 % | 3,0 % |
| CER en marati (MMS-1B) | 95,6 % | 6,0 % |
| WER en ingles (Whisper large-v3-turbo) | 4,9 % | 3,0 % |
| UTMOS en ingles, femenina / masculina | 3,80 / 3,81 | 4,31 / 4,22 |
| Similitud de hablante en ingles respecto al original, femenina / masculina | — | 0,96 / 0,97 |
| Frases que terminan limpiamente (hi / mr / en) | 0,15 / 0,16 / 1,0 | 1,0 / 1,0 / 1,0 |

No se han publicado resultados de benchmarks adicionales (como MMLU o HumanEval, no aplicables a un modelo TTS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 2,4 GB en safetensors, lo que sugiere que la inferencia en precision de los pesos cargados ronda unos pocos GB, pero no se confirma en la model card.
- GPU recomendadas: el entrenamiento se realizo en una A100-80GB; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no confirmado; el modelo usa la libreria MLX (Apple Silicon) y no se ha ejecutado la generacion completa en MLX todavia, solo el forward pass verificado contra PyTorch.
- Opciones de despliegue: el flujo documentado es clonar el repositorio `naklecha/caramel-2`, crear un entorno con `uv` (Python 3.12), autenticarse con `hf auth login` y descargar los pesos en `weights/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caramel-2 Hindi + Marathi (este) | ~1,1B | no disponible | hi, mr, en | Apache 2.0 | Hugging Face (repo privado segun la model card) |
| Caramel-2 (base) | ~1,1B | no disponible | en (principalmente) | Apache 2.0 | Hugging Face (`naklecha/caramel-2`) |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Caramel-2 es el comparable mas directo: misma arquitectura y tamano, pero sin cobertura de hindi ni marati (CER de 89,4 % y 95,6 %). VoxCPM2 es el modelo del que se destila Caramel-2, pero no se dispone de sus especificaciones en la informacion proporcionada. No se han identificado otros modelos TTS comparables en los datos disponibles.

## Limitaciones y advertencias

- En hindi y marati la voz masculina deriva hacia los hablantes masculinos de entrenamiento: la similitud de hablante respecto a su version en ingles es de 0,60 (frente a 0,79 en la voz femenina).
- Las puntuaciones provienen de ASR (MMS-1B y Whisper large-v3-turbo), no de oyentes nativos, por lo que la calidad percibida puede diferir.
- La generacion completa en MLX sobre Apple Silicon no se ha ejecutado aun; solo se verifico el forward pass (coseno >= 0,998) y la carga estricta de pesos.
- El repositorio se describe como privado en la model card (`hf auth login` es necesario para descargarlo), lo que condiciona su disponibilidad publica.
- El ajuste es un piloto con solo 30 minutos de entrenamiento y ~9,4 h de hindi y ~9,5 h de marati; la cobertura de acentos, dominios y hablantes es limitada.
- No se documentan sesgos especificos, riesgo de alucinacion (no aplica a un TTS en el sentido habitual, aunque si la pronunciacion incorrecta de texto ambiguo) ni restricciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (AI4Bharat Rasa e IndicVoices-R) y las frases de prueba (FLEURS) tienen licencia CC-BY-4.0, por lo que conviene revisar `LICENSE` y `NOTICE` del repositorio base.

## Enlaces

- Hugging Face: https://huggingface.co/pratos/caramel-2-hindi-marathi
- Modelo base Caramel-2: https://huggingface.co/naklecha/caramel-2
- Repositorio de codigo Caramel-2: https://github.com/naklecha/caramel-2
- Cloudy (desarrollador del modelo base): https://cloudy.so
- Dataset Rasa (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Rasa
- Dataset IndicVoices-R (AI4Bharat): https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Google FLEURS (frases de evaluacion): no disponible como enlace en la informacion proporcionada
- VoxCPM2 (OpenBMB, modelo origen de la destilacion): no disponible como enlace en la informacion proporcionada
