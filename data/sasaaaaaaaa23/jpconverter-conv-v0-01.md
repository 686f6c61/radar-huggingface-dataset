# SasAaaaAaaa23/JPConverter-Conv-V0.01

## Resumen

JPConverter-Conv-V0.01 es un modelo de conversion para sistemas de entrada (IME) en japones, desarrollado por el usuario SasAaaaAaaa23 y publicado en Hugging Face con licencia MIT. Con 39.147.466 parametros, esta disenado como un motor de conversion hiragana/katakana a texto con kanji en contextos de escritura japonesa, incluyendo conversion en vivo durante la entrada y reconversion de candidatos existentes.

La relevancia tecnica del modelo reside en su arquitectura no estandar: un Transformer "loopado" de seis bloques internos que, al iterarse, se comporta como un modelo de 12 capas. Ademas, incorpora IDs de segmento en la capa de embeddings, engramas y una estructura de prompt basada en tokens especiales (`<lctx>`, `<in>`, `<out>`, `<ent>`, `<hyp>`) para delimitar contexto izquierdo, lectura, candidatos y salida. Esto lo aleja del uso tipico de un LLM: no funciona con un prompt de texto plano en un entorno de ejecucion convencional.

El modelo esta orientado exclusivamente al japones, tiene un tamano reducido (repo de 0,2 GB) y se distribuye en formato GGUF, lo que facilita su despliegue local, pero que requiere un runtime que soporte especificamente su arquitectura y los tokens de segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con loop de 6 bloques internos (equivalente a 12 capas), con IDs de segmento y engramas en la capa de embeddings |
| Parametros totales | 39.147.466 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en GGUF) |
| Idiomas soportados | Japones (`ja`) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se describe como un Transformer ligero orientado a la conversion de texto para IMEs japoneses. Su innovacion principal es la arquitectura de Transformer iterativo: seis bloques internos que se repiten, logrando un comportamiento equivalente a un modelo de 12 capas con menor numero de pesos. La entrada no es solo una secuencia de token IDs: cada posicion lleva asociado un ID de segmento que indica si pertenece a `HEAD`, `LCTX` (contexto izquierdo), `HYP` (candidato previo), `IN` (lectura de entrada) o `OUT` (salida). Esta combinacion de tokens y segment IDs se integra en la capa de embeddings, junto con mecanismos de engramas que capturan coincidencias de n-gramas para reforzar la conversion.

El prompt sigue un formato estructurado basado en tokens especiales: `<s>` para inicio de secuencia, `<lctx>` para el contexto izquierdo previo al cursor, `<hyp>` para candidatos existentes (opcional, util para reconversion), `<in>` para la lectura en katakana, `<reserved_2>` o `<reserved_3>` para seleccionar el modo de conversion (en vivo o al finalizar la entrada), `<out>` como marca de inicio de generacion, y `</s>` (ID 2) como fin. Ademas, admite hasta 16 entradas de diccionario de usuario mediante slots `<ent>` con termino, lectura (`<yomi>`), sinonimos (`<sub>`), ejemplo (`<ex>`) y categoria (`<cls>`). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en japones para conversion de hiragana/katakana a texto con kanji en contextos de IME.
- Conversion en vivo (`<reserved_2>`) durante la escritura y conversion estandar (`<reserved_3>`) al confirmar la entrada.
- Reconversion de candidatos previos mediante la seccion `<hyp>`.
- Incorporacion de diccionario de usuario y nombres propios con hasta 16 entradas `<ent>`, incluyendo lectura, sinonimos, ejemplos y categoria gramatical.
- Uso de contexto izquierdo (`<lctx>`) para desambiguar la conversion segun las palabras previas al cursor.
- Formato de prompt estructurado por tokens especiales y segment IDs, no compatible con prompts de texto plano.
- No consta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Conversion de texto en IMEs japoneses de escritorio: el modelo recibe la lectura en katakana junto con el contexto izquierdo y devuelve el texto convertido, mejorando la precision frente a conversiones sin contexto.
- Reconversion de candidatos en editores de texto: usando la seccion `<hyp>` y `<lctx>`, el usuario puede solicitar una nueva conversion de texto ya escrito, por ejemplo al detectar un kanji incorrecto.
- Conversion en vivo mientras se escribe: el modo `<reserved_2>` permite actualizar la conversion a medida que el usuario introduce caracteres, sin esperar a confirmar la palabra completa.
- Soporte de diccionario personalizado en aplicaciones de escritura: los slots `<ent>` permiten que terminos propios, nombres de empresas, lugares o productos queden registrados y se conviertan correctamente.
- Integracion en aplicaciones de mensajeria o formularios web con IME personalizado: al ser un modelo de 39 millones de parametros en GGUF, puede ejecutarse en local con baja latencia en equipos de usuario final.
- Prototipos de investigacion sobre arquitecturas de Transformer iterativo y segment embeddings: el modelo sirve como caso de estudio reproducible para evaluar el impacto de los IDs de segmento en tareas de generacion condicionada.
- Procesamiento de texto japones en pipelines de transcripcion o dictado: la conversion de lecturas a kanji con contexto permite postprocesar lecturas generadas automaticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 39,1 millones de parametros en punto flotante de 32 bits ocuparia aproximadamente 156 MB, y en cuantizacion de 4 bits alrededor de 20-40 MB.
- GPU recomendadas: no disponible; por su tamano es viable en CPU.
- Compatibilidad con GPU de consumo: si, el tamano del repo es de 0,2 GB, por lo que cabe en practicamente cualquier GPU de consumo actual, aunque el requisito real depende del runtime que soporte la arquitectura.
- Opciones de despliegue: no se especifican runtimes compatibles; llama.cpp, Ollama, vLLM o TGI no estan confirmados, ya que el modelo requiere soporte de IDs de segmento, engramas y Transformer iterativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| JPConverter-Conv-V0.01 | 39,1 M | No disponible | Japones | MIT | GGUF | Hugging Face |
| Alternativas especificas de conversion japonesa | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con modelos equivalentes de conversion para IME japones.

## Limitaciones y advertencias

- Requiere un runtime especifico: no funciona con un prompt de texto plano en un LLM habitual, ya que necesita soporte de IDs de segmento, engramas y arquitectura de Transformer iterativo.
- El modelo esta orientado solo al japones; no se documenta soporte multilingue.
- Los datos de entrenamiento, la longitud de contexto y los benchmarks no estan publicados, por lo que no es posible evaluar su calidad o fiabilidad de forma objetiva.
- Al ser un modelo pequeno de 39 millones de parametros, es previsible una cobertura limitada de vocabulario y de casos dificiles de desambiguacion, aunque se trata de una inferencia no verificada.
- Licencia MIT: permite uso comercial, modificacion y distribucion siempre que se incluya la licencia original.
- El repositorio tiene muy pocas descargas (173) y ningun "like", y su autor no ofrece soporte ni mantenimiento documentado, lo que supone un riesgo para uso en produccion.
- No se documentan sesgos ni riesgos de alucinacion especificos, aunque al ser un modelo de generacion autoregresiva libre es posible que produzca conversiones incorrectas o textos incoherentes.

## Enlaces

- Hugging Face: https://huggingface.co/SasAaaaAaaa23/JPConverter-Conv-V0.01
- Contacto del autor (X): https://x.com/Sasa__0223
