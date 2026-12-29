# xiejiann/bellbird

## Resumen

Bellbird es una familia de paquetes de modelos de audio neuronal para inferencia offline en dispositivo, alojada por el usuario xiejiann en Hugging Face como espejo internacional del proyecto Bellbird de GitHub. El repositorio no contiene un modelo único entrenado desde cero, sino un catálogo (`models.json`) y archivos propietarios `.bbpack` que empaquetan pesos cuantizados en formato `.qtts` y subgrafos precompilados para NPUs de Qualcomm Hexagon y para el Apple Neural Engine mediante CoreML.

El contenido deriva de tres modelos base: VoxCPM2 (2.0B, OpenBMB) para síntesis de voz, Ming 3.0 TTS (0.5B, InclusionAI) para TTS y ACE Music v1 Flash para generación musical. Las modificaciones de Bellbird se limitan a cuantización de pesos, empaquetado en contenedores `.qtts`, compilación offline de subgrafos NPU y sellado de integridad con SHA-256 y firmas Ed25519.

Su relevancia reside en el enfoque: llevar TTS y generación musical a móviles sin conexión, con verificación criptográfica de artefactos y licencias mixtas (Apache 2.0 y ACE Music v1 Flash Community License). Ahora bien, el repositorio ocupa 92.1 GB, no registra descargas ni likes y el modelo base declarado en los metadatos es ACE-Music/ACE-Music-V1-Flash (finetune), por lo que debe tratarse con cautela y revisar las licencias antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los componentes derivan de VoxCPM2, Ming 3.0 TTS y ACE Music v1 Flash; el componente de lenguaje de este último procede de Qwen3.5-2B-Base) |
| Parametros totales | no disponible (familias base declaradas: 2.0B en VoxCPM2 y 0.5B en Ming 3.0 TTS) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos cuantizados en contenedor `.qtts` (esquema concreto no disponible) |
| Idiomas soportados | no disponible |
| Licencia | Mixta: Apache 2.0 (derivados de VoxCPM2 y Ming 3.0 TTS) y ACE Music v1 Flash Community License (derivados de ACE Music; copyright 2026 TimeDomain, Inc.) |
| Formato de pesos | `.qtts` empaquetados en archivos `.bbpack` firmados; subgrafos NPU/ANE precompilados (CoreML, Qualcomm Hexagon) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible una descripcion arquitectonica propia de Bellbird: no hay datos sobre tipo de red (transformer, difusion, flow matching, híbrido), número de capas, dimensión de embeddings ni mecanismo de atención. Lo que sí consta es la cadena de derivación: los modelos de síntesis de voz proceden de VoxCPM2 (2.0B) y Ming-omni-tts-0.5B, mientras que el componente de generación musical procede de ACE Music v1 Flash, cuyo módulo de lenguaje parte de Qwen3.5-2B-Base (Apache 2.0). Los metadatos de Hugging Face marcan ACE-Music/ACE-Music-V1-Flash como modelo base principal con relación de finetune.

Tampoco se documentan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO) ni innovaciones técnicas del autor. Las únicas intervenciones declaradas son de ingeniería: cuantización de pesos, empaquetado en `.qtts` con carga cero-copia, compilación offline de subgrafos para NPU Hexagon y Apple Neural Engine, y verificación de integridad mediante SHA-256 y firmas Ed25519. El catálogo `models.json` actúa como índice firmado de artefactos para los clientes Bellbird.

## Capacidades

- Generación de voz a partir de texto (pipeline `text-to-speech`).
- Generación de música (familia `music_gen` derivada de ACE Music v1 Flash).
- Ejecución completamente offline en dispositivo, sin llamadas a red.
- Aceleración en NPU: Qualcomm Hexagon y Apple Neural Engine (CoreML).
- Catálogo de artefactos firmado con verificación Ed25519 y SHA-256.
- Soporte de tool calling / function calling: no disponible.
- Modo de razonamiento o "thinking mode": no disponible.
- Visión, audio de entrada y otras modalidades: no disponible.
- Multilingüismo: no disponible (la model card no enumera idiomas).

## Casos de uso

- Lectura de texto sin conexión en aplicaciones móviles: los paquetes `.bbpack` con subgrafos NPU permiten integrar voces locales en apps Android (Hexagon) e iOS (Apple Neural Engine) sin exponer texto del usuario a un servidor.
- Asistente de accesibilidad para personas con discapacidad visual: el TTS offline evita dependencia de conectividad y de latencias de red, con validación criptográfica del paquete antes de cargarlo.
- Narración de contenidos en apps de lectura o prensa: los derivados de VoxCPM2 (2.0B) servirían para arquitecturas de mayor calidad y los de Ming 0.5B para respuestas rápidas con menor huella.
- Generación de música de ambiente en dispositivos: el componente ACE Music v1 Flash permite crear fondos musicales locales en apps creativas, siempre sujeto a los términos de la licencia comunitaria.
- Publicidad y videojuegos en local: síntesis de diálogos o efectos musicales desplegados en la app para reducir costes de inferencia en la nube, con la advertencia de que se requiere revisar la sección 4 de la licencia ACE Music sobre servicios de generación musical.
- Escenarios con requisitos de privacidad o entorno aislado (kioscos, vehículos, ámbito sanitario): la ejecución local más la firma de artefactos encaja en despliegues donde no se permite tráfico de datos.
- Distribución de voces con términos de atribución: la estructura de paquetes firmados facilita mantener trazabilidad de qué modelo base y qué licencia acompaña a cada artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible. El tamaño del repositorio es 92.1 GB, pero no se especifica el peso individual de cada `.bbpack`.
- GPU recomendadas: no se listan GPUs de servidor. El diseño apunta a NPUs móviles (Qualcomm Hexagon) y Apple Neural Engine.
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible.
- Despliegue: cliente Bellbird (repositorio GitHub keanji-x/bellbird), ejecución offline con paquetes `.bbpack`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información disponible no permite una comparativa cuantitativa. A modo orientativo de las familias base (tamaños declarados en la model card, no de Bellbird en sí):

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Bellbird (repositorio xiejiann/bellbird) | no disponible | no disponible | Mixta Apache 2.0 + ACE Music v1 Flash Community | 0 descargas, 0 likes |
| openbmb/VoxCPM2 | 2.0B | no disponible | Apache 2.0 | Disponible en Hugging Face |
| inclusionAI/Ming-omni-tts-0.5B | 0.5B | no disponible | Apache 2.0 | Disponible en Hugging Face |
| ACE-Music/ACE-Music-V1-Flash | no disponible | no disponible | ACE Music v1 Flash Community | Disponible en Hugging Face |

## Limitaciones y advertencias

- Repositorio sin tracción verificable: 0 descargas y 0 likes, modelo subido y actualizado en diciembre de 2026. No hay evidencia pública de validación por terceros.
- Es un paquete de artefactos derivados y firmados, no un modelo con arquitectura ni entrenamiento documentados; la ausencia de ficha técnica impide evaluar la calidad real de la síntesis.
- Licencia mixta por familia: `releases/ace-v7/*` y `releases/ace-coreml-v1/*` NO son Apache 2.0 y se rigen por ACE Music v1 Flash Community License, con obligaciones de atribución (sección 3), términos de uso comercial y servicios de generación musical (sección 4) y restricciones (sección 5).
- La política de uso aceptable (Exhibit A) prohíbe imitación no autorizada de artistas o voces identificables, infracción de derechos de autor, contenido ilegal o dañino y entrenamiento o destilación de modelos competidores desde los pesos o salidas.
- Clonación de voz: solo debe usarse con la propia voz o con consentimiento previo explícito.
- Formato propietario (`.qtts` / `.bbpack`) y subgrafos compilados para plataformas concretas: no es portable a stacks estándar de inferencia y depende del cliente Bellbird.
- Sin garantías: los archivos se ofrecen "AS IS".
- Idiomas, contexto y esquema de cuantización no documentados, lo que limita la planificación en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xiejiann/bellbird
- Repositorio GitHub de Bellbird: https://github.com/keanji-x/bellbird
- Licencia ACE Music v1 Flash: https://huggingface.co/xiejiann/bellbird/blob/main/LICENSE-ACE-MUSIC-V1-FLASH.txt
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Modelo base Ming-omni-tts-0.5B: https://huggingface.co/inclusionAI/Ming-omni-tts-0.5B
- Modelo base ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Componente de lenguaje base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
