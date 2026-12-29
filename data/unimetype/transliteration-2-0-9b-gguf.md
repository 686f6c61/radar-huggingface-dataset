# UnimeType/Transliteration-2.0-9B-GGUF

## Resumen

UnimeType Transliteration 2.0 9B (v2.6) es un modelo de generacion de texto especializado en transliteracion para metodos de entrada (IME), desarrollado por UnimeType y afinado a partir de Qwen/Qwen3.5-9B en precision BF16. Su funcion es convertir texto escrito en alfabeto latino o ASCII (pinyin, romaji, hinglish, arabizi, transliteracion de cirilico, griego, vietnamita y lenguas europeas) al sistema de escritura nativo correspondiente, manteniendo intactos los terminos en ingles intercalados, menciones con arroba, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.

El modelo cubre 12 idiomas en 13 modos de salida y emplea un protocolo compacto de mensaje de usuario en JSON de una sola linea con prompt de sistema vacio (0 tokens de sobrecarga). Se distribuye en formato GGUF con dos cuantizaciones, Q4_K_M y Q8_0, lo que permite ejecucion local en portatiles, moviles y entornos WebAssembly sin depender de la nube. Con 8.953.803.264 parametros (unos 9B) y un repositorio de 15,2 GB, es la variante insignia de la familia v2.6 (0.8B, 4B y 9B).

Es relevante porque el autor lo ha marcado como version superada (superseded) por las familias 3.0, 3.4 y 3.5, pero se mantiene publico por compatibilidad hacia atras con clientes existentes de Transliteration-2.0. Quien evalúe el modelo hoy debe saber que existe una alternativa de 4B con mayor precision declarada y menor consumo de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-9B (detalles internos de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits k-quant) y Q8_0 (8 bits casi sin perdida) |
| Idiomas soportados | 13 declarados: en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas de transliteracion en 13 modos, con japones en modo natural y kana) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio hermano en BF16 Safetensors y MLX 6-bit) |

## Arquitectura y entrenamiento

El modelo es un afinado supervisado de Qwen/Qwen3.5-9B en precision BF16 sin cuantizar, del que hereda la arquitectura transformer. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (el autor menciona `dataset_v5.1`), ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones internas de atencion o decodificacion especulativa.

La aportacion tecnica diferencial esta en la interfaz y el protocolo: el modelo opera con `unimetype-convert-short-v3`, un mensaje de usuario en JSON compacto de una sola linea y prompt de sistema vacio, de modo que no consume tokens en preambulos. La finalidad es la conversio determinista en el dispositivo, con preservacion de elementos no transliterables (codigo, URL, rutas, numeros, handles). La version v2.6 anade recuperacion de errores tipograficos en escritura a ciegas (blind-typing typo recovery) y amplia de 4 a 12 los idiomas de transliteracion. El autor reporta una precision estricta del 92,09% en un conjunto alineado con v4 de 708 casos.

## Capacidades

- Transliteracion de pinyin chino, romaji japones (modos natural y kana), hinglish para hindi, arabizi para arabe, y transliteracion de ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano.
- Preservacion de terminos en ingles intercalados, menciones con arroba, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Recuperacion de errores tipograficos en escritura a ciegas (incorporada en v2.6).
- Operacion con prompt de sistema vacio y protocolo JSON compacto de una sola linea.
- Generacion de texto conversacional en el pipeline `text-generation`.
- Capacidad multilingue documentada en 13 idiomas.
- No se documentan tool calling, function calling, modo razonamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Escritura en chino con pinyin en escritorio: el usuario teclea pinyin en un teclado ASCII y el modelo convierte a ideogramas solo en el momento deseado, sin cambiar de distribucion durante la frase.
- Entrada de japones con romaji en macOS, Windows, Linux, iOS, Android y ChromeOS: los modos natural y kana permiten elegir el estilo de salida segun el tipo de contenido (correo, chat, documentacion).
- Entrada de hindi via hinglish y de arabe via arabizi para usuarios que no dominan el teclado nativo: el modelo tolera ortografias romanizadas habituales y preserva hashtags y menciones.
- Desarrollo y edicion de codigo con atajos ASCII de una tecla en Figma, Blender u Overleaf: el modelo no altera fragmentos de codigo, comandos LaTeX ni rutas.
- Atencion al cliente multilingue: redaccion de respuestas en espanol, frances, portugues, aleman, italiano, ruso o vietnamita a partir de texto romanizado, controlando la salida en chino, japones, hindi y arabe.
- Procesamiento local sin red: clasificacion y normalizacion de texto romanizado procedente de formularios o chats para pipelines de datos, con salida en escritura nativa.
- Integracion en entornos sin GPU dedicada: la cuantizacion Q4_K_M permite ejecutar la conversion en portatiles y en WebAssembly dentro del navegador.

## Benchmarks y rendimiento

La model card atribuye a Transliteration-2.0-9B una precision estricta del 92,09% sobre un conjunto alineado con v4 de 708 casos. No se publican en la informacion disponible resultados numericos para MMLU, HumanEval, GSM8K ni comparaciones tabuladas por modelo.

| Metrica | Resultado | Notas |
|---|---|---|
| Precision estricta (conjunto v4, 708 casos) | 92,09% | Dato declarado por el autor en la model card para la variante 9B v2.6 |
| MMLU, HumanEval, GSM8K | No disponible | No aplica directamente al caso de uso del modelo, no se han publicado datos |
| Comparativa frente a DeepSeek V4.1 Flash | No disponible con cifras | La model card afirma que la familia posterior 3.5-zh-9B supera al modelo de nube, sin numeros en esta ficha |

## Requisitos de hardware

- VRAM o memoria unificada estimada segun la model card: aproximadamente 5,6 a 7,4 GB para la familia 9B, segun formato y cuantizacion.
- GGUF Q4_K_M: opcion equilibrada de velocidad y RAM para portatiles, runtimes moviles y WebAssembly; requiere entorno con al menos 6 GB libres como referencia.
- GGUF Q8_0: cuantizacion casi sin perdida, recomendada para LM Studio, `llama.cpp` y Ollama en escritorio; requiere entorno con al menos 8 GB libres como referencia.
- Repositorio completo: 15,2 GB, que incluye ambas cuantizaciones y ficheros auxiliares.
- GPU dedicadas recomendadas: no disponibles; el modelo esta pensado para ejecucion en CPU y Apple Silicon (MLX 6-bit) y no se indican modelos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no se especifican modelos concretos, pero por tamano deberia ejecutarse en tarjetas de 8 GB o mas en Q4_K_M; dato no confirmado por el autor.
- Opciones de despliegue: `llama.cpp`, Ollama (con Modelfiles en el repositorio de GitHub), LM Studio, `mlx-lm` en Apple Silicon y entornos WebAssembly; el repositorio hermano en BF16 Safetensors permite PyTorch y vLLM.
- Latencia y throughput: no disponibles para esta version 9B; se cita 197 ms solo para el modelo posterior Transliteration-3.5-zh-4B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Estado |
|---|---|---|---|---|---|
| UnimeType/Transliteration-2.0-9B-GGUF (este) | 9B | No disponible | 92,09% de precision estricta en 708 casos v4 | Apache 2.0 | Version superada, mantenida por compatibilidad |
| UnimeType/Transliteration-3.4-4B-GGUF | 4B | No disponible | 74,0% declarado, con 0 casos danados y resultado superior a 3.0-9B | No disponible | Version recomendada para 12 idiomas |
| UnimeType/Transliteration-3.5-zh-9B-GGUF | 9B | No disponible | Declarado por encima de DeepSeek V4.1 Flash | No disponible | Version insignia para chino e ingles |
| UnimeType/Transliteration-3.0-9B-GGUF | 9B | No disponible | Hasta +16 puntos porcentuales de exactitud ciega declarada frente a v2.6 | No disponible | Version recomendada de 12 idiomas |

Todas las alternativas pertenecen a la misma familia de UnimeType; no se han identificado en la informacion disponible otros modelos comparables de terceros centrados en transliteracion para IME.

## Limitaciones y advertencias

- El repositorio esta marcado como version superada: el autor recomienda migrar a Transliteration-3.4-4B-GGUF para 12 idiomas y a Transliteration-3.5-zh para chino e ingles.
- El modelo depende de un protocolo muy concreto (JSON compacto de una linea, prompt de sistema vacio); salir de ese formato puede degradar la salida.
- La documentacion no incluye datos sobre sesgos, tasa de alucinacion en transliteracion, ni comportamiento ante texto muy largo sin estructura clara.
- La longitud de contexto no esta publicada, por lo que no se puede garantizar el tratamiento de entradas extensas.
- Se trata de una transliteracion determinista para entrada de usuario: no se debe confiar en el modelo para tareas abiertas de razonamiento, codigo o matematicas, su uso esta restringido por diseno.
- Licencia Apache 2.0, permisiva para uso comercial; deben conservarse los avisos de licencia y los terminos de Qwen/Qwen3.5-9B del modelo base.
- Los vehiculos de la familia son GGUF de cuantizacion: Q4_K_M introduce perdida de fidelidad frente a BF16, y la latencia real no esta cuantificada para este tamano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Toolkit de inferencia local y Modelfiles de Ollama: https://github.com/UnimeType/transliteration
- Playground interactivo: https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Aplicacion de teclado UnimeType: https://unimetype.com/download?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_2_6
- Metodologia de evaluacion y guia de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models?utm_source=huggingface&utm_medium=referral&utm_campaign=transliteration_2_6
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Version recomendada 12 idiomas: https://huggingface.co/UnimeType/Transliteration-3.4-4B-GGUF
- Version chino rapida: https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-GGUF
- Version chino insignia: https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-GGUF
- Version 3.0-9B: https://huggingface.co/UnimeType/Transliteration-3.0-9B-GGUF
- Variante 0.8B: https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante 4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Variante 9B en MLX: https://huggingface.co/UnimeType/Transliteration-2.0-9B
- Variante 9B en BF16 Safetensors: https://huggingface.co/UnimeType/Transliteration-2.0-9B-Safetensors
