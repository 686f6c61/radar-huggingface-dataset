# rittikb/cohere-transcribe-nano-metal

## Resumen

`rittikb/cohere-transcribe-nano-metal` es una exportación no oficial del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano, desarrollado por Cohere Labs, preparada para ejecutarse en el runtime Metal `cohere-metal` sobre Apple Silicon. No se trata de un modelo nuevo ni de un fine-tuning: los pesos se exportan sin cambios y el tokenizador se copia tal cual del repositorio original, por lo que las capacidades de transcripción son las del modelo base.

El repositorio ocupa 0,9 GB y contiene únicamente un fichero de pesos en formato binario propio (`weights.bin`, 885.800.960 bytes), el vocabulario, el tokenizador y un índice, todos con hash SHA-256 publicado. La licencia es Apache 2.0, heredada del modelo base, y el único idioma declarado es inglés.

Su relevancia es acotada: interesa a desarrolladores que quieran ejecutar transcripción de voz en Mac con GPU integrada sin depender de PyTorch ni de conversiones a GGUF, siempre asumiendo que es un artefacto comunitario sin soporte oficial de Cohere y con cero descargas registradas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos de 885.800.960 bytes en `weights.bin`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato binario propio, sin cuantizacion declarada) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propio para Metal (`weights.bin`), mas `vocab.json`, `tokenizer.json` e `index.json` |

## Arquitectura y entrenamiento

La model card no documenta arquitectura, numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF, DPO u otro ajuste posterior. Lo unico verificable es que el artefacto deriva de `CohereLabs/cohere-transcribe-2.0-nano` mediante una exportacion de formato: los pesos no se modifican y el tokenizador se copia literalmente del repositorio original.

La innovacion tecnica de este repositorio no esta en el modelo sino en el empaquetado: los tensores se serializan en un unico `weights.bin` con un `index.json` que describe su disposicion, pensado para el runtime escrito a mano `cohere-metal` de Bradley Farquharson, que ejecuta la inferencia sobre Metal en Apple Silicon. El autor publica los SHA-256 de los cuatro ficheros para permitir verificar la integridad de la descarga.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) en ingles.
- Transcripcion de audio a texto mediante el runtime Metal `cohere-metal` en Apple Silicon.
- Tokenizacion compatible con el tokenizador original de Cohere Transcribe 2.0 Nano.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision, audio generativo, tool calling, function calling ni agentes multi-paso.
- No se documenta soporte multilingue: el unico idioma declarado es ingles.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion local en Mac: ejecutar el modelo con `cohere-metal` sobre GPU integrada de Apple Silicon para pasar notas de voz o reuniones en ingles a texto sin enviar audio a servicios en la nube.
- Subtitulado de videos en ingles: procesar pistas de audio en lote en un equipo de desarrollo para generar subtitulos, aprovechando que el runtime no requiere PyTorch.
- Prototipado de asistentes de voz: integrar la transcripcion como primer eslabon de un pipeline local (audio a texto y despues un LLM) en aplicaciones de escritorio para macOS.
- Investigacion en ASR en hardware de consumo: usar el repositorio como referencia de serializacion de pesos para Metal y comparar latencias frente a implementaciones en CPU.
- Herramientas de accesibilidad: dictado y transcripcion en tiempo casi real en aplicaciones nativas de macOS para usuarios que necesiten convertir voz en texto.
- Evaluacion de despliegue sin dependencias pesadas: verificar el comportamiento del modelo base en un entorno minimo (solo runtime Metal y ficheros del repo) antes de decidir un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero de pesos ocupa 885.800.960 bytes (aproximadamente 845 MiB), por lo que la memoria unificada necesaria sera como minimo del orden de 1 GB mas las activaciones y el estado del runtime, sin cifra oficial.
- GPU recomendadas: no disponible. El unico requisito declarado es Apple Silicon con soporte Metal.
- Cabe en GPU de consumo: si, en equipos Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra), al ser el destino declarado del runtime `cohere-metal`. No se indica compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: runtime `cohere-metal` (https://github.com/BradleyFarquharson/cohere-metal). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propio y no GGUF ni safetensors.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| rittikb/cohere-transcribe-nano-metal | no disponible | no disponible | en | Apache 2.0 | binario propio para Metal | Hugging Face, 0 descargas |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | no disponible | Apache 2.0 (segun el repo derivado) | no disponible | Hugging Face (modelo base oficial) |
| Whisper (variantes nano/base de OpenAI) | no disponible en esta ficha | no disponible | multilingue | MIT (segun versiones publicadas) | safetensors, GGUF y otros | Amplia, con soporte en llama.cpp y whisper.cpp |

La comparativa se limita a estos tres porque no se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la informacion proporcionada. Frente al modelo base, este repositorio solo cambia el formato de pesos; frente a Whisper, la diferencia principal es el ecosistema de ejecucion (Metal propietario frente a whisper.cpp) y el soporte de idiomas declarado (solo ingles).

## Limitaciones y advertencias

- Exportacion no oficial: el propio autor indica que no esta afiliada a Cohere, por lo que no hay soporte, garantias ni mantenimiento por parte del fabricante del modelo.
- Solo ingles: cualquier audio en otro idioma queda fuera del alcance declarado.
- Sin datos de arquitectura, contexto ni cuantizacion: no se puede estimar con precision el consumo de memoria, la latencia ni la longitud maxima de audio procesable.
- Formato de pesos propietario: no es compatible con safetensors, GGUF ni con los runners habituales (vLLM, llama.cpp, Ollama, TGI), lo que ata el uso al runtime `cohere-metal`.
- Dependencia de plataforma: requiere Apple Silicon y Metal; no hay ruta documentada para Linux, Windows o GPU NVIDIA.
- Riesgo de alucinacion en ASR: no se publican tasas de error (WER) ni evaluaciones, de modo que la calidad de transcripcion no esta verificada en este repositorio.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de que los problemas se hayan detectado y corregido por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero al ser una conversion de terceros conviene verificar la licencia y los terminos del modelo base antes de desplegar en produccion.
- Integridad: los SHA-256 publicados permiten comprobar los ficheros, pero no se documenta el proceso de conversion ni el script utilizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rittikb/cohere-transcribe-nano-metal
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Runtime Metal: https://github.com/BradleyFarquharson/cohere-metal
- No se han encontrado en la informacion disponible papers, blogs ni demos adicionales.
