# XXXXRT/GPT-SoVITS-v5turbo

## Resumen

GPT-SoVITS-v5turbo es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot, publicado por el usuario XXXXRT como una conversión de inferencia del modelo base GPT-SoVITS de lj1995. A partir de una grabación de referencia de entre 3 y 10 segundos junto con su transcripción, el modelo sintetiza voz en chino, inglés o mezcla de ambos idiomas, generando audio a 48 kHz.

La variante V5turbo incorpora un modelo de flujo de cuatro pasos y un vocoder V5 compartido, y obtiene el timbre directamente del espectrograma de la referencia. El repositorio empaqueta los pesos SoVITS en formato safetensors y fija mediante `config.json` seis componentes auxiliares (texto a semántica, BERT, HuBERT, G2PW, frontend y vocoder) a revisiones concretas del Hub de Hugging Face.

Su relevancia radica en que ofrece un pipeline de clonación de voz reproducible y con versiones fijadas, pensado para servirse mediante SGLang-Omni, lo que facilita despliegues en producción con una API compatible con `/v1/audio/speech`. El tamaño del repositorio es de 0,8 GB y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-SoVITS (modelo de flujo de cuatro pasos con vocoder V5 compartido) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), ingles (en) y mezcla de ambos |
| Licencia | MIT (los componentes enlazados conservan su propia licencia) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en GPT-SoVITS, un sistema de síntesis de voz que combina un módulo de generación de tokens semánticos a partir de texto (componente `s1v3`) con un modelo SoVITS que convierte esas representaciones en audio. En esta variante V5turbo, la síntesis utiliza un modelo de flujo de cuatro pasos y un vocoder V5 compartido que produce audio a 48 kHz. El timbre de la voz sintetizada se deriva del espectrograma de la grabación de referencia, lo que permite la clonación zero-shot con solo 3-10 segundos de audio.

Los pesos incluidos en el repositorio son los pesos preentrenados convertidos desde `gsv-v5-pretrained/s2Gv5turbo.pth` del release de GPT-SoVITS. La conversión pliega la normalización de pesos y elimina parámetros de entrenamiento no utilizados. No se ha realizado fine-tuning ni se incluye ninguna voz de referencia. El pipeline depende de seis componentes fijados por commit: `XXXXRT/GPT-SoVITS-s1v3`, `XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large`, `XXXXRT/GPT-SoVITS-chinese-hubert-base`, `XXXXRT/GPT-SoVITS-G2PW`, `XXXXRT/GPT-SoVITS-frontend` y `XXXXRT/GPT-SoVITS-v5-vocoder`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en chino, inglés y mezcla de ambos idiomas.
- Clonación de voz zero-shot a partir de una referencia de 3-10 segundos y su transcripción.
- Generación de audio a 48 kHz mediante vocoder V5.
- Derivación del timbre desde el espectrograma de la referencia.
- Servicio mediante API HTTP compatible con el endpoint `/v1/audio/speech` de SGLang-Omni.
- Soporte de carga de checkpoints divididos mediante SGLang-Omni (PR #5263).
- Fijado de dependencias por commit para reproducibilidad del pipeline.

## Casos de uso

- Doblaje y localización de contenido: el modelo permite generar voces en chino e inglés a partir de una muestra breve, lo que facilita adaptar vídeos o audiolibros a distintos idiomas manteniendo el timbre del hablante original.
- Asistentes de voz personalizados: con una referencia de 3-10 segundos se puede dotar a un asistente conversacional de una voz concreta, sirviendo el modelo mediante SGLang-Omni y consumiendo el endpoint `/v1/audio/speech`.
- Generación de audiolibros y narración: la salida a 48 kHz y el soporte de texto mixto chino-inglés lo hacen adecuado para narrar contenidos técnicos que mezclan ambos idiomas.
- Prototipado de interfaces de voz: los desarrolladores pueden integrar el endpoint HTTP en aplicaciones web o móviles para convertir texto en audio con una voz de marca propia.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o contenidos educativos, con la posibilidad de elegir una voz de referencia autorizada.
- Investigación en clonación de voz: el pipeline con versiones fijadas por commit y checksums SHA-256 facilita la reproducibilidad de experimentos de síntesis y clonación.
- Producción de contenido multimedia: generación de locuciones para vídeos, pódcast o demos con una voz consistente a lo largo de múltiples clips.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,8 GB, pero no se especifica el consumo de VRAM).
- GPU recomendadas: el autor indica que se ejecute en una GPU NVIDIA, sin especificar modelos concretos.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: SGLang-Omni (`sgl-omni serve --model-path XXXXRT/GPT-SoVITS-v5turbo --port 8000`), instalando el extra `.[gpt-sovits]` desde un checkout que incluya el PR #5263.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GPT-SoVITS-v5turbo | no disponible | no disponible | zh, en | MIT | Variante V5turbo con flujo de 4 pasos y vocoder V5 a 48 kHz |
| GPT-SoVITS-v2Pro | no disponible | no disponible | no disponible | no disponible | Variante del mismo runtime SGLang-Omni |
| GPT-SoVITS-v2ProPlus | no disponible | no disponible | no disponible | no disponible | Variante del mismo runtime SGLang-Omni |
| GPT-SoVITS-v5dev | no disponible | no disponible | no disponible | no disponible | Variante del mismo runtime SGLang-Omni |

No se dispone de datos de benchmarks ni de especificaciones detalladas de las variantes alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino e inglés (incluida la mezcla de ambos); no se declaran otros idiomas.
- Requiere una grabación de referencia de 3-10 segundos y su transcripción para la clonación de voz.
- El autor advierte explícitamente de usar únicamente voces para las que se tenga permiso de síntesis.
- No se incluye ninguna voz de referencia ni fine-tuning; los pesos son los preentrenados convertidos.
- Los componentes enlazados (BERT, HuBERT, G2PW, frontend, vocoder, s1v3) conservan su propia licencia y atribución, distinta de la MIT del repositorio.
- El despliegue requiere un checkout de SGLang-Omni con el PR #5263 y una GPU NVIDIA.
- La primera ejecución descarga el repositorio y seis componentes fijados; es necesario mantener la caché de Hugging Face para reutilizar archivos compartidos.
- No se dispone de información sobre sesgos, riesgo de alucinación o limitaciones de contexto.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación comunitaria.

## Enlaces

- [Hugging Face: XXXXRT/GPT-SoVITS-v5turbo](https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo)
- [Modelo base: lj1995/GPT-SoVITS](https://huggingface.co/lj1995/GPT-SoVITS)
- [PR #5263 de SGLang-Omni](https://github.com/sgl-project/sglang-omni/pull/5263)
- [Componente s1v3](https://huggingface.co/XXXXRT/GPT-SoVITS-s1v3)
- [Componente BERT](https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-roberta-wwm-ext-large)
- [Componente HuBERT](https://huggingface.co/XXXXRT/GPT-SoVITS-chinese-hubert-base)
- [Componente G2PW](https://huggingface.co/XXXXRT/GPT-SoVITS-G2PW)
- [Componente frontend](https://huggingface.co/XXXXRT/GPT-SoVITS-frontend)
- [Componente vocoder](https://huggingface.co/XXXXRT/GPT-SoVITS-v5-vocoder)
- [Variante V2 Pro](https://huggingface.co/XXXXRT/GPT-SoVITS-v2Pro)
- [Variante V2 ProPlus](https://huggingface.co/XXXXRT/GPT-SoVITS-v2ProPlus)
- [Variante V5dev](https://huggingface.co/XXXXRT/GPT-SoVITS-v5dev)
- [Pesos originales s2Gv5turbo.pth](https://huggingface.co/lj1995/GPT-SoVITS/blob/8f8857563c040d542de108a2c18b0425abd6c9c5/gsv-v5-pretrained/s2Gv5turbo.pth)
- [Checksums SHA256SUMS](https://huggingface.co/XXXXRT/GPT-SoVITS-v5turbo/blob/main/SHA256SUMS)
