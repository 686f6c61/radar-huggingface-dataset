# tarantila/voicework-translators

## Resumen

voicework-translators es un repositorio de artefactos de traduccion automatica publicado por el usuario tarantila, no un modelo entrenado desde cero. Contiene tres componentes empaquetados para su descarga automatica por parte de la aplicacion iOS VoiceWork: dos conversores de quickmt a formato Core ML (en-uk y uk-en) y un adaptador LoRA en GGUF para el modelo google/translategemma-4b-it. El repositorio esta etiquetado como pipeline de traduccion y cubre los pares de idiomas ingles y ucraniano.

El interes tecnico del repositorio es limitado pero concreto: demuestra un flujo de despliegue en dispositivo (on-device) para traduccion en iOS mediante Core ML, con una ventana de 96 tokens y busqueda en haz de 5 dentro del decodificador. El modelo en-uk fue ademas reentrenado por el autor sobre aproximadamente 12.000 pares de frases sinteticas de estilo hablado, lo que lo orienta a traduccion conversacional mas que a texto formal.

No se trata de un lanzamiento general: la propia model card indica que los archivos estan empaquetados para esa aplicacion y no estan pensados como release publico. El tamano total del repositorio es de 0,8 GB, con licencia CC BY 4.0 para los artefactos derivados de quickmt y sujecion a los Terminos de Uso de Gemma para el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de traduccion (quickmt) convertido a Core ML; adaptador LoRA sobre google/translategemma-4b-it |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 96 tokens (ventana del decodificador en los modelos Core ML) |
| Tipos de cuantizacion | no disponible para Core ML; el adaptador se distribuye en GGUF |
| Idiomas soportados | ingles (en) y ucraniano (uk) |
| Licencia | CC BY 4.0 (artefactos quickmt); Terminos de Uso de Gemma (adaptador) |
| Formato de pesos | Core ML (quickmt-en-uk, quickmt-uk-en); GGUF (translator-tune) |

## Arquitectura y entrenamiento

El repositorio agrupa tres artefactos con origenes distintos. Los dos directorios quickmt-* son conversiones a Core ML de los modelos del proyecto quickmt (quickmt/quickmt-en-uk y quickmt/quickmt-uk-en). La conversion mantiene la arquitectura transformer original de traduccion, con una ventana de 96 tokens y decodificacion por haz de 5 dentro del decodificador. El modelo uk-en conserva los pesos originales sin modificaciones; el en-uk fue reentrenado por el autor sobre unos 12.000 pares de frases sinteticas de ingles hablado con sus traducciones al ucraniano.

El tercer componente, translator-tune, es un adaptador LoRA en formato GGUF para google/translategemma-4b-it, entrenado sobre los mismos pares sinteticos y destinado exclusivamente a traduccion de video. Al ser un adaptador, requiere el modelo base TranslateGemma y queda sujeto a los Terminos de Uso de Gemma. No se documentan en la informacion disponible detalles sobre el dataset de preentrenamiento original de quickmt, el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica bidireccional ingles-ucraniano mediante los modelos Core ML (quickmt-en-uk y quickmt-uk-en).
- Traduccion orientada a registro hablado en la direccion en-uk, gracias al reentrenamiento sobre frases sinteticas de estilo conversacional.
- Ejecucion en dispositivo en iOS mediante Core ML, sin dependencia de servidores externos.
- Traduccion de video en-uk mediante el adaptador LoRA sobre TranslateGemma 4B.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion en tiempo real dentro de una app iOS: los modelos Core ML se ejecutan localmente en el dispositivo, lo que permite traducir sin conexion y sin enviar texto a servidores externos, adecuado para conversaciones presenciales.
- Subtitulado o doblaje de video en-uk: el adaptador translator-tune sobre TranslateGemma 4B esta pensado especificamente para traduccion de video, donde el contexto de frase es mayor que en una ventana de 96 tokens.
- Asistencia a personas desplazadas ucranianas: traduccion bidireccional en-uk en movil para tramites, orientacion o comunicacion cotidiana, con el registro hablado que cubre el reentrenamiento.
- Traduccion de mensajes cortos y conversacionales: la ventana de 96 tokens encaja con mensajes de chat, indicaciones breves y frases sueltas propias de una app de voz.
- Prototipado de pipelines de traduccion on-device: sirve como referencia para convertir modelos de traduccion a Core ML y medir latencia en hardware Apple.
- Evaluacion de adaptadores LoRA para traduccion sobre modelos base grandes: translator-tune ejemplifica el flujo de ajuste fino ligero (14 MB) sobre un modelo de 4B para una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los modelos Core ML estan disenados para ejecucion en dispositivo Apple (iPhone/iPad con Neural Engine o GPU integrada); no se especifican requisitos minimos de hardware.
- El repositorio completo ocupa 0,8 GB, con unos 385 MB por cada modelo Core ML y 14 MB para el adaptador LoRA.
- El adaptador translator-tune requiere el modelo base google/translategemma-4b-it; no se detalla la VRAM necesaria para servir ese modelo base, que por su tamano de 4B suele requerir GPU con al menos 8-16 GB segun cuantizacion.
- Opciones de despliegue: Core ML en iOS para los modelos quickmt; llama.cpp u otro runtime compatible con GGUF para el adaptador, junto con el modelo base.
- No se dispone de datos de latencia ni throughput en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voicework-translators | no disponible | 96 tokens (Core ML) | en, uk | CC BY 4.0 / Terminos Gemma | Hugging Face, empaquetado para app |
| quickmt/quickmt-en-uk | no disponible | no disponible | en, uk | CC BY 4.0 | Hugging Face |
| google/translategemma-4b-it | 4B (aproximado por el nombre) | no disponible | multiple | Terminos de Uso de Gemma | Hugging Face |

La comparativa se limita a los modelos de los que se tiene referencia directa en la informacion disponible; no se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- El repositorio no es un release general: la model card indica que los archivos estan empaquetados para la app VoiceWork y no estan pensados para uso general.
- La ventana de 96 tokens limita la traduccion a fragmentos cortos; textos largos requeriran segmentacion.
- Solo cubre el par ingles-ucraniano; no hay soporte para otros idiomas.
- El reentrenamiento en-uk se hizo sobre unos 12.000 pares sinteticos, lo que puede introducir sesgos hacia el estilo hablado y reducir la calidad en registro formal o tecnico.
- El adaptador translator-tune depende del modelo base TranslateGemma y esta sujeto a los Terminos de Uso de Gemma, con posibles restricciones para uso comercial.
- No se documentan evaluaciones de calidad, sesgos ni tasas de alucinacion.
- El autor no ofrece garantias de mantenimiento ni soporte; el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tarantila/voicework-translators
- Proyecto quickmt: https://huggingface.co/quickmt
- Modelo base quickmt en-uk: https://huggingface.co/quickmt/quickmt-en-uk
- Modelo base quickmt uk-en: https://huggingface.co/quickmt/quickmt-uk-en
- Modelo base TranslateGemma: https://huggingface.co/google/translategemma-4b-it
