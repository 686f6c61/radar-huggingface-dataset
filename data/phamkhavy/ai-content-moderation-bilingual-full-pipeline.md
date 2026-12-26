# PhamKhaVY/AI-Content-Moderation-Bilingual-Full-Pipeline

## Resumen

SensitiveAI es un pipeline completo de moderacion de contenido que combina un motor de reglas determinista con dos modelos neuronales de clasificacion fine-tuneados a partir de `mDeBERTa-v3-base`, uno por idioma (vietnamita e ingles), con deteccion de idioma y fusion de puntuaciones adaptada al idioma. Lo desarrolla el usuario PhamKhaVY y se publica en Hugging Face bajo licencia MIT.

El sistema resuelve la moderacion de odio y contenido ofensivo en escenarios bilingues y de codigo mezclado (vietnamita con fragmentos en ingles), un caso frecuente en redes sociales del sudeste asiatico que los clasificadores monolingues suelen fallar. Para ello segmenta el texto en spans por idioma, enruta cada span a su modelo correspondiente y normaliza variantes ofuscadas (sin acentos, leetspeak, caracteres invisibles, separadores) antes de aplicar el lexico.

La relevancia actual es practica: incluye servidor FastAPI, Dockerfile para CPU, checkpoints entrenados y configuraciones YAML de enrutado y fusion, lo que permite desplegar una API de moderacion en produccion con latencias del orden de 9 ms por comentario en una GPU de portatil. El repositorio ocupa 1,7 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline hibrido: detector de idioma + enrutado + motor de reglas lexico + dos clasificadores transformer `mDeBERTa-v3-base` con cabecera de pooling multi-vista |
| Parametros totales | no disponible (dos checkpoints derivados de `mDeBERTa-v3-base`; tamano del repo 1,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (modelo vietnamita) / 128 tokens (modelo ingles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (`vi`), ingles (`en`), codigo mezclado (`mix`) y deteccion de otros idiomas (`other`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El pipeline consta de cinco etapas encadenadas. La primera es un detector de idioma hibrido que combina heuristicas de diacriticos vietnamitas y frecuencias bilingues (peso 0,60) con `langid.py` (peso 0,40), con un umbral de mezcla `mix_floor = 0.12` y salida `other` por debajo de 0,50. La segunda segmenta el comentario en spans por idioma. La tercera enruta cada span y aplica motores de reglas con lexicon verificado: 668 entradas en vietnamita (594 HATE, 74 OFFENSIVE; 82,5 % construcciones multi-palabra) y 818 en ingles (86 HATE, 356 OFFENSIVE, 376 CLEAN). El motor normaliza Unicode NFC, pasa a minusculas, elimina caracteres invisibles y colapsa repeticiones, y genera cuatro vistas anti-ofuscacion: alias sin acentos, leetspeak, repeticion colapsada y separadores eliminados.

La cuarta etapa son los modelos neuronales: el modelo vietnamita usa `mDeBERTa-v3-base` con cabecera de pooling multi-vista y `max_length = 256` (checkpoint `run_009`); el ingles es un `mDeBERTa-v3-base` fine-tuneado en dos etapas con `max_length = 128` (checkpoint `run_001`). La quinta etapa fusiona probabilidades de forma ponderada por idioma: `p_fused = alpha * p_AI + (1 - alpha) * r`, con vectores `alpha` y umbrales por clase definidos en la configuracion del router.

Los datos de entrenamiento y evaluacion provienen de ViHSD (vietnamita) y Davidson (`tdavidson/hate_speech_offensive`, ingles); el detector de idioma se valida ademas con ViNLI y Leipzig Wortschatz. La model card no detalla el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Clasificacion de hate speech y contenido ofensivo con decision (`BLOCK` u otra categoria) y puntuacion fusionada.
- Deteccion de idioma con salida `vi`, `en`, `mix` u `other`.
- Segmentacion por spans para detectar insultos en ingles incrustados en frases vietnamitas.
- Robustez ante ofuscacion: sin acentos, leetspeak, caracteres invisibles, repeticiones y separadores.
- Motor de reglas con coincidencias explicables (`matches`), categorias (`HATE`, `OFFENSIVE`) y nivel de riesgo (`risk`).
- API REST con endpoints `/health`, `/api/v1/moderate` y `/api/v1/moderate/batch`.
- Inferencia directa en Python mediante `LangAwareFusion`, `CheckpointPredictor` y `LanguageRouter`.
- Despliegue en contenedor Docker preparado para CPU.
- No dispone de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni modo thinking.

## Casos de uso

- Moderacion de comentarios en redes sociales bilingues: el pipeline detecta el idioma por span y aplica el modelo y el lexicon adecuados, de modo que un insulto en ingles dentro de una frase vietnamita se captura sin depender de un unico clasificador.
- Filtrado previo de UGC en plataformas de noticias y foros vietnamitas: el endpoint `/api/v1/moderate/batch` permite procesar lotes y devolver `decision`, `score`, `categories` y `risk` para alimentar colas de revision humana.
- Pre-moderacion en chat en vivo: con 9,07 ms de latencia media serializada (P95 12,69 ms) en una RTX 4060 Laptop, es viable bloquear mensajes antes de su entrega.
- Revision asistida con trazabilidad: la salida `matches` del motor de reglas aporta evidencia auditable de por que un comentario se marca, util para equipos de confianza y seguridad.
- Clasificacion de comentarios historicos en auditorias: el throughput de 110,2 textos/s del pipeline completo permite reprocesar corpus de decenas de miles de comentarios en minutos en hardware consumer.
- Servicio interno de moderacion en stacks Python: al ser un paquete con `main.py` FastAPI y Dockerfile, se integra como microservicio tras un API gateway sin reentrenamiento.
- Deteccion de evasion por ofuscacion en comunidades vietnamitas: las cuatro vistas anti-ofuscacion del motor de reglas cubren variantes sin diacriticos y leetspeak habituales en intentos de sortear filtros.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 9.158 ejemplos de test held-out combinados:

| Modo | Idioma | Dataset | N | Accuracy | Macro-F1 | ECE | Throughput |
|---|---|---|---:|---:|---:|---:|---:|
| Solo backbone | Vietnamita | ViHSD | 6.680 | 87,11 % | 66,08 % | 0,1143 | 198,3 textos/s |
| Solo backbone | Ingles | Davidson | 2.478 | 90,84 % | 76,76 % | 0,1022 | 408,5 textos/s |
| Pipeline completo | Vietnamita | ViHSD | 6.680 | 86,65 % | 65,12 % | 0,0968 | 110,2 textos/s |
| Pipeline completo | Ingles | Davidson | 2.478 | 88,34 % | 74,49 % | 0,1060 | 110,2 textos/s |
| Pipeline completo | Mixto | ViHSD + Davidson | 9.158 | 87,10 % | 77,81 % | 0,0759 | 110,2 textos/s |

Deteccion de idioma: 99,81 % de accuracy en frases estandar (59.868 ejemplos de ViNLI y Leipzig Wortschatz) y 94,11 % de enrutado estricto en comentarios ruidosos de redes sociales (9.158 de ViHSD + Davidson).

Latencia media serializada en RTX 4060 Laptop: 9,07 ms por comentario (5,22 ms de enrutado + 3,85 ms de inferencia AI; P95 12,69 ms).

## Requisitos de hardware

- Inferencia en CPU: viable segun la model card, que incluye un Dockerfile preparado para CPU; no se publican tiempos concretos en CPU.
- VRAM estimada: no disponible. Los checkpoints derivan de `mDeBERTa-v3-base` (repo total de 1,7 GB); en FP32 y con dos modelos cargados a la vez el consumo es del orden de varios GB.
- GPU de referencia del autor: RTX 4060 Laptop, con 110,2 textos/s en pipeline completo y 198,3-408,5 textos/s solo con el backbone.
- Cabe en GPU consumer: si, la RTX 4060 Laptop es la referencia medida; no hay datos para GPUs de gama inferior.
- Opciones de despliegue: FastAPI con `uvicorn main:app`, Docker (CPU), inferencia directa en Python con `LangAwareFusion`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF.
- Latencia y throughput: 9,07 ms por comentario (P95 12,69 ms) y 110,2 textos/s en pipeline completo sobre RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SensitiveAI (este) | Hibrido reglas + mDeBERTa-v3-base | vi, en, mix | 256 / 128 | 87,10 % acc y 77,81 macro-F1 en mixto (9.158) | MIT | Hugging Face, 0 descargas |
| Clasificador monolingue mDeBERTa-v3-base | Transformer unico | multilingue | hasta 512 (tipico del backbone) | no disponible para la tarea | MIT (backbone) | Ampliamente disponible |
| Detectores de hate speech basados en lexico | Reglas | dependiente del lexicon | no aplica | no disponible | variable | Disponible |

La model card no incluye comparaciones contra modelos externos de moderacion, por lo que la tabla se limita a categorias alternativas y no a resultados medidos.

## Limitaciones y advertencias

- El pipeline completo rinde ligeramente por debajo del backbone solo en ambos idiomas (86,65 % frente a 87,11 % en vietnamita; 88,34 % frente a 90,84 % en ingles), aunque mejora el ECE y el macro-F1 en el flujo mixto.
- Los modelos solo cubren vietnamita e ingles; los textos clasificados como `other` quedan fuera del alcance de la moderacion neural.
- La ventana de contexto es corta (256 y 128 tokens): comentarios largos o hilos completos no se evaluan de forma global.
- Riesgo de alucinacion en el sentido de falsos positivos y negativos: el lexicon verificado admite 376 entradas marcadas como CLEAN en ingles, y el umbral de fusion puede bloquear texto legitimo.
- Los sesgos de los datasets de origen (ViHSD y Davidson) se trasladan al modelo; no se documenta una evaluacion de sesgo por demografia o tema.
- El repositorio publicado indica 0 descargas y 0 likes y fue creado el 26 de diciembre de 2026, por lo que no existe validacion independiente de terceros.
- La model card esta truncada en la descripcion del formato de respuesta (campo `language`), y no detalla cuantizaciones ni requisitos de memoria en CPU.
- Licencia MIT: permite uso comercial con atribucion y sin garantia explicita; conviene revisar las licencias de los datasets de entrenamiento por separado.

## Enlaces

- Hugging Face: https://huggingface.co/PhamKhaVY/AI-Content-Moderation-Bilingual-Full-Pipeline
- Repositorio citado en la model card (clonado con Git LFS): https://huggingface.co/phamkhavy/sensitiveai-bilingual-pipeline
- Dataset ViHSD (vietnamita): no disponible como enlace en la informacion proporcionada
- Dataset `tdavidson/hate_speech_offensive` (ingles): https://huggingface.co/datasets/tdavidson/hate_speech_offensive
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada
