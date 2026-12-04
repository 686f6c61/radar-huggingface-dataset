# softsay/wanxiang-lts-zh-hans-gram

## Resumen

`wanxiang-lts-zh-hans-gram` es un modelo de lenguaje gramatical (grammar model, extensión `.gram`) para el motor de métodos de entrada Rime, orientado a la escritura en chino simplificado mediante pinyin. Lo desarrolla amzxyz como parte del proyecto 万象拼音 (Wanxiang Pinyin), y la copia publicada en Hugging Face por el usuario softsay es el fichero de la release `LTS` (2025-12-07) sin modificar, con un tamaño de 390.786.092 bytes (aproximadamente 0,4 GB) y hash SHA-256 `e9ddd501b7d536bc5ea1346f8f900ae49a719a05be349e0a17cb27e717143ca5`.

No se trata de un modelo generativo de propósito general ni de un LLM conversacional: es un modelo estadístico de n-gramas que asigna puntuaciones de probabilidad a secuencias de palabras, de modo que el motor Rime pueda desambiguar entre candidatos homófonos y elegir la segmentación correcta al convertir una cadena de pinyin en una frase completa en chino simplificado. Su relevancia es práctica: mejora la precisión de la conversión de frases largas en teclados y entornos de escritura basados en Rime, incluido el teclado iOS de SoftSay, que descarga este fichero cuando el usuario activa la opción de frases largas más precisas.

La información disponible no incluye detalles sobre arquitectura interna, número de parámetros ni ventana de contexto en el sentido habitual de los transformers; el fichero es un artefacto binario propietario del formato `.gram` de Rime. La ficha siguiente refleja únicamente lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de lenguaje gramatical en formato `.gram` para el motor Rime (n-gramas; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (artefacto binario `.gram`, no se distribuye en safetensors ni GGUF) |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | `.gram` (formato binario del motor Rime); 390.786.092 bytes |
| Autor original | amzxyz (proyecto 万象拼音 / Wanxiang Pinyin, release `LTS` de 2025-12-07) |
| Publicador en Hugging Face | softsay |
| Hash SHA-256 | `e9ddd501b7d536bc5ea1346f8f900ae49a719a05be349e0a17cb27e717143ca5` |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por el formato y el uso declarado, se trata de un modelo de lenguaje gramatical consumido por el motor Rime para puntuar secuencias de palabras en chino simplificado; el fichero `.gram` es un artefacto binario propio de ese ecosistema, no un checkpoint de transformer con pesos en safetensors o GGUF. No consta información sobre número de tokens de entrenamiento, composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

El autor original es amzxyz, responsable del proyecto 万象拼音 (RIME-LMDG). La release referenciada es `LTS` con fecha 2025-12-07. SoftSay declara explícitamente que no entrenó ni modificó el modelo: su copia es el fichero de release sin cambios, verificado por hash. Cualquier innovación técnica concreta (tokenización, suavizado, poda del modelo) no está documentada en la información disponible.

## Capacidades

- Puntuación gramatical de secuencias de palabras en chino simplificado para desambiguar la conversión pinyin a caracteres.
- Mejora de la precisión en la conversión de frases largas frente a modelos de menor orden o sin contexto gramatical.
- Integración nativa con el motor de métodos de entrada Rime mediante el formato `.gram`.
- Uso en teclados móviles: el teclado iOS de SoftSay descarga el fichero cuando el usuario activa la opción de frases largas más precisas.
- Funcionamiento local en el dispositivo, sin dependencia de servicios en la nube una vez descargado.
- No soporta generación de texto libre, razonamiento, código, matemáticas, visión, tool calling ni comportamiento de agente; no es un modelo conversacional.

## Casos de uso

- Escritura diaria en chino simplificado con Rime: el motor consulta el modelo para elegir la segmentación y los caracteres correctos al escribir frases completas en pinyin, reduciendo el número de correcciones manuales.
- Teclados móviles basados en Rime: el teclado iOS de SoftSay descarga este fichero cuando el usuario activa la opción de frases largas más precisas y lo lee desde el dispositivo, de modo que la mejora se aplica sin conexión.
- Entornos de escritura sin conexión o con requisitos de privacidad: al ejecutarse localmente sobre el fichero descargado, no se envía el texto del usuario a servidores externos.
- Configuraciones personalizadas de Rime en escritorio (Linux, macOS, Windows): usuarios que ya emplean esquemas de 万象拼音 pueden incorporar la release `LTS` para mejorar la conversión de frases largas en sus propios perfiles.
- Evaluación y comparación de modelos gramaticales: investigadores o desarrolladores de métodos de entrada pueden medir la precisión de conversión con y sin este modelo sobre corpus propios de chino simplificado.
- Distribución dentro de aplicaciones de terceros: al estar bajo CC BY 4.0, un desarrollador puede incluir el fichero en su app siempre que atribuya la autoría a amzxyz y respete los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta como parte del motor Rime, no en GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica; el consumo relevante es de almacenamiento (aproximadamente 0,4 GB) y de memoria RAM durante la carga por parte de Rime.
- Opciones de despliegue: motor de métodos de entrada Rime (escritorio y móvil); teclado iOS de SoftSay como cliente que descarga el fichero.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Idioma | Licencia | Uso | Disponibilidad |
|---|---|---|---|---|---|
| wanxiang-lts-zh-hans-gram (amzxyz, release LTS) | `.gram` | chino simplificado | CC BY 4.0 | Modelo gramatical para Rime | Hugging Face (copia de softsay) |
| Modelos gramaticales incluidos por defecto en esquemas Rime | `.gram` | chino (tradicional/simplificado según esquema) | según esquema | Puntuación gramatical para Rime | Distribuidos con los esquemas correspondientes |
| Modelos de lenguaje de propósito general (por ejemplo, LLM de 1-7B parámetros) | safetensors, GGUF | multilingüe | variable | Generación de texto, no conversión pinyin | Hugging Face y otros repositorios |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre chino simplificado; no está pensado para chino tradicional ni para otros idiomas.
- No es un modelo generativo: no puede usarse para chat, razonamiento, código ni tareas de propósito general.
- El formato `.gram` es específico del motor Rime; no es portable a otros runtimes sin conversión, y no se documenta en la información disponible cómo realizarla.
- No consta información sobre sesgos del corpus de entrenamiento ni sobre tasas de error en la conversión.
- La licencia CC BY 4.0 exige atribución a amzxyz y permite uso comercial siempre que se cumplan sus términos; conviene revisar el fichero `LICENSE` incluido en el repositorio.
- Esta copia concreta la publica softsay, no el autor original; para producción conviene verificar el hash SHA-256 contra la release oficial de amzxyz antes de desplegarla.
- No se han publicado benchmarks ni métricas de latencia, por lo que no es posible cuantificar la mejora frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/softsay/wanxiang-lts-zh-hans-gram
- Proyecto original de amzxyz (RIME-LMDG): https://github.com/amzxyz/RIME-LMDG
