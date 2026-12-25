# tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-MLX-4bit es una cuantizacion a 4 bits en formato MLX de un modelo multimodal de 30B parametros derivado de Muse-Glimmer-1.5-30B (Meta Superintelligence Labs), en su variante "uncensored" con ajuste agresivo realizada por HauhauCS. La conversion la firma el usuario tuhoiisa y esta pensada exclusivamente para Apple Silicon, ya que utiliza la libreria MLX y `mlx-vlm`.

El modelo es capaz de procesar imagenes y texto (pipeline `image-text-to-text`) y los tags indican soporte de vision, video, razonamiento agentico, generacion de codigo y conversacion de rol. Al tratarse de un modelo afinado para eliminar restricciones de rechazo, esta orientado a casos de roleplay y generacion creativa sin filtros de contenido, aunque conserva capacidades tecnicas generales.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B multimodal en hardware Apple con memoria unificada de 24 GB o mas, algo imposible con los pesos BF16 originales. El repo ocupa unos 19,5 GB en cuatro shards safetensors y su licencia es Apache 2.0 con clausulas adicionales de atribucion comercial de HauhauCS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + codificador de vision); detalles internos no disponibles |
| Parametros totales | no disponible (el nombre indica 30B, no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con `group_size=64`; codificador de vision y proyector en BF16 |
| Idiomas soportados | ingles y multilingue |
| Licencia | apache-2.0-with-hauhaucs-attribution (con addendum de atribucion comercial y SHA de seguridad de HauhauCS) |
| Formato de pesos | safetensors (MLX), 4 shards, ~19,5 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un modelo multimodal `image-text-to-text` con soporte de vision y video, y que se ejecuta mediante `mlx-vlm`, lo que implica un componente de lenguaje junto a un codificador de vision y un proyector. No se indica el numero de capas, tipo de atencion ni si emplea tecnicas como decodificacion especulativa nativa, aunque el autor sugiere emparejarlo con un drafter DFlash-2 para acelerar la generacion.

No hay datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF o DPO. Lo unico verificable es el proceso de ajuste posterior: HauhauCS produjo una version "Uncensored" con una variante "Aggressive" de eliminar rechazos, y sobre ella tuhoiisa aplico una cuantizacion a 4 bits (group_size=64) manteniendo en BF16 el codificador de vision y el proyector, integrados en el propio checkpoint sin fichero `mmproj` separado.

## Capacidades

- Generacion de texto y conversacion multiturno.
- Procesamiento de imagenes y video (pipeline image-text-to-text, tags vision y video).
- Razonamiento agentico y multi-paso (tag agentic).
- Generacion de codigo (tag coding).
- Roleplay y conversaciones sin filtros de rechazo (tags uncensored, roleplay, rp).
- Capacidades multilingues (tag multilingual, con ingles como idioma principal).
- Alternativa de aceleracion mediante decodificacion especulativa con drafters DFlash-2 externos.
- No se documentan tool calling, function calling, modo thinking ni audio.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar el modelo con `mlx-vlm` para describir imagenes, responder preguntas sobre capturas o documentos escaneados sin salir del equipo, aprovechando la cuantizacion de 4 bits.
- Roleplay y narrativa interactiva: el ajuste uncensored-aggressive permite generar dialogos y ficcion sin rechazos, orientado a autores y comunidades de juego de rol.
- Analisis de video corto: combinando los tags de video y la ventana de vision, se pueden resumir o etiquetar clips en flujos locales de investigacion.
- Generacion de codigo asistida en Apple Silicon: usar la capacidad de coding en editores locales (LM Studio, oMLX) sin depender de la nube.
- Prototipado de agentes locales: el tag agentic indica aptitud para cadenas de razonamiento multi-paso en entornos de prueba con hardware de 24-32 GB.
- Traduccion y asistencia multilingue experimental: con el tag multilingual, aunque el soporte principal sea ingles, util para borradores y comparativas.
- Experimentos de investigacion sobre alineacion y censura: al estar disponible la variante BF16 y la cuantizada, permite comparar comportamientos con y sin ajuste de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria recomendada por el autor: 24 GB o mas de memoria unificada; 32 GB o mas para contextos largos.
- Tamano en disco del checkpoint: aproximadamente 19,5 GB en cuatro shards safetensors.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra con memoria unificada adecuada). No es un formato para GPU NVIDIA, dado que usa MLX.
- En consumer GPU tradicional: no aplica, porque los pesos estan en formato MLX; para NVIDIA habria que usar la version BF16 o convertir a otras cuantizaciones (no disponibles en este repo).
- Despliegue: `mlx-vlm` (CLI y libreria Python), LM Studio (backend MLX) y oMLX.
- Aceleracion opcional: emparejar con drafters 4-bit MLX DFlash-2 (por ejemplo `kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit` o `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`) para decodificacion especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (tuhoiisa MLX 4-bit) | 30B (segun nombre, no verificado) | no disponible | 4-bit MLX, vision BF16 | apache-2.0 + addendum HauhauCS | Hugging Face, solo Apple Silicon |
| HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16 | 30B (segun nombre) | no disponible | BF16 | apache-2.0 + addendum HauhauCS | Hugging Face, GPU/CPU |
| meta-models/Muse-Glimmer-1.5-30B | 30B (segun nombre) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit` | 30B (segun nombre) | no disponible | INT4 QAT MLX + drafter | no disponible | Hugging Face, Apple Silicon |

## Limitaciones y advertencias

- Es un modelo "uncensored": no aplica filtros de rechazo, lo que aumenta el riesgo de generar contenido sensible, ilegal o danino segun el uso.
- Riesgo de alucinacion no cuantificado; al no haber benchmarks publicados, el rendimiento factual es desconocido.
- Contexto maximo no documentado: no se puede planificar con ventanas concretas.
- Solo funciona en Apple Silicon con MLX; no es portable a vLLM, llama.cpp, Ollama ni TGI sin reconversion.
- El codificador de vision y el proyector quedan en BF16, por lo que el consumo real excede el de un modelo solo-texto de 4 bits.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM.
- Licencia con addendum de HauhauCS: requiere atribucion comercial y cumplimiento del SHA de seguridad; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- La version es una cuantizacion de terceros (tuhoiisa) sobre un ajuste tambien de terceros (HauhauCS): puede introducir degradacion frente al BF16 original, especialmente en idiomas distintos del ingles.
- El soporte multilingue es secundario; el ingles es el idioma principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuhoiisa/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-MLX-4bit
- Modelo base BF16 (HauhauCS): https://huggingface.co/HauhauCS/Muse-Glimmer-1.5-30B-Uncensored-HauhauCS-Aggressive-BF16
- Modelo original (Meta Superintelligence Labs): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 (kaisers): https://huggingface.co/kaisers/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Drafter DFlash-2 (seudonym): https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Apoyo al autor: https://buymeacoffee.com/tuhoiisa
